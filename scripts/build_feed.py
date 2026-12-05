#!/usr/bin/env python3
"""Build RSS and JSON feeds of school lunch menus from Mateo's open menu API.

Runs once a week (Friday evening, see .github/workflows/feed.yml) and fetches,
in one request per unit, every day from yesterday through Sunday of the coming week.

Output (under feed/):
  index.json            all units with names, types, municipality and feed URLs
  <unitId>/week.json    the coming week's menu (Monday-Friday) for one unit
  <unitId>/rss.xml      the same menu as RSS 2.0, one item per day
  <unitId>/days.json    every fetched day (the raw range the other files are cut from)
  <unitId>/3day.json    yesterday, today and tomorrow
  <unitId>/3day.xml     the same three days as RSS 2.0

A full run does nothing but the --daily work if the target week has already been fetched
since the latest Friday 17:00 UTC, so extra or late runs cost no API requests.
--force fetches anyway.

Run with --daily (once a day, just after midnight) to rebuild only the 3day files
from days.json. That mode makes no API requests.

It also regenerates mateo_open_list_en.md and the stats block in README.md
(between the <!-- stats:start --> and <!-- stats:end --> markers).
Run with --list-only to refresh just the list and README without fetching menus.

Only the Python standard library is used.
"""
import collections
import datetime as dt
import email.utils
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

API = "https://meny-api.mateo.se/api/v1"
SITE = "https://meny.mateo.se"
PAGES = os.environ.get("FEED_BASE_URL", "https://vibbe.github.io/mateo_feed").rstrip("/")
OUT = os.environ.get("FEED_DIR", "feed")
UA = {"User-Agent": "mateo_feed/1.0 (+https://github.com/vibbe/mateo_feed)"}
DELAY = 0.5             # seconds between requests
MAX_FAIL_RATIO = 0.2    # abort without writing anything if more than this share of units fail
TZ = ZoneInfo("Europe/Stockholm")
WEEKDAYS = ["Måndag", "Tisdag", "Onsdag", "Torsdag", "Fredag", "Lördag", "Söndag"]
RELATIVE = [("yesterday", "Igår"), ("today", "Idag"), ("tomorrow", "Imorgon")]


def get_json(path):
    url = API + path
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read())
        except Exception as e:  # network, HTTP or JSON error
            last = e
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"{url}: {last}")


def target_week(now):
    """Next week from Friday onwards (the scheduled run), otherwise the current week."""
    monday = now.date() - dt.timedelta(days=now.weekday())
    if now.weekday() >= 4:
        monday += dt.timedelta(days=7)
    return monday, monday + dt.timedelta(days=4)


def last_weekly_slot(now):
    """The latest Friday 17:00 UTC (the weekly cron time) at or before now."""
    utc = now.astimezone(dt.timezone.utc)
    slot = utc.replace(hour=17, minute=0, second=0, microsecond=0)
    slot -= dt.timedelta(days=(utc.weekday() - 4) % 7)
    if slot > utc:
        slot -= dt.timedelta(days=7)
    return slot


def already_fetched(now, monday):
    """True if the target week has been fetched since the latest weekly slot."""
    try:
        with open(f"{OUT}/index.json", encoding="utf-8") as f:
            index = json.load(f)
        return (index["week"]["from"] == monday.isoformat()
                and dt.datetime.fromisoformat(index["fetched"]) >= last_weekly_slot(now))
    except (OSError, ValueError, KeyError, TypeError):
        return False  # missing or unreadable: fetch


def load_catalog():
    """All counties -> organizations -> units, plus a flat, id-sorted unit list."""
    catalog, units = [], []
    for county in get_json("/counties"):
        orgs = []
        for org in county.get("organizations", []):
            time.sleep(DELAY)
            data = get_json("/organizations/" + urllib.parse.quote(org["slug"]))
            org_units = []
            for u in data.get("units") or []:
                unit = {
                    "id": u["id"],
                    "name": (u.get("name") or "").strip(),
                    "type": u.get("type"),
                    "organization": org["name"],
                    "organizationSlug": org["slug"],
                    "county": county["name"],
                }
                org_units.append(unit)
                units.append(unit)
            orgs.append({"name": org["name"], "slug": org["slug"], "units": org_units})
        catalog.append({"name": county["name"], "organizations": orgs})
    return catalog, sorted(units, key=lambda u: u["id"])


def parse_days(raw):
    """API response -> {date: day} with cleaned meal names."""
    out = {}
    for d in raw:
        date = d["date"][:10]
        meals = [{"name": " ".join((m.get("name") or "").split()),
                  "type": m.get("type"),
                  "allergens": m.get("allergens") or [],
                  "labels": m.get("labels") or []}
                 for m in d.get("meals") or [] if (m.get("name") or "").strip()]
        out[date] = {"deviation": d.get("deviation"), "meals": meals}
    return out


def day_entry(date, by_date):
    d = by_date.get(date.isoformat(), {})
    return {"date": date.isoformat(), "weekday": WEEKDAYS[date.weekday()],
            "deviation": d.get("deviation"), "meals": d.get("meals", [])}


def date_range(start, end):
    return [start + dt.timedelta(days=i) for i in range((end - start).days + 1)]


def unit_page(unit):
    return f"{SITE}/{urllib.parse.quote(unit['organizationSlug'])}/{unit['id']}"


def meal_line(meal):
    """Dish name prefixed with Mateo's own meal type, e.g. 'Lunch 2: ...', when there is one."""
    kind = (meal.get("type") or "").strip().rstrip(":").strip()
    return f"{kind}: {meal['name']}" if kind else meal["name"]


def rss(unit, items, built, title, description, guid_suffix=None):
    """items: list of (item title, day dict). Days without meals or deviation are skipped."""
    page = unit_page(unit)
    root = ET.Element("rss", version="2.0")
    ch = ET.SubElement(root, "channel")
    ET.SubElement(ch, "title").text = f"{unit['name']} ({unit['organization']}) – {title}"
    ET.SubElement(ch, "link").text = page
    ET.SubElement(ch, "description").text = (
        f"{description} for {unit['name']}, {unit['organization']}. "
        "Unofficial mirror of Mateo's menu data.")
    ET.SubElement(ch, "language").text = "sv"
    ET.SubElement(ch, "lastBuildDate").text = email.utils.format_datetime(built)
    for item_title, day in items:
        lines = [meal_line(m) for m in day["meals"]]
        if day["deviation"]:
            lines.insert(0, str(day["deviation"]))
        if not lines:
            continue  # weekend / holiday / closed / not published
        date = dt.date.fromisoformat(day["date"])
        it = ET.SubElement(ch, "item")
        ET.SubElement(it, "title").text = item_title
        ET.SubElement(it, "description").text = "\n".join(lines)
        ET.SubElement(it, "link").text = page
        guid = f"mateo-{unit['id']}-{day['date']}"
        if guid_suffix:
            guid += "-" + guid_suffix(day)
        ET.SubElement(it, "guid", isPermaLink="false").text = guid
        ET.SubElement(it, "pubDate").text = email.utils.format_datetime(
            dt.datetime.combine(date, dt.time(6, 0), TZ))
    ET.indent(root)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"


def short_date(day):
    date = dt.date.fromisoformat(day["date"])
    return f"{day['weekday']} {date.day}/{date.month}"


def unit_fields(stored):
    return {k: stored[k] for k in ("id", "name", "type", "organization", "organizationSlug", "county")}


def write_3day(stored, today, built):
    """Write <id>/3day.json and 3day.xml (yesterday, today, tomorrow) from a days.json dict."""
    unit = unit_fields(stored)
    by_date = {d["date"]: d for d in stored["days"]}
    lo, hi = stored["range"]["from"], stored["range"]["to"]
    days, items = [], []
    for offset, (rel, label) in zip((-1, 0, 1), RELATIVE):
        date = today + dt.timedelta(days=offset)
        day = dict(day_entry(date, by_date), relative=rel)
        # outside the fetched range: we simply do not know (e.g. the weekly run failed)
        day["missing"] = not (lo <= day["date"] <= hi)
        days.append(day)
        items.append((f"{label} – {short_date(day)}", day))
    data = dict(unit, today=today.isoformat(), built=built.isoformat(),
                fetched=stored["fetched"], days=days)
    base = f"{OUT}/{unit['id']}"
    try:
        with open(f"{base}/3day.json", encoding="utf-8") as f:
            old = json.load(f)
        if (old["today"], old["fetched"]) == (data["today"], data["fetched"]):
            return  # already built for this day from this data: avoid a timestamp-only commit
    except (OSError, ValueError, KeyError):
        pass
    write(f"{base}/3day.json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    write(f"{base}/3day.xml", rss(unit, items, built, "yesterday, today, tomorrow",
                                  "Lunch menu for yesterday, today and tomorrow",
                                  guid_suffix=lambda d: d["relative"]))


def build_3day_all(today, built):
    n = 0
    for name in sorted(os.listdir(OUT)):
        path = os.path.join(OUT, name, "days.json")
        if name.isdigit() and os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                write_3day(json.load(f), today, built)
            n += 1
    return n


TYPE_NAMES = {
    "preschool": "Preschool", "school": "School", "retirementhome": "Retirement home",
    "homecare": "Home care", "dayprogram": "Day program",
    "highschool": "Upper secondary school", "afterschoolcenter": "After-school centre",
}
LIST_FILE = os.environ.get("LIST_FILE", "mateo_open_list_en.md")
README_FILE = os.environ.get("README_FILE", "README.md")
STATS_START, STATS_END = "<!-- stats:start -->", "<!-- stats:end -->"


def type_name(t):
    return TYPE_NAMES.get(t, t or "")


def list_stats(catalog):
    orgs = [o for c in catalog for o in c["organizations"]]
    units = [u for o in orgs for u in o["units"]]
    types = collections.Counter(u["type"] for u in units)
    return {
        "counties": len(catalog),
        "orgs": len(orgs),
        "orgs_with_units": sum(1 for o in orgs if o["units"]),
        "units": len(units),
        "types": types.most_common(),
        "other": [o["name"] for c in catalog if c["name"] == "Övrigt" for o in c["organizations"]],
    }


def anchor(name):
    return name.lower().replace(" ", "-")


def build_list(catalog, date, monday, friday):
    st = list_stats(catalog)
    counties = sorted(catalog, key=lambda c: c["name"])
    county_line = f"- {st['counties']} counties"
    if st["other"]:
        county_line += (f" ({st['counties'] - 1} Swedish counties plus \"Övrigt\", which holds organizations "
                        f"not tied to a county: {', '.join(st['other'])})")
    out = [
        "# Mateo open menu API — all units",
        "",
        "A list of all units (schools, preschools, retirement homes etc.) available in Mateo's open menu API, "
        "`https://meny-api.mateo.se/api/v1`. Mateo is the menu provider used by many Swedish municipalities, so this "
        "list does not cover every school in Sweden, only the municipalities that use Mateo. Municipality, county "
        "and unit names are kept in Swedish.",
        "",
        "The API is undocumented but public and needs no key. It was found in the JS bundle of https://meny.mateo.se. "
        "It may change without notice.",
        "",
        "**Feeds:** every unit has a weekly RSS and JSON feed with the coming week's menu, linked in the tables "
        "below, and a 3-day feed (yesterday, today, tomorrow) at the same address with `3day.xml` / `3day.json` "
        f"instead. See the [README](README.md) for details, or [{PAGES}/{OUT}/index.json]({PAGES}/{OUT}/index.json) "
        "for all units in machine-readable form.",
        "",
        f"**Fetched:** {date} (updated automatically every Friday)",
        "",
        county_line,
        f"- {st['orgs']} organizations ({st['orgs_with_units']} with published units). Most are municipalities; "
        "some municipalities have more than one organization (for example a separate one for education), and "
        "Mateo has its own demo organization.",
        f"- **{st['units']} units in total**",
        "",
        "Units per type:",
        "",
    ]
    out += [f"- {type_name(t)}: {n}" for t, n in st["types"]]
    out += [
        "",
        "## Endpoints",
        "",
        "| Request | Returns |",
        "|---|---|",
        "| `GET /counties` | All counties with their organizations |",
        "| `GET /organizations` | All organizations (municipalities etc.) |",
        "| `GET /organizations/{slug}` | One organization including its `units` |",
        "| `GET /units/search?q=<text>` | Search units by name |",
        "| `GET /days/{unitId}?from=YYYY-MM-DD&to=YYYY-MM-DD` | The menu, per day |",
        "",
        "Example:",
        "",
        "```bash",
        f'curl -s "https://meny-api.mateo.se/api/v1/days/23?from={monday}&to={friday}"',
        "```",
        "",
        "`unitId` in the tables is the id that `/days/{unitId}` takes. It is also the number at the end of the "
        "meny.mateo.se URL. The meny.mateo.se links are built from the same id and slug but have not been checked "
        "one by one.",
        "",
        "## Fair use",
        "",
        "The API is unofficial. Cache the results on your server or device instead of polling, and pause between "
        "requests if you query many units. Slugs with å/ä/ö (e.g. `laxå`) must be URL-encoded.",
        "",
        "## Contents",
        "",
        "Grouped by county, then by municipality (organization). Municipalities that are signed up but have not "
        "published any units are listed at the end of each county.",
        "",
    ]
    out += [f"- [{c['name']}](#{anchor(c['name'])})" for c in counties]
    out.append("")
    for c in counties:
        out += [f"## {c['name']}", ""]
        empty = []
        for o in sorted(c["organizations"], key=lambda o: o["name"]):
            if not o["units"]:
                empty.append(f"{o['name']} (`{o['slug']}`)")
                continue
            out += [f"### {o['name']} (`{o['slug']}`, {len(o['units'])} units)", "",
                    "| unitId | Name | Type | Menu | Feed |", "|---:|---|---|---|---|"]
            for u in sorted(o["units"], key=lambda u: u["name"].lower()):
                name = u["name"].replace("|", "\\|")
                feed = f"{PAGES}/{OUT}/{u['id']}"
                out.append(f"| {u['id']} | {name} | {type_name(u['type'])} | "
                           f"[meny.mateo.se]({SITE}/{urllib.parse.quote(o['slug'])}/{u['id']}) | "
                           f"[RSS]({feed}/rss.xml) · [JSON]({feed}/week.json) |")
            out.append("")
        if empty:
            out += ["**Signed up but no units published yet:** " + ", ".join(empty), ""]
    return "\n".join(out)


def build_readme_stats(catalog, date):
    st = list_stats(catalog)
    lines = [
        STATS_START,
        f"The list was last updated on {date}. It covers **{st['units']} units** from {st['orgs_with_units']} "
        "organizations. Most are municipalities; some municipalities have more than one organization (for example "
        f"a separate one for education), and Mateo has its own demo organization. {st['orgs']} organizations are "
        "registered in the API, but most have not published any units yet.",
        "",
        "| Type | Count |",
        "| :--- | ---: |",
    ]
    lines += [f"| {type_name(t)} | {n} |" for t, n in st["types"]]
    lines += [f"| **Total** | **{st['units']}** |", STATS_END]
    return "\n".join(lines)


def update_readme(catalog, date):
    if not os.path.exists(README_FILE):
        return
    text = open(README_FILE, encoding="utf-8").read()
    a, b = text.find(STATS_START), text.find(STATS_END)
    if a < 0 or b < a:
        print("README has no stats markers, skipping", file=sys.stderr)
        return
    write(README_FILE, text[:a] + build_readme_stats(catalog, date) + text[b + len(STATS_END):])


def write(path, text):
    if os.path.dirname(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def main():
    now = dt.datetime.now(TZ)
    monday, friday = target_week(now)

    if "--daily" in sys.argv:
        built = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        n = build_3day_all(now.date(), built)
        print(f"3-day feeds for {now.date()} written for {n} units", file=sys.stderr)
        return

    if "--list-only" in sys.argv:
        # Only refresh mateo_open_list_en.md and the README stats (no menu requests).
        catalog, _ = load_catalog()
        date = now.date().isoformat()
        write(LIST_FILE, build_list(catalog, date, monday, friday))
        update_readme(catalog, date)
        print("List and README updated", file=sys.stderr)
        return
    if "--force" not in sys.argv and already_fetched(now, monday):
        build_3day_all(now.date(), dt.datetime.now(dt.timezone.utc).replace(microsecond=0))
        print(f"Week {monday} is already fetched, no API requests made (--force to override)",
              file=sys.stderr)
        return
    # One request per unit covers yesterday (for the 3-day feed) through the coming Sunday.
    range_from = min(now.date() - dt.timedelta(days=1), monday)
    range_to = friday + dt.timedelta(days=2)  # through Sunday, so Friday's "tomorrow" is covered
    print(f"Week {monday} – {friday}, fetching {range_from} – {range_to}", file=sys.stderr)

    catalog, units = load_catalog()
    print(f"{len(units)} units", file=sys.stderr)

    fetched_days, failed = {}, []
    for i, u in enumerate(units, 1):
        time.sleep(DELAY)
        try:
            raw = get_json(f"/days/{u['id']}?from={range_from}&to={range_to}")
            fetched_days[u["id"]] = parse_days(raw)
        except Exception as e:
            failed.append(u["id"])
            print(f"FAIL {u['id']}: {e}", file=sys.stderr)
        if i % 100 == 0:
            print(f"{i}/{len(units)}", file=sys.stderr)

    if units and len(failed) / len(units) > MAX_FAIL_RATIO:
        sys.exit(f"{len(failed)}/{len(units)} units failed, keeping the previous feed untouched")

    fetched = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    index = []
    for u in units:
        base = f"{PAGES}/{OUT}/{u['id']}"
        entry = dict(u, json=f"{base}/week.json", rss=f"{base}/rss.xml",
                     json3day=f"{base}/3day.json", rss3day=f"{base}/3day.xml", page=unit_page(u))
        if u["id"] in fetched_days:
            by_date = fetched_days[u["id"]]
            week_days = [day_entry(d, by_date) for d in date_range(monday, friday)]
            week = dict(u, week={"from": monday.isoformat(), "to": friday.isoformat()},
                        fetched=fetched.isoformat(), days=week_days)
            stored = dict(u, range={"from": range_from.isoformat(), "to": range_to.isoformat()},
                          fetched=fetched.isoformat(),
                          days=[day_entry(d, by_date) for d in date_range(range_from, range_to)])
            write(f"{OUT}/{u['id']}/week.json", json.dumps(week, ensure_ascii=False, indent=1) + "\n")
            write(f"{OUT}/{u['id']}/days.json", json.dumps(stored, ensure_ascii=False, indent=1) + "\n")
            write(f"{OUT}/{u['id']}/rss.xml", rss(u, [(short_date(d), d) for d in week_days], fetched,
                                                  "lunch menu", "Lunch menu for the coming week"))
            entry["stale"] = False
        else:
            # keep last week's files (if any) and flag them
            entry["stale"] = True
        index.append(entry)

    # remove feeds for units that no longer exist in the API
    current = {str(u["id"]) for u in units}
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if name.isdigit() and name not in current and os.path.isdir(path):
            for f in os.listdir(path):
                os.remove(os.path.join(path, f))
            os.rmdir(path)

    write(f"{OUT}/index.json", json.dumps({
        "fetched": fetched.isoformat(),
        "week": {"from": monday.isoformat(), "to": friday.isoformat()},
        "range": {"from": range_from.isoformat(), "to": range_to.isoformat()},
        "source": API,
        "units": index,
    }, ensure_ascii=False, indent=1) + "\n")
    date = now.date().isoformat()
    write(LIST_FILE, build_list(catalog, date, monday, friday))
    update_readme(catalog, date)
    build_3day_all(now.date(), fetched)
    print(f"Done: {len(fetched_days)} ok, {len(failed)} failed", file=sys.stderr)


if __name__ == "__main__":
    main()
