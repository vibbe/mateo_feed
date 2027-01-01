# Mateo open menu API — all units

A list of all units (schools, preschools, retirement homes etc.) available in Mateo's open menu API, `https://meny-api.mateo.se/api/v1`. Mateo is the menu provider used by many Swedish municipalities, so this list does not cover every school in Sweden, only the municipalities that use Mateo. Municipality, county and unit names are kept in Swedish.

The API is undocumented but public and needs no key. It was found in the JS bundle of https://meny.mateo.se. It may change without notice.

**Feeds:** every unit has a weekly RSS and JSON feed with the coming week's menu, linked in the tables below, and a 3-day feed (yesterday, today, tomorrow) at the same address with `3day.xml` / `3day.json` instead. See the [README](README.md) for details, or [https://vibbe.github.io/mateo_feed/feed/index.json](https://vibbe.github.io/mateo_feed/feed/index.json) for all units in machine-readable form.

**Fetched:** 2027-01-01 (updated automatically every Friday)

- 22 counties (21 Swedish counties plus "Övrigt", which holds organizations not tied to a county: Mateo)
- 290 organizations (48 with published units). Most are municipalities; some municipalities have more than one organization (for example a separate one for education), and Mateo has its own demo organization.
- **924 units in total**

Units per type:

- Preschool: 400
- School: 357
- Retirement home: 88
- Home care: 25
- Day program: 22
- Upper secondary school: 20
- After-school centre: 12

## Endpoints

| Request | Returns |
|---|---|
| `GET /counties` | All counties with their organizations |
| `GET /organizations` | All organizations (municipalities etc.) |
| `GET /organizations/{slug}` | One organization including its `units` |
| `GET /units/search?q=<text>` | Search units by name |
| `GET /days/{unitId}?from=YYYY-MM-DD&to=YYYY-MM-DD` | The menu, per day |

Example:

```bash
curl -s "https://meny-api.mateo.se/api/v1/days/23?from=2027-01-04&to=2027-01-08"
```

`unitId` in the tables is the id that `/days/{unitId}` takes. It is also the number at the end of the meny.mateo.se URL. The meny.mateo.se links are built from the same id and slug but have not been checked one by one.

## Fair use

The API is unofficial. Cache the results on your server or device instead of polling, and pause between requests if you query many units. Slugs with å/ä/ö (e.g. `laxå`) must be URL-encoded.

## Contents

Grouped by county, then by municipality (organization). Municipalities that are signed up but have not published any units are listed at the end of each county.

- [Blekinge län](#blekinge-län)
- [Dalarnas län](#dalarnas-län)
- [Gotlands län](#gotlands-län)
- [Gävleborgs län](#gävleborgs-län)
- [Hallands län](#hallands-län)
- [Jämtlands län](#jämtlands-län)
- [Jönköpings län](#jönköpings-län)
- [Kalmar län](#kalmar-län)
- [Kronobergs län](#kronobergs-län)
- [Norrbottens län](#norrbottens-län)
- [Skåne län](#skåne-län)
- [Stockholms län](#stockholms-län)
- [Södermanlands län](#södermanlands-län)
- [Uppsala län](#uppsala-län)
- [Värmlands län](#värmlands-län)
- [Västerbottens län](#västerbottens-län)
- [Västernorrlands län](#västernorrlands-län)
- [Västmanlands län](#västmanlands-län)
- [Västra Götalands län](#västra-götalands-län)
- [Örebro län](#örebro-län)
- [Östergötlands län](#östergötlands-län)
- [Övrigt](#övrigt)

## Blekinge län

**Signed up but no units published yet:** Karlshamn (`karlshamn`), Karlskrona (`karlskrona`), Olofström (`olofstrom`), Ronneby (`ronneby`), Sölvesborg (`solvesborg`)

## Dalarnas län

### Leksand (`leksand`, 21 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 391 | Björkbackens äldreboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/leksand/391) | [RSS](https://vibbe.github.io/mateo_feed/feed/391/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/391/week.json) |
| 402 | Djura | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/402) | [RSS](https://vibbe.github.io/mateo_feed/feed/402/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/402/week.json) |
| 389 | Edshult och Lyckavägens äldreboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/leksand/389) | [RSS](https://vibbe.github.io/mateo_feed/feed/389/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/389/week.json) |
| 395 | Gärde | School | [meny.mateo.se](https://meny.mateo.se/leksand/395) | [RSS](https://vibbe.github.io/mateo_feed/feed/395/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/395/week.json) |
| 403 | Igelkotten | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/403) | [RSS](https://vibbe.github.io/mateo_feed/feed/403/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/403/week.json) |
| 399 | Insjön | School | [meny.mateo.se](https://meny.mateo.se/leksand/399) | [RSS](https://vibbe.github.io/mateo_feed/feed/399/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/399/week.json) |
| 396 | Källbacken | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/396) | [RSS](https://vibbe.github.io/mateo_feed/feed/396/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/396/week.json) |
| 398 | Leksands Gymnasium | School | [meny.mateo.se](https://meny.mateo.se/leksand/398) | [RSS](https://vibbe.github.io/mateo_feed/feed/398/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/398/week.json) |
| 404 | Lissgården | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/404) | [RSS](https://vibbe.github.io/mateo_feed/feed/404/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/404/week.json) |
| 409 | Myran | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/409) | [RSS](https://vibbe.github.io/mateo_feed/feed/409/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/409/week.json) |
| 400 | Nyckelpigan | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/400) | [RSS](https://vibbe.github.io/mateo_feed/feed/400/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/400/week.json) |
| 401 | Paviljongen | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/401) | [RSS](https://vibbe.github.io/mateo_feed/feed/401/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/401/week.json) |
| 394 | Pelikanen | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/394) | [RSS](https://vibbe.github.io/mateo_feed/feed/394/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/394/week.json) |
| 393 | Rosen | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/393) | [RSS](https://vibbe.github.io/mateo_feed/feed/393/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/393/week.json) |
| 397 | Sammilsdal | School | [meny.mateo.se](https://meny.mateo.se/leksand/397) | [RSS](https://vibbe.github.io/mateo_feed/feed/397/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/397/week.json) |
| 405 | Siljansnäs | School | [meny.mateo.se](https://meny.mateo.se/leksand/405) | [RSS](https://vibbe.github.io/mateo_feed/feed/405/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/405/week.json) |
| 390 | Solhems äldreboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/leksand/390) | [RSS](https://vibbe.github.io/mateo_feed/feed/390/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/390/week.json) |
| 392 | Tällberg | School | [meny.mateo.se](https://meny.mateo.se/leksand/392) | [RSS](https://vibbe.github.io/mateo_feed/feed/392/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/392/week.json) |
| 408 | Tällberg | Preschool | [meny.mateo.se](https://meny.mateo.se/leksand/408) | [RSS](https://vibbe.github.io/mateo_feed/feed/408/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/408/week.json) |
| 407 | Ullvi | School | [meny.mateo.se](https://meny.mateo.se/leksand/407) | [RSS](https://vibbe.github.io/mateo_feed/feed/407/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/407/week.json) |
| 406 | Åkerö | School | [meny.mateo.se](https://meny.mateo.se/leksand/406) | [RSS](https://vibbe.github.io/mateo_feed/feed/406/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/406/week.json) |

**Signed up but no units published yet:** Avesta (`avesta`), Borlänge (`borlange`), Falun (`falun`), Gagnef (`gagnef`), Hedemora (`hedemora`), Ludvika (`ludvika`), Malung-Sälen (`malung-salen`), Mora (`mora`), Orsa (`orsa`), Rättvik (`rattvik`), Smedjebacken (`smedjebacken`), Säter (`sater`), Vansbro (`vansbro`), Älvdalen (`alvdalen`)

## Gotlands län

**Signed up but no units published yet:** Gotland (`gotland`)

## Gävleborgs län

### Gävle (`gavle`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 913 | Fridhemsskolan | School | [meny.mateo.se](https://meny.mateo.se/gavle/913) | [RSS](https://vibbe.github.io/mateo_feed/feed/913/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/913/week.json) |
| 914 | Hemlingborg Skola | School | [meny.mateo.se](https://meny.mateo.se/gavle/914) | [RSS](https://vibbe.github.io/mateo_feed/feed/914/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/914/week.json) |
| 679 | Hemlingborg Vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/gavle/679) | [RSS](https://vibbe.github.io/mateo_feed/feed/679/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/679/week.json) |
| 966 | Hemlingborgs Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/gavle/966) | [RSS](https://vibbe.github.io/mateo_feed/feed/966/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/966/week.json) |

**Signed up but no units published yet:** Bollnäs (`bollnas`), Hofors (`hofors`), Hudiksvall (`hudiksvall`), Ljusdal (`ljusdal`), Nordanstig (`nordanstig`), Ockelbo (`ockelbo`), Ovanåker (`ovanaker`), Sandviken (`sandviken`), Söderhamn (`soderhamn`)

## Hallands län

### Varberg (`varberg`, 85 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1047 | Almers skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1047) | [RSS](https://vibbe.github.io/mateo_feed/feed/1047/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1047/week.json) |
| 1046 | Ankarskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1046) | [RSS](https://vibbe.github.io/mateo_feed/feed/1046/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1046/week.json) |
| 1058 | Apelvikshöjds Seniorrestaurang | Day program | [meny.mateo.se](https://meny.mateo.se/varberg/1058) | [RSS](https://vibbe.github.io/mateo_feed/feed/1058/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1058/week.json) |
| 1059 | Björnligans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1059) | [RSS](https://vibbe.github.io/mateo_feed/feed/1059/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1059/week.json) |
| 1054 | Bläshammar förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1054) | [RSS](https://vibbe.github.io/mateo_feed/feed/1054/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1054/week.json) |
| 1053 | Bläshammar skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1053) | [RSS](https://vibbe.github.io/mateo_feed/feed/1053/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1053/week.json) |
| 1057 | Bockstenskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1057) | [RSS](https://vibbe.github.io/mateo_feed/feed/1057/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1057/week.json) |
| 911 | Bolmens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/911) | [RSS](https://vibbe.github.io/mateo_feed/feed/911/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/911/week.json) |
| 1060 | Brunnsberg förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1060) | [RSS](https://vibbe.github.io/mateo_feed/feed/1060/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1060/week.json) |
| 1051 | Bua förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1051) | [RSS](https://vibbe.github.io/mateo_feed/feed/1051/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1051/week.json) |
| 1052 | Bua skolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1052) | [RSS](https://vibbe.github.io/mateo_feed/feed/1052/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1052/week.json) |
| 1061 | Bumerangens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1061) | [RSS](https://vibbe.github.io/mateo_feed/feed/1061/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1061/week.json) |
| 1055 | Centralskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1055) | [RSS](https://vibbe.github.io/mateo_feed/feed/1055/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1055/week.json) |
| 1049 | Derome förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1049) | [RSS](https://vibbe.github.io/mateo_feed/feed/1049/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1049/week.json) |
| 1050 | Derome skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1050) | [RSS](https://vibbe.github.io/mateo_feed/feed/1050/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1050/week.json) |
| 1068 | Ekebo förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1068) | [RSS](https://vibbe.github.io/mateo_feed/feed/1068/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1068/week.json) |
| 1077 | Ekekullen Seniorrestaurang | Day program | [meny.mateo.se](https://meny.mateo.se/varberg/1077) | [RSS](https://vibbe.github.io/mateo_feed/feed/1077/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1077/week.json) |
| 1076 | Ekekullen SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1076) | [RSS](https://vibbe.github.io/mateo_feed/feed/1076/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1076/week.json) |
| 1073 | Frodes förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1073) | [RSS](https://vibbe.github.io/mateo_feed/feed/1073/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1073/week.json) |
| 1070 | Furubergsskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1070) | [RSS](https://vibbe.github.io/mateo_feed/feed/1070/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1070/week.json) |
| 1067 | Göthriks förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1067) | [RSS](https://vibbe.github.io/mateo_feed/feed/1067/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1067/week.json) |
| 1066 | Göthriks skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1066) | [RSS](https://vibbe.github.io/mateo_feed/feed/1066/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1066/week.json) |
| 912 | Hagaskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/912) | [RSS](https://vibbe.github.io/mateo_feed/feed/912/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/912/week.json) |
| 1074 | Hajvägens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1074) | [RSS](https://vibbe.github.io/mateo_feed/feed/1074/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1074/week.json) |
| 1072 | Håstens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1072) | [RSS](https://vibbe.github.io/mateo_feed/feed/1072/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1072/week.json) |
| 907 | Håstensskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/907) | [RSS](https://vibbe.github.io/mateo_feed/feed/907/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/907/week.json) |
| 1071 | Håstensskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1071) | [RSS](https://vibbe.github.io/mateo_feed/feed/1071/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1071/week.json) |
| 1182 | Håstensskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1182) | [RSS](https://vibbe.github.io/mateo_feed/feed/1182/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1182/week.json) |
| 1195 | Håstensskolan | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/varberg/1195) | [RSS](https://vibbe.github.io/mateo_feed/feed/1195/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1195/week.json) |
| 1062 | Karlbergs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1062) | [RSS](https://vibbe.github.io/mateo_feed/feed/1062/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1062/week.json) |
| 1065 | Klapperstenens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1065) | [RSS](https://vibbe.github.io/mateo_feed/feed/1065/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1065/week.json) |
| 1075 | Knarråsens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1075) | [RSS](https://vibbe.github.io/mateo_feed/feed/1075/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1075/week.json) |
| 1069 | Kullerbyttans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1069) | [RSS](https://vibbe.github.io/mateo_feed/feed/1069/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1069/week.json) |
| 1079 | Kung Karl förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1079) | [RSS](https://vibbe.github.io/mateo_feed/feed/1079/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1079/week.json) |
| 1078 | Kung Karl skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1078) | [RSS](https://vibbe.github.io/mateo_feed/feed/1078/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1078/week.json) |
| 1081 | Kungsängen Seniorrestaurang | Day program | [meny.mateo.se](https://meny.mateo.se/varberg/1081) | [RSS](https://vibbe.github.io/mateo_feed/feed/1081/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1081/week.json) |
| 1080 | Kungsängen SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1080) | [RSS](https://vibbe.github.io/mateo_feed/feed/1080/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1080/week.json) |
| 1063 | Limabacka förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1063) | [RSS](https://vibbe.github.io/mateo_feed/feed/1063/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1063/week.json) |
| 1064 | Limagården SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1064) | [RSS](https://vibbe.github.io/mateo_feed/feed/1064/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1064/week.json) |
| 1085 | Lindbergs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1085) | [RSS](https://vibbe.github.io/mateo_feed/feed/1085/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1085/week.json) |
| 1084 | Lindbergs skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1084) | [RSS](https://vibbe.github.io/mateo_feed/feed/1084/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1084/week.json) |
| 1091 | Lindgården SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1091) | [RSS](https://vibbe.github.io/mateo_feed/feed/1091/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1091/week.json) |
| 1143 | Mariedalsskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1143) | [RSS](https://vibbe.github.io/mateo_feed/feed/1143/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1143/week.json) |
| 930 | Midsommargården SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/930) | [RSS](https://vibbe.github.io/mateo_feed/feed/930/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/930/week.json) |
| 1093 | Myllans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1093) | [RSS](https://vibbe.github.io/mateo_feed/feed/1093/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1093/week.json) |
| 1087 | Nedregårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1087) | [RSS](https://vibbe.github.io/mateo_feed/feed/1087/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1087/week.json) |
| 1095 | Peder Skrivare Hus1 | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/varberg/1095) | [RSS](https://vibbe.github.io/mateo_feed/feed/1095/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1095/week.json) |
| 1094 | Peder Skrivare Hus9 | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/varberg/1094) | [RSS](https://vibbe.github.io/mateo_feed/feed/1094/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1094/week.json) |
| 1098 | Peder Skrivare Renen | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/varberg/1098) | [RSS](https://vibbe.github.io/mateo_feed/feed/1098/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1098/week.json) |
| 1099 | Peder Skrivare Skeppet | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/varberg/1099) | [RSS](https://vibbe.github.io/mateo_feed/feed/1099/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1099/week.json) |
| 1092 | Prästakullens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1092) | [RSS](https://vibbe.github.io/mateo_feed/feed/1092/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1092/week.json) |
| 1089 | Påskbergsskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1089) | [RSS](https://vibbe.github.io/mateo_feed/feed/1089/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1089/week.json) |
| 1088 | Ramlyckans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1088) | [RSS](https://vibbe.github.io/mateo_feed/feed/1088/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1088/week.json) |
| 1086 | Ramstorps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1086) | [RSS](https://vibbe.github.io/mateo_feed/feed/1086/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1086/week.json) |
| 1083 | Rolfstorp skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1083) | [RSS](https://vibbe.github.io/mateo_feed/feed/1083/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1083/week.json) |
| 1096 | Rolfstorps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1096) | [RSS](https://vibbe.github.io/mateo_feed/feed/1096/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1096/week.json) |
| 1231 | Sannagården SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1231) | [RSS](https://vibbe.github.io/mateo_feed/feed/1231/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1231/week.json) |
| 1097 | Sibbarps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1097) | [RSS](https://vibbe.github.io/mateo_feed/feed/1097/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1097/week.json) |
| 1109 | Sibbarps skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1109) | [RSS](https://vibbe.github.io/mateo_feed/feed/1109/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1109/week.json) |
| 1101 | Skeppets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1101) | [RSS](https://vibbe.github.io/mateo_feed/feed/1101/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1101/week.json) |
| 1106 | Skällinge förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1106) | [RSS](https://vibbe.github.io/mateo_feed/feed/1106/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1106/week.json) |
| 1104 | Skällinge skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1104) | [RSS](https://vibbe.github.io/mateo_feed/feed/1104/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1104/week.json) |
| 1114 | Solkulla förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1114) | [RSS](https://vibbe.github.io/mateo_feed/feed/1114/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1114/week.json) |
| 1110 | Spannarps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1110) | [RSS](https://vibbe.github.io/mateo_feed/feed/1110/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1110/week.json) |
| 1120 | Spannarps skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/1120) | [RSS](https://vibbe.github.io/mateo_feed/feed/1120/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1120/week.json) |
| 1116 | Stenens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1116) | [RSS](https://vibbe.github.io/mateo_feed/feed/1116/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1116/week.json) |
| 1115 | Stenåsa förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1115) | [RSS](https://vibbe.github.io/mateo_feed/feed/1115/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1115/week.json) |
| 1100 | Stråvalla förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1100) | [RSS](https://vibbe.github.io/mateo_feed/feed/1100/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1100/week.json) |
| 1111 | Sunnanängs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1111) | [RSS](https://vibbe.github.io/mateo_feed/feed/1111/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1111/week.json) |
| 1119 | Söderlyckans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1119) | [RSS](https://vibbe.github.io/mateo_feed/feed/1119/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1119/week.json) |
| 1117 | Södertulls Seniorrestaurang | Day program | [meny.mateo.se](https://meny.mateo.se/varberg/1117) | [RSS](https://vibbe.github.io/mateo_feed/feed/1117/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1117/week.json) |
| 908 | Trönninge skola | School | [meny.mateo.se](https://meny.mateo.se/varberg/908) | [RSS](https://vibbe.github.io/mateo_feed/feed/908/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/908/week.json) |
| 1107 | Trönningebjärs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1107) | [RSS](https://vibbe.github.io/mateo_feed/feed/1107/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1107/week.json) |
| 1108 | Trönningenäs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1108) | [RSS](https://vibbe.github.io/mateo_feed/feed/1108/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1108/week.json) |
| 1103 | Ugglans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1103) | [RSS](https://vibbe.github.io/mateo_feed/feed/1103/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1103/week.json) |
| 1105 | Valinge förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1105) | [RSS](https://vibbe.github.io/mateo_feed/feed/1105/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1105/week.json) |
| 1056 | Varberg montessori | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1056) | [RSS](https://vibbe.github.io/mateo_feed/feed/1056/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1056/week.json) |
| 1121 | Videbo SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1121) | [RSS](https://vibbe.github.io/mateo_feed/feed/1121/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1121/week.json) |
| 1113 | Vidhöge förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1113) | [RSS](https://vibbe.github.io/mateo_feed/feed/1113/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1113/week.json) |
| 1226 | Vidhöge SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1226) | [RSS](https://vibbe.github.io/mateo_feed/feed/1226/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1226/week.json) |
| 1112 | Vidhögeskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1112) | [RSS](https://vibbe.github.io/mateo_feed/feed/1112/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1112/week.json) |
| 1102 | Väröbackaskolan | School | [meny.mateo.se](https://meny.mateo.se/varberg/1102) | [RSS](https://vibbe.github.io/mateo_feed/feed/1102/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1102/week.json) |
| 1048 | Åskloster förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/varberg/1048) | [RSS](https://vibbe.github.io/mateo_feed/feed/1048/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1048/week.json) |
| 1090 | Östergården Seniorrestaurang | Day program | [meny.mateo.se](https://meny.mateo.se/varberg/1090) | [RSS](https://vibbe.github.io/mateo_feed/feed/1090/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1090/week.json) |
| 1082 | Östergården SÄBO | Retirement home | [meny.mateo.se](https://meny.mateo.se/varberg/1082) | [RSS](https://vibbe.github.io/mateo_feed/feed/1082/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1082/week.json) |

**Signed up but no units published yet:** Falkenberg (`falkenberg`), Halmstad (`halmstad`), Hylte (`hylte`), Kungsbacka (`kungsbacka`), Laholm (`laholm`)

## Jämtlands län

### Härjedalen (`harjedalen`, 3 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 325 | Matsedel för skolor och förskolor i Härjedalen | School | [meny.mateo.se](https://meny.mateo.se/harjedalen/325) | [RSS](https://vibbe.github.io/mateo_feed/feed/325/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/325/week.json) |
| 321 | Matsedel för särskilt boende och hemtjänst i Härjedalen | Home care | [meny.mateo.se](https://meny.mateo.se/harjedalen/321) | [RSS](https://vibbe.github.io/mateo_feed/feed/321/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/321/week.json) |
| 328 | Matsedel för särskilt boende och hemtjänst i Härjedalen | Retirement home | [meny.mateo.se](https://meny.mateo.se/harjedalen/328) | [RSS](https://vibbe.github.io/mateo_feed/feed/328/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/328/week.json) |

### Krokom (`krokom`, 2 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1215 | Matdistribution | Home care | [meny.mateo.se](https://meny.mateo.se/krokom/1215) | [RSS](https://vibbe.github.io/mateo_feed/feed/1215/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1215/week.json) |
| 987 | Prästkragen | Preschool | [meny.mateo.se](https://meny.mateo.se/krokom/987) | [RSS](https://vibbe.github.io/mateo_feed/feed/987/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/987/week.json) |

### Strömsund (`stromsund`, 7 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 373 | Matsedel dagverksamheten | Day program | [meny.mateo.se](https://meny.mateo.se/stromsund/373) | [RSS](https://vibbe.github.io/mateo_feed/feed/373/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/373/week.json) |
| 140 | Matsedel fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/stromsund/140) | [RSS](https://vibbe.github.io/mateo_feed/feed/140/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/140/week.json) |
| 706 | Matsedel förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/stromsund/706) | [RSS](https://vibbe.github.io/mateo_feed/feed/706/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/706/week.json) |
| 569 | Matsedel gymnasium | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/stromsund/569) | [RSS](https://vibbe.github.io/mateo_feed/feed/569/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/569/week.json) |
| 656 | Matsedel hemtjänst | Home care | [meny.mateo.se](https://meny.mateo.se/stromsund/656) | [RSS](https://vibbe.github.io/mateo_feed/feed/656/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/656/week.json) |
| 572 | Matsedel skola | School | [meny.mateo.se](https://meny.mateo.se/stromsund/572) | [RSS](https://vibbe.github.io/mateo_feed/feed/572/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/572/week.json) |
| 151 | Matsedel äldreomsorg | Retirement home | [meny.mateo.se](https://meny.mateo.se/stromsund/151) | [RSS](https://vibbe.github.io/mateo_feed/feed/151/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/151/week.json) |

### Åre (`are`, 23 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 882 | Bjurgården | School | [meny.mateo.se](https://meny.mateo.se/are/882) | [RSS](https://vibbe.github.io/mateo_feed/feed/882/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/882/week.json) |
| 897 | Duved skola | School | [meny.mateo.se](https://meny.mateo.se/are/897) | [RSS](https://vibbe.github.io/mateo_feed/feed/897/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/897/week.json) |
| 888 | Eggforsens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/888) | [RSS](https://vibbe.github.io/mateo_feed/feed/888/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/888/week.json) |
| 901 | Filurens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/901) | [RSS](https://vibbe.github.io/mateo_feed/feed/901/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/901/week.json) |
| 893 | Fjällbackens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/893) | [RSS](https://vibbe.github.io/mateo_feed/feed/893/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/893/week.json) |
| 978 | Förskolans meny | Preschool | [meny.mateo.se](https://meny.mateo.se/are/978) | [RSS](https://vibbe.github.io/mateo_feed/feed/978/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/978/week.json) |
| 885 | JGY Åre | School | [meny.mateo.se](https://meny.mateo.se/are/885) | [RSS](https://vibbe.github.io/mateo_feed/feed/885/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/885/week.json) |
| 891 | Kyrkslättens skola | School | [meny.mateo.se](https://meny.mateo.se/are/891) | [RSS](https://vibbe.github.io/mateo_feed/feed/891/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/891/week.json) |
| 896 | Lillskogens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/896) | [RSS](https://vibbe.github.io/mateo_feed/feed/896/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/896/week.json) |
| 889 | Lillvallens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/889) | [RSS](https://vibbe.github.io/mateo_feed/feed/889/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/889/week.json) |
| 980 | Matlådor meny | Home care | [meny.mateo.se](https://meny.mateo.se/are/980) | [RSS](https://vibbe.github.io/mateo_feed/feed/980/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/980/week.json) |
| 887 | Mattmars fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/887) | [RSS](https://vibbe.github.io/mateo_feed/feed/887/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/887/week.json) |
| 886 | Månsåsens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/886) | [RSS](https://vibbe.github.io/mateo_feed/feed/886/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/886/week.json) |
| 883 | Mörsil skola | School | [meny.mateo.se](https://meny.mateo.se/are/883) | [RSS](https://vibbe.github.io/mateo_feed/feed/883/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/883/week.json) |
| 884 | Racklöfska skola | School | [meny.mateo.se](https://meny.mateo.se/are/884) | [RSS](https://vibbe.github.io/mateo_feed/feed/884/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/884/week.json) |
| 890 | Skansens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/890) | [RSS](https://vibbe.github.io/mateo_feed/feed/890/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/890/week.json) |
| 977 | Skolans meny | School | [meny.mateo.se](https://meny.mateo.se/are/977) | [RSS](https://vibbe.github.io/mateo_feed/feed/977/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/977/week.json) |
| 892 | Stamgärde skola | School | [meny.mateo.se](https://meny.mateo.se/are/892) | [RSS](https://vibbe.github.io/mateo_feed/feed/892/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/892/week.json) |
| 902 | Storliens fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/902) | [RSS](https://vibbe.github.io/mateo_feed/feed/902/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/902/week.json) |
| 894 | Villa Stamgärdes fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/are/894) | [RSS](https://vibbe.github.io/mateo_feed/feed/894/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/894/week.json) |
| 881 | Äldreomsorg | Retirement home | [meny.mateo.se](https://meny.mateo.se/are/881) | [RSS](https://vibbe.github.io/mateo_feed/feed/881/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/881/week.json) |
| 979 | Äldreomsorgens meny | Retirement home | [meny.mateo.se](https://meny.mateo.se/are/979) | [RSS](https://vibbe.github.io/mateo_feed/feed/979/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/979/week.json) |
| 895 | Åre skola | School | [meny.mateo.se](https://meny.mateo.se/are/895) | [RSS](https://vibbe.github.io/mateo_feed/feed/895/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/895/week.json) |

**Signed up but no units published yet:** Berg (`berg`), Bräcke (`bracke`), Ragunda (`ragunda`), Östersund (`ostersund`)

## Jönköpings län

### Aneby (`aneby`, 3 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 965 | Meny hemdistribution | Home care | [meny.mateo.se](https://meny.mateo.se/aneby/965) | [RSS](https://vibbe.github.io/mateo_feed/feed/965/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/965/week.json) |
| 964 | Meny skola och förskola | School | [meny.mateo.se](https://meny.mateo.se/aneby/964) | [RSS](https://vibbe.github.io/mateo_feed/feed/964/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/964/week.json) |
| 963 | Meny äldreomsorg Antuna | Retirement home | [meny.mateo.se](https://meny.mateo.se/aneby/963) | [RSS](https://vibbe.github.io/mateo_feed/feed/963/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/963/week.json) |

### Eksjö (`eksjo`, 10 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1218 | Furulundskolan | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1218) | [RSS](https://vibbe.github.io/mateo_feed/feed/1218/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1218/week.json) |
| 1217 | Förskolan Getingen | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1217) | [RSS](https://vibbe.github.io/mateo_feed/feed/1217/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1217/week.json) |
| 1206 | Grevhagsskolan | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1206) | [RSS](https://vibbe.github.io/mateo_feed/feed/1206/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1206/week.json) |
| 1208 | Hultskolan & Förskolan Hult | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1208) | [RSS](https://vibbe.github.io/mateo_feed/feed/1208/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1208/week.json) |
| 1207 | Höredaskolan & Förskolan Sunnanäng | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1207) | [RSS](https://vibbe.github.io/mateo_feed/feed/1207/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1207/week.json) |
| 1216 | Ingatorpsskolan | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1216) | [RSS](https://vibbe.github.io/mateo_feed/feed/1216/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1216/week.json) |
| 1204 | Linnéskolan | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1204) | [RSS](https://vibbe.github.io/mateo_feed/feed/1204/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1204/week.json) |
| 1210 | Nifsarpsskolan | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1210) | [RSS](https://vibbe.github.io/mateo_feed/feed/1210/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1210/week.json) |
| 1209 | Norrtullskolan | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1209) | [RSS](https://vibbe.github.io/mateo_feed/feed/1209/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1209/week.json) |
| 1205 | Prästängsskolan Snäckan | School | [meny.mateo.se](https://meny.mateo.se/eksjo/1205) | [RSS](https://vibbe.github.io/mateo_feed/feed/1205/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1205/week.json) |

### Gislaved (`gislaved`, 1 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 122 | Förskola/skolans matsedel | School | [meny.mateo.se](https://meny.mateo.se/gislaved/122) | [RSS](https://vibbe.github.io/mateo_feed/feed/122/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/122/week.json) |

### Gnosjö (`gnosjo`, 16 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 212 | Avdelning ÄO | Retirement home | [meny.mateo.se](https://meny.mateo.se/gnosjo/212) | [RSS](https://vibbe.github.io/mateo_feed/feed/212/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/212/week.json) |
| 225 | Bokskogen | Preschool | [meny.mateo.se](https://meny.mateo.se/gnosjo/225) | [RSS](https://vibbe.github.io/mateo_feed/feed/225/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/225/week.json) |
| 238 | Bäcka 7-9 & GKC | School | [meny.mateo.se](https://meny.mateo.se/gnosjo/238) | [RSS](https://vibbe.github.io/mateo_feed/feed/238/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/238/week.json) |
| 240 | Bäckalyckans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/gnosjo/240) | [RSS](https://vibbe.github.io/mateo_feed/feed/240/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/240/week.json) |
| 161 | Bäckaskolan låg/mellanstadie | School | [meny.mateo.se](https://meny.mateo.se/gnosjo/161) | [RSS](https://vibbe.github.io/mateo_feed/feed/161/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/161/week.json) |
| 218 | Ekbackens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/gnosjo/218) | [RSS](https://vibbe.github.io/mateo_feed/feed/218/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/218/week.json) |
| 154 | Ekbackens skola | School | [meny.mateo.se](https://meny.mateo.se/gnosjo/154) | [RSS](https://vibbe.github.io/mateo_feed/feed/154/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/154/week.json) |
| 232 | Fabriken Rosa & Gula | After-school centre | [meny.mateo.se](https://meny.mateo.se/gnosjo/232) | [RSS](https://vibbe.github.io/mateo_feed/feed/232/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/232/week.json) |
| 170 | Hillerstorpsskolan | School | [meny.mateo.se](https://meny.mateo.se/gnosjo/170) | [RSS](https://vibbe.github.io/mateo_feed/feed/170/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/170/week.json) |
| 147 | Kluringens kök | Preschool | [meny.mateo.se](https://meny.mateo.se/gnosjo/147) | [RSS](https://vibbe.github.io/mateo_feed/feed/147/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/147/week.json) |
| 177 | Kulltorpsskolan | School | [meny.mateo.se](https://meny.mateo.se/gnosjo/177) | [RSS](https://vibbe.github.io/mateo_feed/feed/177/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/177/week.json) |
| 142 | Regnbågen | Preschool | [meny.mateo.se](https://meny.mateo.se/gnosjo/142) | [RSS](https://vibbe.github.io/mateo_feed/feed/142/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/142/week.json) |
| 374 | Restaurang Rosen | Day program | [meny.mateo.se](https://meny.mateo.se/gnosjo/374) | [RSS](https://vibbe.github.io/mateo_feed/feed/374/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/374/week.json) |
| 186 | Storå | Preschool | [meny.mateo.se](https://meny.mateo.se/gnosjo/186) | [RSS](https://vibbe.github.io/mateo_feed/feed/186/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/186/week.json) |
| 193 | Åvikens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/gnosjo/193) | [RSS](https://vibbe.github.io/mateo_feed/feed/193/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/193/week.json) |
| 204 | Åvikens skola | School | [meny.mateo.se](https://meny.mateo.se/gnosjo/204) | [RSS](https://vibbe.github.io/mateo_feed/feed/204/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/204/week.json) |

### Sävsjö (`savsjo`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 879 | Matsedel | Retirement home | [meny.mateo.se](https://meny.mateo.se/savsjo/879) | [RSS](https://vibbe.github.io/mateo_feed/feed/879/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/879/week.json) |
| 1196 | Meny Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/savsjo/1196) | [RSS](https://vibbe.github.io/mateo_feed/feed/1196/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1196/week.json) |
| 962 | Meny Skola | School | [meny.mateo.se](https://meny.mateo.se/savsjo/962) | [RSS](https://vibbe.github.io/mateo_feed/feed/962/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/962/week.json) |
| 880 | Meny äldreomsorg | Retirement home | [meny.mateo.se](https://meny.mateo.se/savsjo/880) | [RSS](https://vibbe.github.io/mateo_feed/feed/880/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/880/week.json) |

### Tranås (`tranas`, 11 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 349 | Bergets restaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/tranas/349) | [RSS](https://vibbe.github.io/mateo_feed/feed/349/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/349/week.json) |
| 323 | Fröafallsskolan | School | [meny.mateo.se](https://meny.mateo.se/tranas/323) | [RSS](https://vibbe.github.io/mateo_feed/feed/323/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/323/week.json) |
| 354 | Granelundsskolan | School | [meny.mateo.se](https://meny.mateo.se/tranas/354) | [RSS](https://vibbe.github.io/mateo_feed/feed/354/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/354/week.json) |
| 330 | Gripenbergs skola | School | [meny.mateo.se](https://meny.mateo.se/tranas/330) | [RSS](https://vibbe.github.io/mateo_feed/feed/330/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/330/week.json) |
| 343 | Hubbarpsskolan | School | [meny.mateo.se](https://meny.mateo.se/tranas/343) | [RSS](https://vibbe.github.io/mateo_feed/feed/343/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/343/week.json) |
| 318 | Junkaremålsskolan | School | [meny.mateo.se](https://meny.mateo.se/tranas/318) | [RSS](https://vibbe.github.io/mateo_feed/feed/318/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/318/week.json) |
| 335 | Linderås skola | School | [meny.mateo.se](https://meny.mateo.se/tranas/335) | [RSS](https://vibbe.github.io/mateo_feed/feed/335/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/335/week.json) |
| 352 | Restaurang Parkhallen | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/tranas/352) | [RSS](https://vibbe.github.io/mateo_feed/feed/352/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/352/week.json) |
| 338 | Sommens skola | School | [meny.mateo.se](https://meny.mateo.se/tranas/338) | [RSS](https://vibbe.github.io/mateo_feed/feed/338/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/338/week.json) |
| 315 | Äldreboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/tranas/315) | [RSS](https://vibbe.github.io/mateo_feed/feed/315/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/315/week.json) |
| 346 | Ängarydsskolan | School | [meny.mateo.se](https://meny.mateo.se/tranas/346) | [RSS](https://vibbe.github.io/mateo_feed/feed/346/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/346/week.json) |

**Signed up but no units published yet:** Habo (`habo`), Jönköping (`jonkoping`), Mullsjö (`mullsjo`), Nässjö (`nassjo`), Vaggeryd (`vaggeryd`), Vetlanda (`vetlanda`), Värnamo (`varnamo`)

## Kalmar län

### Borgholm (`borgholm`, 8 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 974 | Förskola Borgholm | Preschool | [meny.mateo.se](https://meny.mateo.se/borgholm/974) | [RSS](https://vibbe.github.io/mateo_feed/feed/974/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/974/week.json) |
| 1201 | Förskola Rälla | Preschool | [meny.mateo.se](https://meny.mateo.se/borgholm/1201) | [RSS](https://vibbe.github.io/mateo_feed/feed/1201/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1201/week.json) |
| 1203 | Förskola Åkerbo | Preschool | [meny.mateo.se](https://meny.mateo.se/borgholm/1203) | [RSS](https://vibbe.github.io/mateo_feed/feed/1203/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1203/week.json) |
| 1198 | Skola Borgholm | School | [meny.mateo.se](https://meny.mateo.se/borgholm/1198) | [RSS](https://vibbe.github.io/mateo_feed/feed/1198/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1198/week.json) |
| 1200 | Skola Rälla | School | [meny.mateo.se](https://meny.mateo.se/borgholm/1200) | [RSS](https://vibbe.github.io/mateo_feed/feed/1200/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1200/week.json) |
| 1202 | Skola Åkerbo | School | [meny.mateo.se](https://meny.mateo.se/borgholm/1202) | [RSS](https://vibbe.github.io/mateo_feed/feed/1202/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1202/week.json) |
| 975 | Äldreomsorg Borgholm | Retirement home | [meny.mateo.se](https://meny.mateo.se/borgholm/975) | [RSS](https://vibbe.github.io/mateo_feed/feed/975/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/975/week.json) |
| 1199 | Äldreomsorg Åkerbo | Retirement home | [meny.mateo.se](https://meny.mateo.se/borgholm/1199) | [RSS](https://vibbe.github.io/mateo_feed/feed/1199/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1199/week.json) |

### Kalmar (`kalmar`, 5 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1220 | Matsedel Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kalmar/1220) | [RSS](https://vibbe.github.io/mateo_feed/feed/1220/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1220/week.json) |
| 1211 | Matsedel Grundskola | School | [meny.mateo.se](https://meny.mateo.se/kalmar/1211) | [RSS](https://vibbe.github.io/mateo_feed/feed/1211/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1211/week.json) |
| 1214 | Matsedel Påryd Skola/Förskola | School | [meny.mateo.se](https://meny.mateo.se/kalmar/1214) | [RSS](https://vibbe.github.io/mateo_feed/feed/1214/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1214/week.json) |
| 1213 | Äldreomsorg Restauranger | Retirement home | [meny.mateo.se](https://meny.mateo.se/kalmar/1213) | [RSS](https://vibbe.github.io/mateo_feed/feed/1213/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1213/week.json) |
| 1212 | Äldreomsorg Vård och Omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/kalmar/1212) | [RSS](https://vibbe.github.io/mateo_feed/feed/1212/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1212/week.json) |

### Mörbylånga (`morbylanga`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1189 | Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/morbylanga/1189) | [RSS](https://vibbe.github.io/mateo_feed/feed/1189/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1189/week.json) |
| 1188 | Hemtjänstportioner | Home care | [meny.mateo.se](https://meny.mateo.se/morbylanga/1188) | [RSS](https://vibbe.github.io/mateo_feed/feed/1188/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1188/week.json) |
| 1191 | Omsorg | Retirement home | [meny.mateo.se](https://meny.mateo.se/morbylanga/1191) | [RSS](https://vibbe.github.io/mateo_feed/feed/1191/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1191/week.json) |
| 1190 | Skolan | School | [meny.mateo.se](https://meny.mateo.se/morbylanga/1190) | [RSS](https://vibbe.github.io/mateo_feed/feed/1190/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1190/week.json) |

**Signed up but no units published yet:** Emmaboda (`emmaboda`), Hultsfred (`hultsfred`), Högsby (`hogsby`), Mönsterås (`monsteras`), Nybro (`nybro`), Oskarshamn (`oskarshamn`), Torsås (`torsas`), Vimmerby (`vimmerby`), Västervik (`vastervik`)

## Kronobergs län

**Signed up but no units published yet:** Alvesta (`alvesta`), Lessebo (`lessebo`), Ljungby (`ljungby`), Markaryd (`markaryd`), Tingsryd (`tingsryd`), Uppvidinge (`uppvidinge`), Växjö (`vaxjo`), Älmhult (`almhult`)

## Norrbottens län

### Arvidsjaur (`arvidsjaur`, 3 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 571 | Matsedel hemtjänst | Home care | [meny.mateo.se](https://meny.mateo.se/arvidsjaur/571) | [RSS](https://vibbe.github.io/mateo_feed/feed/571/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/571/week.json) |
| 573 | Matsedel hemtjänst Glommers | Home care | [meny.mateo.se](https://meny.mateo.se/arvidsjaur/573) | [RSS](https://vibbe.github.io/mateo_feed/feed/573/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/573/week.json) |
| 570 | Matsedel äldreomsorg | Retirement home | [meny.mateo.se](https://meny.mateo.se/arvidsjaur/570) | [RSS](https://vibbe.github.io/mateo_feed/feed/570/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/570/week.json) |

**Signed up but no units published yet:** Arjeplog (`arjeplog`), Boden (`boden`), Gällivare (`gallivare`), Haparanda (`haparanda`), Jokkmokk (`jokkmokk`), Kalix (`kalix`), Kiruna (`kiruna`), Luleå (`lulea`), Pajala (`pajala`), Piteå (`pitea`), Älvsbyn (`alvsbyn`), Överkalix (`overkalix`), Övertorneå (`overtornea`)

## Skåne län

### Kävlinge Omsorg (`kavlinge`, 2 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 554 | Meny måltidstjänst | Home care | [meny.mateo.se](https://meny.mateo.se/kavlinge/554) | [RSS](https://vibbe.github.io/mateo_feed/feed/554/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/554/week.json) |
| 552 | Särskilt boende | Retirement home | [meny.mateo.se](https://meny.mateo.se/kavlinge/552) | [RSS](https://vibbe.github.io/mateo_feed/feed/552/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/552/week.json) |

### Kävlinge Utbildning (`kavlinge-utbildning`, 34 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 922 | Annelundsskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/922) | [RSS](https://vibbe.github.io/mateo_feed/feed/922/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/922/week.json) |
| 1175 | Annelundsskolan fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1175) | [RSS](https://vibbe.github.io/mateo_feed/feed/1175/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1175/week.json) |
| 356 | Arvidsborgs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/356) | [RSS](https://vibbe.github.io/mateo_feed/feed/356/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/356/week.json) |
| 1172 | Blichers skola | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1172) | [RSS](https://vibbe.github.io/mateo_feed/feed/1172/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1172/week.json) |
| 319 | Dösjebro förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/319) | [RSS](https://vibbe.github.io/mateo_feed/feed/319/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/319/week.json) |
| 921 | Dösjebroskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/921) | [RSS](https://vibbe.github.io/mateo_feed/feed/921/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/921/week.json) |
| 1174 | Dösjebroskolan fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1174) | [RSS](https://vibbe.github.io/mateo_feed/feed/1174/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1174/week.json) |
| 357 | Emyhills förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/357) | [RSS](https://vibbe.github.io/mateo_feed/feed/357/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/357/week.json) |
| 600 | Förskolan Stjärnan | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/600) | [RSS](https://vibbe.github.io/mateo_feed/feed/600/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/600/week.json) |
| 358 | Henkelstorps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/358) | [RSS](https://vibbe.github.io/mateo_feed/feed/358/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/358/week.json) |
| 359 | Kompassens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/359) | [RSS](https://vibbe.github.io/mateo_feed/feed/359/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/359/week.json) |
| 923 | Korsbackaskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/923) | [RSS](https://vibbe.github.io/mateo_feed/feed/923/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/923/week.json) |
| 332 | Lackalänga förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/332) | [RSS](https://vibbe.github.io/mateo_feed/feed/332/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/332/week.json) |
| 924 | Ljungenskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/924) | [RSS](https://vibbe.github.io/mateo_feed/feed/924/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/924/week.json) |
| 1176 | Ljungenskolans fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1176) | [RSS](https://vibbe.github.io/mateo_feed/feed/1176/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1176/week.json) |
| 367 | Ljunggårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/367) | [RSS](https://vibbe.github.io/mateo_feed/feed/367/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/367/week.json) |
| 1171 | Montessori förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1171) | [RSS](https://vibbe.github.io/mateo_feed/feed/1171/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1171/week.json) |
| 1170 | Montessori skola | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1170) | [RSS](https://vibbe.github.io/mateo_feed/feed/1170/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1170/week.json) |
| 360 | Nya dala förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/360) | [RSS](https://vibbe.github.io/mateo_feed/feed/360/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/360/week.json) |
| 925 | Nyvångsskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/925) | [RSS](https://vibbe.github.io/mateo_feed/feed/925/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/925/week.json) |
| 1177 | Nyvångsskolans fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1177) | [RSS](https://vibbe.github.io/mateo_feed/feed/1177/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1177/week.json) |
| 929 | Olympiaskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/929) | [RSS](https://vibbe.github.io/mateo_feed/feed/929/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/929/week.json) |
| 1181 | Olympiaskolan fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1181) | [RSS](https://vibbe.github.io/mateo_feed/feed/1181/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1181/week.json) |
| 926 | Rinnebäcksskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/926) | [RSS](https://vibbe.github.io/mateo_feed/feed/926/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/926/week.json) |
| 1178 | Rinnebäcksskolan fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1178) | [RSS](https://vibbe.github.io/mateo_feed/feed/1178/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1178/week.json) |
| 361 | Skönadals förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/361) | [RSS](https://vibbe.github.io/mateo_feed/feed/361/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/361/week.json) |
| 927 | Skönadalsskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/927) | [RSS](https://vibbe.github.io/mateo_feed/feed/927/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/927/week.json) |
| 1179 | Skönadalsskolan  fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1179) | [RSS](https://vibbe.github.io/mateo_feed/feed/1179/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1179/week.json) |
| 1173 | Små fötternas förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1173) | [RSS](https://vibbe.github.io/mateo_feed/feed/1173/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1173/week.json) |
| 362 | Stationsstadens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/362) | [RSS](https://vibbe.github.io/mateo_feed/feed/362/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/362/week.json) |
| 363 | Stinsgårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/363) | [RSS](https://vibbe.github.io/mateo_feed/feed/363/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/363/week.json) |
| 364 | Tolvåkers förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/364) | [RSS](https://vibbe.github.io/mateo_feed/feed/364/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/364/week.json) |
| 928 | Tolvåkerskolan | School | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/928) | [RSS](https://vibbe.github.io/mateo_feed/feed/928/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/928/week.json) |
| 1180 | Tolvåkerskolan  Fritids | After-school centre | [meny.mateo.se](https://meny.mateo.se/kavlinge-utbildning/1180) | [RSS](https://vibbe.github.io/mateo_feed/feed/1180/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1180/week.json) |

### Malmö (`malmo`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 410 | Hemtjänst Malmö Stad | Home care | [meny.mateo.se](https://meny.mateo.se/malmo/410) | [RSS](https://vibbe.github.io/mateo_feed/feed/410/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/410/week.json) |
| 411 | Samlade menyer för våra restauranger och mötesplatser | Day program | [meny.mateo.se](https://meny.mateo.se/malmo/411) | [RSS](https://vibbe.github.io/mateo_feed/feed/411/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/411/week.json) |
| 412 | Vård,- och omsorgs boende | Retirement home | [meny.mateo.se](https://meny.mateo.se/malmo/412) | [RSS](https://vibbe.github.io/mateo_feed/feed/412/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/412/week.json) |
| 598 | Webpubliceringar | Retirement home | [meny.mateo.se](https://meny.mateo.se/malmo/598) | [RSS](https://vibbe.github.io/mateo_feed/feed/598/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/598/week.json) |

### Sjöbo (`sjobo`, 15 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 183 | Blockflöjtens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/183) | [RSS](https://vibbe.github.io/mateo_feed/feed/183/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/183/week.json) |
| 131 | Emanuelskolan | School | [meny.mateo.se](https://meny.mateo.se/sjobo/131) | [RSS](https://vibbe.github.io/mateo_feed/feed/131/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/131/week.json) |
| 188 | Kompassens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/188) | [RSS](https://vibbe.github.io/mateo_feed/feed/188/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/188/week.json) |
| 167 | Lillgårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/167) | [RSS](https://vibbe.github.io/mateo_feed/feed/167/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/167/week.json) |
| 174 | Linnéstugans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/174) | [RSS](https://vibbe.github.io/mateo_feed/feed/174/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/174/week.json) |
| 144 | Lövestad skola, restaurang Guldgrytan | School | [meny.mateo.se](https://meny.mateo.se/sjobo/144) | [RSS](https://vibbe.github.io/mateo_feed/feed/144/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/144/week.json) |
| 201 | Lövestads förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/201) | [RSS](https://vibbe.github.io/mateo_feed/feed/201/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/201/week.json) |
| 136 | Restaurang Färs , Färsingaskolan | School | [meny.mateo.se](https://meny.mateo.se/sjobo/136) | [RSS](https://vibbe.github.io/mateo_feed/feed/136/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/136/week.json) |
| 156 | Restaurang Piraten, Malena gymnasiet | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/sjobo/156) | [RSS](https://vibbe.github.io/mateo_feed/feed/156/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/156/week.json) |
| 139 | Sandbäcksskolan | School | [meny.mateo.se](https://meny.mateo.se/sjobo/139) | [RSS](https://vibbe.github.io/mateo_feed/feed/139/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/139/week.json) |
| 163 | Storkskolan | School | [meny.mateo.se](https://meny.mateo.se/sjobo/163) | [RSS](https://vibbe.github.io/mateo_feed/feed/163/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/163/week.json) |
| 195 | Tallbackens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/195) | [RSS](https://vibbe.github.io/mateo_feed/feed/195/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/195/week.json) |
| 179 | Tofta förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/179) | [RSS](https://vibbe.github.io/mateo_feed/feed/179/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/179/week.json) |
| 150 | Vollsjö skola | School | [meny.mateo.se](https://meny.mateo.se/sjobo/150) | [RSS](https://vibbe.github.io/mateo_feed/feed/150/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/150/week.json) |
| 954 | Åsums förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sjobo/954) | [RSS](https://vibbe.github.io/mateo_feed/feed/954/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/954/week.json) |

### Svedala (`svedala`, 25 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 226 | Bara Backar förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/226) | [RSS](https://vibbe.github.io/mateo_feed/feed/226/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/226/week.json) |
| 244 | Bara skolan måltid | School | [meny.mateo.se](https://meny.mateo.se/svedala/244) | [RSS](https://vibbe.github.io/mateo_feed/feed/244/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/244/week.json) |
| 231 | Erlandsdals förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/231) | [RSS](https://vibbe.github.io/mateo_feed/feed/231/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/231/week.json) |
| 211 | Floraparkens förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/211) | [RSS](https://vibbe.github.io/mateo_feed/feed/211/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/211/week.json) |
| 243 | Hattstugans förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/243) | [RSS](https://vibbe.github.io/mateo_feed/feed/243/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/243/week.json) |
| 971 | Hemtjänst norr kök Solgården | Home care | [meny.mateo.se](https://meny.mateo.se/svedala/971) | [RSS](https://vibbe.github.io/mateo_feed/feed/971/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/971/week.json) |
| 970 | Hemtjänst väster kök Holmagården | Home care | [meny.mateo.se](https://meny.mateo.se/svedala/970) | [RSS](https://vibbe.github.io/mateo_feed/feed/970/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/970/week.json) |
| 969 | Hemtjänst öster kök Toftaängen | Home care | [meny.mateo.se](https://meny.mateo.se/svedala/969) | [RSS](https://vibbe.github.io/mateo_feed/feed/969/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/969/week.json) |
| 268 | Klågerupskolan måltid | School | [meny.mateo.se](https://meny.mateo.se/svedala/268) | [RSS](https://vibbe.github.io/mateo_feed/feed/268/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/268/week.json) |
| 247 | Klöverstugans förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/247) | [RSS](https://vibbe.github.io/mateo_feed/feed/247/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/247/week.json) |
| 270 | Kyrkskolan måltid | School | [meny.mateo.se](https://meny.mateo.se/svedala/270) | [RSS](https://vibbe.github.io/mateo_feed/feed/270/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/270/week.json) |
| 250 | Marbäcks förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/250) | [RSS](https://vibbe.github.io/mateo_feed/feed/250/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/250/week.json) |
| 271 | Marbäckskolan måltid | School | [meny.mateo.se](https://meny.mateo.se/svedala/271) | [RSS](https://vibbe.github.io/mateo_feed/feed/271/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/271/week.json) |
| 253 | Mumindalens förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/253) | [RSS](https://vibbe.github.io/mateo_feed/feed/253/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/253/week.json) |
| 206 | Naverlönnskolan måltid | School | [meny.mateo.se](https://meny.mateo.se/svedala/206) | [RSS](https://vibbe.github.io/mateo_feed/feed/206/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/206/week.json) |
| 221 | NFU restaurang Å vad mer | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/svedala/221) | [RSS](https://vibbe.github.io/mateo_feed/feed/221/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/221/week.json) |
| 265 | Restaurang Aggarthorp Aggarpskolan | School | [meny.mateo.se](https://meny.mateo.se/svedala/265) | [RSS](https://vibbe.github.io/mateo_feed/feed/265/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/265/week.json) |
| 273 | Roslättskolan måltid | School | [meny.mateo.se](https://meny.mateo.se/svedala/273) | [RSS](https://vibbe.github.io/mateo_feed/feed/273/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/273/week.json) |
| 256 | Rödluvans förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/256) | [RSS](https://vibbe.github.io/mateo_feed/feed/256/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/256/week.json) |
| 657 | Seniorrestaurangen Holmagården | Home care | [meny.mateo.se](https://meny.mateo.se/svedala/657) | [RSS](https://vibbe.github.io/mateo_feed/feed/657/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/657/week.json) |
| 275 | Spångholmskolan | School | [meny.mateo.se](https://meny.mateo.se/svedala/275) | [RSS](https://vibbe.github.io/mateo_feed/feed/275/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/275/week.json) |
| 239 | Tegelbrukets förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/239) | [RSS](https://vibbe.github.io/mateo_feed/feed/239/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/239/week.json) |
| 259 | Tofta förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/259) | [RSS](https://vibbe.github.io/mateo_feed/feed/259/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/259/week.json) |
| 262 | Åkerbrukets förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/262) | [RSS](https://vibbe.github.io/mateo_feed/feed/262/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/262/week.json) |
| 216 | Örtagårdens förskola måltid | Preschool | [meny.mateo.se](https://meny.mateo.se/svedala/216) | [RSS](https://vibbe.github.io/mateo_feed/feed/216/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/216/week.json) |

### Ängelholm (`angelholm`, 42 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1139 | Ausås förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1139) | [RSS](https://vibbe.github.io/mateo_feed/feed/1139/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1139/week.json) |
| 1140 | Boklundens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1140) | [RSS](https://vibbe.github.io/mateo_feed/feed/1140/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1140/week.json) |
| 1141 | Ekens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1141) | [RSS](https://vibbe.github.io/mateo_feed/feed/1141/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1141/week.json) |
| 1124 | Errarp skola | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1124) | [RSS](https://vibbe.github.io/mateo_feed/feed/1124/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1124/week.json) |
| 1142 | Fridhems förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1142) | [RSS](https://vibbe.github.io/mateo_feed/feed/1142/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1142/week.json) |
| 1144 | Hjärnarps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1144) | [RSS](https://vibbe.github.io/mateo_feed/feed/1144/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1144/week.json) |
| 1145 | Karlsgårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1145) | [RSS](https://vibbe.github.io/mateo_feed/feed/1145/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1145/week.json) |
| 1151 | Katthults förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1151) | [RSS](https://vibbe.github.io/mateo_feed/feed/1151/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1151/week.json) |
| 1146 | Klockargårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1146) | [RSS](https://vibbe.github.io/mateo_feed/feed/1146/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1146/week.json) |
| 1125 | Kungsgårdsskolan och Rebbelberga | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1125) | [RSS](https://vibbe.github.io/mateo_feed/feed/1125/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1125/week.json) |
| 1147 | Ljunggårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1147) | [RSS](https://vibbe.github.io/mateo_feed/feed/1147/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1147/week.json) |
| 1148 | Lunnagårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1148) | [RSS](https://vibbe.github.io/mateo_feed/feed/1148/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1148/week.json) |
| 1127 | Magnarps skola | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1127) | [RSS](https://vibbe.github.io/mateo_feed/feed/1127/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1127/week.json) |
| 1128 | Montessoriskolan | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1128) | [RSS](https://vibbe.github.io/mateo_feed/feed/1128/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1128/week.json) |
| 1149 | Morkullans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1149) | [RSS](https://vibbe.github.io/mateo_feed/feed/1149/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1149/week.json) |
| 1150 | Munkabyns förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1150) | [RSS](https://vibbe.github.io/mateo_feed/feed/1150/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1150/week.json) |
| 1152 | Munkalyckans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1152) | [RSS](https://vibbe.github.io/mateo_feed/feed/1152/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1152/week.json) |
| 1158 | Norregårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1158) | [RSS](https://vibbe.github.io/mateo_feed/feed/1158/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1158/week.json) |
| 1129 | Nyhemsskolan | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1129) | [RSS](https://vibbe.github.io/mateo_feed/feed/1129/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1129/week.json) |
| 1153 | Pomona förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1153) | [RSS](https://vibbe.github.io/mateo_feed/feed/1153/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1153/week.json) |
| 1130 | Rönnegymnasiet | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1130) | [RSS](https://vibbe.github.io/mateo_feed/feed/1130/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1130/week.json) |
| 1131 | Skillingeskolan | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1131) | [RSS](https://vibbe.github.io/mateo_feed/feed/1131/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1131/week.json) |
| 1154 | Skogslyckans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1154) | [RSS](https://vibbe.github.io/mateo_feed/feed/1154/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1154/week.json) |
| 1155 | Skörpagårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1155) | [RSS](https://vibbe.github.io/mateo_feed/feed/1155/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1155/week.json) |
| 1123 | Strövelstorp skola | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1123) | [RSS](https://vibbe.github.io/mateo_feed/feed/1123/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1123/week.json) |
| 1157 | Sälens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1157) | [RSS](https://vibbe.github.io/mateo_feed/feed/1157/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1157/week.json) |
| 1132 | Södra Utmarkens skola | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1132) | [RSS](https://vibbe.github.io/mateo_feed/feed/1132/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1132/week.json) |
| 1134 | Söndrebalgs skola | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1134) | [RSS](https://vibbe.github.io/mateo_feed/feed/1134/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1134/week.json) |
| 1156 | Sörgårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1156) | [RSS](https://vibbe.github.io/mateo_feed/feed/1156/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1156/week.json) |
| 1159 | Tallbitens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1159) | [RSS](https://vibbe.github.io/mateo_feed/feed/1159/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1159/week.json) |
| 1160 | Tegelgårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1160) | [RSS](https://vibbe.github.io/mateo_feed/feed/1160/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1160/week.json) |
| 1133 | Toftaskolan | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1133) | [RSS](https://vibbe.github.io/mateo_feed/feed/1133/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1133/week.json) |
| 1161 | Torlarps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1161) | [RSS](https://vibbe.github.io/mateo_feed/feed/1161/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1161/week.json) |
| 1135 | Valhall College | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1135) | [RSS](https://vibbe.github.io/mateo_feed/feed/1135/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1135/week.json) |
| 1162 | Valhall Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1162) | [RSS](https://vibbe.github.io/mateo_feed/feed/1162/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1162/week.json) |
| 1136 | Viktoriaskolan | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1136) | [RSS](https://vibbe.github.io/mateo_feed/feed/1136/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1136/week.json) |
| 1137 | Villanskolan | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1137) | [RSS](https://vibbe.github.io/mateo_feed/feed/1137/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1137/week.json) |
| 1163 | Villervalla förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1163) | [RSS](https://vibbe.github.io/mateo_feed/feed/1163/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1163/week.json) |
| 1164 | Ängavångens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1164) | [RSS](https://vibbe.github.io/mateo_feed/feed/1164/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1164/week.json) |
| 1165 | Äventyrets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1165) | [RSS](https://vibbe.github.io/mateo_feed/feed/1165/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1165/week.json) |
| 1166 | Össjö Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/angelholm/1166) | [RSS](https://vibbe.github.io/mateo_feed/feed/1166/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1166/week.json) |
| 1138 | Össjö skola | School | [meny.mateo.se](https://meny.mateo.se/angelholm/1138) | [RSS](https://vibbe.github.io/mateo_feed/feed/1138/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1138/week.json) |

**Signed up but no units published yet:** Bjuv (`bjuv`), Bromölla (`bromolla`), Båstad (`bastad`), Eslöv (`eslov`), Helsingborg (`helsingborg`), Hässleholm (`hassleholm`), Höganäs (`hoganas`), Hörby (`horby`), Höör (`hoor`), Klippan (`klippan`), Kristianstad (`kristianstad`), Landskrona (`landskrona`), Lomma (`lomma`), Lund (`lund`), Osby (`osby`), Perstorp (`perstorp`), Simrishamn (`simrishamn`), Skurup (`skurup`), Staffanstorp (`staffanstorp`), Svalöv (`svalov`), Tomelilla (`tomelilla`), Trelleborg (`trelleborg`), Vellinge (`vellinge`), Ystad (`ystad`), Örkelljunga (`orkelljunga`), Östra Göinge (`ostra-goinge`)

## Stockholms län

### Sollentuna (`sollentuna`, 28 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 973 | Bagarbyvägens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/973) | [RSS](https://vibbe.github.io/mateo_feed/feed/973/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/973/week.json) |
| 952 | Bikupans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/952) | [RSS](https://vibbe.github.io/mateo_feed/feed/952/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/952/week.json) |
| 961 | Brageskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/961) | [RSS](https://vibbe.github.io/mateo_feed/feed/961/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/961/week.json) |
| 931 | Bygatans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/931) | [RSS](https://vibbe.github.io/mateo_feed/feed/931/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/931/week.json) |
| 935 | Edsbergsskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/935) | [RSS](https://vibbe.github.io/mateo_feed/feed/935/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/935/week.json) |
| 1168 | Fågelsångens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/1168) | [RSS](https://vibbe.github.io/mateo_feed/feed/1168/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1168/week.json) |
| 936 | Gillboskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/936) | [RSS](https://vibbe.github.io/mateo_feed/feed/936/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/936/week.json) |
| 937 | Gröndalsskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/937) | [RSS](https://vibbe.github.io/mateo_feed/feed/937/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/937/week.json) |
| 932 | Gärdesskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/932) | [RSS](https://vibbe.github.io/mateo_feed/feed/932/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/932/week.json) |
| 938 | Helenelundsskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/938) | [RSS](https://vibbe.github.io/mateo_feed/feed/938/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/938/week.json) |
| 943 | Häggviksskolan/SMK | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/943) | [RSS](https://vibbe.github.io/mateo_feed/feed/943/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/943/week.json) |
| 972 | Igelkottens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/972) | [RSS](https://vibbe.github.io/mateo_feed/feed/972/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/972/week.json) |
| 942 | Kärrdalsskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/942) | [RSS](https://vibbe.github.io/mateo_feed/feed/942/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/942/week.json) |
| 955 | Mallas förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/955) | [RSS](https://vibbe.github.io/mateo_feed/feed/955/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/955/week.json) |
| 1167 | Regnbågens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/1167) | [RSS](https://vibbe.github.io/mateo_feed/feed/1167/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1167/week.json) |
| 934 | Rudbecks gymnasium | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/sollentuna/934) | [RSS](https://vibbe.github.io/mateo_feed/feed/934/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/934/week.json) |
| 959 | Rösjö förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/959) | [RSS](https://vibbe.github.io/mateo_feed/feed/959/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/959/week.json) |
| 940 | Silverdalskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/940) | [RSS](https://vibbe.github.io/mateo_feed/feed/940/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/940/week.json) |
| 953 | Sjörövarens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/953) | [RSS](https://vibbe.github.io/mateo_feed/feed/953/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/953/week.json) |
| 956 | Sofielunds fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/956) | [RSS](https://vibbe.github.io/mateo_feed/feed/956/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/956/week.json) |
| 939 | Sofielundsskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/939) | [RSS](https://vibbe.github.io/mateo_feed/feed/939/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/939/week.json) |
| 957 | Tegelhagens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/957) | [RSS](https://vibbe.github.io/mateo_feed/feed/957/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/957/week.json) |
| 933 | Tegelhagens skola | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/933) | [RSS](https://vibbe.github.io/mateo_feed/feed/933/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/933/week.json) |
| 948 | Turebergsskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/948) | [RSS](https://vibbe.github.io/mateo_feed/feed/948/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/948/week.json) |
| 949 | Vaxmoraskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/949) | [RSS](https://vibbe.github.io/mateo_feed/feed/949/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/949/week.json) |
| 960 | Väsjö förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/960) | [RSS](https://vibbe.github.io/mateo_feed/feed/960/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/960/week.json) |
| 950 | Väsjöskolan | School | [meny.mateo.se](https://meny.mateo.se/sollentuna/950) | [RSS](https://vibbe.github.io/mateo_feed/feed/950/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/950/week.json) |
| 958 | Äpplets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sollentuna/958) | [RSS](https://vibbe.github.io/mateo_feed/feed/958/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/958/week.json) |

### Solna (`solna`, 23 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 251 | Bergshamraskolan | School | [meny.mateo.se](https://meny.mateo.se/solna/251) | [RSS](https://vibbe.github.io/mateo_feed/feed/251/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/251/week.json) |
| 209 | Borgens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/209) | [RSS](https://vibbe.github.io/mateo_feed/feed/209/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/209/week.json) |
| 172 | Ekenbergsskolan | School | [meny.mateo.se](https://meny.mateo.se/solna/172) | [RSS](https://vibbe.github.io/mateo_feed/feed/172/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/172/week.json) |
| 1221 | FKök Igelbäcken | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/1221) | [RSS](https://vibbe.github.io/mateo_feed/feed/1221/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1221/week.json) |
| 261 | Fröets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/261) | [RSS](https://vibbe.github.io/mateo_feed/feed/261/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/261/week.json) |
| 180 | Granbackaskolan | School | [meny.mateo.se](https://meny.mateo.se/solna/180) | [RSS](https://vibbe.github.io/mateo_feed/feed/180/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/180/week.json) |
| 255 | Järvastadens skola | School | [meny.mateo.se](https://meny.mateo.se/solna/255) | [RSS](https://vibbe.github.io/mateo_feed/feed/255/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/255/week.json) |
| 245 | Kometens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/245) | [RSS](https://vibbe.github.io/mateo_feed/feed/245/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/245/week.json) |
| 236 | Kullens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/236) | [RSS](https://vibbe.github.io/mateo_feed/feed/236/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/236/week.json) |
| 575 | Lottagatans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/575) | [RSS](https://vibbe.github.io/mateo_feed/feed/575/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/575/week.json) |
| 215 | Lyckoklöverns förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/215) | [RSS](https://vibbe.github.io/mateo_feed/feed/215/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/215/week.json) |
| 159 | Parkskolan | School | [meny.mateo.se](https://meny.mateo.se/solna/159) | [RSS](https://vibbe.github.io/mateo_feed/feed/159/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/159/week.json) |
| 258 | Råsunda centralskola | School | [meny.mateo.se](https://meny.mateo.se/solna/258) | [RSS](https://vibbe.github.io/mateo_feed/feed/258/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/258/week.json) |
| 248 | Råsunda skola | School | [meny.mateo.se](https://meny.mateo.se/solna/248) | [RSS](https://vibbe.github.io/mateo_feed/feed/248/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/248/week.json) |
| 197 | Skytteholmsskolan | School | [meny.mateo.se](https://meny.mateo.se/solna/197) | [RSS](https://vibbe.github.io/mateo_feed/feed/197/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/197/week.json) |
| 266 | Solna anpassad grundskola/ Skytteholm | School | [meny.mateo.se](https://meny.mateo.se/solna/266) | [RSS](https://vibbe.github.io/mateo_feed/feed/266/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/266/week.json) |
| 184 | Solna gymnasium | School | [meny.mateo.se](https://meny.mateo.se/solna/184) | [RSS](https://vibbe.github.io/mateo_feed/feed/184/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/184/week.json) |
| 230 | Solskenets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/230) | [RSS](https://vibbe.github.io/mateo_feed/feed/230/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/230/week.json) |
| 189 | Tallbackaskolan | School | [meny.mateo.se](https://meny.mateo.se/solna/189) | [RSS](https://vibbe.github.io/mateo_feed/feed/189/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/189/week.json) |
| 241 | Tellus förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/241) | [RSS](https://vibbe.github.io/mateo_feed/feed/241/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/241/week.json) |
| 203 | Tunets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/203) | [RSS](https://vibbe.github.io/mateo_feed/feed/203/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/203/week.json) |
| 222 | Uddens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/solna/222) | [RSS](https://vibbe.github.io/mateo_feed/feed/222/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/222/week.json) |
| 252 | Ulriksdalsskolan | School | [meny.mateo.se](https://meny.mateo.se/solna/252) | [RSS](https://vibbe.github.io/mateo_feed/feed/252/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/252/week.json) |

### Vaxholm (`vaxholm`, 11 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 333 | Förskolan Blynäsviken | Preschool | [meny.mateo.se](https://meny.mateo.se/vaxholm/333) | [RSS](https://vibbe.github.io/mateo_feed/feed/333/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/333/week.json) |
| 314 | Förskolan Lekhagen | Preschool | [meny.mateo.se](https://meny.mateo.se/vaxholm/314) | [RSS](https://vibbe.github.io/mateo_feed/feed/314/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/314/week.json) |
| 339 | Kronängsskolan | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/339) | [RSS](https://vibbe.github.io/mateo_feed/feed/339/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/339/week.json) |
| 327 | Montessori förskola | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/327) | [RSS](https://vibbe.github.io/mateo_feed/feed/327/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/327/week.json) |
| 341 | Resarö skola | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/341) | [RSS](https://vibbe.github.io/mateo_feed/feed/341/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/341/week.json) |
| 324 | Rindö förskola | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/324) | [RSS](https://vibbe.github.io/mateo_feed/feed/324/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/324/week.json) |
| 320 | Rindö skola | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/320) | [RSS](https://vibbe.github.io/mateo_feed/feed/320/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/320/week.json) |
| 331 | Skärgårdsholken | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/331) | [RSS](https://vibbe.github.io/mateo_feed/feed/331/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/331/week.json) |
| 344 | Söderfjärdsskolan | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/344) | [RSS](https://vibbe.github.io/mateo_feed/feed/344/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/344/week.json) |
| 317 | Vaxö skola | School | [meny.mateo.se](https://meny.mateo.se/vaxholm/317) | [RSS](https://vibbe.github.io/mateo_feed/feed/317/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/317/week.json) |
| 336 | Överby förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/vaxholm/336) | [RSS](https://vibbe.github.io/mateo_feed/feed/336/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/336/week.json) |

**Signed up but no units published yet:** Botkyrka (`botkyrka`), Danderyd (`danderyd`), Ekerö (`ekero`), Haninge (`haninge`), Huddinge (`huddinge`), Järfälla (`jarfalla`), Lidingö (`lidingo`), Nacka (`nacka`), Norrtälje (`norrtälje`), Nykvarn (`nykvarn`), Nynäshamn (`nynashamn`), Salem (`salem`), Sigtuna (`sigtuna`), Stockholm (`stockholm`), Sundbyberg (`sundbyberg`), Södertälje (`sodertalje`), Tyresö (`tyreso`), Täby (`taby`), Upplands Väsby (`upplands-vasby`), Upplands-Bro (`upplands-bro`), Vallentuna (`vallentuna`), Värmdö (`varmdo`), Österåker (`osteraker`)

## Södermanlands län

### Flen Omsorg (`flen`, 1 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 133 | Meny Säbo | Retirement home | [meny.mateo.se](https://meny.mateo.se/flen/133) | [RSS](https://vibbe.github.io/mateo_feed/feed/133/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/133/week.json) |

### Flen Utbildning (`flen-utbildning`, 15 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 137 | Bettnaskolans restaurang | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/137) | [RSS](https://vibbe.github.io/mateo_feed/feed/137/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/137/week.json) |
| 148 | Björkliden förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/148) | [RSS](https://vibbe.github.io/mateo_feed/feed/148/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/148/week.json) |
| 124 | Bruksskolans restaurang | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/124) | [RSS](https://vibbe.github.io/mateo_feed/feed/124/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/124/week.json) |
| 145 | Knekten förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/145) | [RSS](https://vibbe.github.io/mateo_feed/feed/145/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/145/week.json) |
| 152 | Kungsfågeln förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/152) | [RSS](https://vibbe.github.io/mateo_feed/feed/152/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/152/week.json) |
| 141 | Kyrkskolans restaurang | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/141) | [RSS](https://vibbe.github.io/mateo_feed/feed/141/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/141/week.json) |
| 165 | Malma Södersidan | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/165) | [RSS](https://vibbe.github.io/mateo_feed/feed/165/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/165/week.json) |
| 128 | Malmaskolans restaurang | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/128) | [RSS](https://vibbe.github.io/mateo_feed/feed/128/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/128/week.json) |
| 593 | Matbruket Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/593) | [RSS](https://vibbe.github.io/mateo_feed/feed/593/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/593/week.json) |
| 592 | Matbruket Skola | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/592) | [RSS](https://vibbe.github.io/mateo_feed/feed/592/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/592/week.json) |
| 134 | Matgrottan | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/134) | [RSS](https://vibbe.github.io/mateo_feed/feed/134/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/134/week.json) |
| 160 | Mårbacka förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/160) | [RSS](https://vibbe.github.io/mateo_feed/feed/160/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/160/week.json) |
| 130 | Stenhammarskolans restaurang | School | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/130) | [RSS](https://vibbe.github.io/mateo_feed/feed/130/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/130/week.json) |
| 125 | Tallbacken förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/125) | [RSS](https://vibbe.github.io/mateo_feed/feed/125/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/125/week.json) |
| 157 | Tomtebo förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/flen-utbildning/157) | [RSS](https://vibbe.github.io/mateo_feed/feed/157/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/157/week.json) |

**Signed up but no units published yet:** Eskilstuna (`eskilstuna`), Gnesta (`gnesta`), Katrineholm (`katrineholm`), Nyköping (`nykoping`), Oxelösund (`oxelosund`), Strängnäs (`strangnas`), Trosa (`trosa`), Vingåker (`vingaker`)

## Uppsala län

### Heby (`heby`, 20 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 439 | Bullerbyn | Preschool | [meny.mateo.se](https://meny.mateo.se/heby/439) | [RSS](https://vibbe.github.io/mateo_feed/feed/439/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/439/week.json) |
| 436 | Graniten | Preschool | [meny.mateo.se](https://meny.mateo.se/heby/436) | [RSS](https://vibbe.github.io/mateo_feed/feed/436/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/436/week.json) |
| 681 | Harbo | Preschool | [meny.mateo.se](https://meny.mateo.se/heby/681) | [RSS](https://vibbe.github.io/mateo_feed/feed/681/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/681/week.json) |
| 445 | Harbo | School | [meny.mateo.se](https://meny.mateo.se/heby/445) | [RSS](https://vibbe.github.io/mateo_feed/feed/445/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/445/week.json) |
| 602 | Heby | School | [meny.mateo.se](https://meny.mateo.se/heby/602) | [RSS](https://vibbe.github.io/mateo_feed/feed/602/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/602/week.json) |
| 905 | Heby | After-school centre | [meny.mateo.se](https://meny.mateo.se/heby/905) | [RSS](https://vibbe.github.io/mateo_feed/feed/905/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/905/week.json) |
| 994 | Kvarnängen | Retirement home | [meny.mateo.se](https://meny.mateo.se/heby/994) | [RSS](https://vibbe.github.io/mateo_feed/feed/994/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/994/week.json) |
| 442 | Leklandia | Preschool | [meny.mateo.se](https://meny.mateo.se/heby/442) | [RSS](https://vibbe.github.io/mateo_feed/feed/442/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/442/week.json) |
| 1225 | Leklandia | Preschool | [meny.mateo.se](https://meny.mateo.se/heby/1225) | [RSS](https://vibbe.github.io/mateo_feed/feed/1225/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1225/week.json) |
| 595 | Liljebacken | Retirement home | [meny.mateo.se](https://meny.mateo.se/heby/595) | [RSS](https://vibbe.github.io/mateo_feed/feed/595/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/595/week.json) |
| 444 | Lönneberga | Preschool | [meny.mateo.se](https://meny.mateo.se/heby/444) | [RSS](https://vibbe.github.io/mateo_feed/feed/444/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/444/week.json) |
| 594 | Lövsta | Retirement home | [meny.mateo.se](https://meny.mateo.se/heby/594) | [RSS](https://vibbe.github.io/mateo_feed/feed/594/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/594/week.json) |
| 440 | Morgongåva | Preschool | [meny.mateo.se](https://meny.mateo.se/heby/440) | [RSS](https://vibbe.github.io/mateo_feed/feed/440/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/440/week.json) |
| 682 | Morgongåva | School | [meny.mateo.se](https://meny.mateo.se/heby/682) | [RSS](https://vibbe.github.io/mateo_feed/feed/682/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/682/week.json) |
| 596 | Rungården | Retirement home | [meny.mateo.se](https://meny.mateo.se/heby/596) | [RSS](https://vibbe.github.io/mateo_feed/feed/596/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/596/week.json) |
| 438 | Tärnsjö | School | [meny.mateo.se](https://meny.mateo.se/heby/438) | [RSS](https://vibbe.github.io/mateo_feed/feed/438/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/438/week.json) |
| 1224 | Tärnsjö | School | [meny.mateo.se](https://meny.mateo.se/heby/1224) | [RSS](https://vibbe.github.io/mateo_feed/feed/1224/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1224/week.json) |
| 580 | Vittinge | School | [meny.mateo.se](https://meny.mateo.se/heby/580) | [RSS](https://vibbe.github.io/mateo_feed/feed/580/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/580/week.json) |
| 435 | Östervåla | School | [meny.mateo.se](https://meny.mateo.se/heby/435) | [RSS](https://vibbe.github.io/mateo_feed/feed/435/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/435/week.json) |
| 904 | Östervåla | After-school centre | [meny.mateo.se](https://meny.mateo.se/heby/904) | [RSS](https://vibbe.github.io/mateo_feed/feed/904/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/904/week.json) |

### Tierp (`tierp`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 368 | Måltider Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/tierp/368) | [RSS](https://vibbe.github.io/mateo_feed/feed/368/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/368/week.json) |
| 370 | Måltider Grundskola/Gymnasium | School | [meny.mateo.se](https://meny.mateo.se/tierp/370) | [RSS](https://vibbe.github.io/mateo_feed/feed/370/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/370/week.json) |
| 369 | Måltider Hemmat | Home care | [meny.mateo.se](https://meny.mateo.se/tierp/369) | [RSS](https://vibbe.github.io/mateo_feed/feed/369/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/369/week.json) |
| 371 | Måltider Äldreboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/tierp/371) | [RSS](https://vibbe.github.io/mateo_feed/feed/371/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/371/week.json) |

### Uppsala (`uppsala`, 10 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 589 | 0. Porfyrens seniorrestaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/uppsala/589) | [RSS](https://vibbe.github.io/mateo_feed/feed/589/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/589/week.json) |
| 114 | Bernadottes seniorrestaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/uppsala/114) | [RSS](https://vibbe.github.io/mateo_feed/feed/114/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/114/week.json) |
| 118 | Förskolemeny | Preschool | [meny.mateo.se](https://meny.mateo.se/uppsala/118) | [RSS](https://vibbe.github.io/mateo_feed/feed/118/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/118/week.json) |
| 120 | Grundskolans meny | School | [meny.mateo.se](https://meny.mateo.se/uppsala/120) | [RSS](https://vibbe.github.io/mateo_feed/feed/120/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/120/week.json) |
| 588 | Leopolds seniorrestaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/uppsala/588) | [RSS](https://vibbe.github.io/mateo_feed/feed/588/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/588/week.json) |
| 590 | Linnés seniorrestaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/uppsala/590) | [RSS](https://vibbe.github.io/mateo_feed/feed/590/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/590/week.json) |
| 111 | Meny för Uppsalas kommunala gymnasieskolor | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/uppsala/111) | [RSS](https://vibbe.github.io/mateo_feed/feed/111/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/111/week.json) |
| 116 | Meny restaurang Kungsörnen, Leopold och Porfyren | Retirement home | [meny.mateo.se](https://meny.mateo.se/uppsala/116) | [RSS](https://vibbe.github.io/mateo_feed/feed/116/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/116/week.json) |
| 112 | Meny Seniorköket | Retirement home | [meny.mateo.se](https://meny.mateo.se/uppsala/112) | [RSS](https://vibbe.github.io/mateo_feed/feed/112/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/112/week.json) |
| 113 | Västra Stenhagens seniorrestaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/uppsala/113) | [RSS](https://vibbe.github.io/mateo_feed/feed/113/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/113/week.json) |

### Älvkarleby (`alvkarleby`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 564 | Matlådor via hemtjänst | Home care | [meny.mateo.se](https://meny.mateo.se/alvkarleby/564) | [RSS](https://vibbe.github.io/mateo_feed/feed/564/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/564/week.json) |
| 910 | Meny för förskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/alvkarleby/910) | [RSS](https://vibbe.github.io/mateo_feed/feed/910/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/910/week.json) |
| 576 | Meny för skolan | School | [meny.mateo.se](https://meny.mateo.se/alvkarleby/576) | [RSS](https://vibbe.github.io/mateo_feed/feed/576/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/576/week.json) |
| 563 | Tallmons Vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/alvkarleby/563) | [RSS](https://vibbe.github.io/mateo_feed/feed/563/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/563/week.json) |

### Östhammar (`osthammar`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 989 | Matsedel Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/osthammar/989) | [RSS](https://vibbe.github.io/mateo_feed/feed/989/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/989/week.json) |
| 991 | Matsedel Matlådor | Home care | [meny.mateo.se](https://meny.mateo.se/osthammar/991) | [RSS](https://vibbe.github.io/mateo_feed/feed/991/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/991/week.json) |
| 988 | Matsedel Skola | School | [meny.mateo.se](https://meny.mateo.se/osthammar/988) | [RSS](https://vibbe.github.io/mateo_feed/feed/988/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/988/week.json) |
| 990 | Matsedel Särskilt boende | Retirement home | [meny.mateo.se](https://meny.mateo.se/osthammar/990) | [RSS](https://vibbe.github.io/mateo_feed/feed/990/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/990/week.json) |

**Signed up but no units published yet:** Enköping (`enkoping`), Håbo (`hobo`), Knivsta (`knivsta`)

## Värmlands län

### Filipstad (`filipstad`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1234 | Nordmarks skola | School | [meny.mateo.se](https://meny.mateo.se/filipstad/1234) | [RSS](https://vibbe.github.io/mateo_feed/feed/1234/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1234/week.json) |
| 1232 | Skolmat Huvudenhet | School | [meny.mateo.se](https://meny.mateo.se/filipstad/1232) | [RSS](https://vibbe.github.io/mateo_feed/feed/1232/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1232/week.json) |
| 1235 | Stålvalla skolan | School | [meny.mateo.se](https://meny.mateo.se/filipstad/1235) | [RSS](https://vibbe.github.io/mateo_feed/feed/1235/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1235/week.json) |
| 1233 | Äldreomsorg/hemtjänst huvudenhet | Retirement home | [meny.mateo.se](https://meny.mateo.se/filipstad/1233) | [RSS](https://vibbe.github.io/mateo_feed/feed/1233/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1233/week.json) |

**Signed up but no units published yet:** Arvika (`arvika`), Eda (`eda`), Forshaga (`forshaga`), Grums (`grums`), Hagfors (`hagfors`), Hammarö (`hammarö`), Karlstad (`karlstad`), Kil (`kil`), Kristinehamn (`kristinehamn`), Munkfors (`munkfors`), Storfors (`storfors`), Sunne (`sunne`), Säffle (`saffle`), Torsby (`torsby`), Årjäng (`arjang`)

## Västerbottens län

### Bjurholm (`bjurholm`, 4 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 117 | Castorskolan | School | [meny.mateo.se](https://meny.mateo.se/bjurholm/117) | [RSS](https://vibbe.github.io/mateo_feed/feed/117/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/117/week.json) |
| 115 | Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/bjurholm/115) | [RSS](https://vibbe.github.io/mateo_feed/feed/115/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/115/week.json) |
| 121 | Skola | School | [meny.mateo.se](https://meny.mateo.se/bjurholm/121) | [RSS](https://vibbe.github.io/mateo_feed/feed/121/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/121/week.json) |
| 119 | Äldreboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/bjurholm/119) | [RSS](https://vibbe.github.io/mateo_feed/feed/119/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/119/week.json) |

### Malå (`mala`, 16 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 228 | Dagvården | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/228) | [RSS](https://vibbe.github.io/mateo_feed/feed/228/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/228/week.json) |
| 651 | Hemtjänst | Home care | [meny.mateo.se](https://meny.mateo.se/mala/651) | [RSS](https://vibbe.github.io/mateo_feed/feed/651/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/651/week.json) |
| 233 | Hemtjänsten | Home care | [meny.mateo.se](https://meny.mateo.se/mala/233) | [RSS](https://vibbe.github.io/mateo_feed/feed/233/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/233/week.json) |
| 217 | Hemtjänsten F3 | Home care | [meny.mateo.se](https://meny.mateo.se/mala/217) | [RSS](https://vibbe.github.io/mateo_feed/feed/217/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/217/week.json) |
| 187 | Miklagård 1 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/187) | [RSS](https://vibbe.github.io/mateo_feed/feed/187/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/187/week.json) |
| 192 | Miklagård 2 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/192) | [RSS](https://vibbe.github.io/mateo_feed/feed/192/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/192/week.json) |
| 198 | Miklagård 3 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/198) | [RSS](https://vibbe.github.io/mateo_feed/feed/198/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/198/week.json) |
| 202 | Miklagård 4 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/202) | [RSS](https://vibbe.github.io/mateo_feed/feed/202/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/202/week.json) |
| 652 | Skola | School | [meny.mateo.se](https://meny.mateo.se/mala/652) | [RSS](https://vibbe.github.io/mateo_feed/feed/652/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/652/week.json) |
| 654 | Sojaprotein | School | [meny.mateo.se](https://meny.mateo.se/mala/654) | [RSS](https://vibbe.github.io/mateo_feed/feed/654/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/654/week.json) |
| 168 | Sörgården 1 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/168) | [RSS](https://vibbe.github.io/mateo_feed/feed/168/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/168/week.json) |
| 173 | Sörgården 2 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/173) | [RSS](https://vibbe.github.io/mateo_feed/feed/173/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/173/week.json) |
| 178 | Sörgården 3 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/178) | [RSS](https://vibbe.github.io/mateo_feed/feed/178/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/178/week.json) |
| 182 | Sörgården 4 | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/182) | [RSS](https://vibbe.github.io/mateo_feed/feed/182/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/182/week.json) |
| 207 | Tjambo | Preschool | [meny.mateo.se](https://meny.mateo.se/mala/207) | [RSS](https://vibbe.github.io/mateo_feed/feed/207/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/207/week.json) |
| 653 | Äldreboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/mala/653) | [RSS](https://vibbe.github.io/mateo_feed/feed/653/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/653/week.json) |

### Sorsele (`sorsele`, 5 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1237 | Blåhaken fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/sorsele/1237) | [RSS](https://vibbe.github.io/mateo_feed/feed/1237/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1237/week.json) |
| 1238 | Humlan fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/sorsele/1238) | [RSS](https://vibbe.github.io/mateo_feed/feed/1238/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1238/week.json) |
| 1240 | Nyckelpigan fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/sorsele/1240) | [RSS](https://vibbe.github.io/mateo_feed/feed/1240/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1240/week.json) |
| 1239 | Trollsländan fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/sorsele/1239) | [RSS](https://vibbe.github.io/mateo_feed/feed/1239/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1239/week.json) |
| 1236 | Vindelälvskolan | School | [meny.mateo.se](https://meny.mateo.se/sorsele/1236) | [RSS](https://vibbe.github.io/mateo_feed/feed/1236/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1236/week.json) |

### Umeå (`umea`, 128 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 485 | Backen | School | [meny.mateo.se](https://meny.mateo.se/umea/485) | [RSS](https://vibbe.github.io/mateo_feed/feed/485/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/485/week.json) |
| 446 | Bergatrollet | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/446) | [RSS](https://vibbe.github.io/mateo_feed/feed/446/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/446/week.json) |
| 494 | Berghem | School | [meny.mateo.se](https://meny.mateo.se/umea/494) | [RSS](https://vibbe.github.io/mateo_feed/feed/494/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/494/week.json) |
| 448 | Berghem förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/448) | [RSS](https://vibbe.github.io/mateo_feed/feed/448/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/448/week.json) |
| 424 | Björken | School | [meny.mateo.se](https://meny.mateo.se/umea/424) | [RSS](https://vibbe.github.io/mateo_feed/feed/424/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/424/week.json) |
| 447 | Blåkulla | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/447) | [RSS](https://vibbe.github.io/mateo_feed/feed/447/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/447/week.json) |
| 519 | Botsmark | School | [meny.mateo.se](https://meny.mateo.se/umea/519) | [RSS](https://vibbe.github.io/mateo_feed/feed/519/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/519/week.json) |
| 560 | Bruksbacken vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/umea/560) | [RSS](https://vibbe.github.io/mateo_feed/feed/560/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/560/week.json) |
| 531 | Brännan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/531) | [RSS](https://vibbe.github.io/mateo_feed/feed/531/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/531/week.json) |
| 486 | Brännland | School | [meny.mateo.se](https://meny.mateo.se/umea/486) | [RSS](https://vibbe.github.io/mateo_feed/feed/486/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/486/week.json) |
| 487 | Bräntberg | School | [meny.mateo.se](https://meny.mateo.se/umea/487) | [RSS](https://vibbe.github.io/mateo_feed/feed/487/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/487/week.json) |
| 488 | Bullmark | School | [meny.mateo.se](https://meny.mateo.se/umea/488) | [RSS](https://vibbe.github.io/mateo_feed/feed/488/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/488/week.json) |
| 579 | Böle | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/579) | [RSS](https://vibbe.github.io/mateo_feed/feed/579/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/579/week.json) |
| 110 | Böleäng | School | [meny.mateo.se](https://meny.mateo.se/umea/110) | [RSS](https://vibbe.github.io/mateo_feed/feed/110/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/110/week.json) |
| 489 | Carlshöjd | School | [meny.mateo.se](https://meny.mateo.se/umea/489) | [RSS](https://vibbe.github.io/mateo_feed/feed/489/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/489/week.json) |
| 490 | Carlslund | School | [meny.mateo.se](https://meny.mateo.se/umea/490) | [RSS](https://vibbe.github.io/mateo_feed/feed/490/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/490/week.json) |
| 526 | Dragonskolans gymnasium | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/umea/526) | [RSS](https://vibbe.github.io/mateo_feed/feed/526/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/526/week.json) |
| 450 | Dungen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/450) | [RSS](https://vibbe.github.io/mateo_feed/feed/450/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/450/week.json) |
| 451 | Ejderdunet | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/451) | [RSS](https://vibbe.github.io/mateo_feed/feed/451/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/451/week.json) |
| 452 | Eriksdal förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/452) | [RSS](https://vibbe.github.io/mateo_feed/feed/452/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/452/week.json) |
| 582 | Eriksdal vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/umea/582) | [RSS](https://vibbe.github.io/mateo_feed/feed/582/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/582/week.json) |
| 428 | Ersdungen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/428) | [RSS](https://vibbe.github.io/mateo_feed/feed/428/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/428/week.json) |
| 429 | Ersdungen | School | [meny.mateo.se](https://meny.mateo.se/umea/429) | [RSS](https://vibbe.github.io/mateo_feed/feed/429/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/429/week.json) |
| 492 | Ersmark | School | [meny.mateo.se](https://meny.mateo.se/umea/492) | [RSS](https://vibbe.github.io/mateo_feed/feed/492/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/492/week.json) |
| 491 | Ersäng | School | [meny.mateo.se](https://meny.mateo.se/umea/491) | [RSS](https://vibbe.github.io/mateo_feed/feed/491/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/491/week.json) |
| 493 | Flurkmark | School | [meny.mateo.se](https://meny.mateo.se/umea/493) | [RSS](https://vibbe.github.io/mateo_feed/feed/493/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/493/week.json) |
| 561 | Forslundagymnasiet | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/umea/561) | [RSS](https://vibbe.github.io/mateo_feed/feed/561/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/561/week.json) |
| 453 | Fröhuset | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/453) | [RSS](https://vibbe.github.io/mateo_feed/feed/453/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/453/week.json) |
| 535 | Fyren | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/535) | [RSS](https://vibbe.github.io/mateo_feed/feed/535/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/535/week.json) |
| 537 | Gitarren | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/537) | [RSS](https://vibbe.github.io/mateo_feed/feed/537/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/537/week.json) |
| 454 | Glaciären | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/454) | [RSS](https://vibbe.github.io/mateo_feed/feed/454/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/454/week.json) |
| 534 | Granbacken | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/534) | [RSS](https://vibbe.github.io/mateo_feed/feed/534/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/534/week.json) |
| 909 | Grisbacka tillagning | School | [meny.mateo.se](https://meny.mateo.se/umea/909) | [RSS](https://vibbe.github.io/mateo_feed/feed/909/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/909/week.json) |
| 504 | Grubbe | School | [meny.mateo.se](https://meny.mateo.se/umea/504) | [RSS](https://vibbe.github.io/mateo_feed/feed/504/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/504/week.json) |
| 455 | Grönstenen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/455) | [RSS](https://vibbe.github.io/mateo_feed/feed/455/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/455/week.json) |
| 524 | Gungan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/524) | [RSS](https://vibbe.github.io/mateo_feed/feed/524/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/524/week.json) |
| 433 | Haga | School | [meny.mateo.se](https://meny.mateo.se/umea/433) | [RSS](https://vibbe.github.io/mateo_feed/feed/433/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/433/week.json) |
| 456 | Haga förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/456) | [RSS](https://vibbe.github.io/mateo_feed/feed/456/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/456/week.json) |
| 457 | Hallbacken | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/457) | [RSS](https://vibbe.github.io/mateo_feed/feed/457/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/457/week.json) |
| 601 | Hedlunda | School | [meny.mateo.se](https://meny.mateo.se/umea/601) | [RSS](https://vibbe.github.io/mateo_feed/feed/601/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/601/week.json) |
| 505 | Hissjö | School | [meny.mateo.se](https://meny.mateo.se/umea/505) | [RSS](https://vibbe.github.io/mateo_feed/feed/505/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/505/week.json) |
| 556 | Holmsund vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/umea/556) | [RSS](https://vibbe.github.io/mateo_feed/feed/556/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/556/week.json) |
| 458 | Hörnan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/458) | [RSS](https://vibbe.github.io/mateo_feed/feed/458/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/458/week.json) |
| 506 | Hörnefors | School | [meny.mateo.se](https://meny.mateo.se/umea/506) | [RSS](https://vibbe.github.io/mateo_feed/feed/506/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/506/week.json) |
| 522 | Innertavle | School | [meny.mateo.se](https://meny.mateo.se/umea/522) | [RSS](https://vibbe.github.io/mateo_feed/feed/522/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/522/week.json) |
| 459 | Karet | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/459) | [RSS](https://vibbe.github.io/mateo_feed/feed/459/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/459/week.json) |
| 460 | Karusellen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/460) | [RSS](https://vibbe.github.io/mateo_feed/feed/460/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/460/week.json) |
| 538 | Klumpen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/538) | [RSS](https://vibbe.github.io/mateo_feed/feed/538/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/538/week.json) |
| 461 | Kompassen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/461) | [RSS](https://vibbe.github.io/mateo_feed/feed/461/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/461/week.json) |
| 539 | Kornetten | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/539) | [RSS](https://vibbe.github.io/mateo_feed/feed/539/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/539/week.json) |
| 416 | Kragen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/416) | [RSS](https://vibbe.github.io/mateo_feed/feed/416/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/416/week.json) |
| 597 | Kungsgården | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/597) | [RSS](https://vibbe.github.io/mateo_feed/feed/597/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/597/week.json) |
| 462 | Kålmasken | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/462) | [RSS](https://vibbe.github.io/mateo_feed/feed/462/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/462/week.json) |
| 484 | Linblomman | School | [meny.mateo.se](https://meny.mateo.se/umea/484) | [RSS](https://vibbe.github.io/mateo_feed/feed/484/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/484/week.json) |
| 414 | Linjalen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/414) | [RSS](https://vibbe.github.io/mateo_feed/feed/414/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/414/week.json) |
| 481 | Linnean | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/481) | [RSS](https://vibbe.github.io/mateo_feed/feed/481/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/481/week.json) |
| 546 | Lundagård förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/546) | [RSS](https://vibbe.github.io/mateo_feed/feed/546/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/546/week.json) |
| 555 | Lundagård vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/umea/555) | [RSS](https://vibbe.github.io/mateo_feed/feed/555/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/555/week.json) |
| 413 | Luvan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/413) | [RSS](https://vibbe.github.io/mateo_feed/feed/413/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/413/week.json) |
| 583 | Maja Beskow | School | [meny.mateo.se](https://meny.mateo.se/umea/583) | [RSS](https://vibbe.github.io/mateo_feed/feed/583/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/583/week.json) |
| 518 | Maja Beskowgymnasiet | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/umea/518) | [RSS](https://vibbe.github.io/mateo_feed/feed/518/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/518/week.json) |
| 516 | Marieberg | School | [meny.mateo.se](https://meny.mateo.se/umea/516) | [RSS](https://vibbe.github.io/mateo_feed/feed/516/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/516/week.json) |
| 463 | Mariedal Fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/463) | [RSS](https://vibbe.github.io/mateo_feed/feed/463/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/463/week.json) |
| 431 | Mariehem | School | [meny.mateo.se](https://meny.mateo.se/umea/431) | [RSS](https://vibbe.github.io/mateo_feed/feed/431/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/431/week.json) |
| 425 | Mariehem | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/425) | [RSS](https://vibbe.github.io/mateo_feed/feed/425/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/425/week.json) |
| 422 | Marinan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/422) | [RSS](https://vibbe.github.io/mateo_feed/feed/422/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/422/week.json) |
| 466 | Missionären | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/466) | [RSS](https://vibbe.github.io/mateo_feed/feed/466/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/466/week.json) |
| 467 | Mjölken | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/467) | [RSS](https://vibbe.github.io/mateo_feed/feed/467/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/467/week.json) |
| 483 | Myrstacken | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/483) | [RSS](https://vibbe.github.io/mateo_feed/feed/483/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/483/week.json) |
| 464 | Målaren | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/464) | [RSS](https://vibbe.github.io/mateo_feed/feed/464/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/464/week.json) |
| 465 | Måttet | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/465) | [RSS](https://vibbe.github.io/mateo_feed/feed/465/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/465/week.json) |
| 548 | Nordstjärnan förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/548) | [RSS](https://vibbe.github.io/mateo_feed/feed/548/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/548/week.json) |
| 557 | Nordstjärnan vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/umea/557) | [RSS](https://vibbe.github.io/mateo_feed/feed/557/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/557/week.json) |
| 577 | Norra Ålidhem | School | [meny.mateo.se](https://meny.mateo.se/umea/577) | [RSS](https://vibbe.github.io/mateo_feed/feed/577/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/577/week.json) |
| 507 | Obbola | School | [meny.mateo.se](https://meny.mateo.se/umea/507) | [RSS](https://vibbe.github.io/mateo_feed/feed/507/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/507/week.json) |
| 468 | Paletten | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/468) | [RSS](https://vibbe.github.io/mateo_feed/feed/468/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/468/week.json) |
| 528 | Pilbacken | School | [meny.mateo.se](https://meny.mateo.se/umea/528) | [RSS](https://vibbe.github.io/mateo_feed/feed/528/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/528/week.json) |
| 469 | Prosten | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/469) | [RSS](https://vibbe.github.io/mateo_feed/feed/469/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/469/week.json) |
| 574 | Reveljen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/574) | [RSS](https://vibbe.github.io/mateo_feed/feed/574/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/574/week.json) |
| 470 | Rosendal | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/470) | [RSS](https://vibbe.github.io/mateo_feed/feed/470/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/470/week.json) |
| 471 | Rymden | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/471) | [RSS](https://vibbe.github.io/mateo_feed/feed/471/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/471/week.json) |
| 415 | Röbäck | School | [meny.mateo.se](https://meny.mateo.se/umea/415) | [RSS](https://vibbe.github.io/mateo_feed/feed/415/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/415/week.json) |
| 540 | Rödäng | School | [meny.mateo.se](https://meny.mateo.se/umea/540) | [RSS](https://vibbe.github.io/mateo_feed/feed/540/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/540/week.json) |
| 520 | Rödåsel | School | [meny.mateo.se](https://meny.mateo.se/umea/520) | [RSS](https://vibbe.github.io/mateo_feed/feed/520/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/520/week.json) |
| 472 | Sanda | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/472) | [RSS](https://vibbe.github.io/mateo_feed/feed/472/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/472/week.json) |
| 566 | Sandaliden | School | [meny.mateo.se](https://meny.mateo.se/umea/566) | [RSS](https://vibbe.github.io/mateo_feed/feed/566/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/566/week.json) |
| 517 | Sandbacken | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/517) | [RSS](https://vibbe.github.io/mateo_feed/feed/517/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/517/week.json) |
| 581 | Sandgärdan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/581) | [RSS](https://vibbe.github.io/mateo_feed/feed/581/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/581/week.json) |
| 482 | Sandvik | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/482) | [RSS](https://vibbe.github.io/mateo_feed/feed/482/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/482/week.json) |
| 513 | Sjöfru | School | [meny.mateo.se](https://meny.mateo.se/umea/513) | [RSS](https://vibbe.github.io/mateo_feed/feed/513/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/513/week.json) |
| 419 | Sjöstjärnan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/419) | [RSS](https://vibbe.github.io/mateo_feed/feed/419/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/419/week.json) |
| 473 | Skattelden | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/473) | [RSS](https://vibbe.github.io/mateo_feed/feed/473/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/473/week.json) |
| 514 | Skärgårds | School | [meny.mateo.se](https://meny.mateo.se/umea/514) | [RSS](https://vibbe.github.io/mateo_feed/feed/514/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/514/week.json) |
| 533 | Slöjdaren | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/533) | [RSS](https://vibbe.github.io/mateo_feed/feed/533/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/533/week.json) |
| 474 | Smeden | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/474) | [RSS](https://vibbe.github.io/mateo_feed/feed/474/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/474/week.json) |
| 475 | Smöret | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/475) | [RSS](https://vibbe.github.io/mateo_feed/feed/475/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/475/week.json) |
| 508 | Sofiehem | School | [meny.mateo.se](https://meny.mateo.se/umea/508) | [RSS](https://vibbe.github.io/mateo_feed/feed/508/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/508/week.json) |
| 476 | Solbacken | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/476) | [RSS](https://vibbe.github.io/mateo_feed/feed/476/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/476/week.json) |
| 543 | Solen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/543) | [RSS](https://vibbe.github.io/mateo_feed/feed/543/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/543/week.json) |
| 587 | Solgårdens vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/umea/587) | [RSS](https://vibbe.github.io/mateo_feed/feed/587/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/587/week.json) |
| 478 | Stengärdan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/478) | [RSS](https://vibbe.github.io/mateo_feed/feed/478/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/478/week.json) |
| 477 | Stengången | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/477) | [RSS](https://vibbe.github.io/mateo_feed/feed/477/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/477/week.json) |
| 562 | Storsjö | School | [meny.mateo.se](https://meny.mateo.se/umea/562) | [RSS](https://vibbe.github.io/mateo_feed/feed/562/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/562/week.json) |
| 479 | Storsjö förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/479) | [RSS](https://vibbe.github.io/mateo_feed/feed/479/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/479/week.json) |
| 498 | Stöcke | School | [meny.mateo.se](https://meny.mateo.se/umea/498) | [RSS](https://vibbe.github.io/mateo_feed/feed/498/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/498/week.json) |
| 512 | Stöcksjö | School | [meny.mateo.se](https://meny.mateo.se/umea/512) | [RSS](https://vibbe.github.io/mateo_feed/feed/512/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/512/week.json) |
| 109 | Svidjan | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/109) | [RSS](https://vibbe.github.io/mateo_feed/feed/109/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/109/week.json) |
| 530 | Sävar | School | [meny.mateo.se](https://meny.mateo.se/umea/530) | [RSS](https://vibbe.github.io/mateo_feed/feed/530/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/530/week.json) |
| 509 | Södra Ålidhem | School | [meny.mateo.se](https://meny.mateo.se/umea/509) | [RSS](https://vibbe.github.io/mateo_feed/feed/509/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/509/week.json) |
| 499 | Sörfors | School | [meny.mateo.se](https://meny.mateo.se/umea/499) | [RSS](https://vibbe.github.io/mateo_feed/feed/499/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/499/week.json) |
| 515 | Sörmjöle | School | [meny.mateo.se](https://meny.mateo.se/umea/515) | [RSS](https://vibbe.github.io/mateo_feed/feed/515/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/515/week.json) |
| 547 | Tanden | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/547) | [RSS](https://vibbe.github.io/mateo_feed/feed/547/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/547/week.json) |
| 495 | Tavelsjö | School | [meny.mateo.se](https://meny.mateo.se/umea/495) | [RSS](https://vibbe.github.io/mateo_feed/feed/495/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/495/week.json) |
| 496 | Tegs central | School | [meny.mateo.se](https://meny.mateo.se/umea/496) | [RSS](https://vibbe.github.io/mateo_feed/feed/496/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/496/week.json) |
| 500 | Teleskopet | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/500) | [RSS](https://vibbe.github.io/mateo_feed/feed/500/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/500/week.json) |
| 497 | Tomtebogård | School | [meny.mateo.se](https://meny.mateo.se/umea/497) | [RSS](https://vibbe.github.io/mateo_feed/feed/497/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/497/week.json) |
| 532 | Tränset | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/532) | [RSS](https://vibbe.github.io/mateo_feed/feed/532/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/532/week.json) |
| 578 | Tvillingen | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/578) | [RSS](https://vibbe.github.io/mateo_feed/feed/578/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/578/week.json) |
| 423 | Täfteå | School | [meny.mateo.se](https://meny.mateo.se/umea/423) | [RSS](https://vibbe.github.io/mateo_feed/feed/423/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/423/week.json) |
| 501 | Uven | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/501) | [RSS](https://vibbe.github.io/mateo_feed/feed/501/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/501/week.json) |
| 558 | Väst-Teg vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/umea/558) | [RSS](https://vibbe.github.io/mateo_feed/feed/558/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/558/week.json) |
| 541 | Västangård | School | [meny.mateo.se](https://meny.mateo.se/umea/541) | [RSS](https://vibbe.github.io/mateo_feed/feed/541/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/541/week.json) |
| 502 | Ängsgården | Preschool | [meny.mateo.se](https://meny.mateo.se/umea/502) | [RSS](https://vibbe.github.io/mateo_feed/feed/502/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/502/week.json) |
| 427 | Östermalm | School | [meny.mateo.se](https://meny.mateo.se/umea/427) | [RSS](https://vibbe.github.io/mateo_feed/feed/427/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/427/week.json) |
| 527 | Östra Ersboda | School | [meny.mateo.se](https://meny.mateo.se/umea/527) | [RSS](https://vibbe.github.io/mateo_feed/feed/527/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/527/week.json) |
| 510 | Östteg | School | [meny.mateo.se](https://meny.mateo.se/umea/510) | [RSS](https://vibbe.github.io/mateo_feed/feed/510/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/510/week.json) |
| 511 | Överboda | School | [meny.mateo.se](https://meny.mateo.se/umea/511) | [RSS](https://vibbe.github.io/mateo_feed/feed/511/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/511/week.json) |
| 655 | Översten | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/umea/655) | [RSS](https://vibbe.github.io/mateo_feed/feed/655/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/655/week.json) |

### Vilhelmina (`vilhelmina`, 13 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 382 | 45an | Home care | [meny.mateo.se](https://meny.mateo.se/vilhelmina/382) | [RSS](https://vibbe.github.io/mateo_feed/feed/382/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/382/week.json) |
| 380 | Akuten Ava | Retirement home | [meny.mateo.se](https://meny.mateo.se/vilhelmina/380) | [RSS](https://vibbe.github.io/mateo_feed/feed/380/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/380/week.json) |
| 385 | Dikanäs skola/förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/vilhelmina/385) | [RSS](https://vibbe.github.io/mateo_feed/feed/385/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/385/week.json) |
| 377 | Hembergsskolan | School | [meny.mateo.se](https://meny.mateo.se/vilhelmina/377) | [RSS](https://vibbe.github.io/mateo_feed/feed/377/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/377/week.json) |
| 378 | Malgomajskolan | School | [meny.mateo.se](https://meny.mateo.se/vilhelmina/378) | [RSS](https://vibbe.github.io/mateo_feed/feed/378/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/378/week.json) |
| 381 | Myltan fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/vilhelmina/381) | [RSS](https://vibbe.github.io/mateo_feed/feed/381/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/381/week.json) |
| 379 | Norrskenet fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/vilhelmina/379) | [RSS](https://vibbe.github.io/mateo_feed/feed/379/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/379/week.json) |
| 386 | Saxnäs skola/förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/vilhelmina/386) | [RSS](https://vibbe.github.io/mateo_feed/feed/386/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/386/week.json) |
| 387 | Tranan fsk | Preschool | [meny.mateo.se](https://meny.mateo.se/vilhelmina/387) | [RSS](https://vibbe.github.io/mateo_feed/feed/387/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/387/week.json) |
| 384 | Vilhelmina förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/vilhelmina/384) | [RSS](https://vibbe.github.io/mateo_feed/feed/384/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/384/week.json) |
| 383 | Vilhelmina hemtjänst | Home care | [meny.mateo.se](https://meny.mateo.se/vilhelmina/383) | [RSS](https://vibbe.github.io/mateo_feed/feed/383/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/383/week.json) |
| 388 | Vilhelmina särskilt boende | Retirement home | [meny.mateo.se](https://meny.mateo.se/vilhelmina/388) | [RSS](https://vibbe.github.io/mateo_feed/feed/388/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/388/week.json) |
| 376 | Volgsjö skola | School | [meny.mateo.se](https://meny.mateo.se/vilhelmina/376) | [RSS](https://vibbe.github.io/mateo_feed/feed/376/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/376/week.json) |

**Signed up but no units published yet:** Dorotea (`dorotea`), Lycksele (`lycksele`), Nordmaling (`nordmaling`), Norsjö (`norsjo`), Robertsfors (`robertsfors`), Skellefteå (`skelleftea`), Storuman (`storuman`), Vindeln (`vindeln`), Vännäs (`vannas`), Åsele (`asele`)

## Västernorrlands län

### Sundsvall (`sundsvall`, 101 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 981 | Anemonens tillagningskök | Retirement home | [meny.mateo.se](https://meny.mateo.se/sundsvall/981) | [RSS](https://vibbe.github.io/mateo_feed/feed/981/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/981/week.json) |
| 868 | Anundgårds förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/868) | [RSS](https://vibbe.github.io/mateo_feed/feed/868/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/868/week.json) |
| 841 | Baldersvägens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/841) | [RSS](https://vibbe.github.io/mateo_feed/feed/841/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/841/week.json) |
| 861 | Bergsåkers skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/861) | [RSS](https://vibbe.github.io/mateo_feed/feed/861/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/861/week.json) |
| 986 | Biståndsbedömda matlådor från Nackstaköket | Home care | [meny.mateo.se](https://meny.mateo.se/sundsvall/986) | [RSS](https://vibbe.github.io/mateo_feed/feed/986/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/986/week.json) |
| 869 | Bosvedjans skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/869) | [RSS](https://vibbe.github.io/mateo_feed/feed/869/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/869/week.json) |
| 669 | Bredsands skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/669) | [RSS](https://vibbe.github.io/mateo_feed/feed/669/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/669/week.json) |
| 620 | Bällsta förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/620) | [RSS](https://vibbe.github.io/mateo_feed/feed/620/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/620/week.json) |
| 623 | Bågens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/623) | [RSS](https://vibbe.github.io/mateo_feed/feed/623/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/623/week.json) |
| 616 | Copernicus förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/616) | [RSS](https://vibbe.github.io/mateo_feed/feed/616/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/616/week.json) |
| 853 | Eidervägen dagbarnsvårdare | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/853) | [RSS](https://vibbe.github.io/mateo_feed/feed/853/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/853/week.json) |
| 854 | Essviks förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/854) | [RSS](https://vibbe.github.io/mateo_feed/feed/854/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/854/week.json) |
| 863 | Essviks skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/863) | [RSS](https://vibbe.github.io/mateo_feed/feed/863/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/863/week.json) |
| 614 | Forsa förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/614) | [RSS](https://vibbe.github.io/mateo_feed/feed/614/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/614/week.json) |
| 622 | Forskarens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/622) | [RSS](https://vibbe.github.io/mateo_feed/feed/622/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/622/week.json) |
| 604 | Fyrens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/604) | [RSS](https://vibbe.github.io/mateo_feed/feed/604/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/604/week.json) |
| 642 | Fågelgränds förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/642) | [RSS](https://vibbe.github.io/mateo_feed/feed/642/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/642/week.json) |
| 640 | Geijer förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/640) | [RSS](https://vibbe.github.io/mateo_feed/feed/640/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/640/week.json) |
| 670 | Granbergsskolan västra | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/670) | [RSS](https://vibbe.github.io/mateo_feed/feed/670/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/670/week.json) |
| 678 | Granbergsskolan östra | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/678) | [RSS](https://vibbe.github.io/mateo_feed/feed/678/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/678/week.json) |
| 834 | Granlohögs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/834) | [RSS](https://vibbe.github.io/mateo_feed/feed/834/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/834/week.json) |
| 671 | Gångvikens skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/671) | [RSS](https://vibbe.github.io/mateo_feed/feed/671/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/671/week.json) |
| 609 | Haga förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/609) | [RSS](https://vibbe.github.io/mateo_feed/feed/609/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/609/week.json) |
| 661 | Hagaskolan | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/661) | [RSS](https://vibbe.github.io/mateo_feed/feed/661/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/661/week.json) |
| 843 | Hellbergs anpassade skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/843) | [RSS](https://vibbe.github.io/mateo_feed/feed/843/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/843/week.json) |
| 662 | Hellbergsskolan | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/662) | [RSS](https://vibbe.github.io/mateo_feed/feed/662/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/662/week.json) |
| 619 | Hemmanets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/619) | [RSS](https://vibbe.github.io/mateo_feed/feed/619/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/619/week.json) |
| 608 | Humlans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/608) | [RSS](https://vibbe.github.io/mateo_feed/feed/608/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/608/week.json) |
| 605 | Härmsta förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/605) | [RSS](https://vibbe.github.io/mateo_feed/feed/605/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/605/week.json) |
| 672 | Höglundaskolan | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/672) | [RSS](https://vibbe.github.io/mateo_feed/feed/672/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/672/week.json) |
| 673 | Högoms skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/673) | [RSS](https://vibbe.github.io/mateo_feed/feed/673/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/673/week.json) |
| 606 | Indals förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/606) | [RSS](https://vibbe.github.io/mateo_feed/feed/606/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/606/week.json) |
| 840 | Karlavagnens dygnet runt-omsorg | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/840) | [RSS](https://vibbe.github.io/mateo_feed/feed/840/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/840/week.json) |
| 613 | Klingsta förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/613) | [RSS](https://vibbe.github.io/mateo_feed/feed/613/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/613/week.json) |
| 610 | Korsta förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/610) | [RSS](https://vibbe.github.io/mateo_feed/feed/610/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/610/week.json) |
| 617 | Kronans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/617) | [RSS](https://vibbe.github.io/mateo_feed/feed/617/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/617/week.json) |
| 618 | Kubens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/618) | [RSS](https://vibbe.github.io/mateo_feed/feed/618/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/618/week.json) |
| 612 | Kulans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/612) | [RSS](https://vibbe.github.io/mateo_feed/feed/612/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/612/week.json) |
| 665 | Kyrkmons skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/665) | [RSS](https://vibbe.github.io/mateo_feed/feed/665/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/665/week.json) |
| 859 | Lanternans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/859) | [RSS](https://vibbe.github.io/mateo_feed/feed/859/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/859/week.json) |
| 824 | Lidens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/824) | [RSS](https://vibbe.github.io/mateo_feed/feed/824/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/824/week.json) |
| 823 | Lidens skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/823) | [RSS](https://vibbe.github.io/mateo_feed/feed/823/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/823/week.json) |
| 983 | Lidens tillagningskök | Retirement home | [meny.mateo.se](https://meny.mateo.se/sundsvall/983) | [RSS](https://vibbe.github.io/mateo_feed/feed/983/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/983/week.json) |
| 674 | Ljustadalens skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/674) | [RSS](https://vibbe.github.io/mateo_feed/feed/674/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/674/week.json) |
| 644 | Lucksta förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/644) | [RSS](https://vibbe.github.io/mateo_feed/feed/644/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/644/week.json) |
| 866 | Lucksta skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/866) | [RSS](https://vibbe.github.io/mateo_feed/feed/866/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/866/week.json) |
| 842 | Lärarens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/842) | [RSS](https://vibbe.github.io/mateo_feed/feed/842/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/842/week.json) |
| 819 | Matfors skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/819) | [RSS](https://vibbe.github.io/mateo_feed/feed/819/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/819/week.json) |
| 984 | Matknutens tillagningskök | Retirement home | [meny.mateo.se](https://meny.mateo.se/sundsvall/984) | [RSS](https://vibbe.github.io/mateo_feed/feed/984/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/984/week.json) |
| 856 | Mjösunds förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/856) | [RSS](https://vibbe.github.io/mateo_feed/feed/856/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/856/week.json) |
| 648 | Nacksta förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/648) | [RSS](https://vibbe.github.io/mateo_feed/feed/648/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/648/week.json) |
| 621 | Nedansjö förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/621) | [RSS](https://vibbe.github.io/mateo_feed/feed/621/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/621/week.json) |
| 864 | Nivrenaskolan | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/864) | [RSS](https://vibbe.github.io/mateo_feed/feed/864/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/864/week.json) |
| 615 | Nolbykullens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/615) | [RSS](https://vibbe.github.io/mateo_feed/feed/615/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/615/week.json) |
| 668 | Norrbacka skola och fsk | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/668) | [RSS](https://vibbe.github.io/mateo_feed/feed/668/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/668/week.json) |
| 603 | Pilotkök | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/603) | [RSS](https://vibbe.github.io/mateo_feed/feed/603/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/603/week.json) |
| 650 | Polstjärnans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/650) | [RSS](https://vibbe.github.io/mateo_feed/feed/650/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/650/week.json) |
| 611 | Riddarens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/611) | [RSS](https://vibbe.github.io/mateo_feed/feed/611/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/611/week.json) |
| 607 | Robäckens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/607) | [RSS](https://vibbe.github.io/mateo_feed/feed/607/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/607/week.json) |
| 643 | Rondellens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/643) | [RSS](https://vibbe.github.io/mateo_feed/feed/643/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/643/week.json) |
| 649 | Rågens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/649) | [RSS](https://vibbe.github.io/mateo_feed/feed/649/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/649/week.json) |
| 631 | Rönnbackens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/631) | [RSS](https://vibbe.github.io/mateo_feed/feed/631/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/631/week.json) |
| 862 | S:t Olofsskolan | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/862) | [RSS](https://vibbe.github.io/mateo_feed/feed/862/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/862/week.json) |
| 870 | Sidsjö förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/870) | [RSS](https://vibbe.github.io/mateo_feed/feed/870/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/870/week.json) |
| 647 | Skogsparkens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/647) | [RSS](https://vibbe.github.io/mateo_feed/feed/647/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/647/week.json) |
| 632 | Skottsunds förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/632) | [RSS](https://vibbe.github.io/mateo_feed/feed/632/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/632/week.json) |
| 982 | Skottsundsbackens tillagningskök | Retirement home | [meny.mateo.se](https://meny.mateo.se/sundsvall/982) | [RSS](https://vibbe.github.io/mateo_feed/feed/982/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/982/week.json) |
| 865 | Skönsmons skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/865) | [RSS](https://vibbe.github.io/mateo_feed/feed/865/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/865/week.json) |
| 636 | Snurrans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/636) | [RSS](https://vibbe.github.io/mateo_feed/feed/636/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/636/week.json) |
| 676 | Solede skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/676) | [RSS](https://vibbe.github.io/mateo_feed/feed/676/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/676/week.json) |
| 629 | Solens Montessoriförskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/629) | [RSS](https://vibbe.github.io/mateo_feed/feed/629/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/629/week.json) |
| 637 | Solrosens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/637) | [RSS](https://vibbe.github.io/mateo_feed/feed/637/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/637/week.json) |
| 627 | Solstrålens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/627) | [RSS](https://vibbe.github.io/mateo_feed/feed/627/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/627/week.json) |
| 659 | Stige skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/659) | [RSS](https://vibbe.github.io/mateo_feed/feed/659/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/659/week.json) |
| 628 | Stjärnans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/628) | [RSS](https://vibbe.github.io/mateo_feed/feed/628/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/628/week.json) |
| 630 | Storkens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/630) | [RSS](https://vibbe.github.io/mateo_feed/feed/630/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/630/week.json) |
| 857 | Stångå förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/857) | [RSS](https://vibbe.github.io/mateo_feed/feed/857/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/857/week.json) |
| 639 | Stöde förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/639) | [RSS](https://vibbe.github.io/mateo_feed/feed/639/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/639/week.json) |
| 817 | Stöde skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/817) | [RSS](https://vibbe.github.io/mateo_feed/feed/817/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/817/week.json) |
| 664 | Sundsvalls Gymnasium Västermalm | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/sundsvall/664) | [RSS](https://vibbe.github.io/mateo_feed/feed/664/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/664/week.json) |
| 830 | Sundsvalls Montessoriförskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/830) | [RSS](https://vibbe.github.io/mateo_feed/feed/830/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/830/week.json) |
| 831 | Sundsvalls Montessoriskola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/831) | [RSS](https://vibbe.github.io/mateo_feed/feed/831/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/831/week.json) |
| 667 | Sundvalls Gymnasium Hedbergska | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/sundsvall/667) | [RSS](https://vibbe.github.io/mateo_feed/feed/667/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/667/week.json) |
| 675 | Södermalms skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/675) | [RSS](https://vibbe.github.io/mateo_feed/feed/675/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/675/week.json) |
| 633 | Södra bergets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/633) | [RSS](https://vibbe.github.io/mateo_feed/feed/633/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/633/week.json) |
| 645 | Sörängsbackens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/645) | [RSS](https://vibbe.github.io/mateo_feed/feed/645/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/645/week.json) |
| 634 | Tallvägens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/634) | [RSS](https://vibbe.github.io/mateo_feed/feed/634/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/634/week.json) |
| 858 | Tingstagårdens förskola (Tidigare Nolby förskola) | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/858) | [RSS](https://vibbe.github.io/mateo_feed/feed/858/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/858/week.json) |
| 666 | Uslands skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/666) | [RSS](https://vibbe.github.io/mateo_feed/feed/666/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/666/week.json) |
| 985 | Va 'Gott tillagningskök | Retirement home | [meny.mateo.se](https://meny.mateo.se/sundsvall/985) | [RSS](https://vibbe.github.io/mateo_feed/feed/985/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/985/week.json) |
| 626 | Vallens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/626) | [RSS](https://vibbe.github.io/mateo_feed/feed/626/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/626/week.json) |
| 867 | Vallens skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/867) | [RSS](https://vibbe.github.io/mateo_feed/feed/867/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/867/week.json) |
| 635 | Vapelskogens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/635) | [RSS](https://vibbe.github.io/mateo_feed/feed/635/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/635/week.json) |
| 624 | Vibacke förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/624) | [RSS](https://vibbe.github.io/mateo_feed/feed/624/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/624/week.json) |
| 660 | Vibackeskolan | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/660) | [RSS](https://vibbe.github.io/mateo_feed/feed/660/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/660/week.json) |
| 638 | Vikingens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/638) | [RSS](https://vibbe.github.io/mateo_feed/feed/638/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/638/week.json) |
| 641 | Vretens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/641) | [RSS](https://vibbe.github.io/mateo_feed/feed/641/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/641/week.json) |
| 646 | Ängoms förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/646) | [RSS](https://vibbe.github.io/mateo_feed/feed/646/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/646/week.json) |
| 625 | Äppellunda förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/sundsvall/625) | [RSS](https://vibbe.github.io/mateo_feed/feed/625/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/625/week.json) |
| 663 | Åkersviks skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/663) | [RSS](https://vibbe.github.io/mateo_feed/feed/663/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/663/week.json) |
| 677 | Österro skola | School | [meny.mateo.se](https://meny.mateo.se/sundsvall/677) | [RSS](https://vibbe.github.io/mateo_feed/feed/677/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/677/week.json) |

### Timrå (`timra`, 3 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1228 | Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/timra/1228) | [RSS](https://vibbe.github.io/mateo_feed/feed/1228/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1228/week.json) |
| 1229 | Högstadium & Gymnasiet | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/timra/1229) | [RSS](https://vibbe.github.io/mateo_feed/feed/1229/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1229/week.json) |
| 1227 | Skola F-6 | School | [meny.mateo.se](https://meny.mateo.se/timra/1227) | [RSS](https://vibbe.github.io/mateo_feed/feed/1227/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1227/week.json) |

**Signed up but no units published yet:** Härnösand (`harnosand`), Kramfors (`kramfors`), Sollefteå (`solleftea`), Ånge (`ange`), Örnsköldsvik (`ornskoldsvik`)

## Västmanlands län

**Signed up but no units published yet:** Arboga (`arboga`), Fagersta (`fagersta`), Hallstahammar (`hallstahammar`), Köping (`koping`), Norberg (`norberg`), Sala (`sala`), Skinnskatteberg (`skinnskatteberg`), Surahammar (`surahammar`), Västerås (`vasteras`)

## Västra Götalands län

### Kungälv (`kungalv`, 1 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1197 | Meny Ängegärde Vård och Omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/kungalv/1197) | [RSS](https://vibbe.github.io/mateo_feed/feed/1197/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1197/week.json) |

### Mölndal - Skola och förskola (`molndal`, 70 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 127 | Almåsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/127) | [RSS](https://vibbe.github.io/mateo_feed/feed/127/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/127/week.json) |
| 289 | Balltorpskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/289) | [RSS](https://vibbe.github.io/mateo_feed/feed/289/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/289/week.json) |
| 175 | Balltorpsskogens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/175) | [RSS](https://vibbe.github.io/mateo_feed/feed/175/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/175/week.json) |
| 181 | Barnsjövägens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/181) | [RSS](https://vibbe.github.io/mateo_feed/feed/181/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/181/week.json) |
| 288 | Bifrost förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/288) | [RSS](https://vibbe.github.io/mateo_feed/feed/288/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/288/week.json) |
| 126 | Bosgårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/126) | [RSS](https://vibbe.github.io/mateo_feed/feed/126/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/126/week.json) |
| 290 | Bosgårdsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/290) | [RSS](https://vibbe.github.io/mateo_feed/feed/290/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/290/week.json) |
| 919 | Brattåsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/919) | [RSS](https://vibbe.github.io/mateo_feed/feed/919/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/919/week.json) |
| 219 | Bräcka förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/219) | [RSS](https://vibbe.github.io/mateo_feed/feed/219/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/219/week.json) |
| 227 | Bölets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/227) | [RSS](https://vibbe.github.io/mateo_feed/feed/227/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/227/week.json) |
| 171 | Eklanda E-huset | School | [meny.mateo.se](https://meny.mateo.se/molndal/171) | [RSS](https://vibbe.github.io/mateo_feed/feed/171/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/171/week.json) |
| 166 | Eklandaskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/166) | [RSS](https://vibbe.github.io/mateo_feed/feed/166/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/166/week.json) |
| 158 | Ekskogens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/158) | [RSS](https://vibbe.github.io/mateo_feed/feed/158/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/158/week.json) |
| 237 | Enerbackens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/237) | [RSS](https://vibbe.github.io/mateo_feed/feed/237/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/237/week.json) |
| 293 | Freja gymnasiet | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/molndal/293) | [RSS](https://vibbe.github.io/mateo_feed/feed/293/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/293/week.json) |
| 292 | Fässbergsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/292) | [RSS](https://vibbe.github.io/mateo_feed/feed/292/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/292/week.json) |
| 242 | Fågelstens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/242) | [RSS](https://vibbe.github.io/mateo_feed/feed/242/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/242/week.json) |
| 246 | Gastorps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/246) | [RSS](https://vibbe.github.io/mateo_feed/feed/246/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/246/week.json) |
| 249 | Glasbergets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/249) | [RSS](https://vibbe.github.io/mateo_feed/feed/249/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/249/week.json) |
| 296 | Glasbergsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/296) | [RSS](https://vibbe.github.io/mateo_feed/feed/296/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/296/week.json) |
| 257 | Gundefjällets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/257) | [RSS](https://vibbe.github.io/mateo_feed/feed/257/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/257/week.json) |
| 132 | Gärdesplans förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/132) | [RSS](https://vibbe.github.io/mateo_feed/feed/132/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/132/week.json) |
| 153 | Gärdesängens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/153) | [RSS](https://vibbe.github.io/mateo_feed/feed/153/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/153/week.json) |
| 264 | Hagåkers förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/264) | [RSS](https://vibbe.github.io/mateo_feed/feed/264/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/264/week.json) |
| 297 | Hallenskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/297) | [RSS](https://vibbe.github.io/mateo_feed/feed/297/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/297/week.json) |
| 267 | Heljereds förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/267) | [RSS](https://vibbe.github.io/mateo_feed/feed/267/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/267/week.json) |
| 200 | Hällesåkers skola | School | [meny.mateo.se](https://meny.mateo.se/molndal/200) | [RSS](https://vibbe.github.io/mateo_feed/feed/200/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/200/week.json) |
| 269 | Högalidens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/269) | [RSS](https://vibbe.github.io/mateo_feed/feed/269/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/269/week.json) |
| 1222 | Höganäs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/1222) | [RSS](https://vibbe.github.io/mateo_feed/feed/1222/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1222/week.json) |
| 123 | Jungfrustigens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/123) | [RSS](https://vibbe.github.io/mateo_feed/feed/123/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/123/week.json) |
| 311 | Katrinebergs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/311) | [RSS](https://vibbe.github.io/mateo_feed/feed/311/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/311/week.json) |
| 138 | Katrinebergsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/138) | [RSS](https://vibbe.github.io/mateo_feed/feed/138/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/138/week.json) |
| 272 | Krokslätts förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/272) | [RSS](https://vibbe.github.io/mateo_feed/feed/272/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/272/week.json) |
| 294 | Krokslättsgymnasiet | Upper secondary school | [meny.mateo.se](https://meny.mateo.se/molndal/294) | [RSS](https://vibbe.github.io/mateo_feed/feed/294/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/294/week.json) |
| 298 | Krokslättsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/298) | [RSS](https://vibbe.github.io/mateo_feed/feed/298/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/298/week.json) |
| 299 | Kvarnbyskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/299) | [RSS](https://vibbe.github.io/mateo_feed/feed/299/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/299/week.json) |
| 190 | Kyrkängens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/190) | [RSS](https://vibbe.github.io/mateo_feed/feed/190/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/190/week.json) |
| 274 | Känguruns förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/274) | [RSS](https://vibbe.github.io/mateo_feed/feed/274/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/274/week.json) |
| 276 | Lackarebäcks förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/276) | [RSS](https://vibbe.github.io/mateo_feed/feed/276/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/276/week.json) |
| 301 | Lackarebäcksskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/301) | [RSS](https://vibbe.github.io/mateo_feed/feed/301/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/301/week.json) |
| 210 | Lindeviskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/210) | [RSS](https://vibbe.github.io/mateo_feed/feed/210/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/210/week.json) |
| 917 | Nya Solängsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/917) | [RSS](https://vibbe.github.io/mateo_feed/feed/917/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/917/week.json) |
| 279 | Ormås förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/279) | [RSS](https://vibbe.github.io/mateo_feed/feed/279/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/279/week.json) |
| 302 | Pepparedsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/302) | [RSS](https://vibbe.github.io/mateo_feed/feed/302/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/302/week.json) |
| 254 | Ryets förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/254) | [RSS](https://vibbe.github.io/mateo_feed/feed/254/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/254/week.json) |
| 312 | Rävekärrs förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/312) | [RSS](https://vibbe.github.io/mateo_feed/feed/312/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/312/week.json) |
| 303 | Rävekärrsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/303) | [RSS](https://vibbe.github.io/mateo_feed/feed/303/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/303/week.json) |
| 304 | Sinntorp H skolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/304) | [RSS](https://vibbe.github.io/mateo_feed/feed/304/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/304/week.json) |
| 305 | Sinntorp K skolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/305) | [RSS](https://vibbe.github.io/mateo_feed/feed/305/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/305/week.json) |
| 280 | Sinntorps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/280) | [RSS](https://vibbe.github.io/mateo_feed/feed/280/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/280/week.json) |
| 306 | Skånhällaskolan kök | School | [meny.mateo.se](https://meny.mateo.se/molndal/306) | [RSS](https://vibbe.github.io/mateo_feed/feed/306/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/306/week.json) |
| 1223 | Snickargården förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/1223) | [RSS](https://vibbe.github.io/mateo_feed/feed/1223/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1223/week.json) |
| 295 | Solängsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/295) | [RSS](https://vibbe.github.io/mateo_feed/feed/295/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/295/week.json) |
| 149 | Stallbackens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/149) | [RSS](https://vibbe.github.io/mateo_feed/feed/149/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/149/week.json) |
| 281 | Stensjöns förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/281) | [RSS](https://vibbe.github.io/mateo_feed/feed/281/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/281/week.json) |
| 282 | Stretereds förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/282) | [RSS](https://vibbe.github.io/mateo_feed/feed/282/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/282/week.json) |
| 307 | Streteredsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/307) | [RSS](https://vibbe.github.io/mateo_feed/feed/307/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/307/week.json) |
| 284 | Svejserdalens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/284) | [RSS](https://vibbe.github.io/mateo_feed/feed/284/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/284/week.json) |
| 300 | Sörgårdsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/300) | [RSS](https://vibbe.github.io/mateo_feed/feed/300/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/300/week.json) |
| 285 | Toltorps förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/285) | [RSS](https://vibbe.github.io/mateo_feed/feed/285/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/285/week.json) |
| 308 | Toltorpsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/308) | [RSS](https://vibbe.github.io/mateo_feed/feed/308/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/308/week.json) |
| 143 | Trollbäckens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/143) | [RSS](https://vibbe.github.io/mateo_feed/feed/143/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/143/week.json) |
| 286 | Valås förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/286) | [RSS](https://vibbe.github.io/mateo_feed/feed/286/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/286/week.json) |
| 129 | Valåsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/129) | [RSS](https://vibbe.github.io/mateo_feed/feed/129/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/129/week.json) |
| 283 | Vommedalens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/283) | [RSS](https://vibbe.github.io/mateo_feed/feed/283/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/283/week.json) |
| 309 | Västerbergskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/309) | [RSS](https://vibbe.github.io/mateo_feed/feed/309/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/309/week.json) |
| 135 | Åby allé förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/135) | [RSS](https://vibbe.github.io/mateo_feed/feed/135/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/135/week.json) |
| 310 | Åbybergsskolan | School | [meny.mateo.se](https://meny.mateo.se/molndal/310) | [RSS](https://vibbe.github.io/mateo_feed/feed/310/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/310/week.json) |
| 260 | Ålegårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/260) | [RSS](https://vibbe.github.io/mateo_feed/feed/260/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/260/week.json) |
| 287 | Östergårds förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/molndal/287) | [RSS](https://vibbe.github.io/mateo_feed/feed/287/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/287/week.json) |

### Mölndal - vård och omsorg
 (`molndal-ao`, 23 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 692 | Bokskogen | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/692) | [RSS](https://vibbe.github.io/mateo_feed/feed/692/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/692/week.json) |
| 685 | Brattås restaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/685) | [RSS](https://vibbe.github.io/mateo_feed/feed/685/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/685/week.json) |
| 658 | Brattås vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/658) | [RSS](https://vibbe.github.io/mateo_feed/feed/658/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/658/week.json) |
| 683 | Brogården  vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/683) | [RSS](https://vibbe.github.io/mateo_feed/feed/683/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/683/week.json) |
| 705 | Club Brattås | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/705) | [RSS](https://vibbe.github.io/mateo_feed/feed/705/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/705/week.json) |
| 838 | Doktorandgatan | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/838) | [RSS](https://vibbe.github.io/mateo_feed/feed/838/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/838/week.json) |
| 837 | Drottninghög | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/837) | [RSS](https://vibbe.github.io/mateo_feed/feed/837/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/837/week.json) |
| 688 | Eklanda vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/688) | [RSS](https://vibbe.github.io/mateo_feed/feed/688/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/688/week.json) |
| 844 | Ekspinnaregatan | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/844) | [RSS](https://vibbe.github.io/mateo_feed/feed/844/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/844/week.json) |
| 845 | Element Katrineberg | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/845) | [RSS](https://vibbe.github.io/mateo_feed/feed/845/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/845/week.json) |
| 846 | Element Trixarna | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/846) | [RSS](https://vibbe.github.io/mateo_feed/feed/846/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/846/week.json) |
| 689 | Fallströmmen (Bifrost korttidsenhet) | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/689) | [RSS](https://vibbe.github.io/mateo_feed/feed/689/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/689/week.json) |
| 849 | Frölundagatan 49 | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/849) | [RSS](https://vibbe.github.io/mateo_feed/feed/849/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/849/week.json) |
| 850 | Frölundagatan 51 | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/850) | [RSS](https://vibbe.github.io/mateo_feed/feed/850/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/850/week.json) |
| 693 | Fässberg  vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/693) | [RSS](https://vibbe.github.io/mateo_feed/feed/693/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/693/week.json) |
| 691 | Fässberg restaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/691) | [RSS](https://vibbe.github.io/mateo_feed/feed/691/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/691/week.json) |
| 836 | Havrekornsgatan | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/836) | [RSS](https://vibbe.github.io/mateo_feed/feed/836/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/836/week.json) |
| 847 | Kulturkompaniet | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/847) | [RSS](https://vibbe.github.io/mateo_feed/feed/847/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/847/week.json) |
| 851 | Kunskapsgatan | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/851) | [RSS](https://vibbe.github.io/mateo_feed/feed/851/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/851/week.json) |
| 684 | Lackarebäck  vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/684) | [RSS](https://vibbe.github.io/mateo_feed/feed/684/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/684/week.json) |
| 687 | Lackarebäcks restaurang | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/687) | [RSS](https://vibbe.github.io/mateo_feed/feed/687/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/687/week.json) |
| 848 | Park och Miljö | Day program | [meny.mateo.se](https://meny.mateo.se/molndal-ao/848) | [RSS](https://vibbe.github.io/mateo_feed/feed/848/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/848/week.json) |
| 690 | Sörgårdens  vård- och omsorgsboende | Retirement home | [meny.mateo.se](https://meny.mateo.se/molndal-ao/690) | [RSS](https://vibbe.github.io/mateo_feed/feed/690/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/690/week.json) |

**Signed up but no units published yet:** Ale (`ale`), Alingsås (`alingsa`), Bengtsfors (`bengtsfors`), Bollebygd (`bollebygd`), Borås (`boras`), Dals-Ed (`dals-ed`), Essunga (`essunga`), Falköping (`falkoping`), Färgelanda (`fargelanda`), Grästorp (`grastorp`), Gullspång (`gullspang`), Göteborg (`goteborg`), Götene (`gotene`), Herrljunga (`herrljunga`), Hjo (`hjo`), Härryda (`harryda`), Karlsborg (`karlsborg`), Lerum (`lerum`), Lidköping (`lidkoping`), Lilla Edet (`lilla-edet`), Lysekil (`lysekil`), Mariestad (`mariestad`), Mark (`mark`), Mellerud (`mellerud`), Munkedal (`munkedal`), Orust (`orust`), Partille (`partille`), Skövde (`skovde`), Sotenäs (`sotenas`), Stenungsund (`stenungsund`), Strömstad (`stromstad`), Svenljunga (`svenljunga`), Tanum (`tanum`), Tibro (`tibro`), Tidaholm (`tidaholm`), Tjörn (`tjorn`), Tranemo (`tranemo`), Trollhättan (`trollhattan`), Töreboda (`toreboda`), Uddevalla (`uddevalla`), Ulricehamn (`ulricehamn`), Vara (`vara`), Vänersborg (`vanersborg`), Vårgårda (`varsas`), Åmål (`amal`), Öckerö (`ockero`)

## Örebro län

### Karlskoga (`karlskoga`, 7 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 1184 | Bullerdalen/Skogsbaggen kök | Preschool | [meny.mateo.se](https://meny.mateo.se/karlskoga/1184) | [RSS](https://vibbe.github.io/mateo_feed/feed/1184/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1184/week.json) |
| 1183 | Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/karlskoga/1183) | [RSS](https://vibbe.github.io/mateo_feed/feed/1183/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1183/week.json) |
| 1185 | Grundskola | School | [meny.mateo.se](https://meny.mateo.se/karlskoga/1185) | [RSS](https://vibbe.github.io/mateo_feed/feed/1185/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1185/week.json) |
| 1192 | Gymnasiet | School | [meny.mateo.se](https://meny.mateo.se/karlskoga/1192) | [RSS](https://vibbe.github.io/mateo_feed/feed/1192/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1192/week.json) |
| 1187 | Matlåda Hemtjänst | Home care | [meny.mateo.se](https://meny.mateo.se/karlskoga/1187) | [RSS](https://vibbe.github.io/mateo_feed/feed/1187/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1187/week.json) |
| 1186 | Solbringen | Retirement home | [meny.mateo.se](https://meny.mateo.se/karlskoga/1186) | [RSS](https://vibbe.github.io/mateo_feed/feed/1186/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1186/week.json) |
| 1169 | Stråningstorp Mottagningskök | School | [meny.mateo.se](https://meny.mateo.se/karlskoga/1169) | [RSS](https://vibbe.github.io/mateo_feed/feed/1169/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/1169/week.json) |

### Lekeberg (`lekeberg`, 6 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 169 | Förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/lekeberg/169) | [RSS](https://vibbe.github.io/mateo_feed/feed/169/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/169/week.json) |
| 196 | Hemtjänsten | Home care | [meny.mateo.se](https://meny.mateo.se/lekeberg/196) | [RSS](https://vibbe.github.io/mateo_feed/feed/196/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/196/week.json) |
| 191 | Restaurang Träffen | Retirement home | [meny.mateo.se](https://meny.mateo.se/lekeberg/191) | [RSS](https://vibbe.github.io/mateo_feed/feed/191/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/191/week.json) |
| 162 | Skola | School | [meny.mateo.se](https://meny.mateo.se/lekeberg/162) | [RSS](https://vibbe.github.io/mateo_feed/feed/162/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/162/week.json) |
| 185 | Äldreomsorgen Mån-fredag | Retirement home | [meny.mateo.se](https://meny.mateo.se/lekeberg/185) | [RSS](https://vibbe.github.io/mateo_feed/feed/185/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/185/week.json) |
| 176 | Äldreomsorgen Mån-söndag | Retirement home | [meny.mateo.se](https://meny.mateo.se/lekeberg/176) | [RSS](https://vibbe.github.io/mateo_feed/feed/176/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/176/week.json) |

**Signed up but no units published yet:** Askersund (`askersund`), Degerfors (`degerfors`), Hallsberg (`hallsberg`), Hällefors (`hällefors`), Kumla (`kumla`), Laxå (`laxå`), Lindesberg (`lindesberg`), Ljusnarsberg (`ljusnarsberg`), Nora (`nora`), Örebro (`orebro`)

## Östergötlands län

### Linköping (`linkoping`, 89 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 50 | Anders Ljungstedts Gymnasium | School | [meny.mateo.se](https://meny.mateo.se/linkoping/50) | [RSS](https://vibbe.github.io/mateo_feed/feed/50/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/50/week.json) |
| 25 | Arenaskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/25) | [RSS](https://vibbe.github.io/mateo_feed/feed/25/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/25/week.json) |
| 85 | Askeby skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/85) | [RSS](https://vibbe.github.io/mateo_feed/feed/85/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/85/week.json) |
| 82 | Bankekinds skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/82) | [RSS](https://vibbe.github.io/mateo_feed/feed/82/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/82/week.json) |
| 26 | Berzeliusskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/26) | [RSS](https://vibbe.github.io/mateo_feed/feed/26/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/26/week.json) |
| 91 | Björnbärsvägen 67 | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/91) | [RSS](https://vibbe.github.io/mateo_feed/feed/91/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/91/week.json) |
| 36 | Björnkärrsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/36) | [RSS](https://vibbe.github.io/mateo_feed/feed/36/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/36/week.json) |
| 79 | Blästadskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/79) | [RSS](https://vibbe.github.io/mateo_feed/feed/79/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/79/week.json) |
| 88 | Bogestadsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/88) | [RSS](https://vibbe.github.io/mateo_feed/feed/88/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/88/week.json) |
| 90 | Brandliljegatan 2 | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/90) | [RSS](https://vibbe.github.io/mateo_feed/feed/90/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/90/week.json) |
| 84 | Brokinds skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/84) | [RSS](https://vibbe.github.io/mateo_feed/feed/84/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/84/week.json) |
| 39 | Brunnbyskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/39) | [RSS](https://vibbe.github.io/mateo_feed/feed/39/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/39/week.json) |
| 100 | Bäckskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/100) | [RSS](https://vibbe.github.io/mateo_feed/feed/100/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/100/week.json) |
| 65 | Bärstadsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/65) | [RSS](https://vibbe.github.io/mateo_feed/feed/65/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/65/week.json) |
| 64 | Ekdungeskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/64) | [RSS](https://vibbe.github.io/mateo_feed/feed/64/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/64/week.json) |
| 77 | Ekholmsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/77) | [RSS](https://vibbe.github.io/mateo_feed/feed/77/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/77/week.json) |
| 107 | Ekkälleskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/107) | [RSS](https://vibbe.github.io/mateo_feed/feed/107/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/107/week.json) |
| 60 | Ekängsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/60) | [RSS](https://vibbe.github.io/mateo_feed/feed/60/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/60/week.json) |
| 46 | Elsa Brändström skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/46) | [RSS](https://vibbe.github.io/mateo_feed/feed/46/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/46/week.json) |
| 104 | Folkungaskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/104) | [RSS](https://vibbe.github.io/mateo_feed/feed/104/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/104/week.json) |
| 105 | Fridtunaskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/105) | [RSS](https://vibbe.github.io/mateo_feed/feed/105/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/105/week.json) |
| 51 | Förskolor med leverans från Anders Ljungstedts Gymnasium | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/51) | [RSS](https://vibbe.github.io/mateo_feed/feed/51/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/51/week.json) |
| 29 | Förskolor med leverans från Berzeliusskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/29) | [RSS](https://vibbe.github.io/mateo_feed/feed/29/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/29/week.json) |
| 73 | Förskolor med leverans från Brokinds skola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/73) | [RSS](https://vibbe.github.io/mateo_feed/feed/73/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/73/week.json) |
| 67 | Förskolor med leverans från Ekängsskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/67) | [RSS](https://vibbe.github.io/mateo_feed/feed/67/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/67/week.json) |
| 87 | Förskolor med leverans från Harvestad skolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/87) | [RSS](https://vibbe.github.io/mateo_feed/feed/87/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/87/week.json) |
| 95 | Förskolor med leverans från Kunskapsgallerian | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/95) | [RSS](https://vibbe.github.io/mateo_feed/feed/95/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/95/week.json) |
| 72 | Förskolor med leverans från Kärna | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/72) | [RSS](https://vibbe.github.io/mateo_feed/feed/72/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/72/week.json) |
| 920 | Förskolor med leverans från Ljungsbroskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/920) | [RSS](https://vibbe.github.io/mateo_feed/feed/920/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/920/week.json) |
| 48 | Förskolor med leverans från Tornhagsskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/48) | [RSS](https://vibbe.github.io/mateo_feed/feed/48/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/48/week.json) |
| 49 | Förskolor med leverans från Ulleviskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/49) | [RSS](https://vibbe.github.io/mateo_feed/feed/49/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/49/week.json) |
| 74 | Förskolor med leverans från Vikingstad skola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/74) | [RSS](https://vibbe.github.io/mateo_feed/feed/74/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/74/week.json) |
| 75 | Förskolor med leverans från Vist skola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/75) | [RSS](https://vibbe.github.io/mateo_feed/feed/75/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/75/week.json) |
| 59 | Förskolor med leverans från Änggårdsskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/59) | [RSS](https://vibbe.github.io/mateo_feed/feed/59/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/59/week.json) |
| 78 | Förskolor med leverns från Ekholmsskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/78) | [RSS](https://vibbe.github.io/mateo_feed/feed/78/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/78/week.json) |
| 106 | Förskolor med leverns från Fridtunaskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/106) | [RSS](https://vibbe.github.io/mateo_feed/feed/106/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/106/week.json) |
| 99 | Förskolor med leverns från Vidingsjöskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/99) | [RSS](https://vibbe.github.io/mateo_feed/feed/99/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/99/week.json) |
| 93 | Förskolor med leverns från Vist skola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/93) | [RSS](https://vibbe.github.io/mateo_feed/feed/93/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/93/week.json) |
| 102 | Förskolor med leverns från Ånestadskolan | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/102) | [RSS](https://vibbe.github.io/mateo_feed/feed/102/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/102/week.json) |
| 47 | Göstringsgatan förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/47) | [RSS](https://vibbe.github.io/mateo_feed/feed/47/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/47/week.json) |
| 97 | Hagbyskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/97) | [RSS](https://vibbe.github.io/mateo_feed/feed/97/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/97/week.json) |
| 86 | Harvestads skolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/86) | [RSS](https://vibbe.github.io/mateo_feed/feed/86/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/86/week.json) |
| 61 | Himnaskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/61) | [RSS](https://vibbe.github.io/mateo_feed/feed/61/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/61/week.json) |
| 66 | Himnavägen 149 förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/66) | [RSS](https://vibbe.github.io/mateo_feed/feed/66/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/66/week.json) |
| 80 | Hjulsbroskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/80) | [RSS](https://vibbe.github.io/mateo_feed/feed/80/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/80/week.json) |
| 108 | Honnörsgatan 4 | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/108) | [RSS](https://vibbe.github.io/mateo_feed/feed/108/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/108/week.json) |
| 43 | K-huset | School | [meny.mateo.se](https://meny.mateo.se/linkoping/43) | [RSS](https://vibbe.github.io/mateo_feed/feed/43/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/43/week.json) |
| 27 | Katedralskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/27) | [RSS](https://vibbe.github.io/mateo_feed/feed/27/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/27/week.json) |
| 44 | Kungsbergsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/44) | [RSS](https://vibbe.github.io/mateo_feed/feed/44/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/44/week.json) |
| 94 | Kunskapsgallerian | School | [meny.mateo.se](https://meny.mateo.se/linkoping/94) | [RSS](https://vibbe.github.io/mateo_feed/feed/94/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/94/week.json) |
| 81 | Kvinnebyskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/81) | [RSS](https://vibbe.github.io/mateo_feed/feed/81/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/81/week.json) |
| 76 | Källgårdsvägen 1 förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/76) | [RSS](https://vibbe.github.io/mateo_feed/feed/76/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/76/week.json) |
| 68 | Kärna skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/68) | [RSS](https://vibbe.github.io/mateo_feed/feed/68/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/68/week.json) |
| 96 | Lillgårdsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/96) | [RSS](https://vibbe.github.io/mateo_feed/feed/96/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/96/week.json) |
| 62 | Linghemsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/62) | [RSS](https://vibbe.github.io/mateo_feed/feed/62/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/62/week.json) |
| 550 | Linköpings idrottsgymnasium | School | [meny.mateo.se](https://meny.mateo.se/linkoping/550) | [RSS](https://vibbe.github.io/mateo_feed/feed/550/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/550/week.json) |
| 549 | Linnégymnasiet | School | [meny.mateo.se](https://meny.mateo.se/linkoping/549) | [RSS](https://vibbe.github.io/mateo_feed/feed/549/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/549/week.json) |
| 38 | Ljungsbroskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/38) | [RSS](https://vibbe.github.io/mateo_feed/feed/38/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/38/week.json) |
| 37 | Mårdtorpsgatan 63 förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/37) | [RSS](https://vibbe.github.io/mateo_feed/feed/37/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/37/week.json) |
| 41 | Norra Cloettavägen förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/41) | [RSS](https://vibbe.github.io/mateo_feed/feed/41/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/41/week.json) |
| 89 | Norrbergaskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/89) | [RSS](https://vibbe.github.io/mateo_feed/feed/89/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/89/week.json) |
| 35 | Nya Rydsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/35) | [RSS](https://vibbe.github.io/mateo_feed/feed/35/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/35/week.json) |
| 32 | Nygårdsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/32) | [RSS](https://vibbe.github.io/mateo_feed/feed/32/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/32/week.json) |
| 33 | Nygårdsvägens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/33) | [RSS](https://vibbe.github.io/mateo_feed/feed/33/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/33/week.json) |
| 56 | Nykils skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/56) | [RSS](https://vibbe.github.io/mateo_feed/feed/56/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/56/week.json) |
| 103 | Ridhusgatan 4 | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/103) | [RSS](https://vibbe.github.io/mateo_feed/feed/103/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/103/week.json) |
| 31 | Rosendalsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/31) | [RSS](https://vibbe.github.io/mateo_feed/feed/31/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/31/week.json) |
| 34 | Skattegårdens förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/34) | [RSS](https://vibbe.github.io/mateo_feed/feed/34/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/34/week.json) |
| 52 | Skeda skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/52) | [RSS](https://vibbe.github.io/mateo_feed/feed/52/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/52/week.json) |
| 53 | Slaka skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/53) | [RSS](https://vibbe.github.io/mateo_feed/feed/53/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/53/week.json) |
| 55 | Slestadsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/55) | [RSS](https://vibbe.github.io/mateo_feed/feed/55/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/55/week.json) |
| 83 | Sätra skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/83) | [RSS](https://vibbe.github.io/mateo_feed/feed/83/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/83/week.json) |
| 63 | Tallbodaskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/63) | [RSS](https://vibbe.github.io/mateo_feed/feed/63/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/63/week.json) |
| 45 | Tanneforsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/45) | [RSS](https://vibbe.github.io/mateo_feed/feed/45/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/45/week.json) |
| 24 | Test | School | [meny.mateo.se](https://meny.mateo.se/linkoping/24) | [RSS](https://vibbe.github.io/mateo_feed/feed/24/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/24/week.json) |
| 69 | Tokarpsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/69) | [RSS](https://vibbe.github.io/mateo_feed/feed/69/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/69/week.json) |
| 42 | Tornhagsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/42) | [RSS](https://vibbe.github.io/mateo_feed/feed/42/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/42/week.json) |
| 30 | Ulleviskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/30) | [RSS](https://vibbe.github.io/mateo_feed/feed/30/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/30/week.json) |
| 680 | Ulrika skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/680) | [RSS](https://vibbe.github.io/mateo_feed/feed/680/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/680/week.json) |
| 58 | Utsädesgatan 60 förskola | Preschool | [meny.mateo.se](https://meny.mateo.se/linkoping/58) | [RSS](https://vibbe.github.io/mateo_feed/feed/58/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/58/week.json) |
| 71 | Valkebokskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/71) | [RSS](https://vibbe.github.io/mateo_feed/feed/71/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/71/week.json) |
| 57 | Vallastaden skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/57) | [RSS](https://vibbe.github.io/mateo_feed/feed/57/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/57/week.json) |
| 28 | Vasa Arena | School | [meny.mateo.se](https://meny.mateo.se/linkoping/28) | [RSS](https://vibbe.github.io/mateo_feed/feed/28/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/28/week.json) |
| 98 | Vidingsjöskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/98) | [RSS](https://vibbe.github.io/mateo_feed/feed/98/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/98/week.json) |
| 70 | Vikingstad skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/70) | [RSS](https://vibbe.github.io/mateo_feed/feed/70/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/70/week.json) |
| 92 | Vist skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/92) | [RSS](https://vibbe.github.io/mateo_feed/feed/92/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/92/week.json) |
| 40 | Vreta Kloster skola | School | [meny.mateo.se](https://meny.mateo.se/linkoping/40) | [RSS](https://vibbe.github.io/mateo_feed/feed/40/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/40/week.json) |
| 54 | Änggårdsskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/54) | [RSS](https://vibbe.github.io/mateo_feed/feed/54/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/54/week.json) |
| 101 | Ånestadskolan | School | [meny.mateo.se](https://meny.mateo.se/linkoping/101) | [RSS](https://vibbe.github.io/mateo_feed/feed/101/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/101/week.json) |

**Signed up but no units published yet:** Boxholm (`boxholm`), Finspång (`finspang`), Kinda (`kinda`), Mjölby (`mjolby`), Motala (`motala`), Norrköping (`norrkoping`), Söderköping (`soderkoping`), Vadstena (`vadstena`), Valdemarsvik (`valdemarsvik`), Ydre (`ydre`), Åtvidaberg (`atvidaberg`), Ödeshög (`odeshog`)

## Övrigt

### Mateo (`mateo`, 2 units)

| unitId | Name | Type | Menu | Feed |
|---:|---|---|---|---|
| 372 | Kantarellgatan | Day program | [meny.mateo.se](https://meny.mateo.se/mateo/372) | [RSS](https://vibbe.github.io/mateo_feed/feed/372/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/372/week.json) |
| 23 | Sundvikensskola | School | [meny.mateo.se](https://meny.mateo.se/mateo/23) | [RSS](https://vibbe.github.io/mateo_feed/feed/23/rss.xml) · [JSON](https://vibbe.github.io/mateo_feed/feed/23/week.json) |
