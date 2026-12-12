# mateo_feed

Weekly **RSS and JSON feeds** of Swedish school lunch menus (and preschools, retirement homes etc.) from **Mateo**, the menu system that replaced skolmaten.se for many Swedish municipalities. [meny.mateo.se](https://meny.mateo.se) has no RSS or iCal of its own, so this repo publishes one for every unit in Mateo's unofficial open API (`https://meny-api.mateo.se/api/v1`).

- **Feeds:** [vibbe.github.io/mateo_feed/feed/index.json](https://vibbe.github.io/mateo_feed/feed/index.json) lists all units with their feed URLs.
- **The list:** [mateo_open_list_en.md](mateo_open_list_en.md) has all units by county and municipality, with menu and feed links.
- **Updated:** the menus are fetched every **Friday evening** by GitHub Actions. The 3-day feed (yesterday, today, tomorrow) is rebuilt every night from that data.

> **Please be gentle:** The data comes from an **unofficial API** that may change without notice. Use the feeds below instead of polling the API directly. They are fetched once a week at a fixed time, so the API is only queried then.

## Quick start

1. **Find your unit's `unitId`.** Open your school on meny.mateo.se. The number at the end of the URL is the id, for example `https://meny.mateo.se/mateo/23` → `23`. You can also search for it in [the list](mateo_open_list_en.md).
2. **Use a feed:**
   - Week, RSS: `https://vibbe.github.io/mateo_feed/feed/{unitId}/rss.xml`
   - Week, JSON: `https://vibbe.github.io/mateo_feed/feed/{unitId}/week.json`
   - Yesterday, today and tomorrow, RSS: `https://vibbe.github.io/mateo_feed/feed/{unitId}/3day.xml`
   - Yesterday, today and tomorrow, JSON: `https://vibbe.github.io/mateo_feed/feed/{unitId}/3day.json`

Example, Mateo's demo school Sundvikensskola (`unitId` 23): week [RSS](https://vibbe.github.io/mateo_feed/feed/23/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/23/week.json), 3-day [RSS](https://vibbe.github.io/mateo_feed/feed/23/3day.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/23/3day.json)

## Feeds (RSS & JSON)

| What | URL |
|---|---|
| All units with their feed URLs | [`feed/index.json`](https://vibbe.github.io/mateo_feed/feed/index.json) |
| One unit, RSS (one item per day) | `https://vibbe.github.io/mateo_feed/feed/{unitId}/rss.xml` |
| One unit, JSON | `https://vibbe.github.io/mateo_feed/feed/{unitId}/week.json` |
| One unit, yesterday/today/tomorrow, RSS | `https://vibbe.github.io/mateo_feed/feed/{unitId}/3day.xml` |
| One unit, yesterday/today/tomorrow, JSON | `https://vibbe.github.io/mateo_feed/feed/{unitId}/3day.json` |
| One unit, every fetched day | `https://vibbe.github.io/mateo_feed/feed/{unitId}/days.json` |

**Which week?** The feed is built on Friday evening and contains the **coming** week, Monday to Friday. From Friday evening and over the weekend it therefore shows next week's menu, and during the week it shows the current week.

**RSS:** Each item's title is the weekday and date (e.g. `Måndag 7/12`), and the description lists one dish per line, prefixed with Mateo's meal type when it has one (e.g. `Lunch: …`, `Dagens 2: …`). RSS-based modules such as MagicMirror's MMM-Skolmaten should work with just the URL changed.

**JSON** (`week.json`) also has the meal type (e.g. `Dagens 1`, `Lunch`), allergens, labels and any deviation note for the day. Abbreviated:

```json
{
 "id": 23, "name": "Sundvikensskola", "type": "school",
 "organization": "Mateo", "organizationSlug": "mateo", "county": "Övrigt",
 "week": {"from": "2026-12-07", "to": "2026-12-11"},
 "fetched": "2026-12-04T10:25:44+00:00",
 "days": [
  {"date": "2026-12-07", "weekday": "Måndag", "deviation": null,
   "meals": [{"name": "Bönhamburgare 90 gr, ostsås, stekt potatis, coleslaw", "type": "Lunch",
              "allergens": [{"id": 304143002, "meals_id": 713503691, "name": "Mjölk"}, …],
              "labels": [{"id": 125376955, "meals_id": 713503691, "name": "Grönsaksrätter", "color": "green", "icon": "carrot"}]},
             …]},
  …
 ]
}
```

**3-day feed:** `3day.xml` and `3day.json` always cover yesterday, today and tomorrow (Swedish time), weekends included. They are rebuilt every night just after midnight. RSS item titles say which day it is, e.g. `Idag – Måndag 7/12`, `Imorgon – Tisdag 8/12`. Weekend days have no RSS item. In JSON each day has `"relative": "yesterday" | "today" | "tomorrow"`, an empty `meals` list on weekends, and `"missing": true` if the day was outside the fetched data (only happens if a weekly run failed).

**Missing menus:** Days without a published menu (holidays, closed) have no RSS item and an empty `meals` list in JSON. If a unit could not be fetched, its previous week's files are kept and it is marked `"stale": true` in `index.json`.

## How it is updated

Every Friday at 17:00 UTC (18:00 Swedish winter time, 19:00 summer time), [`.github/workflows/feed.yml`](.github/workflows/feed.yml) runs [`scripts/build_feed.py`](scripts/build_feed.py). The script uses only the Python standard library. It:

1. fetches all counties, organizations and units from the API,
2. fetches, in one request per unit and with a pause between requests, every day from yesterday through Sunday of the coming week,
3. writes `feed/` (week, 3-day and `days.json` files), regenerates [mateo_open_list_en.md](mateo_open_list_en.md) and refreshes the unit counts below,
4. commits the result, after which GitHub Pages publishes it.

Every night at 23:05 UTC (00:05 / 01:05 Swedish time) the same workflow runs `build_feed.py --daily`, which only rebuilds the 3-day files from `days.json`. **It makes no API requests**, so Mateo's API is still only queried once a week. GitHub often starts scheduled runs late, so for a while after midnight the 3-day feed may still show the previous day. Check the `today` field in `3day.json` if it matters.

If more than 20% of the units fail, nothing is written and the previous week's feed stays online. The workflow can also be started manually from the Actions tab.

GitHub can delay or drop scheduled runs, sometimes by hours. There are therefore backup times (Friday 21:00 and Saturday 06:00 UTC for the weekly run, 01:35 UTC for the nightly one). A full run first checks whether the week has already been fetched, and if so makes no API requests (tick **force** on a manual run to fetch anyway).

## Overview of Units

<!-- stats:start -->
The list was last updated on 2026-12-12. It covers **910 units** from 45 organizations. Most are municipalities; some municipalities have more than one organization (for example a separate one for education), and Mateo has its own demo organization. 290 organizations are registered in the API, but most have not published any units yet.

| Type | Count |
| :--- | ---: |
| Preschool | 395 |
| School | 352 |
| Retirement home | 85 |
| Home care | 25 |
| Day program | 22 |
| Upper secondary school | 19 |
| After-school centre | 12 |
| **Total** | **910** |
<!-- stats:end -->

## Caching & Polling Guidelines

Menus are fetched **once a week** (Friday evening) and the 3-day files are rebuilt nightly, so frequent requests are unnecessary:

* **Poll the feed, not the API:** Polling the feed every few hours is plenty, for example every 3 hours.
* **Calling the API yourself?** Cache the responses on your server or device for at least **1 hour**, and pause between requests if you query many units.

## Integration Tips (e.g., MagicMirror)

* **Weekend rollover is built in:** The week feed already switches to next week's menu on Friday evening.
* **Just want today's lunch?** Use the 3-day feed and pick the day with `"relative": "today"` (JSON) or the item whose title starts with `Idag` (RSS).
* **Empty weekdays:** A weekday without an RSS item, or with an empty `meals` list, usually means a public holiday, school break, or that the facility is closed.
* **Kitchen's choice:** During school breaks when the after-school centre (fritids) is open, the menu often just says `Köket väljer` or `Kökets val` instead of a dish. The same wording also appears on ordinary school days, so it does not by itself mean there is a break. Treat it as a normal meal.
* **Picking today from the week feed:** Match the date against local Swedish time, not UTC, or the wrong day will be shown just after midnight.

## License

The **code and documentation** in this repository (the scripts, the workflow and this README) are released under the [MIT License](LICENSE).

## Data

The menu and unit data (everything under `feed/` and the units in [mateo_open_list_en.md](mateo_open_list_en.md)) are **not** covered by the MIT License or by any other license from this repository. They belong to the respective municipalities and Mateo.

- This is an unofficial, **non-commercial** mirror, provided as-is with no guarantee of accuracy or availability. It is not affiliated with or endorsed by Mateo or any municipality.
- **For commercial use** of the data, contact Mateo ([mateo.se](https://mateo.se)) and the municipalities concerned. Do not build commercial services on this feed.
- Always check allergens and special diets with the school or kitchen. Do not rely on this feed for them.
- If you represent Mateo or a municipality and want something changed or removed, please open an issue.
