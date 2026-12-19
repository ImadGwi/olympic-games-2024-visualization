# 🏅 Paris 2024 Olympics — Analytics & AI (Step 1)

Interactive Gradio dashboard over the Paris 2024 Olympic Games dataset:
**global filters** (Country, Sport, Medal type) drive four tabs —
**Overview**, **Global & Continental**, **Athletes**, and **Arena & Schedule**.

Step 1 delivers the data layer, the four tabs, tests, screenshots and this README.
Steps 2 (ML + W&B) and 3 (GenAI tab + deployment) are **not** part of this step; the
data-layer contracts (`get_data()`, `filter_data()`) are kept stable for them.

## Screenshots

| Tab 1 — Overview | Tab 2 — Global & Continental |
|---|---|
| ![Tab 1](docs/screenshots/tab1_overview.jpg) | ![Tab 2](docs/screenshots/tab2_global.jpg) |

| Tab 3 — Athletes | Tab 3 — Athlete profile card | Tab 4 — Arena & Schedule |
|---|---|---|
| ![Tab 3](docs/screenshots/tab3_athletes.jpg) | ![Athlete card](docs/screenshots/athletes_profile.jpg) | ![Tab 4](docs/screenshots/tab4_arena.jpg) |

Captured in the browser on the final build (1280 px-wide desktop window, responsive
single-column layout). The Tab 3 profile screenshot shows the `LEDECKY` search hit
with a Wikidata/Wikimedia photo and `n/a` height/weight.

## How to run

Requires **Python ≥ 3.10** (developed and tested on Python 3.11.9). Run from the project root.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:7860>.

- `requirements.txt` — loose install ranges (Gradio 6, Plotly ≥ 6, pandas ≥ 2.2, …).
- `requirements.lock.txt` — exact versions used here (gradio 6.34.0, plotly 7.2.0,
  pandas 3.1.2, numpy 2.4.6, pycountry 26.2.16, pycountry-convert 0.7.2, requests 2.34.2).
- The app needs the CSV files in `./data` (committed). If they are missing, download the
  Kaggle dataset: <https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games>.
- The venue map loads OpenStreetMap tiles and athlete photos are fetched from
  Wikidata/Wikimedia at runtime — both need internet; everything else works offline
  (charts fall back gracefully; a missing photo shows an initials avatar).

### Checks

```bash
python scripts/check_data.py                     # data guard: file presence/shape/schema
python scripts/profile_data.py                   # regenerates docs/data_profile.txt
python -m pytest -q -W error::DeprecationWarning # 76 tests (data + filter + figures)
```

## Project structure

```
project/
├── app.py                      # Gradio 6 app: sidebar filters + 4 tabs (one Blocks/Tabs)
├── requirements.txt            # runtime deps (HF Spaces)
├── requirements.lock.txt       # exact tested versions
├── src/
│   ├── data/
│   │   ├── constants.py        # colour maps, IOC→ISO3, continents, venue coordinates
│   │   ├── load_data.py        # get_data(): clean tables + cached derived tables
│   │   └── filters.py          # filter_data() → Filtered dataclass
│   └── tabs/
│       ├── common.py           # TEMPLATE, empty_fig(), medal_table()
│       ├── overview.py         # KPI cards, medal donut, top-10 stacked bars
│       ├── global_analysis.py  # choropleth, sunburst, grouped bars
│       ├── athletes.py         # search, profile card, age violin, gender charts
│       ├── photos.py           # best-effort Wikidata P18 photo lookup + cache
│       └── arena.py            # schedule Gantt, venue map
├── scripts/                    # check_data.py, profile_data.py
├── tests/                      # test_data_and_filters.py, test_figures_smoke.py
├── docs/
│   ├── data_notes.md           # Phase A findings, traps, venue verification
│   ├── data_profile.txt        # full profiling output
│   └── screenshots/            # tab + profile screenshots
└── data/                       # unmodified Kaggle snapshot (CSVs tracked)
```

All `__init__.py` files are empty. The Steps 2–3 contract is unchanged:
`get_data()` returns the cleaned dict of DataFrames, `filter_data(countries, sports, medals)`
returns the `Filtered` dataclass, and `app.py` keeps a single `gr.Blocks()` with a `gr.Tabs()`.

## Assumptions (decisions D1–D8)

The user was unavailable while Step 1 was built, so the **defaults stated in the plan** were used:

| ID | Assumption / decision taken |
|---|---|
| **D1** | Use the installed Python if ≥ 3.10: **Python 3.11.9** was used. |
| **D2** | **Alternate athletes are counted.** The Athletes KPI is all **11,113** rows, including the 189 rows with `function = "Alternate Athlete"`. A caption on Tab 1 states this. |
| **D3** | **Medal checkboxes do NOT shrink athlete charts or event counts.** They filter only medal tables/charts (`filtered.medals`, `filtered.medallists`). A caption on Tabs 1, 3 and 4 states this. Unchecking all three makes medal tables empty → "No data" charts, no crash. |
| **D4** | Filters live in a **left sidebar** (`gr.Sidebar`). |
| **D5** | **Photos are best effort**: runtime requests to Wikidata (P18 image property), cached in `data/photo_cache.json`; if no reliable photo is found (or the network fails) the card shows an **inline-SVG initials avatar**. |
| **D6** | **Keep the library continent default** for Turkey, Cyprus, Armenia, Azerbaijan, Georgia, Kazakhstan (**Asia**). Only codes the library cannot map get explicit overrides in `CONTINENT_OVERRIDES`: TLS → Asia, XKX/KOS → Europe, and AIN/EOR → "Neutral / Refugee", so no athlete is "Unknown". |
| **D7** | Ideas from the public repositories in section 16 were used as inspiration only; **no code was copied**. Credits are below. |
| **D8** | `./data` is the **unmodified Kaggle snapshot** shared by the team; `scripts/check_data.py` verifies files, shapes and key invariants. |

Other UI assumptions:
- **Venue coordinates are hand-curated** (the dataset has no coordinates) and the seven
  previously unverified entries were checked against OpenStreetMap / Wikimedia Commons /
  Wikipedia before shipping (see *Venue coordinates* below).
- Captions explain scope limits: the country filter does not affect the schedule or
  venues (the data has no country column there); AIN (Neutral) and EOR (Refugee) have no
  map position on the choropleth; the Gantt shows at most the first 400 sessions.
- Responsive CSS keeps all four tab labels visible and stacks wide charts on narrow
  windows; the app was checked at a 1280 px desktop window (~912 CSS px viewport).

## Data notes — the six key traps

Full details, join coverage and all 24 traps are in [`docs/data_notes.md`](docs/data_notes.md)
and [`docs/data_profile.txt`](docs/data_profile.txt).

- **T1 — zeros are "unknown".** `athletes.height` and `athletes.weight` use `0` for missing
  values (only ~46 % of athletes have a real height and ~3 % a real weight), so zeros are
  converted to `NaN` before any statistic and missing values show `n/a`, never `nan`.
- **T3 — source codes are IOC, not ISO-3.** Country codes in the CSVs are IOC codes
  (`GER`, `SUI`, `NED`, `CRO`, `BRN` = Bahrain, `BRU` = Brunei), so `IOC2ISO` maps them in
  one pass and keeps Bahrain (→ `BHR`) distinct from Brunei (→ `BRN`) on the choropleth.
- **T5 — team medals are repeated per athlete in `medallists.csv`.** That file has 2,315
  athlete×medal rows because a team medal appears once per team member, so every medal
  count and ranking uses `medals.csv` (1,044 rows, one per medal awarded).
- **T6 — `medals_total.csv` lacks one bronze for Indonesia.** It totals 1,043 while
  `medals.csv` totals 1,044: badminton player Tunjung's bronze has `medal_code = NaN` in
  `medals.csv` but is missing from `medals_total.csv`, so `medals.csv` is authoritative.
- **T9 — name order differs across files.** Names appear as `Remco EVENEPOEL` in one table
  and `EVENEPOEL Remco` in another, and 10 names are shared by different people, so joins
  are done on codes, the display name is `name_tv` (fallback `name`), and dropdown values
  are athlete codes.
- **T13 — `venues.csv` has no coordinates.** All 35 venues need the hand-curated
  coordinate table, including one venue (Teahupo'o, Tahiti) ~15,700 km from Paris, which
  is why the map has `paris` / `france` / `all` views.

## Filter semantics and counting rules

`filter_data(countries=None, sports=None, medals=None)` is the single filter function used
by every tab. Empty `countries` / `sports` means "no filter"; `medals=None` means all three.

| Filter | Applies to | Does NOT apply to |
|---|---|---|
| Country (NOC) — empty = all | athletes, medals, medallists | schedule, events, venues (they have no country column) |
| Sport — empty = all | athletes (any of their sports), medals, medallists, schedule, events, venues | — |
| Medal checkboxes | medals, medallists only (decision D3) | athletes, schedule, events, venues |
| All 3 medal checkboxes unchecked | medal tables become **empty** → charts show "No data" | other KPIs/charts |

- **Medals** = rows in `filtered.medals` (one row = one medal awarded; a team medal counts once).
- **Country ranking** sorts by Gold, then Silver, then Bronze (official Olympic order).
- **Athletes** = rows in `filtered.athletes` (11,113, alternates included per D2).
- **Countries** = distinct `country_code` in `filtered.athletes`.
- **Sports** = distinct values across the `sports` lists of `filtered.athletes`.
- **Events** = rows in `filtered.events` (329 medal events; reacts to the Sport filter only).

Regression values covered by tests: full data 11,113 / 206 / 45 / 1,044 / 329;
top 5 USA 126, CHN 91, JPN 45, AUS 53, FRA 64; `FRA` → 64 medals (16 gold), 601 athletes;
`FRA + USA + Swimming + Gold` → 75 athletes / 12 medals / 35 events; AIN 5 medals / 32 athletes;
EOR 1 / 37; Judo 60 / 15 / 378; `medals=[]` → 0 medals without error.

## Venue coordinates

`VENUE_COORDS` in `src/data/constants.py` covers all 35 venues. The plan marked seven
entries `# VERIFY`; each was checked against OpenStreetMap (Nominatim), Wikimedia
Commons/Wikidata or Wikipedia and corrected where needed:

| Venue | Updated coordinate (lat, lon) | Reference |
|---|---|---|
| Chateauroux Shooting Centre | 46.8164, 1.7589 | OSM – Centre National de Tir Sportif (old point ≈ 5.2 km off) |
| Elancourt Hill | 48.7885, 1.9682 | OSM |
| Le Bourget Sport Climbing Venue | 48.9425, 2.4296 | Wikimedia Commons / Wikidata Q117075098 |
| Marseille Marina | 43.2669, 5.3696 | OSM – Stade Nautique du Roucas Blanc |
| Saint-Quentin-en-Yvelines BMX Stadium | 48.7863, 2.0343 | Mapcarta / Wikipedia |
| Saint-Quentin-en-Yvelines Velodrome | 48.7880, 2.0350 | OSM |
| Vaires-sur-Marne Nautical Stadium | 48.8624, 2.6332 | midpoint of OSM Eaux Vives / Eaux Calmes |

Map views: **paris** = 25 venues in Île-de-France (zoom 9.2), **france** = 9 venues elsewhere
in France (zoom 4.8), **all** = all 35 including Teahupo'o, Tahiti (zoom 0.5). The map
centres on the bounding box of the selected venues (Plotly 7/MapLibre does not auto-centre
`scatter_map`). The Gantt shows non-cancelled sessions (Paris time), caps bars at 400, and
uses clean `Event - Phase` labels with wrapped y-axis ticks when a single sport is selected.

## Athlete photos

`src/tabs/photos.py` searches Wikidata (`wbsearchentities`, then `wbgetentities` for P18
image claims), prefers a candidate whose description mentions the athlete's country or
sport, and returns `None` when the name is ambiguous and no hint matches (a missing photo
is better than the wrong person). Results — URL or `null` — are cached in
`data/photo_cache.json` (gitignored; delete it to retry `None` entries). The request has a
5 s timeout per call and a descriptive `User-Agent`, and it never raises.

Tested on famous athletes: Duplantis (1.39 s), Ledecky (2.57 s), Peaty (2.28 s) returned
photo URLs; Marchand and Biles returned `None` after Wikimedia replied HTTP 429 (rate
limit on rapid automated requests). The Wikimedia API returns 429 when hammered, so a
`None` caused by throttling is cached and the avatar is shown; clearing the cache later
retries. Failures always fall back to the initials avatar.

## Differences from the plan

- **Versions:** pandas 3.1.2 was installed instead of the tested 3.0.6; all regression
  checks and 76 tests pass on the installed stack (Gradio 6.34.0, Plotly 7.2.0, NumPy 2.4.6).
- **Chart polish beyond the snippets:** top-10 bar category order is fixed so the best
  country renders at the top (Plotly 7 reversed the axis with `autorange="reversed"`);
  choropleth/bar/sunburst hovertemplates are explicit; the age violin title shrinks on
  narrow screens; Gantt labels use `Event - Phase` with wrapped ticks; venue map adds
  explicit `center`/`zoom` and hovertemplate; responsive CSS keeps all four tabs visible.
- **Extra captions:** one-line captions for country-filter scope, medal-filter scope,
  AIN/EOR choropleth exclusion, D2 alternates and the Gantt 400-row cap.
- **Seven venue coordinates corrected** (see above).
- **Git workflow:** the work was built in one pass on `main` rather than one branch per
  tab; Step 1 is committed as a single commit. No remote push was made.
- **Photos:** documented as best effort with observed HTTP 429 throttling behaviour.

## Credits and inspirations

Dataset: **Paris 2024 Olympic Summer Games** by Petro (piterfm) on Kaggle —
<https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games>.

Public projects / references studied for ideas only (no code copied):
- <https://github.com/Inesaini/olympics-dashboard> and <https://github.com/S4afou/olympics-dashboard> — page split, global filters, venue geocoding.
- <https://github.com/laponjade/Paris_2024_Olympic_Games_Dashboard_Challenge_V1> — venue table, profile card, age violin.
- <https://github.com/yasser392/Paris-2024-Olympic-Games-Dashboard> — cleaning utilities, age reference date, continent mapping.
- <https://github.com/mishra-krishna/Olympics-2024-analysis> — Streamlit packaging ideas.
- <https://github.com/chris-ellis-personal/2024-Paris-Olympics-Dashboard> — athlete-code joins, Wikidata photo lookup with cache.
- <https://github.com/Iman-Lebnagria/MedalMind> — folder-layout idea only (Gradio + W&B for later steps).
- <https://github.com/kartikpradyumna92/paris2024-olympics-analysis> and <https://medium.com/@soumavadey/2024-summer-olympics-a-deep-dive-into-the-data-ff01c66152c8> — EDA storytelling angles.
- <https://github.com/arifakram807/Paris-2024-Olympic-Summer-Games-Dashboard-> — visual layout ideas.

Official documentation:
- Gradio: <https://www.gradio.app/docs> · Gradio 6 migration guide: <https://www.gradio.app/guides/gradio-6-migration-guide> · `gr.on`: <https://www.gradio.app/docs/gradio/on>
- Plotly MapLibre migration: <https://plotly.com/python/mapbox-to-maplibre/> · Plotly 7 changes: <https://plotly.com/python/v7-migration/>
- Olympics Paris 2024: <https://olympics.com/en/paris-2024/> · Wikipedia: <https://en.wikipedia.org/wiki/2024_Summer_Olympics>

### Own research (section 16.3)

- **Kaggle dataset page** (<https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games>):
  the file listing still shows the same core CSVs plus a `results/` directory and
  `schedules_preliminary.csv` (≈15 MB total). Step 1 does not depend on `results/`;
  a possible future idea is event-level result tables (times/scores) for richer analysis.
- **Wikimedia API rate limits** (<https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits>):
  as of 2026 the API enforces per-minute limits and returns HTTP 429 with `Retry-After`;
  best practice is ≤3 concurrent requests and a descriptive User-Agent. This matches the
  429s observed during photo testing. **Proposal for later:** honour `Retry-After` with a
  small back-off and do not cache throttled replies as permanent `None` (currently kept
  simple per the plan's cache-null design).
- **Sunburst vs treemap** (<https://plotly.com/blog/treemap-chart-guide/>,
  <https://plotset.com/blog/treemap-vs-sunburst-which-hierarchy-chart-to-use>): sunbursts
  read well for 3–4 levels and show hierarchy shape; treemaps use pixels better for very
  wide leaves. With `maxdepth=3` the 589-slice sunburst is usable but dense; a treemap is
  a candidate alternative worth offering as a toggle, not a replacement.
- **Gradio filter pattern** (<https://www.gradio.app/guides/blocks-and-event-listeners>,
  <https://www.gradio.app/docs/gradio/on>): `gr.on(triggers, fn, inputs, outputs)` was
  confirmed as the intended way to fan multiple filter events into every tab; the
  implementation follows it.
- **Venue coordinates** (<https://www.openstreetmap.org>, <https://commons.wikimedia.org>):
  Nominatim and Wikimedia/Wikidata were used to verify the seven flagged venues; no
  contradictions with other facts in the plan were found.
- **Photo coverage:** Olympedia was considered as an alternative photo source but does
  not expose a free, hotlink-friendly image API; Wikidata P18 remains the best option
  within the "free and legal to hotlink" constraint.
