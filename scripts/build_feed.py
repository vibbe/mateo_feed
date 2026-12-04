#!/usr/bin/env python3
"""Build RSS and JSON feeds of school lunch menus from Mateo's open menu API.

Runs once a week (Friday evening, see .github/workflows/feed.yml) and fetches
the menu for the coming week for every published unit.

Output (under feed/):
  index.json            all units with names, types, municipality and feed URLs
  <unitId>/week.json    the week's menu for one unit
  <unitId>/rss.xml      the same menu as RSS 2.0, one item per day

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
WEEKDAYS = ["Måndag", "Tisdag", "Onsdag", "Torsdag", "Fredag"]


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


def build_days(raw, monday):
    by_date = {d["date"][:10]: d for d in raw}
    days = []
    for i, name in enumerate(WEEKDAYS):
        date = (monday + dt.timedelta(days=i)).isoformat()
        d = by_date.get(date, {})
        meals = [{"name": " ".join((m.get("name") or "").split()),
                  "type": m.get("type"),
                  "allergens": m.get("allergens") or [],
                  "labels": m.get("labels") or []}
                 for m in d.get("meals") or [] if (m.get("name") or "").strip()]
        days.append({"date": date, "weekday": name,
                     "deviation": d.get("deviation"), "meals": meals})
    return days


def rss(unit, week, fetched):
    page = f"{SITE}/{urllib.parse.quote(unit['organizationSlug'])}/{unit['id']}"
    root = ET.Element("rss", version="2.0")
    ch = ET.SubElement(root, "channel")
    ET.SubElement(ch, "title").text = f"{unit['name']} ({unit['organization']}) – lunch menu"
    ET.SubElement(ch, "link").text = page
    ET.SubElement(ch, "description").text = (
        f"Menu for {unit['name']}, {unit['organization']}. "
        "Unofficial mirror of Mateo's menu data, updated weekly.")
    ET.SubElement(ch, "language").text = "sv"
    ET.SubElement(ch, "lastBuildDate").text = email.utils.format_datetime(fetched)
    for day in week["days"]:
        lines = [m["name"] for m in day["meals"]]
        if day["deviation"]:
            lines.insert(0, str(day["deviation"]))
        if not lines:
            continue  # holiday / closed / not published
        date = dt.date.fromisoformat(day["date"])
        it = ET.SubElement(ch, "item")
        ET.SubElement(it, "title").text = f"{day['weekday']} {date.day}/{date.month}"
        ET.SubElement(it, "description").text = "\n".join(lines)
        ET.SubElement(it, "link").text = page
        ET.SubElement(it, "guid", isPermaLink="false").text = f"mateo-{unit['id']}-{day['date']}"
        ET.SubElement(it, "pubDate").text = email.utils.format_datetime(
            dt.datetime.combine(date, dt.time(6, 0), TZ))
    ET.indent(root)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"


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
        "`https://meny-api.mateo.se/api/v1`. Mateo is the menu provider used by Swedish municipalities, so this "
        "list does not cover every school in Sweden, only the municipalities that use Mateo. Municipality, county "
        "and unit names are kept in Swedish.",
        "",
        "The API is undocumented but public and needs no key. It was found in the JS bundle of https://meny.mateo.se. "
        "It may change without notice.",
        "",
        "**Feeds:** every unit has a weekly RSS and JSON feed with the coming week's menu, linked in the tables "
        f"below. See the [README](README.md) for details, or [{PAGES}/{OUT}/index.json]({PAGES}/{OUT}/index.json) "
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

    if "--list-only" in sys.argv:
        # Only refresh mateo_open_list_en.md and the README stats (no menu requests).
        catalog, _ = load_catalog()
        date = now.date().isoformat()
        write(LIST_FILE, build_list(catalog, date, monday, friday))
        update_readme(catalog, date)
        print("List and README updated", file=sys.stderr)
        return
    print(f"Week {monday} – {friday}", file=sys.stderr)

    catalog, units = load_catalog()
    print(f"{len(units)} units", file=sys.stderr)

    weeks, failed = {}, []
    for i, u in enumerate(units, 1):
        time.sleep(DELAY)
        try:
            raw = get_json(f"/days/{u['id']}?from={monday}&to={friday}")
            weeks[u["id"]] = build_days(raw, monday)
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
                     page=f"{SITE}/{urllib.parse.quote(u['organizationSlug'])}/{u['id']}")
        if u["id"] in weeks:
            week = dict(u, week={"from": monday.isoformat(), "to": friday.isoformat()},
                        fetched=fetched.isoformat(), days=weeks[u["id"]])
            write(f"{OUT}/{u['id']}/week.json", json.dumps(week, ensure_ascii=False, indent=1) + "\n")
            write(f"{OUT}/{u['id']}/rss.xml", rss(u, week, fetched))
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
        "source": API,
        "units": index,
    }, ensure_ascii=False, indent=1) + "\n")
    date = now.date().isoformat()
    write(LIST_FILE, build_list(catalog, date, monday, friday))
    update_readme(catalog, date)
    print(f"Done: {len(weeks)} ok, {len(failed)} failed", file=sys.stderr)


if __name__ == "__main__":
    main()
