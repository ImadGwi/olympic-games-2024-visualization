# Data discovery notes — Paris 2024 Kaggle dataset

Source: <https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games>.
Snapshot in `./data` was verified on 2026-12-19 with `scripts/check_data.py` and
`scripts/profile_data.py` (full output in `docs/data_profile.txt`).

## 1. Files and shapes

| File | Rows × Cols | One row = | Key check |
|---|---|---|---|
| `athletes.csv` | 11,113 × 36 | one athlete | `code` unique (11,113), no nulls |
| `medals.csv` | 1,044 × 13 | one medal awarded (team = 1 row) | no single-row key; `medal_code` is mostly null/non-unique |
| `medallists.csv` | 2,315 × 21 | one athlete × one medal | `code_athlete` joins `athletes.code` |
| `medals_total.csv` | 92 × 7 | one country | `country_code` unique |
| `events.csv` | 329 × 5 | one medal event (329 rows, 288 distinct event labels, 45 sports) | `tag` = sport |
| `schedules.csv` | 3,895 × 16 | one scheduled session | no natural unique key |
| `venues.csv` | 35 × 6 | one venue | `venue` unique, no coordinates |
| `nocs.csv` | 224 × 5 | one NOC (includes historic NOCs) | `code` unique |
| `coaches.csv` | 974 × 12 | one coach | `code` unique |
| `teams.csv` | 1,698 × 16 | one team entry | `code` unique |

Other files (`schedules_preliminary.csv`, `technical_officials.csv`, `torch_route.csv`,
`results/*.csv`) are present and intentionally not used by Step 1.

## 2. Nulls, zeros and dtypes

- `athletes.height`: 6,032 zeros + 3 nulls; `athletes.weight`: 10,792 zeros + 5 nulls.
  Zero means "unknown" and is replaced by NaN before any statistics. After cleaning:
  height observed for ~46% of athletes, weight for only ~3% (about 320 values).
- `athletes.coach`: 2,891 nulls; 1,608 rows contain `<br>` markup.
- `athletes.birth_date` parses cleanly as dates. Ages at the reference date 2024-07-26
  range from 11 to 69 (real: skateboarders and equestrian riders).
- `athletes.function`: Athlete 10,924; Alternate Athlete 189.
- `athletes.gender`: Male 5,658, Female 5,455. `medals.gender` and `schedules.gender`
  use M/W/X/O (and schedules has 2 nulls), so they are never mixed with athlete gender.
- `schedules`: status FINISHED 3,824, CANCELLED 70, SCHEDULED 1. 19 days
  (2024-07-24 → 2024-08-11). `end_date` has 2 nulls; 17 sessions have zero or negative
  duration before fixing; all start timestamps carry `+02:00`.
- `events`: no nulls; `event_medal` in schedules is 0 (3,398), 1 (329), 3 (168).
- `venues`: no coordinates; `date_start`/`date_end` has 1 null each.
- `medals.medal_code` has 1 null (the extra Indonesian bronze noted below).

## 3. Stringified list columns

`athletes.disciplines`, `athletes.events` (and `events`/`sports`/`athletes` in the other
files) hold Python-list strings. Three athlete rows (`code` 1972077, 1899865, 1924402)
have **unquoted** lists such as `[Athletics]` and `[4 x 400m Relay Mixed]`, which break
raw `ast.literal_eval`; `parse_list()` falls back to bracket/comma splitting.
32 athletes list more than one discipline (e.g. Cycling Road + Triathlon), so the sport
filter must test membership in the whole list, while a primary `sport = sports[0]` is
used for grouping.

## 4. Small categoricals

- `athletes.function`: Athlete / Alternate Athlete (see above).
- `athletes.current`: True 11,110; False 3.
- `medals.medal_type`: Gold Medal 329, Silver Medal 330, Bronze Medal 385 → 1,044 total.
- `nocs.note`: P 206, H 15, NP 3. 18 historic NOCs are not among the 206 athlete NOCs.
- `medals_total`: 28 countries with 0 gold, 26 with 0 silver, 14 with 0 bronze.
- `venues.sports`: one trailing-space value `['Cycling Track ']`; stripped when parsed.

## 5. Join keys and coverage

- `medallists.code_athlete` ⊆ `athletes.code` (difference is empty: every medallist is
  found among athletes).
- `athletes.country_code` ⊆ `nocs.code` (all 206 athlete NOCs are known; 206 + 18 historic = 224).
- `medals` and `medallists` use the same discipline/sport names as `events` (no mismatches).
- `medals.code` is an athlete code for individual events but a team code such as
  `DIVW3MTEAM2-CHN01` for team events; joining `medals` to `athletes` fails for teams.
- `schedules.venue` has 17 spellings that differ from `venues.venue` (`Roland-Garros Stadium`
  vs `Stade Roland-Garros`, `La Concorde 1..4`, `South Paris Arena 1/4/6`, etc.). After
  applying the 17 aliases, every scheduled venue matches a `venues.csv` row. `Hôtel de Ville`
  is in `venues.csv` but never appears in `schedules.csv`.
- `medals_total.csv` vs `medals.csv`: all 92 countries match except **Indonesia (INA)**,
  which has 1 extra bronze in `medals.csv` (badminton, Tunjung; her medals row has
  `medal_code = NaN`). `medals_total` totals 1,043 vs 1,044 in `medals.csv`.

## 6. Traps confirmed in this snapshot

- **T1**: height/weight zeros = unknown (see §2).
- **T2**: 3 unquoted list rows in `athletes.disciplines`/`events` (see §3).
- **T3 / T3b**: source CSVs use IOC codes, not ISO-3; the mapping table in
  `constants.py` is applied in a single `.map` pass so `BRN` (Bahrain → BHR) never
  collides with `BRU` (Brunei → BRN).
- **T4**: AIN, EOR, TLS, KOS need continent overrides; no athlete may end up as "Unknown".
- **T5**: `medallists.csv` has 2,315 rows because a team medal is repeated per athlete;
  medal totals must come from `medals.csv` (1,044).
- **T6**: `medals_total.csv` is short by 1 bronze (Indonesia, INA) — reference only.
- **T7**: `medal_type` is `"Gold Medal"`, etc.; strip `" Medal"`.
- **T8**: gender vocabularies differ between people tables and medal/schedule tables.
- **T9/T10**: names are ordered differently across files (`Remco EVENEPOEL` vs
  `EVENEPOEL Remco`), and 10 athlete names are shared by different people; join on
  codes, display `display_name` (`name_tv` fallback `name`), and use `code` as the
  dropdown value.
- **T11**: do not join `medals` to `athletes` (team codes).
- **T12**: 17 venue-name aliases + `.strip()` + trailing space in a `sports` list.
- **T13**: `venues.csv` has no coordinates; all 35 venues need the hand-curated
  coordinate table, including Tahiti (~15,700 km from Paris).
- **T14**: schedules have 2 missing ends and 17 zero/negative durations; cap Gantt bars.
- **T15**: 32 multi-sport athletes; `sports` membership filtering, `sport = sports[0]`.
- **T16/T17**: 11,113 athletes must not be sent as dropdown choices; coach text needs
  HTML escaping (1,608 rows contain `<br>`).
- **T24**: ages 11–69 at 2024-07-26 are genuine.

## 7. Venue coordinate verification

`VENUE_COORDS` in `src/data/constants.py` was hand-curated because the dataset provides
no coordinates. Coordinates marked `# VERIFY` were checked against OpenStreetMap /
Wikipedia coordinates before shipping; see `README.md` → Assumptions. The map-area
split is 25 venues in Île-de-France (`paris`), 9 elsewhere in France (`france`), and
1 in Tahiti (`tahiti`).
