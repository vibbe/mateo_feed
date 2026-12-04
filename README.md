# mateo_feed

Weekly **RSS and JSON feeds** of Swedish school lunch menus (and preschools, retirement homes etc.) from **Mateo**, the menu system that replaced skolmaten.se for many Swedish municipalities. [meny.mateo.se](https://meny.mateo.se) has no RSS or iCal of its own, so this repo publishes one for every unit in Mateo's unofficial open API (`https://meny-api.mateo.se/api/v1`).

- **Feeds:** [vibbe.github.io/mateo_feed/feed/index.json](https://vibbe.github.io/mateo_feed/feed/index.json) lists all units with their feed URLs.
- **The list:** [mateo_open_list_en.md](mateo_open_list_en.md) has all units by county and municipality, with menu and feed links.
- **Updated:** automatically every **Friday evening** by GitHub Actions.

> **Please be gentle:** The data comes from an **unofficial API** that may change without notice. Use the feeds below instead of polling the API directly. They are fetched once a week at a fixed time, so the API is only queried then.

## Quick start

1. **Find your unit's `unitId`.** Open your school on meny.mateo.se. The number at the end of the URL is the id, for example `https://meny.mateo.se/mateo/23` → `23`. You can also search for it in [the list](mateo_open_list_en.md).
2. **Use the feed:**
   - RSS: `https://vibbe.github.io/mateo_feed/feed/{unitId}/rss.xml`
   - JSON: `https://vibbe.github.io/mateo_feed/feed/{unitId}/week.json`

Example, Mateo's demo school Sundvikensskola (`unitId` 23): [RSS](https://vibbe.github.io/mateo_feed/feed/23/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/23/week.json)

## Feeds (RSS & JSON)

| What | URL |
|---|---|
| All units with their feed URLs | [`feed/index.json`](https://vibbe.github.io/mateo_feed/feed/index.json) |
| One unit, RSS (one item per day) | `https://vibbe.github.io/mateo_feed/feed/{unitId}/rss.xml` |
| One unit, JSON | `https://vibbe.github.io/mateo_feed/feed/{unitId}/week.json` |

**Which week?** The feed is built on Friday evening and contains the **coming** week, Monday to Friday. From Friday evening and over the weekend it therefore shows next week's menu, and during the week it shows the current week.

**RSS:** Each item's title is the weekday and date (e.g. `Måndag 7/12`), and the description lists one dish per line. RSS-based modules such as MagicMirror's MMM-Skolmaten should work with just the URL changed.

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

**Missing menus:** Days without a published menu (holidays, closed) have no RSS item and an empty `meals` list in JSON. If a unit could not be fetched, its previous week's files are kept and it is marked `"stale": true` in `index.json`.

## How it is updated

Every Friday at 17:00 UTC (18:00 Swedish winter time, 19:00 summer time), [`.github/workflows/feed.yml`](.github/workflows/feed.yml) runs [`scripts/build_feed.py`](scripts/build_feed.py). The script uses only the Python standard library. It:

1. fetches all counties, organizations and units from the API,
2. fetches the coming week's menu for every unit (with a pause between requests),
3. writes `feed/`, regenerates [mateo_open_list_en.md](mateo_open_list_en.md) and refreshes the unit counts below,
4. commits the result, after which GitHub Pages publishes it.

If more than 20 % of the units fail, nothing is written and the previous week's feed stays online. The workflow can also be started manually from the Actions tab.

## Overview of Units

<!-- stats:start -->
The list was last updated on 2026-12-04. It covers **911 units** from 45 organizations. Most are municipalities; some municipalities have more than one organization (for example a separate one for education), and Mateo has its own demo organization. 290 organizations are registered in the API, but most have not published any units yet.

| Type | Count |
| :--- | ---: |
| Preschool | 396 |
| School | 352 |
| Retirement home | 85 |
| Home care | 25 |
| Day program | 22 |
| Upper secondary school | 19 |
| After-school centre | 12 |
| **Total** | **911** |
<!-- stats:end -->

## Caching & Polling Guidelines

The feeds change **once a week** (Friday evening), so frequent requests are unnecessary:

* **Poll the feed, not the API:** Polling the feed every few hours is plenty, for example every 3 hours.
* **Calling the API yourself?** Cache the responses on your server or device for at least **1 hour**, and pause between requests if you query many units.

## Integration Tips (e.g., MagicMirror)

* **Weekend rollover is built in:** The feed already switches to next week's menu on Friday evening.
* **Empty weekdays:** A weekday without an RSS item, or with an empty `meals` list, usually means a public holiday, school break, or that the facility is closed.
* **Today's menu:** Pick the item or day whose date matches today. Use local Swedish time, not UTC, or the wrong day will be shown just after midnight.

## Disclaimer

This is an unofficial, community-maintained resource provided as-is. The menu and unit data belong to Mateo and the respective municipalities. Please use responsibly.
