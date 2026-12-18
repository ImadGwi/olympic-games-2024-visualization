# Paris 2024 Olympic Summer Games — Dataset Schema

Canonical, machine-readable description of all **58 CSV files** in the Paris 2024 Olympic Summer Games dataset: 13 core files in `data/` and 45 sport result files in `data/results/`.

**Source:** [Paris 2024 Olympic Summer Games — Kaggle](https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games?resource=download)  
**Creator:** Petro Ivaniuk (Kaggle: piterfm)  
**Source version:** dataset version 27 (last updated 2024-08-27)  
**License:** CC BY-NC-SA 4.0  
**Generated:** 2026-12-18 (deterministic build from the local `data/` snapshot)

> Companion files: `schema.json` (canonical full schema, including low-cardinality values inside each object), `schema.md` (this document), and `schema.html` (self-contained interactive ER diagram + inspector, opens offline). Rebuild with `python schema/build_schema.py`.

## Dataset at a glance

| Property | Value |
|---|---|
| Dataset | Paris 2024 Olympic Summer Games |
| Source URL | <https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games?resource=download> |
| Creator | Petro Ivaniuk (Kaggle: piterfm) |
| Source version | 27 (last updated 2024-08-27) |
| License | CC BY-NC-SA 4.0 |
| Local root | `data/` |
| CSV objects | 58 (13 core + 45 results) |
| Total rows | 46,427 |
| Total columns / attributes | 1,097 |
| Declared primary keys | 9 objects |
| Foreign-key entries | 306 (294 verified, 12 partial, 0 invalid) |
| Attributes with low-cardinality value list | 541 (≤ 12 distinct non-null values) |

## How to read this schema

Every CSV file is represented as one JSON object. The object name is the file path relative to `data/` with forward slashes (e.g. `athletes.csv`, `results/Swimming.csv`); attribute names are the exact CSV column headers, including spaces and source misspellings such as `Gold Medal` and `discription_other`.

- **object_key**: Path of the CSV file relative to data/, with forward slashes and including the .csv extension (e.g. 'athletes.csv', 'results/Swimming.csv'). This is the exact file name and the object name.
- **attribute_key**: Exact CSV column header, including spaces and source typos (e.g. 'Gold Medal', 'discription_other'). No renaming is applied.
- **value**: One real sample value (mock/illustrative only) converted to the logical JSON type, so a reader can see the shape of the value. It is NOT a constraint, default or complete domain. For array attributes a parsed list is shown; csv_storage explains how the raw CSV cell encodes it.
- **nullable**: True when at least one row has an empty/null cell.
- **distinct_count**: Number of distinct non-null values in the file snapshot (nulls excluded).
- **unique**: True when every non-null value is distinct and at least one non-null value exists (so an attribute can be unique and still nullable).
- **key_role**: primary_key / primary_key_component / foreign_key / foreign_key_component. FKs are also listed in the object's foreign_keys array.
- **column_groups**: Attributes in the same file that describe the same entity/concept (alternate identifiers or representations, e.g. code|name|long_name). The key is the pipe-joined column list; the value is a pipe-joined example row preserving that order. column_group_descriptions explains each group.
- **low_cardinality_values**: Attributes with at most 12 distinct non-null values. In schema.md these values are printed in a table below the object's JSON block; in schema.json they are stored inside the object under low_cardinality_values.
- **foreign_key_status**
  - **verified**: Every non-null source value matched the referenced key (100%).
  - **partial**: Some source values did not match the referenced key; exact counts and examples are recorded in integrity/unmatched_examples.
  - **invalid**: No source value matched (not expected for these files).
- **foreign_key_integrity**: Counts are computed from the actual CSV snapshot. Unit is distinct_values for scalar keys, rows for composite keys, or distinct_list_elements for list-valued keys.
- **kind**: foreign_key = declarative FK/lookup relationship; lookup = parent key is a non-unique lookup column (e.g. results.venue -> schedules.venue). Composite keys list multiple columns in matching order.
- **types**
  - **string**: Text, code, name, date/time as stored in CSV or identifier; see format.
  - **integer**: Whole number (JSON integer).
  - **number**: Numeric value that may have decimals (JSON number).
  - **boolean**: true/false.
  - **array**: String-encoded list in CSV; the logical value is a JSON array of strings. CSV storage is a Python-list literal with single/double quotes, NOT JSON; parse with ast.literal_eval or a tolerant parser.

### Per-attribute metadata

| Field | Meaning |
|---|---|
| `position` | 1-based column position in the CSV. |
| `type` | Logical JSON type: `string`, `integer`, `number`, `boolean` or `array`. |
| `format` | Optional semantic format hint (e.g. `iso-datetime-offset`, `code`, `enum`, `numeric-result`, `polymorphic-id`). |
| `unit` | Optional unit for measurements (`cm`, `kg`). |
| `nullable` / `null_count` | Whether any cell is null, and the number of null/empty cells. |
| `distinct_count` | Count of distinct non-null values in the CSV snapshot. |
| `unique` | `true` when non-null values are all distinct (a unique nullable column is still flagged `nullable`). |
| `key_role` | `primary_key`, `primary_key_component`, `foreign_key`, `foreign_key_component` or `null`. |
| `complex` | Marks attributes that need special handling (composite keys, list literals, polymorphic IDs, sentinel values, mixed semantics). |
| `items` / `csv_storage` | For `array` attributes: element type and how the value is encoded in the CSV cell (Python-list literal, not JSON). |
| `value` | One real sample value converted to the logical type (illustration only — not a default, constraint or full domain). |
| `description` | Semantics, join behaviour and caveats. |

### Low-cardinality attributes

Attributes with **≤ 12 distinct non-null values** have all their distinct values listed: in `schema.json` under the object's `low_cardinality_values`, and in this document in a table directly below the object's JSON block. Values are sorted (numerically for numbers, lexically otherwise). Nulls are not listed as a value; see `null_count`.

### Column groups

`column_groups` maps a pipe-joined list of columns (`col_a|col_b|...`) that describe the same concept or alternate identifiers to a real sample row's pipe-joined values in the same order. `column_group_descriptions` explains each group. Group values are illustrative samples, not constraints.

### Foreign-key representation

Each entry in an object's `foreign_keys` array contains:

- `id` — stable identifier, `source:cols->target:cols` (a `#n` suffix disambiguates conditional polymorphic edges).
- `columns` / `references.{object, columns}` — source column(s) and referenced object/column(s), matched in order for composite keys.
- `relationship` — `many_to_one` or, for list-valued columns, `many_to_many_elements`.
- `kind` — `foreign_key` (declared FK, possibly composite) or `lookup` (the referenced column is a non-unique lookup).
- `condition` — optional predicate selecting which source rows the relationship applies to (polymorphic participants or medallists).
- `list_valued` — `true` when the source cell is a list literal whose elements are checked individually.
- `status` — `verified` (every non-null source value matched), `partial` (some did not match), or `invalid` (none matched; not present in this snapshot).
- `integrity` — `{unit, matched, total, unmatched, null_rows}` computed from the CSV snapshot. `unit` is `distinct_values` for scalar keys, `rows` for composite keys (not every row is distinct, so `matched/total` are rows), or `distinct_list_elements` for list-valued keys.
- `unmatched_examples` — up to 10 source values that did not resolve (present only when `partial`).
- `description` — human explanation including any known exception.

Edges point from the referencing (child) object to the referenced (parent) object. A partial FK is a real, useful relationship that has documented exceptions (sub-venues, federation codes, missing athletes); use a LEFT JOIN.

## Type system

| Type | Meaning | Notes |
|---|---|---|
| `string` | Text, code, name, date, datetime, URL, slug or identifier. | format adds iso-date, iso-datetime, iso-datetime-offset, code, slug, uri, relative-url, enum, free-text, numeric-id. |
| `integer` | Whole number | Counts, positions, numeric surrogate IDs, ranks. |
| `number` | Integer or decimal number | Heights, weights, measurements, results; nullability may have forced float storage in CSV. |
| `boolean` | true / false | Flags such as current, estimated, is_medallist. |
| `array` | JSON array of strings (logical); stored in CSV as a Python-list literal string | Near/within group from ast.literal_eval; 3 malformed cells in athletes.csv need tolerant parsing. |

## Glossary of coded values

### `event_type`

Event-format classification used by medals.csv, medallists.csv and schedules.csv. The H prefix denotes a head-to-head format (inferred from the distribution of sports; the exact codes are source values). It also determines whether medals.code points to an athlete or a team.

| Code | Meaning |
|---|---|
| `ATH` | Individual athlete event, non-head-to-head (e.g. athletics, swimming). medals.code -> athletes.code. |
| `HATH` | Head-to-head individual event (e.g. fencing, judo, tennis, boxing). medals.code -> athletes.code. |
| `TEAM` | Team event, non-head-to-head (e.g. relay, rowing, artistic gymnastics team). medals.code -> teams.code. |
| `HTEAM` | Head-to-head team event (e.g. football, basketball, hockey, volleyball). medals.code -> teams.code. |
| `COUP` | Couple/pair event, non-head-to-head (e.g. artistic swimming duet, canoe double). medals.code -> teams.code. |
| `HCOUP` | Head-to-head couple/pair event (e.g. badminton/table tennis/tennis doubles, beach volleyball pairs). medals.code -> teams.code. |

### `gender_codes`

Compact codes used in most results/schedule/medal tables; athletes.csv spells gender out as Male/Female.

| Code | Meaning |
|---|---|
| `M` | Men |
| `W` | Women |
| `X` | Mixed |
| `O` | Open (e.g. equestrian) |

### `nocs_note`

Status flag in nocs.csv (`note`), inferred from the code set and counts.

| Code | Meaning |
|---|---|
| `P` | Participating NOC in Paris 2024 (206 rows) |
| `H` | Historical / non-current code kept for reference (15 rows) |
| `NP` | Not participating in Paris 2024 (3 rows: BLR, IOA, RUS) |

### `result_type`

Tells how to parse the `result` column. Prefixes IRM_/RM mean the row carries an invalid/no-mark code instead of a normal mark.

| Code | Meaning |
|---|---|
| `TIME` | Duration string (e.g. '1:50:52.7' or '36:12.16') |
| `POINTS` | Numeric points |
| `SCORE` | Score (numeric or text) |
| `DISTANCE` | Distance value |
| `STROKES` | Golf strokes |
| `SETS` | Sets/games score |
| `WEIGHT` | Weight lifted |
| `PERCENT` | Percentage score |
| `FAULT` | Fault count/points |
| `RANK` | Ranking-only result |
| `NO_SCORE` | No valid score |
| `RM` | Result marker / no valid mark |
| `IRM` | Invalid Result Marker |
| `IRM_POINTS` | Invalid marker instead of points |
| `IRM_TIME` | Invalid marker instead of time |
| `IRM_RANK` | Invalid marker instead of rank |

### `result_WLT`

Match outcome in head-to-head/team sports.

| Code | Meaning |
|---|---|
| `W` | Win |
| `L` | Loss |
| `T` | Tie/draw |

### `result_IRM_examples`

Invalid Result Marker codes appearing across results/*.csv. Meaning can be sport-specific; the code is the authoritative value. Common examples:

| Code | Meaning |
|---|---|
| `DNF` | Did not finish |
| `DNS` | Did not start |
| `DSQ` | Disqualified |
| `DQ` | Disqualified |
| `DQB` | Disqualified (sport-specific reason) |
| `RET` | Retired |
| `WD` | Withdrawn |
| `WDR` | Withdrawn |
| `LAP` | Lapped/overtaken |
| `EL` | Eliminated |
| `RT` | Retired (equestrian context) |
| `W/O` | Walkover |
| `FS` | False start |
| `Fall` | Fall (sport climbing) |
| `NO_SCORE` | No score |
| `BFD` | Black-flag disqualification (sailing) |
| `UFD` | U-flag disqualification (sailing) |
| `OCS` | On course side (sailing start) |
| `DNC` | Did not compete |
| `SCP` | Scoring penalty (sailing) |
| `RDG` | Redress (sailing) |
| `NSC` | Not scored (sailing) |
| `DPI` | Disqualification points (sailing) |
| `OVL` | Overtaking penalty (athletics) |
| `REL` | Relegated (cycling) |
| `BUW` | Boat underweight (rowing) |
| `INJ` | Injury |

### `schedules_status`

Status of a scheduled session in schedules.csv.

| Code | Meaning |
|---|---|
| `FINISHED` | Completed |
| `CANCELLED` | Cancelled |
| `SCHEDULED` | Still scheduled in the snapshot |

### `qualification_mark`

Qualification/advancement marker within a stage; codes are sport-specific and not a controlled vocabulary. Values used in a given result file are listed in that file's low-cardinality values table.

_No global table; per-file distinct values are listed with each result object below._

## Data-quality notes

- Composite event keys: events.csv has 329 rows but only 288 distinct event labels; use (sport_code, event) / (discipline, event), never event alone.
- No event_code in events.csv: result files use event_code/stage_code as opaque source codes with no dictionary; join results via (discipline_code, event_name) -> events.(sport_code, event).
- results.venue: 100% of venue labels in result files exist in schedules.csv.venue, but direct matching to the 35 canonical venues in venues.csv is partial (sub-venues and naming variants are missing).
- schedules.csv: 2 ceremony rows (discipline_code=CER) have no events.csv row and null event/venue fields; 8 Artistic Gymnastics qualification rows use 'Men'/'Women' event labels that do not form valid (discipline_code,event) pairs.
- teams.athletes_codes and teams.coaches_codes are soft FKs: 479 of 6,534 distinct athlete codes and 505 of 1,002 distinct coach codes are absent from athletes.csv/coaches.csv respectively.
- athletes.height and athletes.weight use 0.0 as a missing sentinel (6,032 and 10,792 zeros); convert 0 to null before analysis.
- athletes.disciplines/events are Python-list strings; 3 non-current rows contain malformed bracket text. athletes.events also contains 'Relay Only Athlete', absent from events.csv.
- medals.code is polymorphic: branch on event_type (ATH/HATH -> athletes.code; TEAM/HTEAM/COUP/HCOUP -> teams.code).
- medallists.csv contains 47 rows with is_medallist=False (team squad members); filter is_medallist=true for official medallist counts. medallists is athlete-level; medals is competitor-level.
- technical_officials.organisation_code includes 14 federation codes not in nocs.csv (93/107 match).
- Data are stored with source encoding artifacts (e.g. 'Trocad�ro', 'Ch�teau de Versailles', 'Chateauroux'); names are preserved verbatim in attributes and values.

## Object index

### Core files (`data/`)

| Object | Rows | Cols | Primary key | Low-card attrs | FK entries (verified / partial) |
|---|---:|---:|---|---:|---|
| [nocs.csv](#obj-nocs-csv) | 224 | 5 | `code` | 1 | 0 |
| [events.csv](#obj-events-csv) | 329 | 5 | `sport_code`, `event` | 0 | 0 |
| [venues.csv](#obj-venues-csv) | 35 | 6 | `venue` | 0 | 1 (0 / 1) |
| [athletes.csv](#obj-athletes-csv) | 11,113 | 36 | `code` | 3 | 3 (3 / 0) |
| [coaches.csv](#obj-coaches-csv) | 974 | 12 | `code` | 6 | 2 (2 / 0) |
| [technical_officials.csv](#obj-technical-officials-csv) | 1,021 | 11 | `code` | 3 | 2 (1 / 1) |
| [teams.csv](#obj-teams-csv) | 1,698 | 16 | `code` | 3 | 6 (4 / 2) |
| [schedules.csv](#obj-schedules-csv) | 3,895 | 16 | none | 4 | 3 (0 / 3) |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | 2,298 | 18 | none | 6 | 9 (8 / 1) |
| [torch_route.csv](#obj-torch-route-csv) | 73 | 7 | `tag` | 0 | 0 |
| [medallists.csv](#obj-medallists-csv) | 2,315 | 21 | none | 6 | 6 (6 / 0) |
| [medals.csv](#obj-medals-csv) | 1,044 | 13 | none | 4 | 5 (5 / 0) |
| [medals_total.csv](#obj-medals-total-csv) | 92 | 7 | `country_code` | 0 | 1 (1 / 0) |

### Sport result files (`data/results/`)

| Object | Rows | Cols | Primary key | Low-card attrs | FK entries (verified / partial) |
|---|---:|---:|---|---:|---|
| [results/3x3 Basketball.csv](#obj-results-3x3-basketball-csv) | 136 | 19 | none | 12 | 5 (5 / 0) |
| [results/Archery.csv](#obj-results-archery-csv) | 515 | 22 | none | 11 | 7 (7 / 0) |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | 247 | 21 | none | 7 | 7 (7 / 0) |
| [results/Artistic Swimming.csv](#obj-results-artistic-swimming-csv) | 93 | 21 | none | 13 | 6 (6 / 0) |
| [results/Athletics.csv](#obj-results-athletics-csv) | 3,339 | 23 | none | 8 | 7 (7 / 0) |
| [results/Badminton.csv](#obj-results-badminton-csv) | 404 | 19 | none | 11 | 6 (6 / 0) |
| [results/Basketball.csv](#obj-results-basketball-csv) | 104 | 19 | none | 11 | 6 (6 / 0) |
| [results/Beach Volleyball.csv](#obj-results-beach-volleyball-csv) | 216 | 20 | none | 13 | 6 (6 / 0) |
| [results/Boxing.csv](#obj-results-boxing-csv) | 470 | 18 | none | 9 | 6 (5 / 1) |
| [results/Breaking.csv](#obj-results-breaking-csv) | 130 | 20 | none | 12 | 5 (5 / 0) |
| [results/Canoe Slalom.csv](#obj-results-canoe-slalom-csv) | 613 | 23 | none | 10 | 5 (5 / 0) |
| [results/Canoe Sprint.csv](#obj-results-canoe-sprint-csv) | 642 | 23 | none | 12 | 6 (6 / 0) |
| [results/Cycling BMX Freestyle.csv](#obj-results-cycling-bmx-freestyle-csv) | 42 | 20 | none | 15 | 5 (5 / 0) |
| [results/Cycling BMX Racing.csv](#obj-results-cycling-bmx-racing-csv) | 272 | 23 | none | 12 | 5 (5 / 0) |
| [results/Cycling Mountain Bike.csv](#obj-results-cycling-mountain-bike-csv) | 72 | 22 | none | 14 | 6 (5 / 1) |
| [results/Cycling Road.csv](#obj-results-cycling-road-csv) | 251 | 21 | none | 13 | 6 (5 / 1) |
| [results/Cycling Track.csv](#obj-results-cycling-track-csv) | 788 | 23 | none | 10 | 6 (6 / 0) |
| [results/Diving.csv](#obj-results-diving-csv) | 260 | 21 | none | 10 | 7 (7 / 0) |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | 564 | 22 | none | 10 | 7 (7 / 0) |
| [results/Fencing.csv](#obj-results-fencing-csv) | 568 | 19 | none | 10 | 7 (7 / 0) |
| [results/Football.csv](#obj-results-football-csv) | 116 | 19 | none | 12 | 6 (6 / 0) |
| [results/Golf.csv](#obj-results-golf-csv) | 599 | 20 | none | 13 | 5 (5 / 0) |
| [results/Handball.csv](#obj-results-handball-csv) | 152 | 19 | none | 12 | 6 (5 / 1) |
| [results/Hockey.csv](#obj-results-hockey-csv) | 152 | 19 | none | 13 | 6 (6 / 0) |
| [results/Judo.csv](#obj-results-judo-csv) | 884 | 19 | none | 10 | 6 (6 / 0) |
| [results/Marathon Swimming.csv](#obj-results-marathon-swimming-csv) | 55 | 22 | none | 13 | 6 (6 / 0) |
| [results/Modern Pentathlon.csv](#obj-results-modern-pentathlon-csv) | 540 | 22 | none | 10 | 6 (6 / 0) |
| [results/Rhythmic Gymnastics.csv](#obj-results-rhythmic-gymnastics-csv) | 198 | 20 | none | 11 | 6 (6 / 0) |
| [results/Rowing.csv](#obj-results-rowing-csv) | 629 | 22 | none | 10 | 6 (6 / 0) |
| [results/Rugby Sevens.csv](#obj-results-rugby-sevens-csv) | 136 | 19 | none | 10 | 6 (6 / 0) |
| [results/Sailing.csv](#obj-results-sailing-csv) | 2,879 | 20 | none | 10 | 7 (7 / 0) |
| [results/Shooting.csv](#obj-results-shooting-csv) | 781 | 22 | none | 9 | 6 (6 / 0) |
| [results/Skateboarding.csv](#obj-results-skateboarding-csv) | 120 | 20 | none | 14 | 5 (5 / 0) |
| [results/Sport Climbing.csv](#obj-results-sport-climbing-csv) | 216 | 23 | none | 11 | 5 (5 / 0) |
| [results/Surfing.csv](#obj-results-surfing-csv) | 144 | 21 | none | 11 | 6 (6 / 0) |
| [results/Swimming.csv](#obj-results-swimming-csv) | 1,654 | 21 | none | 9 | 7 (7 / 0) |
| [results/Table Tennis.csv](#obj-results-table-tennis-csv) | 364 | 18 | none | 10 | 6 (6 / 0) |
| [results/Taekwondo.csv](#obj-results-taekwondo-csv) | 316 | 20 | none | 12 | 6 (6 / 0) |
| [results/Tennis.csv](#obj-results-tennis-csv) | 416 | 19 | none | 12 | 6 (6 / 0) |
| [results/Trampoline Gymnastics.csv](#obj-results-trampoline-gymnastics-csv) | 52 | 21 | none | 13 | 6 (6 / 0) |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | 125 | 22 | none | 13 | 7 (7 / 0) |
| [results/Volleyball.csv](#obj-results-volleyball-csv) | 104 | 19 | none | 12 | 5 (5 / 0) |
| [results/Water Polo.csv](#obj-results-water-polo-csv) | 148 | 19 | none | 11 | 6 (6 / 0) |
| [results/Weightlifting.csv](#obj-results-weightlifting-csv) | 122 | 21 | none | 14 | 5 (5 / 0) |
| [results/Wrestling.csv](#obj-results-wrestling-csv) | 688 | 18 | none | 7 | 5 (5 / 0) |

## Objects

<a id="obj-nocs-csv"></a>

### `nocs.csv`

National Olympic Committees (NOCs) and related team codes. One row per code. It contains the 206 participating delegations plus historical (H) and non-participating (NP) codes, so it is the master lookup for every country/NOC code in the dataset. Use `code`, never the display name, for joins.

**Domain:** core · **Rows:** 224 · **Attributes:** 5 · **Primary key:** `code` · **Foreign keys:** 0

```json
{
  "file": "nocs.csv",
  "domain": "core",
  "description": "National Olympic Committees (NOCs) and related team codes. One row per code. It contains the 206 participating delegations plus historical (H) and non-participating (NP) codes, so it is the master lookup for every country/NOC code in the dataset. Use `code`, never the display name, for joins.",
  "row_count": 224,
  "primary_key": [
    "code"
  ],
  "attributes": {
    "code": {
      "position": 1,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 224,
      "unique": true,
      "key_role": "primary_key",
      "value": "AFG",
      "description": "National Olympic Committee code (3-letter IOC/NOC code; a few historical codes are longer, e.g. BOC, EUN, OAR, ROC). Primary key and join key for all country/NOC codes."
    },
    "country": {
      "position": 2,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 223,
      "unique": false,
      "key_role": null,
      "value": "Afghanistan",
      "description": "Short display name of the NOC/team. Not unique (COR and KOR both use 'Korea')."
    },
    "country_long": {
      "position": 3,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 223,
      "unique": false,
      "key_role": null,
      "value": "Afghanistan",
      "description": "Long display name of the NOC/team. Not unique (EOR and ROT both use 'Refugee Olympic Team')."
    },
    "tag": {
      "position": 4,
      "type": "string",
      "format": "slug",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 223,
      "unique": false,
      "key_role": null,
      "value": "afghanistan",
      "description": "URL-friendly slug derived from the country name (e.g. 'algeria'). Not unique: COR and KOR share 'korea'; not a join key."
    },
    "note": {
      "position": 5,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "P",
      "description": "Status of the code: P = participating NOC in Paris 2024 (206 rows), H = historical/defunct code included for reference (15 rows), NP = not participating in Paris 2024 (3 rows: BLR, IOA, RUS). Meaning inferred from the code set and row counts."
    }
  },
  "column_groups": {
    "code|country|country_long|tag": "AIN|AIN|AIN|ain"
  },
  "column_group_descriptions": {
    "code|country|country_long|tag": "Four identifiers for the same NOC: code, short name, long name and URL slug."
  },
  "foreign_keys": [],
  "notes": [
    "224 rows: 206 P (participating), 15 H (historical), 3 NP (not participating). Not every row appears in Paris 2024 fact tables.",
    "Display names are not unique: `country` repeats for COR/KOR and `country_long` repeats for EOR/ROT. Join on `code` only."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `note` | string | 3 | `H`, `NP`, `P` |

**Notes**

- 224 rows: 206 P (participating), 15 H (historical), 3 NP (not participating). Not every row appears in Paris 2024 fact tables.
- Display names are not unique: `country` repeats for COR/KOR and `country_long` repeats for EOR/ROT. Join on `code` only.

<a id="obj-events-csv"></a>

### `events.csv`

Event dictionary. Each row is one (sport/discipline, event) pair, so the same generic event label (e.g. 'Men', 'Men's Team') can appear under several sports. The primary key is the composite (`sport_code`, `event`). The table also carries a repeated sport lookup (45 sports) on every row; there is no `event_code` and no separate sport table in this dataset.

**Domain:** core · **Rows:** 329 · **Attributes:** 5 · **Primary key:** `sport_code` + `event` · **Foreign keys:** 0

```json
{
  "file": "events.csv",
  "domain": "core",
  "description": "Event dictionary. Each row is one (sport/discipline, event) pair, so the same generic event label (e.g. 'Men', 'Men's Team') can appear under several sports. The primary key is the composite (`sport_code`, `event`). The table also carries a repeated sport lookup (45 sports) on every row; there is no `event_code` and no separate sport table in this dataset.",
  "row_count": 329,
  "primary_key": [
    "sport_code",
    "event"
  ],
  "attributes": {
    "event": {
      "position": 1,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 288,
      "unique": false,
      "key_role": "primary_key_component",
      "complex": true,
      "value": "Men's Individual",
      "description": "Event name within a sport/discipline (e.g. \"Men's Individual\", \"Mixed Team\"). Not globally unique; it is unique only together with `sport_code`/`sport`. Composite primary-key component."
    },
    "tag": {
      "position": 2,
      "type": "string",
      "format": "slug",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": null,
      "value": "archery",
      "description": "URL slug for the sport/discipline (e.g. 'archery'). Repeated for every event of that sport; 1:1 with `sport` and `sport_code`. Lookup key."
    },
    "sport": {
      "position": 3,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": null,
      "value": "Archery",
      "description": "Sport/discipline display name (e.g. 'Archery'). Repeated for every event of that sport; 1:1 with `sport_code` and `tag`. Lookup key."
    },
    "sport_code": {
      "position": 4,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": "primary_key_component",
      "value": "ARC",
      "description": "3-letter sport/discipline code (e.g. 'ARC'). Repeated for every event of that sport; composite primary-key component and lookup key."
    },
    "sport_url": {
      "position": 5,
      "type": "string",
      "format": "uri",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": null,
      "value": "https://olympics.com/en/paris-2024/sports/archery",
      "description": "Official Olympics.com URL for the sport/discipline; repeated for every event of that sport."
    }
  },
  "column_groups": {
    "tag|sport|sport_code|sport_url": "golf|Golf|GLF|https://olympics.com/en/paris-2024/sports/golf"
  },
  "column_group_descriptions": {
    "tag|sport|sport_code|sport_url": "Four representations/lookup attributes of the same sport: slug, display name, code and official URL."
  },
  "foreign_keys": [],
  "notes": [
    "329 rows = 329 unique (`sport_code`, `event`) pairs, but only 288 unique `event` labels and 45 sports. Filtering `event` alone is ambiguous across sports.",
    "There is no `event_code` column here. Result files have `event_code`, but it has no dictionary in this dataset; join results via (`discipline_code`, `event_name`) -> (`sport_code`, `event`).",
    "One event label used in athletes.csv, 'Relay Only Athlete', is a placeholder and is not present here."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

No attribute has ≤ 12 distinct non-null values (or the attribute is constant-null).

**Notes**

- 329 rows = 329 unique (`sport_code`, `event`) pairs, but only 288 unique `event` labels and 45 sports. Filtering `event` alone is ambiguous across sports.
- There is no `event_code` column here. Result files have `event_code`, but it has no dictionary in this dataset; join results via (`discipline_code`, `event_name`) -> (`sport_code`, `event`).
- One event label used in athletes.csv, 'Relay Only Athlete', is a placeholder and is not present here.

<a id="obj-venues-csv"></a>

### `venues.csv`

Canonical venue directory (35 Paris 2024 venues). One row per venue, with the sports hosted, operating dates, slug and official URL. Schedules and results use 40 venue labels (including sub-venues and naming variants); only 23 of those 40 labels match this table exactly.

**Domain:** core · **Rows:** 35 · **Attributes:** 6 · **Primary key:** `venue` · **Foreign keys:** 1

```json
{
  "file": "venues.csv",
  "domain": "core",
  "description": "Canonical venue directory (35 Paris 2024 venues). One row per venue, with the sports hosted, operating dates, slug and official URL. Schedules and results use 40 venue labels (including sub-venues and naming variants); only 23 of those 40 labels match this table exactly.",
  "row_count": 35,
  "primary_key": [
    "venue"
  ],
  "attributes": {
    "venue": {
      "position": 1,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": true,
      "key_role": "primary_key",
      "value": "Aquatics Centre",
      "description": "Canonical venue name (e.g. 'Aquatics Centre'). Primary key. Matches 23 of the 40 distinct `venue` labels used in schedules.csv; result files also use labels not present here (see schedules/result notes)."
    },
    "sports": {
      "position": 2,
      "type": "array",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 29,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": [
        "Artistic Swimming",
        "Diving",
        "Water Polo"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single quotes) in a CSV cell, e.g. ['Artistic Swimming', 'Diving', 'Water Polo']",
      "description": "String-encoded Python list of sport/discipline names hosted at the venue. Element-wise this is a soft FK to events.sport: 43 of 45 distinct labels match; 'Cycling Track ' (trailing space, Saint-Quentin-en-Yvelines Velodrome) and 'Trampoline' (Bercy Arena; canonical name is 'Trampoline Gymnastics') are non-canonical."
    },
    "date_start": {
      "position": 3,
      "type": "string",
      "format": "iso-datetime",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 25,
      "unique": false,
      "key_role": null,
      "value": "2024-07-27T09:00:00Z",
      "description": "Venue operating start timestamp in UTC (ISO 8601, `Z` suffix). Nullable (1 row)."
    },
    "date_end": {
      "position": 4,
      "type": "string",
      "format": "iso-datetime",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 33,
      "unique": false,
      "key_role": null,
      "value": "2024-08-10T20:00:00Z",
      "description": "Venue operating end timestamp in UTC (ISO 8601, `Z` suffix). Nullable (1 row)."
    },
    "tag": {
      "position": 5,
      "type": "string",
      "format": "slug",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": true,
      "key_role": null,
      "value": "aquatics-centre",
      "description": "URL slug for the venue (e.g. 'aquatics-centre'). Unique in this table; 1:1 with `venue`."
    },
    "url": {
      "position": 6,
      "type": "string",
      "format": "uri",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": true,
      "key_role": null,
      "value": "https://olympics.com/en/paris-2024/venues/aquatics-centre",
      "description": "Official Olympics.com URL for the venue. Unique in this table; 1:1 with `venue`."
    }
  },
  "column_groups": {
    "venue|tag|url": "Invalides|invalides|https://olympics.com/en/paris-2024/venues/invalides"
  },
  "column_group_descriptions": {
    "venue|tag|url": "Three identifiers for the same venue: canonical name, URL slug and official URL."
  },
  "foreign_keys": [
    {
      "id": "venues.csv:sports->events.csv:sport",
      "columns": [
        "sports"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_many_elements",
      "kind": "foreign_key",
      "list_valued": true,
      "status": "partial",
      "integrity": {
        "unit": "distinct_list_elements",
        "matched": 43,
        "total": 45,
        "unmatched": 2,
        "null_rows": 0
      },
      "unmatched_examples": [
        "Cycling Track ",
        "Trampoline"
      ],
      "description": "Element-wise soft FK: list of sport labels hosted at the venue -> events.sport. 43/45 distinct labels match; 2 non-canonical labels exist ('Cycling Track ', 'Trampoline')."
    }
  ],
  "notes": [
    "1 row has null `date_start` and `date_end`.",
    "`sports` contains two non-canonical sport labels ('Cycling Track ', 'Trampoline'); normalize before joining to events.sport.",
    "12 of these 35 canonical venues do not occur in schedules.csv; 17 of the 40 distinct labels in schedules.csv are absent here (sub-venues such as 'La Concorde 1'-'4', 'South Paris Arena 1/4/6', 'Roland-Garros Stadium', etc.)."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

No attribute has ≤ 12 distinct non-null values (or the attribute is constant-null).

**Notes**

- 1 row has null `date_start` and `date_end`.
- `sports` contains two non-canonical sport labels ('Cycling Track ', 'Trampoline'); normalize before joining to events.sport.
- 12 of these 35 canonical venues do not occur in schedules.csv; 17 of the 40 distinct labels in schedules.csv are absent here (sub-venues such as 'La Concorde 1'-'4', 'South Paris Arena 1/4/6', 'Roland-Garros Stadium', etc.).

<a id="obj-athletes-csv"></a>

### `athletes.csv`

Athlete master file: one row per athlete (code is the primary key) with delegation, nationality, physical profile, sport/event assignments, birth data and free-text biography fields. Text fields are biographical profiles, not normalized dimensions.

**Domain:** core · **Rows:** 11,113 · **Attributes:** 36 · **Primary key:** `code` · **Foreign keys:** 3

```json
{
  "file": "athletes.csv",
  "domain": "core",
  "description": "Athlete master file: one row per athlete (code is the primary key) with delegation, nationality, physical profile, sport/event assignments, birth data and free-text biography fields. Text fields are biographical profiles, not normalized dimensions.",
  "row_count": 11113,
  "primary_key": [
    "code"
  ],
  "attributes": {
    "code": {
      "position": 1,
      "type": "integer",
      "format": "integer-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 11113,
      "unique": true,
      "key_role": "primary_key",
      "value": 1532872,
      "description": "Athlete identifier assigned by the source (integer). Primary key; referenced by results.participant_code (Person rows), medallists.code_athlete, medallists.code_athlete, medals.code (individual events) and teams.athletes_codes."
    },
    "current": {
      "position": 2,
      "type": "boolean",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": true,
      "description": "Whether the athlete is a current Paris 2024 athlete in the source snapshot (True = 11,110; False = 3 rows, which also hold malformed list literals)."
    },
    "name": {
      "position": 3,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 11103,
      "unique": false,
      "key_role": null,
      "value": "ALEKSANYAN Artur",
      "description": "Full display name, usually 'SURNAME Given' (e.g. 'ALEKSANYAN Artur'). Display variant, not unique."
    },
    "name_short": {
      "position": 4,
      "type": "string",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 10756,
      "unique": false,
      "key_role": null,
      "value": "ALEKSANYAN A",
      "description": "Short display name, usually 'SURNAME I' (e.g. 'ALEKSANYAN A'). Nullable (3 rows)."
    },
    "name_tv": {
      "position": 5,
      "type": "string",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 11099,
      "unique": false,
      "key_role": null,
      "value": "Artur ALEKSANYAN",
      "description": "TV-style name, usually 'Given SURNAME' (e.g. 'Artur ALEKSANYAN'). Nullable (3 rows)."
    },
    "gender": {
      "position": 6,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Male",
      "description": "Gender label, spelled out: 'Male' or 'Female'."
    },
    "function": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Athlete",
      "description": "Role in the delegation: 'Athlete' or 'Alternate Athlete'."
    },
    "country_code": {
      "position": 8,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 206,
      "unique": false,
      "key_role": "foreign_key",
      "value": "ARM",
      "description": "NOC/delegation code of the athlete. FK -> nocs.csv.code (all 206 distinct values matched)."
    },
    "country": {
      "position": 9,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 206,
      "unique": false,
      "key_role": null,
      "value": "Armenia",
      "description": "Short delegation/country display name corresponding to `country_code`."
    },
    "country_long": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 206,
      "unique": false,
      "key_role": null,
      "value": "Armenia",
      "description": "Long delegation/country display name corresponding to `country_code`; may differ from `country` (e.g. China -> People's Republic of China)."
    },
    "nationality": {
      "position": 11,
      "type": "string",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 197,
      "unique": false,
      "key_role": null,
      "value": "Armenia",
      "description": "Short nationality display name. May differ from delegation country (`country`). Nullable (3 rows)."
    },
    "nationality_long": {
      "position": 12,
      "type": "string",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 197,
      "unique": false,
      "key_role": null,
      "value": "Armenia",
      "description": "Long nationality display name. Nullable (3 rows)."
    },
    "nationality_code": {
      "position": 13,
      "type": "string",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 197,
      "unique": false,
      "key_role": "foreign_key",
      "value": "ARM",
      "description": "NOC code of nationality; FK -> nocs.csv.code (all 197 distinct non-null values matched). Nullable (3 rows)."
    },
    "height": {
      "position": 14,
      "type": "number",
      "unit": "cm",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 74,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 0.0,
      "description": "Height in centimetres. 0.0 is used as a MISSING sentinel (6,032 zeros); real positive values range 140-222 cm. Treat 0 as null before analysis. Nullable (3 rows)."
    },
    "weight": {
      "position": 15,
      "type": "number",
      "unit": "kg",
      "nullable": true,
      "null_count": 5,
      "distinct_count": 55,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 0.0,
      "description": "Weight in kilograms. 0.0 is used as a MISSING sentinel (10,792 zeros; only 316 positive values, 51-113 kg). Treat 0 as null before analysis. Nullable (5 rows)."
    },
    "disciplines": {
      "position": 16,
      "type": "array",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 52,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": [
        "Wrestling"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single quotes) in a CSV cell; 3 rows are malformed bracket text such as [Athletics].",
      "description": "String-encoded Python list of sport/discipline names for the athlete (e.g. ['Wrestling']). Element-wise FK -> events.sport (all 45 distinct values matched after tolerant parsing). Three non-current rows contain malformed bracket-only strings without quotes."
    },
    "events": {
      "position": 17,
      "type": "array",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 643,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": [
        "Men's Greco-Roman 97kg"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single or double quotes) in a CSV cell; 3 rows are malformed bracket text.",
      "description": "String-encoded Python list of event names entered by the athlete (e.g. [\"Men's Greco-Roman 97kg\"]). Soft reference only: `events.event` is not unique without a sport, 3 rows are malformed bracket text, and the placeholder 'Relay Only Athlete' is not in events.csv."
    },
    "birth_date": {
      "position": 18,
      "type": "string",
      "format": "iso-date",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5518,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "1991-10-21",
      "description": "Date of birth (YYYY-MM-DD)."
    },
    "birth_place": {
      "position": 19,
      "type": "string",
      "nullable": true,
      "null_count": 2386,
      "distinct_count": 4725,
      "unique": false,
      "key_role": null,
      "value": "GYUMRI",
      "description": "City/place of birth as free text; not normalized. Nullable (2,386 rows)."
    },
    "birth_country": {
      "position": 20,
      "type": "string",
      "nullable": true,
      "null_count": 1638,
      "distinct_count": 205,
      "unique": false,
      "key_role": null,
      "value": "Armenia",
      "description": "Country of birth as a display name, not a code; spelling variants do not reliably match nocs.csv. Nullable (1,638 rows)."
    },
    "residence_place": {
      "position": 21,
      "type": "string",
      "nullable": true,
      "null_count": 4309,
      "distinct_count": 2752,
      "unique": false,
      "key_role": null,
      "value": "GYUMRI",
      "description": "City/place of residence as free text. Nullable (4,309 rows)."
    },
    "residence_country": {
      "position": 22,
      "type": "string",
      "nullable": true,
      "null_count": 2825,
      "distinct_count": 177,
      "unique": false,
      "key_role": null,
      "value": "Armenia",
      "description": "Country of residence as a display name, not a code; spelling variants do not reliably match nocs.csv. Nullable (2,825 rows)."
    },
    "nickname": {
      "position": 23,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 8147,
      "distinct_count": 2623,
      "unique": false,
      "key_role": null,
      "value": "White Bear",
      "description": "Free-text nickname or anecdote. Nullable (8,147 rows)."
    },
    "hobbies": {
      "position": 24,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 6906,
      "distinct_count": 3405,
      "unique": false,
      "key_role": null,
      "value": "Playing and watching football",
      "description": "Free-text hobbies. Nullable (6,906 rows)."
    },
    "occupation": {
      "position": 25,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 1529,
      "distinct_count": 927,
      "unique": false,
      "key_role": null,
      "value": "Athlete",
      "description": "Free-text occupation(s). Nullable (1,529 rows)."
    },
    "education": {
      "position": 26,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 5575,
      "distinct_count": 5352,
      "unique": false,
      "key_role": null,
      "value": "Graduated from Shirak State University (Gyumri, ARM)",
      "description": "Free-text education profile. Nullable (5,575 rows)."
    },
    "family": {
      "position": 27,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 5552,
      "distinct_count": 5447,
      "unique": false,
      "key_role": null,
      "value": "Father, Gevorg Aleksanyan",
      "description": "Free-text family information. Nullable (5,552 rows)."
    },
    "lang": {
      "position": 28,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 508,
      "distinct_count": 738,
      "unique": false,
      "key_role": null,
      "value": "Armenian, English, Russian",
      "description": "Languages spoken, free text. Nullable (508 rows)."
    },
    "coach": {
      "position": 29,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 2891,
      "distinct_count": 5651,
      "unique": false,
      "key_role": null,
      "value": "Gevorg Aleksanyan (ARM), father",
      "description": "Free-text coach name(s)/notes (not a FK to coaches.csv). Nullable (2,891 rows)."
    },
    "reason": {
      "position": 30,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 5267,
      "distinct_count": 5734,
      "unique": false,
      "key_role": null,
      "value": "He followed his father and his uncle into the sport",
      "description": "Free-text reason for taking up the sport. Nullable (5,267 rows)."
    },
    "hero": {
      "position": 31,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 7798,
      "distinct_count": 2456,
      "unique": false,
      "key_role": null,
      "value": "Footballer Zinedine Zidane (FRA), World Cup winner (1998) and European champion (2000) with France, won the Champions League as a player and three times as a manager with Real Madrid, three-time FIFA World Player of the Year",
      "description": "Free-text sporting hero. Nullable (7,798 rows)."
    },
    "influence": {
      "position": 32,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 8958,
      "distinct_count": 1529,
      "unique": false,
      "key_role": null,
      "value": "His father, Gevorg Aleksanyan",
      "description": "Free-text influences. Nullable (8,958 rows)."
    },
    "philosophy": {
      "position": 33,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 8330,
      "distinct_count": 2761,
      "unique": false,
      "key_role": null,
      "value": "\"Wrestling is my life.\" (mediamax.am. 18 May 2016)",
      "description": "Free-text sporting philosophy/quote. Nullable (8,330 rows)."
    },
    "sporting_relatives": {
      "position": 34,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 8595,
      "distinct_count": 2517,
      "unique": false,
      "key_role": null,
      "value": "Uncle, Roman Amoyan (wrestling), 2008 Olympic bronze medallist and two-time European champion in Greco-Roman",
      "description": "Free-text sporting relatives. Nullable (8,595 rows)."
    },
    "ritual": {
      "position": 35,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 10254,
      "distinct_count": 848,
      "unique": false,
      "key_role": null,
      "value": "In competition she wears a ring or earrings her family gave her",
      "description": "Free-text pre-competition rituals. Nullable (10,256 rows)."
    },
    "other_sports": {
      "position": 36,
      "type": "string",
      "format": "free-text",
      "nullable": true,
      "null_count": 10053,
      "distinct_count": 1046,
      "unique": false,
      "key_role": null,
      "value": "Competed in marathon swimming at London 2012. Finished 20th in the 10km. She also competed in the Marathon Swimming World Cup circuit and at multiple world championships",
      "description": "Free-text other sports practised. Nullable (10,053 rows)."
    }
  },
  "column_groups": {
    "name|name_short|name_tv": "671|671|671",
    "country_code|country|country_long": "AIN|AIN|AIN",
    "nationality_code|nationality|nationality_long": "IRQ|Iraq|Iraq"
  },
  "column_group_descriptions": {
    "name|name_short|name_tv": "Three display variants of the same athlete's name: full name, short name and TV-style name.",
    "country_code|country|country_long": "Three representations of the athlete's delegation country: NOC code, short name and long name.",
    "nationality_code|nationality|nationality_long": "Three representations of nationality: NOC code, short name and long name. Nationality may differ from delegation country."
  },
  "foreign_keys": [
    {
      "id": "athletes.csv:country_code->nocs.csv:code",
      "columns": [
        "country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 206,
        "total": 206,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Athlete's delegation NOC -> nocs.code. Complete: 206/206 distinct values matched."
    },
    {
      "id": "athletes.csv:nationality_code->nocs.csv:code",
      "columns": [
        "nationality_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 197,
        "total": 197,
        "unmatched": 0,
        "null_rows": 3
      },
      "description": "Athlete's nationality NOC -> nocs.code. Complete for non-null values: 197/197 distinct matched."
    },
    {
      "id": "athletes.csv:disciplines->events.csv:sport",
      "columns": [
        "disciplines"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_many_elements",
      "kind": "foreign_key",
      "list_valued": true,
      "status": "verified",
      "integrity": {
        "unit": "distinct_list_elements",
        "matched": 45,
        "total": 45,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Element-wise FK: athlete's sport/discipline list -> events.sport. Complete after tolerant parsing of 3 malformed rows: 45/45 distinct sports matched."
    }
  ],
  "notes": [
    "Primary key is numeric `code`; 10 display names are duplicated across distinct athlete codes.",
    "`height` and `weight` use 0.0 for missing values. Do not average or plot raw zeros as real measurements.",
    "`disciplines` and `events` are Python-list literals stored as strings, not JSON. Parse with a tolerant parser; 3 rows (all `current=False`) are malformed bracket text.",
    "`events` is not declared as a FK: events.event is ambiguous without sport, and 'Relay Only Athlete' has no match in events.csv.",
    "`birth_country` / `residence_country` are country names with non-canonical variants (e.g. 'Centr Afric Re', 'Curaçao'); use `country_code` / `nationality_code` for joins.",
    "`coach` is free text, not a reference to coaches.csv."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `current` | boolean | 2 | `false`, `true` |
| `gender` | string | 2 | `Female`, `Male` |
| `function` | string | 2 | `Alternate Athlete`, `Athlete` |

**Notes**

- Primary key is numeric `code`; 10 display names are duplicated across distinct athlete codes.
- `height` and `weight` use 0.0 for missing values. Do not average or plot raw zeros as real measurements.
- `disciplines` and `events` are Python-list literals stored as strings, not JSON. Parse with a tolerant parser; 3 rows (all `current=False`) are malformed bracket text.
- `events` is not declared as a FK: events.event is ambiguous without sport, and 'Relay Only Athlete' has no match in events.csv.
- `birth_country` / `residence_country` are country names with non-canonical variants (e.g. 'Centr Afric Re', 'Curaçao'); use `country_code` / `nationality_code` for joins.
- `coach` is free text, not a reference to coaches.csv.

<a id="obj-coaches-csv"></a>

### `coaches.csv`

Coach master file: one row per coach (code is the primary key) with delegation, role, sport assignment and optional event category. Disciplines are stored as a single scalar sport name, despite the plural column name.

**Domain:** core · **Rows:** 974 · **Attributes:** 12 · **Primary key:** `code` · **Foreign keys:** 2

```json
{
  "file": "coaches.csv",
  "domain": "core",
  "description": "Coach master file: one row per coach (code is the primary key) with delegation, role, sport assignment and optional event category. Disciplines are stored as a single scalar sport name, despite the plural column name.",
  "row_count": 974,
  "primary_key": [
    "code"
  ],
  "attributes": {
    "code": {
      "position": 1,
      "type": "integer",
      "format": "integer-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 974,
      "unique": true,
      "key_role": "primary_key",
      "value": 1533246,
      "description": "Coach identifier assigned by the source. Primary key"
    },
    "current": {
      "position": 2,
      "type": "boolean",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": true,
      "description": "Current coach flag; all 974 rows are True in this snapshot."
    },
    "name": {
      "position": 3,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 974,
      "unique": true,
      "key_role": null,
      "value": "PEDRERO Ofelia",
      "description": "Coach full display name (e.g. 'PEDRERO Ofelia')."
    },
    "gender": {
      "position": 4,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Female",
      "description": "Coach gender label: 'Female' or 'Male'."
    },
    "function": {
      "position": 5,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "value": "Coach",
      "description": "Coaching role: 'Coach', 'Assistant Coach', 'Head Coach', 'Goalkeeper Coach', '2nd Assistant Coach'."
    },
    "category": {
      "position": 6,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "C",
      "description": "Source category flag; constant 'C' for all rows."
    },
    "country_code": {
      "position": 7,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 98,
      "unique": false,
      "key_role": "foreign_key",
      "value": "MEX",
      "description": "NOC/delegation code of the coach. FK -> nocs.csv.code (all 98 distinct values matched)."
    },
    "country": {
      "position": 8,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 98,
      "unique": false,
      "key_role": null,
      "value": "Mexico",
      "description": "Short country display name corresponding to `country_code`."
    },
    "country_long": {
      "position": 9,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 98,
      "unique": false,
      "key_role": null,
      "value": "Mexico",
      "description": "Long country display name corresponding to `country_code`."
    },
    "disciplines": {
      "position": 10,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Artistic Swimming",
      "description": "Sport/discipline name (single scalar string, not a list, despite the plural name; e.g. 'Artistic Swimming'). FK -> events.sport (all 12 distinct values matched)."
    },
    "events": {
      "position": 11,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 556,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Event category/gender context of the coach assignment: 'Men', 'Women', 'Team' or 'Duet', not an event name. Nullable (556 rows); not a FK to events.csv."
    },
    "birth_date": {
      "position": 12,
      "type": "string",
      "format": "iso-date",
      "nullable": true,
      "null_count": 38,
      "distinct_count": 892,
      "unique": false,
      "key_role": null,
      "value": "1988-03-28",
      "description": "Date of birth (YYYY-MM-DD). Nullable (38 rows)."
    }
  },
  "column_groups": {
    "country_code|country|country_long": "AIN|AIN|AIN"
  },
  "column_group_descriptions": {
    "country_code|country|country_long": "Three representations of the coach's delegation country: NOC code, short name and long name."
  },
  "foreign_keys": [
    {
      "id": "coaches.csv:country_code->nocs.csv:code",
      "columns": [
        "country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 98,
        "total": 98,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Coach's delegation NOC -> nocs.code. Complete: 98/98 distinct matched."
    },
    {
      "id": "coaches.csv:disciplines->events.csv:sport",
      "columns": [
        "disciplines"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 12,
        "total": 12,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Coach's sport (scalar string, despite plural column name) -> events.sport. Complete: 12/12 distinct matched."
    }
  ],
  "notes": [
    "`disciplines` is a scalar sport name (12 distinct sports), not a list. `events` holds categories such as Men/Women/Team/Duet, not event names.",
    "Coach codes are their own identifier namespace (not athlete codes). teams.coaches_codes points here only partially."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `current` | boolean | 1 | `true` |
| `gender` | string | 2 | `Female`, `Male` |
| `function` | string | 5 | `2nd Assistant Coach`, `Assistant Coach`, `Coach`, `Goalkeeper Coach`, `Head Coach` |
| `category` | string | 1 | `C` |
| `disciplines` | string | 12 | `Archery`, `Artistic Gymnastics`, `Artistic Swimming`, `Basketball`, `Football`, `Handball`, `Hockey`, `Rhythmic Gymnastics`, `Rugby Sevens`, `Taekwondo`, `Volleyball`, `Water Polo` |
| `events` | string | 4 | `Duet`, `Men`, `Team`, `Women` |

**Notes**

- `disciplines` is a scalar sport name (12 distinct sports), not a list. `events` holds categories such as Men/Women/Team/Duet, not event names.
- Coach codes are their own identifier namespace (not athlete codes). teams.coaches_codes points here only partially.

<a id="obj-technical-officials-csv"></a>

### `technical_officials.csv`

Technical officials (referees, judges, jury members, delegates, etc.). One row per official. Organisation can be a national NOC or an international federation (e.g. FIG, FIBA, World Athletics), so the organisation code is only a partial FK to nocs.csv.

**Domain:** core · **Rows:** 1,021 · **Attributes:** 11 · **Primary key:** `code` · **Foreign keys:** 2

```json
{
  "file": "technical_officials.csv",
  "domain": "core",
  "description": "Technical officials (referees, judges, jury members, delegates, etc.). One row per official. Organisation can be a national NOC or an international federation (e.g. FIG, FIBA, World Athletics), so the organisation code is only a partial FK to nocs.csv.",
  "row_count": 1021,
  "primary_key": [
    "code"
  ],
  "attributes": {
    "code": {
      "position": 1,
      "type": "integer",
      "format": "integer-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1021,
      "unique": true,
      "key_role": "primary_key",
      "value": 1536406,
      "description": "Technical official identifier assigned by the source. Primary key (not an athlete code)."
    },
    "current": {
      "position": 2,
      "type": "boolean",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": true,
      "description": "Current official flag; all 1,021 rows are True."
    },
    "name": {
      "position": 3,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1021,
      "unique": true,
      "key_role": null,
      "value": "FRATINI Elisabetta",
      "description": "Official full display name."
    },
    "gender": {
      "position": 4,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Female",
      "description": "Official gender label: 'Female' or 'Male'."
    },
    "function": {
      "position": 5,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": null,
      "value": "Referee",
      "description": "Official role (19 distinct values), e.g. 'Referee', 'Judge', 'Umpire', 'Jury Member', 'Technical Official', 'Medical Delegate', 'Judge A'-'Judge I'."
    },
    "category": {
      "position": 6,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "J",
      "description": "Source category flag; constant 'J' for all rows."
    },
    "organisation_code": {
      "position": 7,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 107,
      "unique": false,
      "key_role": "foreign_key",
      "value": "ITA",
      "description": "Code of the official's organisation: usually an NOC code (93 of 107 distinct values match nocs.csv.code), or a sport federation code (e.g. FIG, FIBA, FIVB, IHF, IJF, ISA, PBU, UCI, WR, WS, WT, WSK, WAQU, UWW, WR). Partial/soft FK to nocs.csv.code."
    },
    "organisation": {
      "position": 8,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 107,
      "unique": false,
      "key_role": null,
      "value": "Italy",
      "description": "Organisation short name (country short name or federation abbreviation)."
    },
    "organisation_long": {
      "position": 9,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 107,
      "unique": false,
      "key_role": null,
      "value": "Italy",
      "description": "Organisation long name (country long name or federation full name)."
    },
    "disciplines": {
      "position": 10,
      "type": "array",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 28,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": [
        "Judo"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single quotes) in a CSV cell, e.g. ['Artistic Gymnastics', 'Rhythmic Gymnastics', 'Trampoline Gymnastics']",
      "description": "String-encoded Python list of sports the official works in (e.g. ['Judo']). Element-wise FK -> events.sport (all 25 distinct values matched)."
    },
    "birth_date": {
      "position": 11,
      "type": "string",
      "format": "iso-date",
      "nullable": true,
      "null_count": 1002,
      "distinct_count": 19,
      "unique": true,
      "key_role": null,
      "value": "1964-11-17",
      "description": "Date of birth (YYYY-MM-DD). Almost always missing: nullable, only 19 non-null rows."
    }
  },
  "column_groups": {
    "organisation_code|organisation|organisation_long": "CUB|Cuba|Cuba"
  },
  "column_group_descriptions": {
    "organisation_code|organisation|organisation_long": "Three representations of the same organisation (NOC or federation): code, short name and long name."
  },
  "foreign_keys": [
    {
      "id": "technical_officials.csv:organisation_code->nocs.csv:code",
      "columns": [
        "organisation_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 93,
        "total": 107,
        "unmatched": 14,
        "null_rows": 0
      },
      "unmatched_examples": [
        "FIBA",
        "FIG",
        "FIVB",
        "IHF",
        "IJF",
        "ISA",
        "PBU",
        "UCI",
        "UWW",
        "WAQU"
      ],
      "description": "Official's organisation code -> nocs.code. PARTIAL: 93/107 distinct codes match; 14 are international federation codes not in nocs.csv (FIG, FIBA, FIVB, IHF, IJF, ISA, PBU, UCI, WR, WS, WT, WSK, WAQU, UWW)."
    },
    {
      "id": "technical_officials.csv:disciplines->events.csv:sport",
      "columns": [
        "disciplines"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_many_elements",
      "kind": "foreign_key",
      "list_valued": true,
      "status": "verified",
      "integrity": {
        "unit": "distinct_list_elements",
        "matched": 25,
        "total": 25,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Element-wise FK: official's sports list -> events.sport. Complete: 25/25 distinct matched."
    }
  ],
  "notes": [
    "14 of the 107 distinct `organisation_code` values are international federation codes rather than NOCs, so FK integrity to nocs.csv.code is 93/107 (86.9%).",
    "`birth_date` is null for 1,002 of 1,021 rows."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `current` | boolean | 1 | `true` |
| `gender` | string | 2 | `Female`, `Male` |
| `category` | string | 1 | `J` |

**Notes**

- 14 of the 107 distinct `organisation_code` values are international federation codes rather than NOCs, so FK integrity to nocs.csv.code is 93/107 (86.9%).
- `birth_date` is null for 1,002 of 1,021 rows.

<a id="obj-teams-csv"></a>

### `teams.csv`

Teams and pairs that competed in team/couple events (1,698 rows, code PK). Stores the team label, gender category, delegation, sport and event, plus Python-list strings of athlete/coach names and codes. Athlete/coach code lists are only partially resolvable against athletes.csv / coaches.csv.

**Domain:** core · **Rows:** 1,698 · **Attributes:** 16 · **Primary key:** `code` · **Foreign keys:** 6

```json
{
  "file": "teams.csv",
  "domain": "core",
  "description": "Teams and pairs that competed in team/couple events (1,698 rows, code PK). Stores the team label, gender category, delegation, sport and event, plus Python-list strings of athlete/coach names and codes. Athlete/coach code lists are only partially resolvable against athletes.csv / coaches.csv.",
  "row_count": 1698,
  "primary_key": [
    "code"
  ],
  "attributes": {
    "code": {
      "position": 1,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1698,
      "unique": true,
      "key_role": "primary_key",
      "value": "ARCMTEAM3---CHN01",
      "description": "Team identifier; alphanumeric source code such as 'ARCMTEAM3---CHN01' or 'T000180168080'. Primary key. Referenced by results.participant_code (Team rows), medallists.code_team and medals.code (team events)."
    },
    "current": {
      "position": 2,
      "type": "boolean",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": true,
      "description": "Current team flag: 1,342 True, 356 False."
    },
    "team": {
      "position": 3,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 494,
      "unique": false,
      "key_role": null,
      "value": "People's Republic of China",
      "description": "Team display label. Usually the country/team name, but for pairs can be athlete surnames (e.g. 'COWLEY R / MONTAG J'). Not unique."
    },
    "team_gender": {
      "position": 4,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Team gender/category code: W (women), M (men), X (mixed), O (open)."
    },
    "country_code": {
      "position": 5,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 104,
      "unique": false,
      "key_role": "foreign_key",
      "value": "CHN",
      "description": "NOC/delegation code. FK -> nocs.csv.code (all 104 distinct values matched)."
    },
    "country": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 104,
      "unique": false,
      "key_role": null,
      "value": "China",
      "description": "Short country display name for the delegation."
    },
    "country_long": {
      "position": 7,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 104,
      "unique": false,
      "key_role": null,
      "value": "People's Republic of China",
      "description": "Long country display name for the delegation (e.g. China -> People's Republic of China)."
    },
    "discipline": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 28,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Archery",
      "description": "Sport/discipline display name (e.g. 'Swimming'). FK -> events.sport (all 28 distinct values matched)."
    },
    "disciplines_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 28,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "ARC",
      "description": "Sport/discipline code (singular concept despite plural column name; e.g. 'SWM'). FK -> events.sport_code and composite part of FK to events.(sport_code,event)."
    },
    "events": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 321,
      "distinct_count": 69,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Team",
      "description": "Event name as a scalar string (e.g. \"Men's Team\"); nullable (321 rows). Composite FK (disciplines_code, events) -> events.(sport_code, event) is complete for all non-null rows. Some values are generic labels (Men, Women) rather than full event names."
    },
    "athletes": {
      "position": 11,
      "type": "array",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 1603,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": [
        "KAO Wenchao",
        "LI Zhongyuan",
        "WANG Yan"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single quotes) in a CSV cell, e.g. ['KAO Wenchao', 'LI Zhongyuan', 'WANG Yan']",
      "description": "String-encoded Python list of athlete names as they appear in the team roster. Display only; not a FK. Nullable where the list is missing (3 rows)."
    },
    "coaches": {
      "position": 12,
      "type": "array",
      "nullable": true,
      "null_count": 1452,
      "distinct_count": 239,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": [
        "GOORJIAN Brian",
        "NIELSEN Matt"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single quotes) in a CSV cell",
      "description": "String-encoded Python list of coach names; null for 1,452 rows. Display only; not a FK."
    },
    "athletes_codes": {
      "position": 13,
      "type": "array",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 1611,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": [
        "1913366",
        "1913367",
        "1913369"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single quotes) in a CSV cell",
      "description": "String-encoded Python list of athlete codes (e.g. ['1913366', '1913367', '1913369']). Element-wise partial FK -> athletes.csv.code: only 6,055 of 6,534 distinct codes (92.7%) resolve; 479 codes are absent from athletes.csv. Nullable (3 rows)."
    },
    "num_athletes": {
      "position": 14,
      "type": "integer",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 21,
      "unique": false,
      "key_role": null,
      "value": 3,
      "description": "Count of athletes in the roster; consistent with list length where present. Nullable (3 rows)."
    },
    "coaches_codes": {
      "position": 15,
      "type": "array",
      "nullable": true,
      "null_count": 1452,
      "distinct_count": 239,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": [
        "1940074",
        "1940088"
      ],
      "items": {
        "type": "string"
      },
      "csv_storage": "Python-list literal (single quotes) in a CSV cell",
      "description": "String-encoded Python list of coach codes. Element-wise partial FK -> coaches.csv.code: only 497 of 1,002 distinct codes (49.6%) resolve; 505 codes are absent from coaches.csv. Nullable (1,452 rows)."
    },
    "num_coaches": {
      "position": 16,
      "type": "integer",
      "nullable": true,
      "null_count": 1452,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "value": 2,
      "description": "Count of coaches in the roster. Nullable (1,452 rows)."
    }
  },
  "column_groups": {
    "country_code|country|country_long": "AIN|AIN|AIN",
    "discipline|disciplines_code": "Judo|JUD",
    "athletes|athletes_codes": "['LIU Hao', 'JI Bowen']|['1927393', '1927392']",
    "coaches|coaches_codes": "['KHOLOD Maryna']|['1897752']"
  },
  "column_group_descriptions": {
    "country_code|country|country_long": "Three representations of the team's delegation country: NOC code, short name and long name.",
    "discipline|disciplines_code": "Sport/discipline name and its code for the same sport.",
    "athletes|athletes_codes": "Roster athlete names and their corresponding athlete codes (positionally aligned lists).",
    "coaches|coaches_codes": "Roster coach names and their corresponding coach codes (positionally aligned lists)."
  },
  "foreign_keys": [
    {
      "id": "teams.csv:country_code->nocs.csv:code",
      "columns": [
        "country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 104,
        "total": 104,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team's delegation NOC -> nocs.code. Complete: 104/104 distinct matched."
    },
    {
      "id": "teams.csv:discipline->events.csv:sport",
      "columns": [
        "discipline"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 28,
        "total": 28,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team's sport display name -> events.sport. Complete: 28/28 distinct matched."
    },
    {
      "id": "teams.csv:disciplines_code->events.csv:sport_code",
      "columns": [
        "disciplines_code"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 28,
        "total": 28,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team's sport code -> events.sport_code. Complete: 28/28 distinct matched."
    },
    {
      "id": "teams.csv:disciplines_code+events->events.csv:sport_code+event",
      "columns": [
        "disciplines_code",
        "events"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 1377,
        "total": 1377,
        "unmatched": 0,
        "null_rows": 321
      },
      "description": "Composite FK (sport code, event name) -> events.(sport_code, event). Complete for all 1,377 non-null rows."
    },
    {
      "id": "teams.csv:athletes_codes->athletes.csv:code",
      "columns": [
        "athletes_codes"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_many_elements",
      "kind": "foreign_key",
      "list_valued": true,
      "status": "partial",
      "integrity": {
        "unit": "distinct_list_elements",
        "matched": 6055,
        "total": 6534,
        "unmatched": 479,
        "null_rows": 3
      },
      "unmatched_examples": [
        "1548487",
        "1550298",
        "1550638",
        "1570009",
        "1573051",
        "1892332",
        "1895578",
        "1898199",
        "1913633",
        "1915352"
      ],
      "description": "Element-wise soft FK: list of roster athlete codes -> athletes.code. PARTIAL: 6,055/6,534 distinct codes matched; 479 codes are absent from athletes.csv."
    },
    {
      "id": "teams.csv:coaches_codes->coaches.csv:code",
      "columns": [
        "coaches_codes"
      ],
      "references": {
        "object": "coaches.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_many_elements",
      "kind": "foreign_key",
      "list_valued": true,
      "status": "partial",
      "integrity": {
        "unit": "distinct_list_elements",
        "matched": 497,
        "total": 1002,
        "unmatched": 505,
        "null_rows": 1452
      },
      "unmatched_examples": [
        "1535569",
        "1538318",
        "1538320",
        "1538324",
        "1538327",
        "1538329",
        "1538746",
        "1538749",
        "1538754",
        "1540527"
      ],
      "description": "Element-wise soft FK: list of roster coach codes -> coaches.code. PARTIAL: 497/1,002 distinct codes matched; 505 codes are absent from coaches.csv."
    }
  ],
  "notes": [
    "Team roster code lists are incomplete against the person master tables: athletes_codes 6,055/6,534 distinct matched (479 missing); coaches_codes 497/1,002 distinct matched (505 missing). Treat these as soft FKs and LEFT JOIN.",
    "`team` is a label, not always a country: pairs use 'SURNAME A / SURNAME B'.",
    "356 teams have current=False; 321 teams have null events.",
    "`events` is scalar text, while `athletes`/`coaches`/`athletes_codes`/`coaches_codes` are Python-list literals."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `current` | boolean | 2 | `false`, `true` |
| `team_gender` | string | 4 | `M`, `O`, `W`, `X` |
| `num_coaches` | integer | 12 | `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12` |

**Notes**

- Team roster code lists are incomplete against the person master tables: athletes_codes 6,055/6,534 distinct matched (479 missing); coaches_codes 497/1,002 distinct matched (505 missing). Treat these as soft FKs and LEFT JOIN.
- `team` is a label, not always a country: pairs use 'SURNAME A / SURNAME B'.
- 356 teams have current=False; 321 teams have null events.
- `events` is scalar text, while `athletes`/`coaches`/`athletes_codes`/`coaches_codes` are Python-list literals.

<a id="obj-schedules-csv"></a>

### `schedules.csv`

Day-by-day competition schedule (3,895 rows). Each row is one scheduled session/phase of an event at a venue, including ceremonies and cancelled sessions. There is no primary key. Events link by (`discipline_code`, `event`) to events.csv; venue links to venues.csv only partially because schedules uses 40 venue labels vs 35 canonical venues.

**Domain:** core · **Rows:** 3,895 · **Attributes:** 16 · **Primary key:** none declared · **Foreign keys:** 3

```json
{
  "file": "schedules.csv",
  "domain": "core",
  "description": "Day-by-day competition schedule (3,895 rows). Each row is one scheduled session/phase of an event at a venue, including ceremonies and cancelled sessions. There is no primary key. Events link by (`discipline_code`, `event`) to events.csv; venue links to venues.csv only partially because schedules uses 40 venue labels vs 35 canonical venues.",
  "row_count": 3895,
  "primary_key": null,
  "attributes": {
    "start_date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2130,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-24T15:00:00+02:00",
      "description": "Scheduled session start timestamp in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "end_date": {
      "position": 2,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 2501,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-24T16:45:00+02:00",
      "description": "Scheduled session end timestamp in Paris local time (ISO 8601 with +02:00 offset). Nullable (2 ceremony rows)."
    },
    "day": {
      "position": 3,
      "type": "string",
      "format": "iso-date",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": null,
      "value": "2024-07-24",
      "description": "Calendar day of the session (YYYY-MM-DD), convenient for day-level grouping."
    },
    "status": {
      "position": 4,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "FINISHED",
      "description": "Session status: FINISHED (3,824), CANCELLED (70), SCHEDULED (1)."
    },
    "discipline": {
      "position": 5,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 47,
      "unique": false,
      "key_role": null,
      "value": "Football",
      "description": "Sport/discipline display name (47 distinct incl. 'Opening Ceremony' and 'Closing Ceremony'). Matches events.sport for 45 normal sports; ceremonies have no row in events.csv."
    },
    "discipline_code": {
      "position": 6,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 46,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "FBL",
      "description": "Sport/discipline code (46 distinct). FK -> events.sport_code for 45 codes; 'CER' (ceremonies) is not in events.csv."
    },
    "event": {
      "position": 7,
      "type": "string",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 288,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name (288 distinct, all present in events.csv as labels). Nullable (2 ceremony rows). Composite FK with `discipline_code` -> events.(sport_code, event): valid for 3,885 of 3,893 non-null rows; 8 Artistic Gymnastics qualification rows use generic 'Men'/'Women' labels that do not form an event pair in events.csv."
    },
    "event_medal": {
      "position": 8,
      "type": "integer",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": 0,
      "description": "Medal indicator/count for the session as published: 0 (3,398), 1 (329), 3 (168)."
    },
    "phase": {
      "position": 9,
      "type": "string",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 1161,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Group B",
      "description": "Detailed phase/stage label within the event (e.g. \"Men's Group B\", 'Final'). Nullable (2 ceremony rows). Free text, not a code."
    },
    "gender": {
      "position": 10,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Session gender/category code: M (men), W (women), X (mixed), O (open). Nullable (2 ceremony rows)."
    },
    "event_type": {
      "position": 11,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": "HTEAM",
      "description": "Source event-format classification: ATH (individual, non-head-to-head), HATH (head-to-head individual), TEAM (team, non-head-to-head), HTEAM (head-to-head team), COUP (couple/pair, non-head-to-head), HCOUP (head-to-head couple/pair). Nullable (2 ceremony rows)."
    },
    "venue": {
      "position": 12,
      "type": "string",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 40,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Geoffroy-Guichard Stadium",
      "description": "Venue label (40 distinct). 23 of 40 distinct labels match venues.csv.venue; the other 17 are sub-venues or naming variants (e.g. La Concorde 1-4, South Paris Arena 1/4/6, Roland-Garros Stadium, Nautical St - Flat water). Nullable (2 ceremony rows)."
    },
    "venue_code": {
      "position": 13,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 40,
      "unique": false,
      "key_role": null,
      "value": "STE",
      "description": "Source venue code (40 distinct, e.g. STA, CPL, INV). Nullable (2 ceremony rows). 35 of 40 codes occur in schedules_preliminary.venue_code; not present in venues.csv."
    },
    "location_description": {
      "position": 14,
      "type": "string",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 91,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Geoffroy-Guichard Stadium, Saint-Etienne",
      "description": "Human-readable venue/location label (91 distinct, finer-grained than venue; e.g. 'Grand Palais - Blue Piste'). Nullable (2 ceremony rows)."
    },
    "location_code": {
      "position": 15,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 91,
      "unique": false,
      "key_role": null,
      "value": "STE",
      "description": "Source code for the finer-grained location (91 distinct, e.g. FEB for Grand Palais - Blue Piste). Nullable (2 ceremony rows)."
    },
    "url": {
      "position": 16,
      "type": "string",
      "format": "relative-url",
      "nullable": true,
      "null_count": 85,
      "distinct_count": 3638,
      "unique": false,
      "key_role": null,
      "value": "/en/paris-2024/results/football/men/gpb-000100--",
      "description": "Relative Olympics.com schedule/result path for the session (starts with '/en/paris-2024/...'). Nullable (85 rows)."
    }
  },
  "column_groups": {
    "discipline|discipline_code": "Judo|JUD",
    "venue|venue_code": "Invalides|INV",
    "location_description|location_code": "Invalides|INV"
  },
  "column_group_descriptions": {
    "discipline|discipline_code": "Sport/discipline name and code for the same sport.",
    "venue|venue_code": "Venue display label and source venue code for the same venue.",
    "location_description|location_code": "Finer-grained location description and its code for the same location."
  },
  "foreign_keys": [
    {
      "id": "schedules.csv:discipline_code->events.csv:sport_code",
      "columns": [
        "discipline_code"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 45,
        "total": 46,
        "unmatched": 1,
        "null_rows": 0
      },
      "unmatched_examples": [
        "CER"
      ],
      "description": "Schedule sport code -> events.sport_code. PARTIAL: 45/46 distinct codes matched; 'CER' (Opening/Closing ceremonies) is not an events.csv sport."
    },
    {
      "id": "schedules.csv:discipline_code+event->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "partial",
      "integrity": {
        "unit": "rows",
        "matched": 3885,
        "total": 3893,
        "unmatched": 8,
        "null_rows": 2
      },
      "unmatched_examples": [
        "GAR|Men",
        "GAR|Women"
      ],
      "description": "Composite FK (sport code, event name) -> events.(sport_code, event). PARTIAL: 3,885 of 3,893 non-null rows match; 8 Artistic Gymnastics qualification rows use generic 'Men'/'Women' event labels. 2 ceremony rows have null event."
    },
    {
      "id": "schedules.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 23,
        "total": 40,
        "unmatched": 17,
        "null_rows": 2
      },
      "unmatched_examples": [
        "BMX Stadium",
        "Champ-de-Mars Arena",
        "Chateauroux Shooting Ctr",
        "La Chapelle Arena",
        "La Concorde 1",
        "La Concorde 2",
        "La Concorde 3",
        "La Concorde 4",
        "Le Bourget Climbing Venue",
        "Le Golf National"
      ],
      "description": "Schedule venue label -> venues.venue. PARTIAL: 23/40 distinct labels (rows: see integrity) match venues.csv; 17 sub-venue/naming variants are absent."
    }
  ],
  "notes": [
    "No primary key / row id. Multiple sessions share event, venue and day.",
    "Two ceremony rows (Opening Ceremony and Closing Ceremony, discipline_code=CER) have no matching events.csv row and null event/venue/phase/gender/event_type fields.",
    "Eight Artistic Gymnastics qualification rows use event='Men' or 'Women'; those pairs do not exist in events.csv, although both labels do appear as events in other sports.",
    "Discipline-code FK integrity: 45/46 distinct codes match events.sport_code (CER is the exception). Composite (discipline_code,event) matches 3,885 of 3,893 non-null rows.",
    "Venue FK to venues.csv is partial: 23/40 distinct labels match; every schedule venue label is also present in the result files' venue vocabulary."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `status` | string | 3 | `CANCELLED`, `FINISHED`, `SCHEDULED` |
| `event_medal` | integer | 3 | `0`, `1`, `3` |
| `gender` | string | 4 | `M`, `O`, `W`, `X` |
| `event_type` | string | 6 | `ATH`, `COUP`, `HATH`, `HCOUP`, `HTEAM`, `TEAM` |

**Notes**

- No primary key / row id. Multiple sessions share event, venue and day.
- Two ceremony rows (Opening Ceremony and Closing Ceremony, discipline_code=CER) have no matching events.csv row and null event/venue/phase/gender/event_type fields.
- Eight Artistic Gymnastics qualification rows use event='Men' or 'Women'; those pairs do not exist in events.csv, although both labels do appear as events in other sports.
- Discipline-code FK integrity: 45/46 distinct codes match events.sport_code (CER is the exception). Composite (discipline_code,event) matches 3,885 of 3,893 non-null rows.
- Venue FK to venues.csv is partial: 23/40 distinct labels match; every schedule venue label is also present in the result files' venue vocabulary.

<a id="obj-schedules-preliminary-csv"></a>

### `schedules_preliminary.csv`

Preliminary/early schedule snapshot (2,298 rows, UTC timestamps) with estimated-time flags, medal flags, venue fields and head-to-head team matchups. It is not a row-by-row duplicate of schedules.csv. Venue information is split across `venue_code`/`description` and fallback `venue_code_other`/`discription_other`; the latter column name is misspelled in the source.

**Domain:** core · **Rows:** 2,298 · **Attributes:** 18 · **Primary key:** none declared · **Foreign keys:** 9

```json
{
  "file": "schedules_preliminary.csv",
  "domain": "core",
  "description": "Preliminary/early schedule snapshot (2,298 rows, UTC timestamps) with estimated-time flags, medal flags, venue fields and head-to-head team matchups. It is not a row-by-row duplicate of schedules.csv. Venue information is split across `venue_code`/`description` and fallback `venue_code_other`/`discription_other`; the latter column name is misspelled in the source.",
  "row_count": 2298,
  "primary_key": null,
  "attributes": {
    "date_start_utc": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1315,
      "unique": false,
      "key_role": null,
      "value": "2024-07-25T07:30:00Z",
      "description": "Scheduled start timestamp in UTC (ISO 8601 with Z suffix)."
    },
    "date_end_utc": {
      "position": 2,
      "type": "string",
      "format": "iso-datetime",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1507,
      "unique": false,
      "key_role": null,
      "value": "2024-07-25T10:30:00Z",
      "description": "Scheduled end timestamp in UTC (ISO 8601 with Z suffix)."
    },
    "estimated": {
      "position": 3,
      "type": "boolean",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": false,
      "description": "Source flag: whether the scheduled time/date is estimated (True = 10 rows, False = 2,288)."
    },
    "estimated_start": {
      "position": 4,
      "type": "boolean",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": false,
      "description": "Source flag: whether the start time is estimated (True = 168 rows)."
    },
    "start_text": {
      "position": 5,
      "type": "string",
      "format": "time-text",
      "nullable": true,
      "null_count": 2296,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "09:00",
      "description": "Start time only as text (e.g. '09:00'); present in only 2 rows, otherwise null. Prefer date_start_utc."
    },
    "medal": {
      "position": 6,
      "type": "number",
      "nullable": true,
      "null_count": 1808,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 3.0,
      "description": "Medal indicator/count as published: null (1,808), 1 (341), 3 (149). Stored as float because of nulls; treat as integer flag/count."
    },
    "venue_code": {
      "position": 7,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 82,
      "distinct_count": 35,
      "unique": false,
      "key_role": "foreign_key",
      "value": "INV",
      "description": "Primary venue code (35 distinct, e.g. INV, BCY, STA). FK -> schedules.csv.venue_code (all 35 distinct values matched). Nullable (82 rows); when null the venue is in `venue_code_other`."
    },
    "description": {
      "position": 8,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 74,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Invalides",
      "description": "Mixed-semantics text field: when `venue_code` is present it is the venue name (35 values, all matching schedules.venue); when `venue_code` is null it holds an event/session label (e.g. 'Marathon Race Walk Relay Mixed'). Do not treat as a venue column unconditionally."
    },
    "venue_code_other": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 2216,
      "distinct_count": 10,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "TRO",
      "description": "Fallback venue code for rows where `venue_code` is null (10 distinct values). FK -> schedules.csv.venue_code (all 10 matched). Nullable (2,216 rows)."
    },
    "discription_other": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 2216,
      "distinct_count": 10,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Trocadéro",
      "description": "Fallback venue display name paired with `venue_code_other`. NOTE: column name is misspelled 'discription_other' in the source CSV; keep the exact spelling. All 10 non-null values match schedules.venue. Nullable (2,216 rows)."
    },
    "team_1_code": {
      "position": 11,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 2086,
      "distinct_count": 43,
      "unique": false,
      "key_role": "foreign_key",
      "value": "UZB",
      "description": "NOC code of team 1 for head-to-head matchup rows (43 distinct). FK -> nocs.csv.code (all matched). Nullable (2,086 rows)."
    },
    "team_1": {
      "position": 12,
      "type": "string",
      "nullable": true,
      "null_count": 2086,
      "distinct_count": 43,
      "unique": false,
      "key_role": null,
      "value": "Uzbekistan",
      "description": "Display name of team 1 paired with `team_1_code`. Nullable (2,086 rows)."
    },
    "team_2_code": {
      "position": 13,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 2086,
      "distinct_count": 43,
      "unique": false,
      "key_role": "foreign_key",
      "value": "ESP",
      "description": "NOC code of team 2 for head-to-head matchup rows (43 distinct). FK -> nocs.csv.code (all matched). Nullable (2,086 rows)."
    },
    "team_2": {
      "position": 14,
      "type": "string",
      "nullable": true,
      "null_count": 2086,
      "distinct_count": 43,
      "unique": false,
      "key_role": null,
      "value": "Spain",
      "description": "Display name of team 2 paired with `team_2_code`. Nullable (2,086 rows)."
    },
    "tag": {
      "position": 15,
      "type": "string",
      "format": "slug",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": "foreign_key",
      "value": "archery",
      "description": "Sport/discipline slug (45 distinct). FK -> events.tag (all 45 matched). Preferred canonical sport key because `sport` has 3 non-canonical labels."
    },
    "sport": {
      "position": 16,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Archery",
      "description": "Sport/discipline display label (45 distinct). 42 match events.sport; 3 non-canonical labels exist: 'Basketball 3x3' (canonical '3x3 Basketball'), 'Cycling Track ' (trailing space), 'Trampoline' (canonical 'Trampoline Gymnastics'). Use `tag`/`sport_code` for joins."
    },
    "sport_code": {
      "position": 17,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": "foreign_key",
      "value": "ARC",
      "description": "3-letter sport/discipline code (45 distinct). FK -> events.sport_code (all 45 matched)."
    },
    "sport_url": {
      "position": 18,
      "type": "string",
      "format": "uri",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": null,
      "value": "https://olympics.com/en/paris-2024/sports/archery",
      "description": "Official Olympics.com URL for the sport; mirrored from events.sport_url."
    }
  },
  "column_groups": {
    "venue_code_other|discription_other": "TRO|Trocadéro",
    "team_1_code|team_1": "IRQ|Iraq",
    "team_2_code|team_2": "IRQ|Iraq",
    "tag|sport|sport_code|sport_url": "golf|Golf|GLF|https://olympics.com/en/paris-2024/sports/golf"
  },
  "column_group_descriptions": {
    "venue_code_other|discription_other": "Fallback venue code and venue name for the same venue; note the source typo 'discription_other'.",
    "team_1_code|team_1": "Team 1 NOC code and display name for the same team.",
    "team_2_code|team_2": "Team 2 NOC code and display name for the same team.",
    "tag|sport|sport_code|sport_url": "Canonical sport identifiers (slug, label, code, URL) for the same sport; note `sport` alone has 3 non-canonical labels."
  },
  "foreign_keys": [
    {
      "id": "schedules_preliminary.csv:tag->events.csv:tag",
      "columns": [
        "tag"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "tag"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 45,
        "total": 45,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Canonical sport slug -> events.tag (repeated sport lookup). Complete: 45/45 distinct matched."
    },
    {
      "id": "schedules_preliminary.csv:sport_code->events.csv:sport_code",
      "columns": [
        "sport_code"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 45,
        "total": 45,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Sport code -> events.sport_code (repeated sport lookup). Complete: 45/45 distinct matched."
    },
    {
      "id": "schedules_preliminary.csv:sport->events.csv:sport",
      "columns": [
        "sport"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 42,
        "total": 45,
        "unmatched": 3,
        "null_rows": 0
      },
      "unmatched_examples": [
        "Basketball 3x3",
        "Cycling Track ",
        "Trampoline"
      ],
      "description": "Sport display label -> events.sport. PARTIAL: 42/45 distinct labels match; 'Basketball 3x3', 'Cycling Track ' (trailing space) and 'Trampoline' are non-canonical."
    },
    {
      "id": "schedules_preliminary.csv:venue_code->schedules.csv:venue_code",
      "columns": [
        "venue_code"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue_code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 35,
        "total": 35,
        "unmatched": 0,
        "null_rows": 82
      },
      "description": "Primary venue code -> schedules.venue_code (non-unique lookup). Complete for non-null values: 35/35 distinct matched; 82 null rows."
    },
    {
      "id": "schedules_preliminary.csv:description->schedules.csv:venue#4",
      "columns": [
        "description"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "venue_code.notna()",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 35,
        "total": 35,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "When `venue_code` is present, `description` is the venue name -> schedules.venue (non-unique lookup). Complete for all 35 such labels; when `venue_code` is null the column instead holds event/session labels and is not a venue."
    },
    {
      "id": "schedules_preliminary.csv:discription_other->schedules.csv:venue",
      "columns": [
        "discription_other"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 10,
        "total": 10,
        "unmatched": 0,
        "null_rows": 2216
      },
      "description": "Fallback venue display name (source column typo `discription_other`) -> schedules.venue. Complete for all 10 non-null distinct labels; null on 2,216 rows."
    },
    {
      "id": "schedules_preliminary.csv:venue_code_other->schedules.csv:venue_code",
      "columns": [
        "venue_code_other"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue_code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 10,
        "total": 10,
        "unmatched": 0,
        "null_rows": 2216
      },
      "description": "Fallback venue code -> schedules.venue_code (non-unique lookup). Complete for non-null values: 10/10 distinct matched; 2,216 null rows."
    },
    {
      "id": "schedules_preliminary.csv:team_1_code->nocs.csv:code",
      "columns": [
        "team_1_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 43,
        "total": 43,
        "unmatched": 0,
        "null_rows": 2086
      },
      "description": "Team 1 NOC code -> nocs.code. Complete: 43/43 distinct matched; populated on 212 matchup rows."
    },
    {
      "id": "schedules_preliminary.csv:team_2_code->nocs.csv:code",
      "columns": [
        "team_2_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 43,
        "total": 43,
        "unmatched": 0,
        "null_rows": 2086
      },
      "description": "Team 2 NOC code -> nocs.code. Complete: 43/43 distinct matched; populated on 212 matchup rows."
    }
  ],
  "notes": [
    "No primary key. This is a preliminary schedule snapshot; do not assume it joins row-for-row to schedules.csv.",
    "`description` is mixed: venue name when venue_code is present, event/session label when venue_code is null. `discription_other` is a misspelled source column name.",
    "Timestamps are UTC (Z), unlike schedules.csv which uses Paris local time (+02:00).",
    "`sport` has 3 non-canonical values; join on `tag` or `sport_code` instead.",
    "`team_1_code`/`team_2_code` are populated for 212 matchup rows (2,298 - 2,086 null)."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `estimated` | boolean | 2 | `false`, `true` |
| `estimated_start` | boolean | 2 | `false`, `true` |
| `start_text` | string | 1 | `09:00` |
| `medal` | number | 2 | `1.0`, `3.0` |
| `venue_code_other` | string | 10 | `BOR`, `INV`, `LYO`, `MRS`, `NAN`, `NIC`, `PDP`, `STA`, `STE`, `TRO` |
| `discription_other` | string | 10 | `Bordeaux Stadium`, `Geoffroy-Guichard Stadium`, `Invalides`, `La Beaujoire Stadium`, `Lyon Stadium`, `Marseille Stadium`, `Nice Stadium`, `Parc des Princes`, `Stade de France`, `Trocadéro` |

**Notes**

- No primary key. This is a preliminary schedule snapshot; do not assume it joins row-for-row to schedules.csv.
- `description` is mixed: venue name when venue_code is present, event/session label when venue_code is null. `discription_other` is a misspelled source column name.
- Timestamps are UTC (Z), unlike schedules.csv which uses Paris local time (+02:00).
- `sport` has 3 non-canonical values; join on `tag` or `sport_code` instead.
- `team_1_code`/`team_2_code` are populated for 212 matchup rows (2,298 - 2,086 null).

<a id="obj-torch-route-csv"></a>

### `torch_route.csv`

Olympic torch relay route stages: one row per stage/event (73 rows), with city, UTC start/end timestamps, a slug, official URL and an optional stage number. `tag` is a unique, non-null stage identifier and is used as the primary key.

**Domain:** core · **Rows:** 73 · **Attributes:** 7 · **Primary key:** `tag` · **Foreign keys:** 0

```json
{
  "file": "torch_route.csv",
  "domain": "core",
  "description": "Olympic torch relay route stages: one row per stage/event (73 rows), with city, UTC start/end timestamps, a slug, official URL and an optional stage number. `tag` is a unique, non-null stage identifier and is used as the primary key.",
  "row_count": 73,
  "primary_key": [
    "tag"
  ],
  "attributes": {
    "title": {
      "position": 1,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 73,
      "unique": true,
      "key_role": null,
      "value": "Lighting Ceremony",
      "description": "Stage title (e.g. 'Lighting Ceremony', 'Relay in Greece'); unique across the 73 rows."
    },
    "city": {
      "position": 2,
      "type": "string",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 70,
      "unique": false,
      "key_role": null,
      "value": "Olympia",
      "description": "City/location label for the stage. Nullable (1 row)."
    },
    "date_start": {
      "position": 3,
      "type": "string",
      "format": "iso-datetime",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 73,
      "unique": true,
      "key_role": null,
      "value": "2024-04-15T22:01:00Z",
      "description": "Stage start timestamp in UTC (ISO 8601 with Z suffix)."
    },
    "date_end": {
      "position": 4,
      "type": "string",
      "format": "iso-datetime",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 73,
      "unique": true,
      "key_role": null,
      "value": "2024-04-16T10:01:00Z",
      "description": "Stage end timestamp in UTC (ISO 8601 with Z suffix)."
    },
    "tag": {
      "position": 5,
      "type": "string",
      "format": "slug",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 73,
      "unique": true,
      "key_role": "primary_key",
      "value": "lighting-ceremony",
      "description": "URL slug identifying the stage (e.g. 'lighting-ceremony'). Primary key; all 73 values unique and non-null."
    },
    "url": {
      "position": 6,
      "type": "string",
      "format": "uri",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 73,
      "unique": true,
      "key_role": null,
      "value": "https://olympics.com/en/paris-2024/olympic-torch-relay/stages/lighting-ceremony",
      "description": "Official Olympics.com torch-relay stage URL. Unique across rows."
    },
    "stage_number": {
      "position": 7,
      "type": "integer",
      "nullable": true,
      "null_count": 5,
      "distinct_count": 68,
      "unique": true,
      "key_role": null,
      "value": 1,
      "description": "Numeric relay stage number (1..68; stored as float in CSV only because 5 rows are null). Nullable (5 rows) for special ceremony/logistics stages."
    }
  },
  "column_groups": {
    "title|tag|url": "Vichy|vichy|https://olympics.com/en/paris-2024/olympic-torch-relay/stages/vichy"
  },
  "column_group_descriptions": {
    "title|tag|url": "Three identifiers for the same torch-relay stage: title, slug and official URL."
  },
  "foreign_keys": [],
  "notes": [
    "Standalone table: no foreign keys to other dataset files.",
    "5 rows have null stage_number and 1 row has null city."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

No attribute has ≤ 12 distinct non-null values (or the attribute is constant-null).

**Notes**

- Standalone table: no foreign keys to other dataset files.
- 5 rows have null stage_number and 1 row has null city.

<a id="obj-medallists-csv"></a>

### `medallists.csv`

Athlete-level medallist record (2,315 rows). Team events are expanded to one row per squad member, so `team`, `team_gender` and `code_team` are populated only for team/couple events. Includes 47 rows flagged is_medallist=False (team squad members not credited as medallists) — filter is_medallist=True for official medallist counts. There is no single-column primary key.

**Domain:** core · **Rows:** 2,315 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "medallists.csv",
  "domain": "core",
  "description": "Athlete-level medallist record (2,315 rows). Team events are expanded to one row per squad member, so `team`, `team_gender` and `code_team` are populated only for team/couple events. Includes 47 rows flagged is_medallist=False (team squad members not credited as medallists) — filter is_medallist=True for official medallist counts. There is no single-column primary key.",
  "row_count": 2315,
  "primary_key": null,
  "attributes": {
    "medal_date": {
      "position": 1,
      "type": "string",
      "format": "iso-date",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": "2024-07-27",
      "description": "Date the medal was decided/awarded (YYYY-MM-DD)."
    },
    "medal_type": {
      "position": 2,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "Gold Medal",
      "description": "Medal colour label: 'Gold Medal', 'Silver Medal', 'Bronze Medal'."
    },
    "medal_code": {
      "position": 3,
      "type": "number",
      "format": "enum",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Numeric medal ordinal: 1 = Gold, 2 = Silver, 3 = Bronze. Nullable (1 row, TUNJUNG Gregoria Mariska, Bronze Medal). Stored as float because of the null."
    },
    "name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2053,
      "unique": false,
      "key_role": null,
      "value": "EVENEPOEL Remco",
      "description": "Athlete display name for this medallist row, usually 'SURNAME Given'."
    },
    "gender": {
      "position": 5,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Male",
      "description": "Athlete gender: 'Male' or 'Female'."
    },
    "country_code": {
      "position": 6,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": false,
      "key_role": "foreign_key",
      "value": "BEL",
      "description": "NOC/delegation code of the athlete/team. FK -> nocs.csv.code (all 92 distinct values matched)."
    },
    "country": {
      "position": 7,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": false,
      "key_role": null,
      "value": "Belgium",
      "description": "Short country display name for `country_code`."
    },
    "country_long": {
      "position": 8,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": false,
      "key_role": null,
      "value": "Belgium",
      "description": "Long country display name for `country_code`."
    },
    "nationality_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 92,
      "unique": false,
      "key_role": "foreign_key",
      "value": "BEL",
      "description": "NOC code of nationality; FK -> nocs.csv.code (all 92 distinct non-null values matched). Nullable (1 row)."
    },
    "nationality": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 92,
      "unique": false,
      "key_role": null,
      "value": "Belgium",
      "description": "Short nationality display name. Nullable (1 row)."
    },
    "nationality_long": {
      "position": 11,
      "type": "string",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 92,
      "unique": false,
      "key_role": null,
      "value": "Belgium",
      "description": "Long nationality display name. Nullable (1 row)."
    },
    "team": {
      "position": 12,
      "type": "string",
      "nullable": true,
      "null_count": 760,
      "distinct_count": 101,
      "unique": false,
      "key_role": null,
      "value": "People's Republic of China",
      "description": "Team or pair display label for team/couple events (e.g. 'United States of America', \"LIU Hao / JI Bowen\"). Null for individual events (760 rows)."
    },
    "team_gender": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 760,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Team/category code for team/couple events: W, M, X, O. Null for individual events (760 rows)."
    },
    "discipline": {
      "position": 14,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "Cycling Road",
      "description": "Sport/discipline display name (45 distinct). FK -> events.sport (all 45 matched); part of composite FK with `event` to events.(sport,event)."
    },
    "event": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 288,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Individual Time Trial",
      "description": "Event name within the discipline (288 distinct). Composite FK (discipline, event) -> events.(sport, event) holds for all 2,315 rows."
    },
    "event_type": {
      "position": 16,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": "ATH",
      "description": "Event-format classification: ATH (individual), HATH (head-to-head individual), TEAM (team), HTEAM (head-to-head team), COUP (couple/pair), HCOUP (head-to-head couple/pair). Determines whether team fields are populated."
    },
    "url_event": {
      "position": 17,
      "type": "string",
      "format": "relative-url",
      "nullable": true,
      "null_count": 21,
      "distinct_count": 489,
      "unique": false,
      "key_role": null,
      "value": "/en/paris-2024/results/cycling-road/men-s-individual-time-trial/fnl-000100--",
      "description": "Relative Olympics.com results path for the event/medal match (starts with '/en/paris-2024/...'). Nullable (21 rows)."
    },
    "birth_date": {
      "position": 18,
      "type": "string",
      "format": "iso-date",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1748,
      "unique": false,
      "key_role": null,
      "value": "2000-01-25",
      "description": "Athlete date of birth (YYYY-MM-DD)."
    },
    "code_athlete": {
      "position": 19,
      "type": "string",
      "format": "numeric-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2054,
      "unique": false,
      "key_role": "foreign_key",
      "value": "1903136",
      "description": "Athlete identifier (numeric-looking string). FK -> athletes.csv.code (all 2,054 distinct values matched)."
    },
    "code_team": {
      "position": 20,
      "type": "string",
      "format": "code",
      "nullable": true,
      "null_count": 760,
      "distinct_count": 284,
      "unique": false,
      "key_role": "foreign_key",
      "value": "DIVW3MTEAM2-CHN01",
      "description": "Team identifier for team/couple events. FK -> teams.csv.code (all 284 distinct non-null values matched). Null for individual events (760 rows, same rows where `team` is null)."
    },
    "is_medallist": {
      "position": 21,
      "type": "boolean",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": true,
      "description": "True for official medallists (2,268 rows); False for 47 team-squad rows that appear with a medal_type context but are not counted as medallists. Filter is_medallist = true for medal tallies."
    }
  },
  "column_groups": {
    "name|code_athlete": "AMI|1953038",
    "country_code|country|country_long": "AIN|AIN|AIN",
    "nationality_code|nationality|nationality_long": "CUB|Cuba|Cuba",
    "team|code_team": "Fiji|RU7MTEAM7---FIJ01"
  },
  "column_group_descriptions": {
    "name|code_athlete": "Display name and athlete code for the same athlete.",
    "country_code|country|country_long": "Three representations of the athlete's delegation country: NOC code, short name and long name.",
    "nationality_code|nationality|nationality_long": "Three representations of nationality: NOC code, short name and long name.",
    "team|code_team": "Display label and team code for the same team/pair (present only for team/couple events)."
  },
  "foreign_keys": [
    {
      "id": "medallists.csv:code_athlete->athletes.csv:code",
      "columns": [
        "code_athlete"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2054,
        "total": 2054,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Athlete identifier -> athletes.code. Complete: 2,054/2,054 distinct matched."
    },
    {
      "id": "medallists.csv:code_team->teams.csv:code",
      "columns": [
        "code_team"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 284,
        "total": 284,
        "unmatched": 0,
        "null_rows": 760
      },
      "description": "Team identifier for team/couple events -> teams.code. Complete for non-null values: 284/284 distinct matched; null on 760 individual-event rows."
    },
    {
      "id": "medallists.csv:country_code->nocs.csv:code",
      "columns": [
        "country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 92,
        "total": 92,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Athlete/team delegation NOC -> nocs.code. Complete: 92/92 distinct matched."
    },
    {
      "id": "medallists.csv:nationality_code->nocs.csv:code",
      "columns": [
        "nationality_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 92,
        "total": 92,
        "unmatched": 0,
        "null_rows": 1
      },
      "description": "Athlete nationality NOC -> nocs.code. Complete for non-null values: 92/92 distinct matched; 1 null."
    },
    {
      "id": "medallists.csv:discipline->events.csv:sport",
      "columns": [
        "discipline"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 45,
        "total": 45,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Sport/discipline display name -> events.sport. Complete: 45/45 distinct matched."
    },
    {
      "id": "medallists.csv:discipline+event->events.csv:sport+event",
      "columns": [
        "discipline",
        "event"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 2315,
        "total": 2315,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (sport, event name) -> events.(sport, event). Complete for all 2,315 rows."
    }
  ],
  "notes": [
    "No primary key: a team event contributes one row per squad member. Row identity is a combination of athlete, event and medal context, not a single column.",
    "Filter `is_medallist = true` for the 2,268 official medallist rows; the 47 False rows are team-squad members (only in TEAM/HTEAM events).",
    "Team fields (`team`, `team_gender`, `code_team`) are null for all 760 individual-event rows; `code_team` is non-null exactly when `team` is non-null.",
    "`medal_code` is float because one Bronze row (TUNJUNG Gregoria Mariska) has null medal_code; `nationality_code`/`nationality`/`nationality_long` are also null on that row.",
    "`url_event` is a relative path with 21 nulls. `code_athlete` is numeric-looking text; keep it as a string to avoid type mismatches with other identifier columns."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `medal_type` | string | 3 | `Bronze Medal`, `Gold Medal`, `Silver Medal` |
| `medal_code` | number | 3 | `1.0`, `2.0`, `3.0` |
| `gender` | string | 2 | `Female`, `Male` |
| `team_gender` | string | 4 | `M`, `O`, `W`, `X` |
| `event_type` | string | 6 | `ATH`, `COUP`, `HATH`, `HCOUP`, `HTEAM`, `TEAM` |
| `is_medallist` | boolean | 2 | `false`, `true` |

**Notes**

- No primary key: a team event contributes one row per squad member. Row identity is a combination of athlete, event and medal context, not a single column.
- Filter `is_medallist = true` for the 2,268 official medallist rows; the 47 False rows are team-squad members (only in TEAM/HTEAM events).
- Team fields (`team`, `team_gender`, `code_team`) are null for all 760 individual-event rows; `code_team` is non-null exactly when `team` is non-null.
- `medal_code` is float because one Bronze row (TUNJUNG Gregoria Mariska) has null medal_code; `nationality_code`/`nationality`/`nationality_long` are also null on that row.
- `url_event` is a relative path with 21 nulls. `code_athlete` is numeric-looking text; keep it as a string to avoid type mismatches with other identifier columns.

<a id="obj-medals-csv"></a>

### `medals.csv`

Medal-winning competitor entries at one row per winning competitor (athlete or team/pair) per event (1,044 rows, 992 distinct competitor codes; an athlete/team can win several medals). `code` is POLYMORPHIC: athlete code for event_type ATH/HATH, team code for TEAM/HTEAM/COUP/HCOUP. Use `event_type` to choose the target table. There is no single-column primary key.

**Domain:** core · **Rows:** 1,044 · **Attributes:** 13 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "medals.csv",
  "domain": "core",
  "description": "Medal-winning competitor entries at one row per winning competitor (athlete or team/pair) per event (1,044 rows, 992 distinct competitor codes; an athlete/team can win several medals). `code` is POLYMORPHIC: athlete code for event_type ATH/HATH, team code for TEAM/HTEAM/COUP/HCOUP. Use `event_type` to choose the target table. There is no single-column primary key.",
  "row_count": 1044,
  "primary_key": null,
  "attributes": {
    "medal_type": {
      "position": 1,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "Gold Medal",
      "description": "Medal colour label: 'Gold Medal', 'Silver Medal', 'Bronze Medal'."
    },
    "medal_code": {
      "position": 2,
      "type": "number",
      "format": "enum",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Numeric medal ordinal: 1 = Gold, 2 = Silver, 3 = Bronze. Nullable (1 row, same Tunjung bronze row as medallists.csv); stored as float because of the null."
    },
    "medal_date": {
      "position": 3,
      "type": "string",
      "format": "iso-date",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": "2024-07-27",
      "description": "Date the medal was decided/awarded (YYYY-MM-DD)."
    },
    "name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 810,
      "unique": false,
      "key_role": null,
      "value": "Remco EVENEPOEL",
      "description": "Competitor display name: athlete name for individual events, team/pair label for team/couple events."
    },
    "gender": {
      "position": 5,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Competitor/team gender code: M, W, X, O."
    },
    "discipline": {
      "position": 6,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 45,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "Cycling Road",
      "description": "Sport/discipline display name (45 distinct). FK -> events.sport; part of composite FK with `event` to events.(sport,event)."
    },
    "event": {
      "position": 7,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 288,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Individual Time Trial",
      "description": "Event name within the discipline (288 distinct). Composite FK (discipline, event) -> events.(sport, event) holds for all 1,044 rows."
    },
    "event_type": {
      "position": 8,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": "ATH",
      "description": "Event-format classification: ATH (individual), HATH (head-to-head individual), TEAM (team), HTEAM (head-to-head team), COUP (couple/pair), HCOUP (head-to-head couple/pair). Also tells whether `code` points to athletes.csv or teams.csv."
    },
    "url_event": {
      "position": 9,
      "type": "string",
      "format": "relative-url",
      "nullable": true,
      "null_count": 9,
      "distinct_count": 489,
      "unique": false,
      "key_role": null,
      "value": "/en/paris-2024/results/cycling-road/men-s-individual-time-trial/fnl-000100--",
      "description": "Relative Olympics.com results path for the event/medal match. Nullable (9 rows)."
    },
    "code": {
      "position": 10,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 992,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1903136",
      "description": "Polymorphic competitor identifier: athlete code (athletes.csv.code) when event_type is ATH/HATH; team or pair code (teams.csv.code) when event_type is TEAM/HTEAM/COUP/HCOUP. All 992 distinct codes resolve across the two targets under the event_type condition."
    },
    "country_code": {
      "position": 11,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": false,
      "key_role": "foreign_key",
      "value": "BEL",
      "description": "NOC/delegation code of the competitor. FK -> nocs.csv.code (all 92 distinct values matched)."
    },
    "country": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": false,
      "key_role": null,
      "value": "Belgium",
      "description": "Short country display name for `country_code`."
    },
    "country_long": {
      "position": 13,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": false,
      "key_role": null,
      "value": "Belgium",
      "description": "Long country display name for `country_code`."
    }
  },
  "column_groups": {
    "name|code": "AMI|1953038",
    "country_code|country|country_long": "AIN|AIN|AIN"
  },
  "column_group_descriptions": {
    "name|code": "Display name and polymorphic competitor code for the same competitor.",
    "country_code|country|country_long": "Three representations of the competitor's delegation country: NOC code, short name and long name."
  },
  "foreign_keys": [
    {
      "id": "medals.csv:code->athletes.csv:code#0",
      "columns": [
        "code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "event_type in ['ATH', 'HATH']",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 708,
        "total": 708,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Polymorphic `code` -> athletes.code ONLY when event_type is ATH or HATH (individual events). Complete for that branch: 708/708 distinct codes matched."
    },
    {
      "id": "medals.csv:code->teams.csv:code#1",
      "columns": [
        "code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "event_type in ['TEAM', 'HTEAM', 'COUP', 'HCOUP']",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 284,
        "total": 284,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Polymorphic `code` -> teams.code ONLY when event_type is TEAM, HTEAM, COUP or HCOUP (team/couple events). Complete for that branch: 284/284 distinct codes matched."
    },
    {
      "id": "medals.csv:country_code->nocs.csv:code",
      "columns": [
        "country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 92,
        "total": 92,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Competitor delegation NOC -> nocs.code. Complete: 92/92 distinct matched."
    },
    {
      "id": "medals.csv:discipline->events.csv:sport",
      "columns": [
        "discipline"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 45,
        "total": 45,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Sport/discipline display name -> events.sport. Complete: 45/45 distinct matched."
    },
    {
      "id": "medals.csv:discipline+event->events.csv:sport+event",
      "columns": [
        "discipline",
        "event"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 1044,
        "total": 1044,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (sport, event name) -> events.(sport, event). Complete for all 1,044 rows."
    }
  ],
  "notes": [
    "No primary key. 1,044 rows vs 992 distinct `code` values because one competitor can win several medals.",
    "`code` is polymorphic: resolve via event_type in (ATH, HATH) -> athletes.csv.code; event_type in (TEAM, HTEAM, COUP, HCOUP) -> teams.csv.code. Coverage is 100% in both branches (442 + 266 = 708 distinct athlete codes; 16 + 21 + 100 + 147 = 284 distinct team codes).",
    "`medals.csv` is competitor-level, whereas `medallists.csv` is athlete-level (team rows expanded to squad members). Counts are not interchangeable.",
    "One bronze row has null `medal_code` (Tunjung, Badminton Women's Singles); `url_event` is null for 9 rows."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `medal_type` | string | 3 | `Bronze Medal`, `Gold Medal`, `Silver Medal` |
| `medal_code` | number | 6 | `1.0`, `1.0`, `2.0`, `2.0`, `3.0`, `3.0` |
| `gender` | string | 4 | `M`, `O`, `W`, `X` |
| `event_type` | string | 6 | `ATH`, `COUP`, `HATH`, `HCOUP`, `HTEAM`, `TEAM` |

**Notes**

- No primary key. 1,044 rows vs 992 distinct `code` values because one competitor can win several medals.
- `code` is polymorphic: resolve via event_type in (ATH, HATH) -> athletes.csv.code; event_type in (TEAM, HTEAM, COUP, HCOUP) -> teams.csv.code. Coverage is 100% in both branches (442 + 266 = 708 distinct athlete codes; 16 + 21 + 100 + 147 = 284 distinct team codes).
- `medals.csv` is competitor-level, whereas `medallists.csv` is athlete-level (team rows expanded to squad members). Counts are not interchangeable.
- One bronze row has null `medal_code` (Tunjung, Badminton Women's Singles); `url_event` is null for 9 rows.

<a id="obj-medals-total-csv"></a>

### `medals_total.csv`

Aggregated medal table by NOC: one row per medal-winning country (92 rows), with Gold/Silver/Bronze counts and Total. Primary key is `country_code`; the medal column names contain spaces and must be preserved exactly.

**Domain:** core · **Rows:** 92 · **Attributes:** 7 · **Primary key:** `country_code` · **Foreign keys:** 1

```json
{
  "file": "medals_total.csv",
  "domain": "core",
  "description": "Aggregated medal table by NOC: one row per medal-winning country (92 rows), with Gold/Silver/Bronze counts and Total. Primary key is `country_code`; the medal column names contain spaces and must be preserved exactly.",
  "row_count": 92,
  "primary_key": [
    "country_code"
  ],
  "attributes": {
    "country_code": {
      "position": 1,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": true,
      "key_role": "primary_key",
      "value": "USA",
      "description": "NOC/delegation code. Primary key (92 distinct, all non-null). FK -> nocs.csv.code (all matched)."
    },
    "country": {
      "position": 2,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": true,
      "key_role": null,
      "value": "United States",
      "description": "Short country display name for `country_code`."
    },
    "country_long": {
      "position": 3,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 92,
      "unique": true,
      "key_role": null,
      "value": "United States of America",
      "description": "Long country display name for `country_code`."
    },
    "Gold Medal": {
      "position": 4,
      "type": "integer",
      "format": "count",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "value": 40,
      "description": "Number of gold medals won by the NOC (column name includes a space)."
    },
    "Silver Medal": {
      "position": 5,
      "type": "integer",
      "format": "count",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": 44,
      "description": "Number of silver medals won by the NOC (column name includes a space)."
    },
    "Bronze Medal": {
      "position": 6,
      "type": "integer",
      "format": "count",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": null,
      "value": 42,
      "description": "Number of bronze medals won by the NOC (column name includes a space)."
    },
    "Total": {
      "position": 7,
      "type": "integer",
      "format": "count",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 27,
      "unique": false,
      "key_role": null,
      "value": 126,
      "description": "Total medals for the NOC; equals Gold Medal + Silver Medal + Bronze Medal (column name is capitalised)."
    }
  },
  "column_groups": {
    "country_code|country|country_long": "AIN|AIN|AIN"
  },
  "column_group_descriptions": {
    "country_code|country|country_long": "Three representations of the NOC's country: NOC code, short name and long name."
  },
  "foreign_keys": [
    {
      "id": "medals_total.csv:country_code->nocs.csv:code",
      "columns": [
        "country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 92,
        "total": 92,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "NOC code -> nocs.code. Complete: 92/92 distinct matched."
    }
  ],
  "notes": [
    "One row per medal-winning NOC (92 rows), sorted by medal table order in the source.",
    "Column names 'Gold Medal', 'Silver Medal', 'Bronze Medal' contain spaces; quote them in SQL/pandas."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

No attribute has ≤ 12 distinct non-null values (or the attribute is constant-null).

**Notes**

- One row per medal-winning NOC (92 rows), sorted by medal table order in the source.
- Column names 'Gold Medal', 'Silver Medal', 'Bronze Medal' contain spaces; quote them in SQL/pandas.

<a id="obj-results-3x3-basketball-csv"></a>

### `results/3x3 Basketball.csv`

Result rows for 3x3 Basketball (BK3): 136 rows, 2 event_name value(s), participant rows: 136 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 136 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/3x3 Basketball.csv",
  "domain": "results",
  "description": "Result rows for 3x3 Basketball (BK3): 136 rows, 2 event_name value(s), participant rows: 136 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 136,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 68,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-30T18:59:05+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 68,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BK3MTEAM3-------------GPA-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BK3MTEAM3",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Pool Round",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "value": "Pool Round",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "3x3 Basketball",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: '3x3 Basketball'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "BK3",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'BK3'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "La Concorde 1",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "BK3MTEAM3---LAT01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "value": "Latvia",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": "foreign_key",
      "value": "LAT",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "value": "Latvia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 21,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "3x3 Basketball|BK3",
    "event_code|event_name": "BK3MTEAM3|Men",
    "stage_code|event_stage|stage": "BK3MTEAM3-------------SFNL000200--|Men's Semifinal|Semifinal",
    "participant_country_code|participant_country": "CHN|China",
    "participant_code|participant_name": "BK3WTEAM3---ESP01|Spain"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/3x3 Basketball.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant '3x3 Basketball') -> events.sport. Complete for this file."
    },
    {
      "id": "results/3x3 Basketball.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 136,
        "total": 136,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/3x3 Basketball.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 13,
        "total": 13,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/3x3 Basketball.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 16,
        "total": 16,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/3x3 Basketball.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `BK3MTEAM3`, `BK3WTEAM3` |
| `event_name` | string | 2 | `Men`, `Women` |
| `event_stage` | string | 10 | `Men's Bronze Medal Game`, `Men's Gold Medal Game`, `Men's Play-in Games`, `Men's Pool Round`, `Men's Semifinal`, `Women's Bronze Medal Game`, `Women's Gold Medal Game`, `Women's Play-in Games`, `Women's Pool Round`, `Women's Semifinal` |
| `stage` | string | 5 | `Bronze Medal Game`, `Gold Medal Game`, `Play-in Game`, `Pool Round`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `3x3 Basketball` |
| `discipline_code` | string | 1 | `BK3` |
| `venue` | string | 1 | `La Concorde 1` |
| `participant_type` | string | 1 | `Team` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-archery-csv"></a>

### `results/Archery.csv`

Result rows for Archery (ARC): 515 rows, 5 event_name value(s), participant rows: 384 Person, 131 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 515 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Archery.csv",
  "domain": "results",
  "description": "Result rows for Archery (ARC): 515 rows, 5 event_name value(s), participant rows: 384 Person, 131 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 515,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 112,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-25T16:35:29+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 173,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "ARCMINDIVID-----------QUAL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "ARCMINDIVID",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Individual",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 34,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Individual Ranking Round",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "value": "Ranking Round",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Archery",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Archery'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "ARC",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'ARC'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Invalides",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 179,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1902135",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 157,
      "unique": false,
      "key_role": null,
      "value": "KIM Woojin",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 53,
      "unique": false,
      "key_role": "foreign_key",
      "value": "KOR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 53,
      "unique": false,
      "key_role": null,
      "value": "Korea",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 336,
      "distinct_count": 64,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 113,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 686,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 179,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "qualification_mark": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 499,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 64,
      "unique": false,
      "key_role": null,
      "value": 8.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 22,
      "type": "string",
      "format": "text",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 128,
      "unique": false,
      "key_role": null,
      "value": "4B",
      "description": "Bib/competition number worn by the participant. Nullable in some files. Stored as text in this file (contains non-numeric values)."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Archery|ARC",
    "event_code|event_name": "ARCMTEAM3|Men's Team",
    "stage_code|event_stage|stage": "ARCMTEAM3-------------SFNL000100--|Men's Team Semifinal|Semifinal",
    "participant_country_code|participant_country": "CUB|Cuba",
    "participant_code|participant_name": "1894507|LI Adam"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Archery.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Archery') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Archery.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 515,
        "total": 515,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Archery.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 53,
        "total": 53,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Archery.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 128,
        "total": 128,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Archery.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 51,
        "total": 51,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Archery.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Archery.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS, SETS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 5 | `ARCMINDIVID`, `ARCMTEAM3`, `ARCWINDIVID`, `ARCWTEAM3`, `ARCXTEAM2` |
| `event_name` | string | 5 | `Men's Individual`, `Men's Team`, `Mixed Team`, `Women's Individual`, `Women's Team` |
| `stage` | string | 8 | `1/16 Elimination Round`, `1/32 Elimination Round`, `1/8 Elimination Round`, `Bronze Medal Match`, `Gold Medal Match`, `Quarterfinal`, `Ranking Round`, `Semifinal` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Archery` |
| `discipline_code` | string | 1 | `ARC` |
| `venue` | string | 1 | `Invalides` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 2 | `POINTS`, `SETS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `qualification_mark` | string | 1 | `Q` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS, SETS.

<a id="obj-results-artistic-gymnastics-csv"></a>

### `results/Artistic Gymnastics.csv`

Result rows for Artistic Gymnastics (GAR): 247 rows, 14 event_name value(s), participant rows: 215 Person, 32 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 247 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Artistic Gymnastics.csv",
  "domain": "results",
  "description": "Result rows for Artistic Gymnastics (GAR): 247 rows, 14 event_name value(s), participant rows: 215 Person, 32 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 247,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-31T20:13:54+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GARM1AA---------------FNL-000001--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GARM1AA",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's All-Around",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's All-Around Final",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Final",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Artistic Gymnastics",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Artistic Gymnastics'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "GAR",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'GAR'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 64,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Bercy Arena",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 122,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1896190",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 116,
      "unique": false,
      "key_role": null,
      "value": "DUNKEL Nils",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GER",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": false,
      "key_role": null,
      "value": "Germany",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 102,
      "distinct_count": 24,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 38,
      "distinct_count": 147,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 13.7,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_diff": {
      "position": 19,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 116,
      "distinct_count": 112,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 0.233,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "start_order": {
      "position": 20,
      "type": "number",
      "nullable": true,
      "null_count": 64,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 21,
      "type": "number",
      "nullable": true,
      "null_count": 16,
      "distinct_count": 107,
      "unique": false,
      "key_role": null,
      "value": 139.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Artistic Gymnastics|GAR",
    "event_code|event_name": "GARMTEAM|Men's Team",
    "stage_code|event_stage|stage": "GARMTEAM--------------FNL-000001--|Men's Team Final|Final",
    "participant_country_code|participant_country": "ITA|Italy",
    "participant_code|participant_name": "1918858|SU Weide"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Artistic Gymnastics.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Artistic Gymnastics') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Artistic Gymnastics.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 247,
        "total": 247,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Artistic Gymnastics.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 35,
        "total": 35,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Artistic Gymnastics.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 106,
        "total": 106,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Artistic Gymnastics.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 16,
        "total": 16,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Artistic Gymnastics.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 64
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Artistic Gymnastics.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 64
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: NO_SCORE, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `stage` | string | 2 | `Final`, `Final Results` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Artistic Gymnastics` |
| `discipline_code` | string | 1 | `GAR` |
| `venue` | string | 1 | `Bercy Arena` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 2 | `NO_SCORE`, `POINTS` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: NO_SCORE, POINTS.

<a id="obj-results-artistic-swimming-csv"></a>

### `results/Artistic Swimming.csv`

Result rows for Artistic Swimming (SWA): 93 rows, 2 event_name value(s), participant rows: 93 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 93 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Artistic Swimming.csv",
  "domain": "results",
  "description": "Result rows for Artistic Swimming (SWA): 93 rows, 2 event_name value(s), participant rows: 93 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 93,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-09T22:54:54+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SWAWTEAM2-------------FNL-000200--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SWAWTEAM2",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Duet",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Duet Technical Routine",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "value": "Technical Routine",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Artistic Swimming",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Artistic Swimming'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "SWA",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'SWA'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 28,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Aquatics Centre",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 28,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "SWAWTEAM2---CHN01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "value": "People's Republic of China",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": "foreign_key",
      "value": "CHN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "value": "China",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 17,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 91,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": 276.7867,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 92,
      "distinct_count": 1,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "DNS",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 9,
      "distinct_count": 84,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": 9.5334,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": true,
      "null_count": 28,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "value": 18.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Artistic Swimming|SWA",
    "event_code|event_name": "SWAWTEAM2|Duet",
    "stage_code|event_stage|stage": "SWAWTEAM2-------------FNL---------|Duet Final|Final Results",
    "participant_country_code|participant_country": "CHN|China",
    "participant_code|participant_name": "SWAWTEAM2---JPN01|Japan"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Artistic Swimming.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Artistic Swimming') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Artistic Swimming.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 93,
        "total": 93,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Artistic Swimming.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 18,
        "total": 18,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Artistic Swimming.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 28,
        "total": 28,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Artistic Swimming.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 28
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Artistic Swimming.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 28
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: IRM, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 5 | `2024-08-05T21:49:47+02:00`, `2024-08-06T21:27:51+02:00`, `2024-08-07T20:35:37+02:00`, `2024-08-09T22:54:54+02:00`, `2024-08-10T21:51:39+02:00` |
| `stage_code` | string | 7 | `SWAOTEAM8-------------FNL---------`, `SWAOTEAM8-------------FNL-000100--`, `SWAOTEAM8-------------FNL-000200--`, `SWAOTEAM8-------------FNL-000300--`, `SWAWTEAM2-------------FNL---------`, `SWAWTEAM2-------------FNL-000100--`, `SWAWTEAM2-------------FNL-000200--` |
| `event_code` | string | 2 | `SWAOTEAM8`, `SWAWTEAM2` |
| `event_name` | string | 2 | `Duet`, `Team` |
| `event_stage` | string | 7 | `Duet Final`, `Duet Free Routine`, `Duet Technical Routine`, `Team Acrobatic Routine`, `Team Final`, `Team Free Routine`, `Team Technical Routine` |
| `stage` | string | 4 | `Acrobatic Routine`, `Final Results`, `Free Routine`, `Technical Routine` |
| `gender` | string | 2 | `O`, `W` |
| `discipline_name` | string | 1 | `Artistic Swimming` |
| `discipline_code` | string | 1 | `SWA` |
| `venue` | string | 1 | `Aquatics Centre` |
| `participant_type` | string | 1 | `Team` |
| `result_type` | string | 2 | `IRM`, `POINTS` |
| `result_IRM` | string | 1 | `DNS` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: IRM, POINTS.

<a id="obj-results-athletics-csv"></a>

### `results/Athletics.csv`

Result rows for Athletics (ATH): 3339 rows, 48 event_name value(s), participant rows: 3193 Person, 146 Team; 3 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 3,339 · **Attributes:** 23 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Athletics.csv",
  "domain": "results",
  "description": "Result rows for Athletics (ATH): 3339 rows, 48 event_name value(s), participant rows: 3193 Person, 146 Team; 3 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 3339,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 278,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-03T17:48:06+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 306,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "ATHX4X400M------------RND1000200--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "ATHX4X400M",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "4 x 400m Relay Mixed",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 306,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "4 x 400m Relay Mixed Round 1 - Heat 2",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 55,
      "unique": false,
      "key_role": null,
      "value": "Round 1 - Heat 2",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "X",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Athletics",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Athletics'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "ATH",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'ATH'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 45,
      "distinct_count": 3,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Stade de France",
      "description": "Venue label for the result row. In this file, 3/3 distinct venue labels match venues.csv.venue and 3/3 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1788,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "ATHX4X400M--GBR01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1740,
      "unique": false,
      "key_role": null,
      "value": "Great Britain",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 199,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GBR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 199,
      "unique": false,
      "key_role": null,
      "value": "Great Britain",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 141,
      "distinct_count": 80,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 141,
      "distinct_count": 2501,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "3:10.61",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 3198,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DQ",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 3042,
      "distinct_count": 255,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "+0:51",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "qualification_mark": {
      "position": 21,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 2323,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 22,
      "type": "number",
      "nullable": true,
      "null_count": 45,
      "distinct_count": 91,
      "unique": false,
      "key_role": null,
      "value": 4.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 23,
      "type": "number",
      "nullable": true,
      "null_count": 146,
      "distinct_count": 1683,
      "unique": false,
      "key_role": null,
      "value": 223.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Athletics|ATH",
    "event_code|event_name": "ATHM100M|Men's 100m",
    "stage_code|event_stage|stage": "ATHMMARATHON----------FNL-000100--|Men's Marathon|Final",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1919111|HE Jie"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Athletics.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Athletics') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Athletics.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 3339,
        "total": 3339,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Athletics.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 199,
        "total": 199,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Athletics.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1683,
        "total": 1683,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Athletics.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 105,
        "total": 105,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Athletics.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 3,
        "total": 3,
        "unmatched": 0,
        "null_rows": 45
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Athletics.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 3,
        "total": 3,
        "unmatched": 0,
        "null_rows": 45
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 3/3 distinct labels match venues.csv.venue; 3/3 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: DISTANCE, IRM, POINTS, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Athletics` |
| `discipline_code` | string | 1 | `ATH` |
| `venue` | string | 3 | `Invalides`, `Stade de France`, `Trocadéro` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 4 | `DISTANCE`, `IRM`, `POINTS`, `TIME` |
| `result_IRM` | string | 4 | `DNF`, `DNS`, `DQ`, `NM` |
| `qualification_mark` | string | 5 | `Q`, `Re`, `q`, `qJ`, `qR` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 3/3 distinct labels match venues.csv.venue; 3/3 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: DISTANCE, IRM, POINTS, TIME.

<a id="obj-results-badminton-csv"></a>

### `results/Badminton.csv`

Result rows for Badminton (BDM): 404 rows, 5 event_name value(s), participant rows: 214 Person, 190 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 404 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Badminton.csv",
  "domain": "results",
  "description": "Result rows for Badminton (BDM): 404 rows, 5 event_name value(s), participant rows: 214 Person, 190 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 404,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 202,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T10:00:05+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 202,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BDMMDOUBLES-----------GPA-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BDMMDOUBLES",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Doubles",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 59,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Doubles Group Play Stage - Group A",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": null,
      "value": "Group Play Stage - Group A",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Badminton",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Badminton'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "BDM",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'BDM'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "La Chapelle Arena",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 128,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "BDMMDOUBLES-CHN02",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 128,
      "unique": false,
      "key_role": null,
      "value": "LIANG Wei Keng / WANG Chang",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 49,
      "unique": false,
      "key_role": "foreign_key",
      "value": "CHN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 49,
      "unique": false,
      "key_role": null,
      "value": "China",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 2,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 401,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "RET",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Badminton|BDM",
    "event_code|event_name": "BDMMDOUBLES|Men's Doubles",
    "stage_code|event_stage|stage": "BDMMDOUBLES-----------SFNL000100--|Men's Doubles Semifinal|Semifinal",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1913421|SHI Yu Qi"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Badminton.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Badminton') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Badminton.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 404,
        "total": 404,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Badminton.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 49,
        "total": 49,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Badminton.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 80,
        "total": 80,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Badminton.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 48,
        "total": 48,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Badminton.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 5 | `BDMMDOUBLES`, `BDMMSINGLES`, `BDMWDOUBLES`, `BDMWSINGLES`, `BDMXDOUBLES` |
| `event_name` | string | 5 | `Men's Doubles`, `Men's Singles`, `Mixed Doubles`, `Women's Doubles`, `Women's Singles` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Badminton` |
| `discipline_code` | string | 1 | `BDM` |
| `venue` | string | 1 | `La Chapelle Arena` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result` | integer | 3 | `0`, `1`, `2` |
| `result_type` | string | 2 | `IRM_POINTS`, `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `result_IRM` | string | 1 | `RET` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS.

<a id="obj-results-basketball-csv"></a>

### `results/Basketball.csv`

Result rows for Basketball (BKB): 104 rows, 2 event_name value(s), participant rows: 104 Team; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 104 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Basketball.csv",
  "domain": "results",
  "description": "Result rows for Basketball (BKB): 104 rows, 2 event_name value(s), participant rows: 104 Team; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 104,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 52,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T12:56:50+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 52,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BKBMTEAM5-------------GPA-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BKBMTEAM5",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Group Phase - Group A",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "value": "Group Phase - Group A",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Basketball",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Basketball'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "BKB",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'BKB'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Pierre Mauroy Stadium",
      "description": "Venue label for the result row. In this file, 2/2 distinct venue labels match venues.csv.venue and 2/2 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "BKBMTEAM5---AUS01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AUS",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 47,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 92,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Basketball|BKB",
    "event_code|event_name": "BKBMTEAM5|Men",
    "stage_code|event_stage|stage": "BKBMTEAM5-------------SFNL000100--|Men's Semifinal|Semifinal",
    "participant_country_code|participant_country": "ESP|Spain",
    "participant_code|participant_name": "BKBMTEAM5---ESP01|Spain"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Basketball.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Basketball') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Basketball.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 104,
        "total": 104,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Basketball.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 15,
        "total": 15,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Basketball.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 24,
        "total": 24,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Basketball.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Basketball.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `BKBMTEAM5`, `BKBWTEAM5` |
| `event_name` | string | 2 | `Men`, `Women` |
| `stage` | string | 7 | `Bronze Medal Game`, `Gold Medal Game`, `Group Phase - Group A`, `Group Phase - Group B`, `Group Phase - Group C`, `Quarterfinal`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Basketball` |
| `discipline_code` | string | 1 | `BKB` |
| `venue` | string | 2 | `Bercy Arena`, `Pierre Mauroy Stadium` |
| `participant_type` | string | 1 | `Team` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-beach-volleyball-csv"></a>

### `results/Beach Volleyball.csv`

Result rows for Beach Volleyball (VBV): 216 rows, 2 event_name value(s), participant rows: 216 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 216 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Beach Volleyball.csv",
  "domain": "results",
  "description": "Result rows for Beach Volleyball (VBV): 216 rows, 2 event_name value(s), participant rows: 216 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 216,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 108,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T14:46:36+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 108,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "VBVMTEAM2-------------GPD-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "VBVMTEAM2",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Preliminary Phase - Pool D",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "value": "Preliminary Phase - Pool D",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Beach Volleyball",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Beach Volleyball'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "VBV",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'VBV'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Eiffel Tower Stadium",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "VBVMTEAM2---USA01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": null,
      "value": "Partain/Benesh",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 25,
      "unique": false,
      "key_role": "foreign_key",
      "value": "USA",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 25,
      "unique": false,
      "key_role": null,
      "value": "United States",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 0,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "L",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 215,
      "distinct_count": 1,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "INJ",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "start_order": {
      "position": 20,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Beach Volleyball|VBV",
    "event_code|event_name": "VBVMTEAM2|Men",
    "stage_code|event_stage|stage": "VBVMTEAM2-------------SFNL000200--|Men's Semifinal|Semifinal",
    "participant_country_code|participant_country": "CUB|Cuba",
    "participant_code|participant_name": "VBVMTEAM2---NOR01|Mol/Sorum"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Beach Volleyball.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Beach Volleyball') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Beach Volleyball.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 216,
        "total": 216,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Beach Volleyball.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 25,
        "total": 25,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Beach Volleyball.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 48,
        "total": 48,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Beach Volleyball.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Beach Volleyball.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `VBVMTEAM2`, `VBVWTEAM2` |
| `event_name` | string | 2 | `Men`, `Women` |
| `stage` | string | 12 | `Bronze Medal Match`, `Gold Medal Match`, `Lucky loser round`, `Preliminary Phase - Pool A`, `Preliminary Phase - Pool B`, `Preliminary Phase - Pool C`, `Preliminary Phase - Pool D`, `Preliminary Phase - Pool E`, `Preliminary Phase - Pool F`, `Quarterfinal`, `Round of 16`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Beach Volleyball` |
| `discipline_code` | string | 1 | `VBV` |
| `venue` | string | 1 | `Eiffel Tower Stadium` |
| `participant_type` | string | 1 | `Team` |
| `result` | integer | 3 | `0`, `1`, `2` |
| `result_type` | string | 2 | `IRM_POINTS`, `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `result_IRM` | string | 1 | `INJ` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS.

<a id="obj-results-boxing-csv"></a>

### `results/Boxing.csv`

Result rows for Boxing (BOX): 470 rows, 13 event_name value(s), participant rows: 470 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 470 · **Attributes:** 18 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Boxing.csv",
  "domain": "results",
  "description": "Result rows for Boxing (BOX): 470 rows, 13 event_name value(s), participant rows: 470 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 470,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 235,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-29T12:54:44+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 235,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BOXMO92KG-------------8FNL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BOXMO92KG",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's +92kg",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 62,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's +92kg - Preliminaries - Round of 16",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "value": "Preliminaries - Round of 16",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Boxing",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Boxing'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "BOX",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'BOX'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "North Paris Arena",
      "description": "Venue label for the result row. In this file, 1/2 distinct venue labels match venues.csv.venue and 2/2 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 248,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1955634",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 248,
      "unique": false,
      "key_role": null,
      "value": "EDWARDS Joshua",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 69,
      "unique": false,
      "key_role": "foreign_key",
      "value": "USA",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 69,
      "unique": false,
      "key_role": null,
      "value": "United States",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 10,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 1,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "L",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Boxing|BOX",
    "event_code|event_name": "BOXM51KG|Men's 51kg",
    "stage_code|event_stage|stage": "BOXM51KG--------------FNL-000100--|Men's 51kg - Final|Final",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1926833|WU Yu"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Boxing.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Boxing') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Boxing.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 470,
        "total": 470,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Boxing.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 69,
        "total": 69,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Boxing.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 248,
        "total": 248,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Boxing.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Boxing.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 2,
        "unmatched": 1,
        "null_rows": 0
      },
      "unmatched_examples": [
        "Roland-Garros Stadium"
      ],
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 1/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS, RM."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `stage` | string | 5 | `Final`, `Preliminaries - Round of 16`, `Preliminaries - Round of 32`, `Quarterfinal`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Boxing` |
| `discipline_code` | string | 1 | `BOX` |
| `venue` | string | 2 | `North Paris Arena`, `Roland-Garros Stadium` |
| `participant_type` | string | 1 | `Person` |
| `result` | integer | 6 | `0`, `1`, `2`, `3`, `4`, `5` |
| `result_type` | string | 2 | `POINTS`, `RM` |
| `result_WLT` | string | 2 | `L`, `W` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 1/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS, RM.

<a id="obj-results-breaking-csv"></a>

### `results/Breaking.csv`

Result rows for Breaking (BKG): 130 rows, 2 event_name value(s), participant rows: 130 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 130 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Breaking.csv",
  "domain": "results",
  "description": "Result rows for Breaking (BKG): 130 rows, 2 event_name value(s), participant rows: 130 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 130,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 65,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-10T16:06:18+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 65,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BKGMINDIVID-----------GPA-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BKGMINDIVID",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "B-Boys",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 25,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "B-Boys Round Robin - Group A",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "value": "Round Robin - Group A",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Breaking",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Breaking'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "BKG",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'BKG'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "La Concorde 1",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 33,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1953037",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 33,
      "unique": false,
      "key_role": null,
      "value": "SHIGEKIX",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": "foreign_key",
      "value": "JPN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": "Japan",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 1,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 96,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 129,
      "distinct_count": 1,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "DSQ",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "start_order": {
      "position": 20,
      "type": "string",
      "format": "text",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "RED",
      "description": "Start order / lane / bout order within the stage. Nullable in some files. Stored as text in this file (contains non-numeric values)."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Breaking|BKG",
    "event_code|event_name": "BKGMINDIVID|B-Boys",
    "stage_code|event_stage|stage": "BKGMINDIVID-----------SFNL000100--|B-Boys Semifinal 1|Semifinal 1",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1965474|LEE"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Breaking.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Breaking') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Breaking.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 130,
        "total": 130,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Breaking.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 16,
        "total": 16,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Breaking.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 33,
        "total": 33,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Breaking.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `BKGMINDIVID`, `BKGWINDIVID` |
| `event_name` | string | 2 | `B-Boys`, `B-Girls` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Breaking` |
| `discipline_code` | string | 1 | `BKG` |
| `venue` | string | 1 | `La Concorde 1` |
| `participant_type` | string | 1 | `Person` |
| `result` | integer | 4 | `0`, `1`, `2`, `3` |
| `result_type` | string | 2 | `IRM`, `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `result_IRM` | string | 1 | `DSQ` |
| `start_order` | string | 2 | `BLUE`, `RED` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM, POINTS.

<a id="obj-results-canoe-slalom-csv"></a>

### `results/Canoe Slalom.csv`

Result rows for Canoe Slalom (CSL): 613 rows, 6 event_name value(s), participant rows: 613 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 613 · **Attributes:** 23 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Canoe Slalom.csv",
  "domain": "results",
  "description": "Result rows for Canoe Slalom (CSL): 613 rows, 6 event_name value(s), participant rows: 613 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 613,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 82,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T15:57:24+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 82,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CSLMC1----------------HEAT000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CSLMC1",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Canoe Single",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 82,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Canoe Single Heats 1st Run",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 31,
      "unique": false,
      "key_role": null,
      "value": "Heats 1st Run",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Canoe Slalom",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Canoe Slalom'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "CSL",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'CSL'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Nautical St - White water",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 84,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1880479",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 84,
      "unique": false,
      "key_role": null,
      "value": "GESTIN Nicolas",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 32,
      "unique": false,
      "key_role": "foreign_key",
      "value": "FRA",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 32,
      "unique": false,
      "key_role": null,
      "value": "France",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 191,
      "distinct_count": 375,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "89.90",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 191,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 612,
      "distinct_count": 1,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "DNF",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 234,
      "distinct_count": 337,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 0.0,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "qualification_mark": {
      "position": 21,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 331,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "F",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 22,
      "type": "string",
      "format": "text",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 42,
      "unique": false,
      "key_role": null,
      "value": "19",
      "description": "Start order / lane / bout order within the stage. Nullable in some files. Stored as text in this file (contains non-numeric values)."
    },
    "bib": {
      "position": 23,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": null,
      "value": 2.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Canoe Slalom|CSL",
    "event_code|event_name": "CSLMX1|Men's Kayak Cross",
    "stage_code|event_stage|stage": "CSLMX1----------------FNL-000100--|Men's Kayak Cross Final|Final",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1927300|QUAN Xin"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Canoe Slalom.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Canoe Slalom') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Canoe Slalom.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 613,
        "total": 613,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Canoe Slalom.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 32,
        "total": 32,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Canoe Slalom.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 84,
        "total": 84,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Canoe Slalom.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: FAULT, IRM_RANK, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 6 | `CSLMC1`, `CSLMK1`, `CSLMX1`, `CSLWC1`, `CSLWK1`, `CSLWX1` |
| `event_name` | string | 6 | `Men's Canoe Single`, `Men's Kayak Cross`, `Men's Kayak Single`, `Women's Canoe Single`, `Women's Kayak Cross`, `Women's Kayak Single` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Canoe Slalom` |
| `discipline_code` | string | 1 | `CSL` |
| `venue` | string | 1 | `Nautical St - White water` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 3 | `FAULT`, `IRM_RANK`, `TIME` |
| `result_IRM` | string | 1 | `DNF` |
| `qualification_mark` | string | 7 | `F`, `H`, `QF`, `R1`, `RE`, `SF`, `SM` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: FAULT, IRM_RANK, TIME.

<a id="obj-results-canoe-sprint-csv"></a>

### `results/Canoe Sprint.csv`

Result rows for Canoe Sprint (CSP): 642 rows, 10 event_name value(s), participant rows: 366 Person, 276 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 642 · **Attributes:** 23 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Canoe Sprint.csv",
  "domain": "results",
  "description": "Result rows for Canoe Sprint (CSP): 642 rows, 10 event_name value(s), participant rows: 366 Person, 276 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 642,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 97,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-06T10:41:46+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 99,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CSPMC2-500M-----------HEAT000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CSPMC2-500M",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Canoe Double 500m",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 99,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Canoe Double 500m Heat 1",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": null,
      "value": "Heat 1",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Canoe Sprint",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Canoe Sprint'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "CSP",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'CSP'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Nautical St - Flat water",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 213,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "CSPMC2-500M-AIN01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 205,
      "unique": false,
      "key_role": null,
      "value": "PETROV Zakhar / KOROVASHKOV Alexey",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 50,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AIN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 50,
      "unique": false,
      "key_role": null,
      "value": "AIN",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 9,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 615,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "1:38.65",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 640,
      "distinct_count": 2,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "DNS",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 101,
      "distinct_count": 392,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 0.52,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "qualification_mark": {
      "position": 21,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 147,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SF",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 22,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 9,
      "unique": false,
      "key_role": null,
      "value": 8.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 23,
      "type": "number",
      "nullable": true,
      "null_count": 276,
      "distinct_count": 126,
      "unique": false,
      "key_role": null,
      "value": 73.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Canoe Sprint|CSP",
    "event_code|event_name": "CSPMK4-500M|Men's Kayak Four 500m",
    "stage_code|event_stage|stage": "CSPMK4-500M-----------HEAT000100--|Men's Kayak Four 500m Heat 1|Heat 1",
    "participant_country_code|participant_country": "AIN|AIN",
    "participant_code|participant_name": "1927393|LIU Hao"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Canoe Sprint.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Canoe Sprint') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Canoe Sprint.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 642,
        "total": 642,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Canoe Sprint.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 50,
        "total": 50,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Canoe Sprint.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 126,
        "total": 126,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Canoe Sprint.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 87,
        "total": 87,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Canoe Sprint.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 10 | `CSPMC1-1000M`, `CSPMC2-500M`, `CSPMK1-1000M`, `CSPMK2-500M`, `CSPMK4-500M`, `CSPWC1-200M`, `CSPWC2-500M`, `CSPWK1-500M`, `CSPWK2-500M`, `CSPWK4-500M` |
| `event_name` | string | 10 | `Men's Canoe Double 500m`, `Men's Canoe Single 1000m`, `Men's Kayak Double 500m`, `Men's Kayak Four 500m`, `Men's Kayak Single 1000m`, `Women's Canoe Double 500m`, `Women's Canoe Single 200m`, `Women's Kayak Double 500m`, `Women's Kayak Four 500m`, `Women's Kayak Single 500m` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Canoe Sprint` |
| `discipline_code` | string | 1 | `CSP` |
| `venue` | string | 1 | `Nautical St - Flat water` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `rank` | number | 9 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0`, `9.0` |
| `result_type` | string | 2 | `IRM`, `TIME` |
| `result_IRM` | string | 2 | `DNF`, `DNS` |
| `qualification_mark` | string | 6 | `FA`, `FB`, `FC`, `QF`, `SF`, `X` |
| `start_order` | number | 9 | `0.0`, `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, TIME.

<a id="obj-results-cycling-bmx-freestyle-csv"></a>

### `results/Cycling BMX Freestyle.csv`

Result rows for Cycling BMX Freestyle (BMF): 42 rows, 2 event_name value(s), participant rows: 42 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 42 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Cycling BMX Freestyle.csv",
  "domain": "results",
  "description": "Result rows for Cycling BMX Freestyle (BMF): 42 rows, 2 event_name value(s), participant rows: 42 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 42,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-30T16:39:52+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BMFMINDVFRST----------QUAL--------",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BMFMINDVFRST",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Park",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Park Qualification",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Qualification",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Cycling BMX Freestyle",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Cycling BMX Freestyle'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "BMF",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'BMF'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "La Concorde 2",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1912548",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": null,
      "value": "REILLY Kieran Darren David",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GBR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": null,
      "value": "Great Britain",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 42,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": 91.21,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "qualification_mark": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 24,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 20,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 9,
      "unique": false,
      "key_role": null,
      "value": 5.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Cycling BMX Freestyle|BMF",
    "event_code|event_name": "BMFMINDVFRST|Men's Park",
    "stage_code|event_stage|stage": "BMFMINDVFRST----------FNL-000100--|Men's Park Final|Final",
    "participant_country_code|participant_country": "JPN|Japan",
    "participant_code|participant_name": "1920571|SUN Jiaqi"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Cycling BMX Freestyle.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Cycling BMX Freestyle') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Cycling BMX Freestyle.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 42,
        "total": 42,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Cycling BMX Freestyle.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 17,
        "total": 17,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Cycling BMX Freestyle.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 24,
        "total": 24,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Cycling BMX Freestyle.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 4 | `2024-07-30T14:50:53+02:00`, `2024-07-30T16:39:52+02:00`, `2024-07-31T14:01:20+02:00`, `2024-07-31T15:27:30+02:00` |
| `stage_code` | string | 4 | `BMFMINDVFRST----------FNL-000100--`, `BMFMINDVFRST----------QUAL--------`, `BMFWINDVFRST----------FNL-000100--`, `BMFWINDVFRST----------QUAL--------` |
| `event_code` | string | 2 | `BMFMINDVFRST`, `BMFWINDVFRST` |
| `event_name` | string | 2 | `Men's Park`, `Women's Park` |
| `event_stage` | string | 4 | `Men's Park Final`, `Men's Park Qualification`, `Women's Park Final`, `Women's Park Qualification` |
| `stage` | string | 2 | `Final`, `Qualification` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Cycling BMX Freestyle` |
| `discipline_code` | string | 1 | `BMF` |
| `venue` | string | 1 | `La Concorde 2` |
| `participant_type` | string | 1 | `Person` |
| `rank` | number | 12 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0`, `9.0`, `10.0`, `11.0`, `12.0` |
| `result_type` | string | 1 | `POINTS` |
| `qualification_mark` | string | 1 | `Q` |
| `start_order` | number | 9 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0`, `9.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: POINTS.

<a id="obj-results-cycling-bmx-racing-csv"></a>

### `results/Cycling BMX Racing.csv`

Result rows for Cycling BMX Racing (BMX): 272 rows, 2 event_name value(s), participant rows: 272 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 272 · **Attributes:** 23 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Cycling BMX Racing.csv",
  "domain": "results",
  "description": "Result rows for Cycling BMX Racing (BMX): 272 rows, 2 event_name value(s), participant rows: 272 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 272,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-01T20:14:18+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 34,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BMXMINDVRACE----------QFNL000101--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "BMXMINDVRACE",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 34,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men, Quarterfinals Run 1 Heat 1",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": null,
      "value": "Quarterfinals Run 1 Heat 1",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Cycling BMX Racing",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Cycling BMX Racing'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "BMX",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'BMX'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "BMX Stadium",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1895661",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": null,
      "value": "DAUDET Joris",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 23,
      "unique": false,
      "key_role": "foreign_key",
      "value": "FRA",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 23,
      "unique": false,
      "key_role": null,
      "value": "France",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 14,
      "distinct_count": 257,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "31.692",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 258,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DNF",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 48,
      "distinct_count": 214,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "+0.287",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "qualification_mark": {
      "position": 21,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 264,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 22,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 23,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 46,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Cycling BMX Racing|BMX",
    "event_code|event_name": "BMXMINDVRACE|Men",
    "stage_code|event_stage|stage": "BMXMINDVRACE----------FNL-000100--|Men, Final|Final",
    "participant_country_code|participant_country": "ITA|Italy",
    "participant_code|participant_name": "1912573|WHYTE Kye"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Cycling BMX Racing.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Cycling BMX Racing') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Cycling BMX Racing.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 272,
        "total": 272,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Cycling BMX Racing.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 23,
        "total": 23,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Cycling BMX Racing.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 48,
        "total": 48,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Cycling BMX Racing.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `BMXMINDVRACE`, `BMXWINDVRACE` |
| `event_name` | string | 2 | `Men`, `Women` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Cycling BMX Racing` |
| `discipline_code` | string | 1 | `BMX` |
| `venue` | string | 1 | `BMX Stadium` |
| `participant_type` | string | 1 | `Person` |
| `rank` | number | 8 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0` |
| `result_type` | string | 2 | `IRM`, `TIME` |
| `result_IRM` | string | 3 | `DNF`, `DNS`, `REL` |
| `qualification_mark` | string | 1 | `Q` |
| `start_order` | number | 8 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, TIME.

<a id="obj-results-cycling-mountain-bike-csv"></a>

### `results/Cycling Mountain Bike.csv`

Result rows for Cycling Mountain Bike (MTB): 72 rows, 2 event_name value(s), participant rows: 72 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 72 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Cycling Mountain Bike.csv",
  "domain": "results",
  "description": "Result rows for Cycling Mountain Bike (MTB): 72 rows, 2 event_name value(s), participant rows: 72 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 72,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-29T15:47:24+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "MTBMXCTRY-------------FNL-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "MTBMXCTRY",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Cross-country",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Cross-country",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Cross-country",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Cycling Mountain Bike",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Cycling Mountain Bike'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "MTB",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'MTB'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Elancourt Hill",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 72,
      "unique": true,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1912546",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 72,
      "unique": true,
      "key_role": null,
      "value": "PIDCOCK Thomas",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GBR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": null,
      "value": "Great Britain",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 4,
      "distinct_count": 34,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 18,
      "distinct_count": 48,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "1:26:22",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 54,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "LAP",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 18,
      "distinct_count": 48,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "+0:00",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 22,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 37,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Cycling Mountain Bike|MTB",
    "event_code|event_name": "MTBMXCTRY|Men's Cross-country",
    "stage_code|event_stage|stage": "MTBMXCTRY-------------FNL-000100--|Men's Cross-country|Cross-country",
    "participant_country_code|participant_country": "ITA|Italy",
    "participant_code|participant_name": "1889745|BENZ Nina"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Cycling Mountain Bike.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Cycling Mountain Bike') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Cycling Mountain Bike.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 72,
        "total": 72,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Cycling Mountain Bike.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 38,
        "total": 38,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Cycling Mountain Bike.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 70,
        "total": 72,
        "unmatched": 2,
        "null_rows": 0
      },
      "unmatched_examples": [
        "1878325",
        "1980524"
      ],
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Cycling Mountain Bike.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Cycling Mountain Bike.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Unresolved Person participant_code values (not in athletes.csv): 1980524 (MWAMIKAZI Jazilla); 1878325 (HALBWACHS Aurelie).",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, RANK, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 2 | `2024-07-28T15:48:39+02:00`, `2024-07-29T15:47:24+02:00` |
| `stage_code` | string | 2 | `MTBMXCTRY-------------FNL-000100--`, `MTBWXCTRY-------------FNL-000100--` |
| `event_code` | string | 2 | `MTBMXCTRY`, `MTBWXCTRY` |
| `event_name` | string | 2 | `Men's Cross-country`, `Women's Cross-country` |
| `event_stage` | string | 2 | `Men's Cross-country`, `Women's Cross-country` |
| `stage` | string | 1 | `Cross-country` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Cycling Mountain Bike` |
| `discipline_code` | string | 1 | `MTB` |
| `venue` | string | 1 | `Elancourt Hill` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 3 | `IRM`, `RANK`, `TIME` |
| `result_IRM` | string | 2 | `DNF`, `LAP` |
| `start_order` | number | 5 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Unresolved Person participant_code values (not in athletes.csv): 1980524 (MWAMIKAZI Jazilla); 1878325 (HALBWACHS Aurelie).
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, RANK, TIME.

<a id="obj-results-cycling-road-csv"></a>

### `results/Cycling Road.csv`

Result rows for Cycling Road (CRD): 251 rows, 4 event_name value(s), participant rows: 251 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 251 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Cycling Road.csv",
  "domain": "results",
  "description": "Result rows for Cycling Road (CRD): 251 rows, 4 event_name value(s), participant rows: 251 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 251,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T18:06:44+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CRDMTT----------------FNL-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CRDMTT",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Individual Time Trial",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Individual Time Trial",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "value": "Men's Individual Time Trial",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Cycling Road",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Cycling Road'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "CRD",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'CRD'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Pont Alexandre III",
      "description": "Venue label for the result row. In this file, 2/2 distinct venue labels match venues.csv.venue and 2/2 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 189,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1903136",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 189,
      "unique": false,
      "key_role": null,
      "value": "EVENEPOEL Remco",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 70,
      "unique": false,
      "key_role": "foreign_key",
      "value": "BEL",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 70,
      "unique": false,
      "key_role": null,
      "value": "Belgium",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 29,
      "distinct_count": 78,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 29,
      "distinct_count": 121,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "36:12.16",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 222,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DNF",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 29,
      "distinct_count": 119,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "+0.00",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "bib": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 93,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Cycling Road|CRD",
    "event_code|event_name": "CRDMRR|Men's Road Race",
    "stage_code|event_stage|stage": "CRDMRR----------------FNL-000100--|Men's Road Race|Men's Road Race",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1931269|KIM Euro"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Cycling Road.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Cycling Road') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Cycling Road.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 251,
        "total": 251,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Cycling Road.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 70,
        "total": 70,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Cycling Road.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 188,
        "total": 189,
        "unmatched": 1,
        "null_rows": 0
      },
      "unmatched_examples": [
        "1918038"
      ],
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Cycling Road.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Cycling Road.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Unresolved Person participant_code values (not in athletes.csv): 1918038 (AULAR SANABRIA Orluis Alberto).",
    "Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 4 | `2024-07-27T16:12:12+02:00`, `2024-07-27T18:06:44+02:00`, `2024-08-03T18:12:30+02:00`, `2024-08-04T18:34:24+02:00` |
| `stage_code` | string | 4 | `CRDMRR----------------FNL-000100--`, `CRDMTT----------------FNL-000100--`, `CRDWRR----------------FNL-000100--`, `CRDWTT----------------FNL-000100--` |
| `event_code` | string | 4 | `CRDMRR`, `CRDMTT`, `CRDWRR`, `CRDWTT` |
| `event_name` | string | 4 | `Men's Individual Time Trial`, `Men's Road Race`, `Women's Individual Time Trial`, `Women's Road Race` |
| `event_stage` | string | 4 | `Men's Individual Time Trial`, `Men's Road Race`, `Women's Individual Time Trial`, `Women's Road Race` |
| `stage` | string | 4 | `Men's Individual Time Trial`, `Men's Road Race`, `Women's Individual Time Trial`, `Women's Road Race` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Cycling Road` |
| `discipline_code` | string | 1 | `CRD` |
| `venue` | string | 2 | `Pont Alexandre III`, `Trocadéro` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 2 | `IRM`, `TIME` |
| `result_IRM` | string | 1 | `DNF` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Unresolved Person participant_code values (not in athletes.csv): 1918038 (AULAR SANABRIA Orluis Alberto).
- Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, TIME.

<a id="obj-results-cycling-track-csv"></a>

### `results/Cycling Track.csv`

Result rows for Cycling Track (CTR): 788 rows, 12 event_name value(s), participant rows: 658 Person, 130 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 788 · **Attributes:** 23 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Cycling Track.csv",
  "domain": "results",
  "description": "Result rows for Cycling Track (CTR): 788 rows, 12 event_name value(s), participant rows: 658 Person, 130 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 788,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 55,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-10T18:01:39+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 172,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CTRMKEIRIN------------RND1000400--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CTRMKEIRIN",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Keirin",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 172,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Keirin, First Round - Heat 4",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 26,
      "unique": false,
      "key_role": null,
      "value": "Heat 4",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Cycling Track",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Cycling Track'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "CTR",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'CTR'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 44,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "National Velodrome",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 177,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1898251",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 132,
      "unique": false,
      "key_role": null,
      "value": "YAKOVLEV Mikhail",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": false,
      "key_role": "foreign_key",
      "value": "ISR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": false,
      "key_role": null,
      "value": "Israel",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 5,
      "distinct_count": 30,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 473,
      "distinct_count": 226,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "55",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 284,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 769,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "REL",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 531,
      "distinct_count": 232,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 0.33,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "qualification_mark": {
      "position": 21,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 406,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q1/4",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 22,
      "type": "number",
      "nullable": true,
      "null_count": 44,
      "distinct_count": 30,
      "unique": false,
      "key_role": null,
      "value": 4.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 23,
      "type": "number",
      "nullable": true,
      "null_count": 100,
      "distinct_count": 117,
      "unique": false,
      "key_role": null,
      "value": 176.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Cycling Track|CTR",
    "event_code|event_name": "CTRMKEIRIN|Men's Keirin",
    "stage_code|event_stage|stage": "CTRMMADISON-----------FNL-000100--|Men's Madison, Final|Final",
    "participant_country_code|participant_country": "JPN|Japan",
    "participant_code|participant_name": "1920646|LIU Qi"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Cycling Track.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Cycling Track') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Cycling Track.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 788,
        "total": 788,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Cycling Track.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 35,
        "total": 35,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Cycling Track.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 111,
        "total": 111,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Cycling Track.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 66,
        "total": 66,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Cycling Track.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 44
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, IRM_POINTS, POINTS, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 12 | `CTRMKEIRIN`, `CTRMMADISON`, `CTRMOMNIUM`, `CTRMPURTEAM4`, `CTRMSPRINT`, `CTRMSPRTEAM3`, `CTRWKEIRIN`, `CTRWMADISON`, `CTRWOMNIUM`, `CTRWPURTEAM4`, `CTRWSPRINT`, `CTRWSPRTEAM3` |
| `event_name` | string | 12 | `Men's Keirin`, `Men's Madison`, `Men's Omnium`, `Men's Sprint`, `Men's Team Pursuit`, `Men's Team Sprint`, `Women's Keirin`, `Women's Madison`, `Women's Omnium`, `Women's Sprint`, `Women's Team Pursuit`, `Women's Team Sprint` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Cycling Track` |
| `discipline_code` | string | 1 | `CTR` |
| `venue` | string | 1 | `National Velodrome` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 4 | `IRM`, `IRM_POINTS`, `POINTS`, `TIME` |
| `result_IRM` | string | 5 | `DNF`, `DNS`, `DSQ`, `OVL`, `REL` |
| `qualification_mark` | string | 12 | `Q`, `Q1/16`, `Q1/2`, `Q1/4`, `Q1/8`, `Q5-6`, `Q5-8`, `Q7-12`, `Q7-8`, `QB`, `QG`, `R` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, IRM_POINTS, POINTS, TIME.

<a id="obj-results-diving-csv"></a>

### `results/Diving.csv`

Result rows for Diving (DIV): 260 rows, 8 event_name value(s), participant rows: 228 Person, 32 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 260 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Diving.csv",
  "domain": "results",
  "description": "Result rows for Diving (DIV): 260 rows, 8 event_name value(s), participant rows: 228 Person, 32 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 260,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-09T12:30:56+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DIVM10M---------------PREL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DIVM10M",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's 10m Platform",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's 10m Platform Preliminary",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "Preliminary",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Diving",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Diving'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "DIV",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'DIV'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Aquatics Centre",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 138,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1901556",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 118,
      "unique": false,
      "key_role": null,
      "value": "CAO Yuan",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 32,
      "unique": false,
      "key_role": "foreign_key",
      "value": "CHN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 32,
      "unique": false,
      "key_role": null,
      "value": "China",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 29,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 254,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 500.15,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_diff": {
      "position": 19,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 16,
      "distinct_count": 230,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 3.0,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "qualification_mark": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 124,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 29,
      "unique": false,
      "key_role": null,
      "value": 5.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Diving|DIV",
    "event_code|event_name": "DIVM10M|Men's 10m Platform",
    "stage_code|event_stage|stage": "DIVM10M---------------FNL-000100--|Men's 10m Platform Final|Final",
    "participant_country_code|participant_country": "CUB|Cuba",
    "participant_code|participant_name": "1901556|CAO Yuan"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Diving.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Diving') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Diving.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 260,
        "total": 260,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Diving.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 32,
        "total": 32,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Diving.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 106,
        "total": 106,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Diving.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 32,
        "total": 32,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Diving.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Diving.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 8 | `DIVM10M`, `DIVM10MTEAM2`, `DIVM3M`, `DIVM3MTEAM2`, `DIVW10M`, `DIVW10MTEAM2`, `DIVW3M`, `DIVW3MTEAM2` |
| `event_name` | string | 8 | `Men's 10m Platform`, `Men's 3m Springboard`, `Men's Synchronised 10m Platform`, `Men's Synchronised 3m Springboard`, `Women's 10m Platform`, `Women's 3m Springboard`, `Women's Synchronised 10m Platform`, `Women's Synchronised 3m Springboard` |
| `stage` | string | 3 | `Final`, `Preliminary`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Diving` |
| `discipline_code` | string | 1 | `DIV` |
| `venue` | string | 1 | `Aquatics Centre` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 1 | `POINTS` |
| `qualification_mark` | string | 2 | `Q`, `R` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: POINTS.

<a id="obj-results-equestrian-csv"></a>

### `results/Equestrian.csv`

Result rows for Equestrian (EQU): 564 rows, 6 event_name value(s), participant rows: 460 Person, 104 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 564 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Equestrian.csv",
  "domain": "results",
  "description": "Result rows for Equestrian (EQU): 564 rows, 6 event_name value(s), participant rows: 460 Person, 104 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 564,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 20,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-31T15:37:07+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "EQUODRESINDV----------GP--000600--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "EQUODRESINDV",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Dressage Individual",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Dressage Individual Grand Prix Group F",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": null,
      "value": "Grand Prix Groupe F",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "O",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Equestrian",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Equestrian'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "EQU",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'EQU'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 80,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Château de Versailles",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 250,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1914905",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 228,
      "unique": false,
      "key_role": null,
      "value": "von BREDOW-WERNDL Jessica",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GER",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": null,
      "value": "Germany",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 288,
      "distinct_count": 66,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 37,
      "distinct_count": 304,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 82.065,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "PERCENT",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 527,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "EL",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "qualification_mark": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 481,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": true,
      "null_count": 80,
      "distinct_count": 74,
      "unique": false,
      "key_role": null,
      "value": 10.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 22,
      "type": "number",
      "nullable": true,
      "null_count": 88,
      "distinct_count": 204,
      "unique": false,
      "key_role": null,
      "value": 241.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Equestrian|EQU",
    "event_code|event_name": "EQUOJUMPTEAM|Jumping Team",
    "stage_code|event_stage|stage": "EQUOJUMPTEAM----------FNL-000100--|Jumping Team Final|Final",
    "participant_country_code|participant_country": "ESP|Spain",
    "participant_code|participant_name": "1939472|PRICE Tim"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Equestrian.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Equestrian') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Equestrian.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 564,
        "total": 564,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Equestrian.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 48,
        "total": 48,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Equestrian.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 204,
        "total": 204,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Equestrian.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 46,
        "total": 46,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Equestrian.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 80
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Equestrian.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 80
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: IRM, PERCENT, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 6 | `EQUODRESINDV`, `EQUODRESTEAM`, `EQUOEVENINDV`, `EQUOEVENTEAM`, `EQUOJUMPINDV`, `EQUOJUMPTEAM` |
| `event_name` | string | 6 | `Dressage Individual`, `Dressage Team`, `Eventing Individual`, `Eventing Team`, `Jumping Individual`, `Jumping Team` |
| `gender` | string | 1 | `O` |
| `discipline_name` | string | 1 | `Equestrian` |
| `discipline_code` | string | 1 | `EQU` |
| `venue` | string | 1 | `Château de Versailles` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 3 | `IRM`, `PERCENT`, `POINTS` |
| `result_IRM` | string | 3 | `EL`, `RT`, `WD` |
| `qualification_mark` | string | 2 | `Q`, `q` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: IRM, PERCENT, POINTS.

<a id="obj-results-fencing-csv"></a>

### `results/Fencing.csv`

Result rows for Fencing (FEN): 568 rows, 12 event_name value(s), participant rows: 424 Person, 144 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 568 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Fencing.csv",
  "domain": "results",
  "description": "Result rows for Fencing (FEN): 568 rows, 12 event_name value(s), participant rows: 424 Person, 144 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 568,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 271,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-29T09:42:35+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 284,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "FENMFOIL--------------R64-001000--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "FENMFOIL",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Foil Individual",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 96,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Foil Individual Table of 64",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "value": "Table of 64",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Fencing",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Fencing'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "FEN",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'FEN'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Grand Palais",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 260,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1888267",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 228,
      "unique": false,
      "key_role": null,
      "value": "CHEN Yi-Tung",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 53,
      "unique": false,
      "key_role": "foreign_key",
      "value": "TPE",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 53,
      "unique": false,
      "key_role": null,
      "value": "Chinese Taipei",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 37,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 15,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Fencing|FEN",
    "event_code|event_name": "FENMTEAMFOIL|Men's Foil Team",
    "stage_code|event_stage|stage": "FENMTEAMFOIL----------QFNL000400--|Men's Foil Team Table of 8|Table of 8",
    "participant_country_code|participant_country": "PER|Peru",
    "participant_code|participant_name": "1902466|XU Jie"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Fencing.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Fencing') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Fencing.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 568,
        "total": 568,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Fencing.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 53,
        "total": 53,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Fencing.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 212,
        "total": 212,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Fencing.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 48,
        "total": 48,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Fencing.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Fencing.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 12 | `FENMEPEE`, `FENMFOIL`, `FENMSABRE`, `FENMTEAMEPEE`, `FENMTEAMFOIL`, `FENMTEAMSABR`, `FENWEPEE`, `FENWFOIL`, `FENWSABRE`, `FENWTEAMEPEE`, `FENWTEAMFOIL`, `FENWTEAMSABR` |
| `event_name` | string | 12 | `Men's Foil Individual`, `Men's Foil Team`, `Men's Sabre Individual`, `Men's Sabre Team`, `Men's Épée Individual`, `Men's Épée Team`, `Women's Foil Individual`, `Women's Foil Team`, `Women's Sabre Individual`, `Women's Sabre Team`, `Women's Épée Individual`, `Women's Épée Team` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Fencing` |
| `discipline_code` | string | 1 | `FEN` |
| `venue` | string | 1 | `Grand Palais` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-football-csv"></a>

### `results/Football.csv`

Result rows for Football (FBL): 116 rows, 2 event_name value(s), participant rows: 116 Team; 7 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 116 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Football.csv",
  "domain": "results",
  "description": "Result rows for Football (FBL): 116 rows, 2 event_name value(s), participant rows: 116 Team; 7 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 116,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 58,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-24T17:41:08+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 58,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "FBLMTEAM11------------GPC-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "FBLMTEAM11",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Group C",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "value": "Group C",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Football",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Football'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "FBL",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'FBL'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Parc des Princes",
      "description": "Venue label for the result row. In this file, 7/7 distinct venue labels match venues.csv.venue and 7/7 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 28,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "FBLMTEAM11--UZB01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 23,
      "unique": false,
      "key_role": null,
      "value": "Uzbekistan",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 23,
      "unique": false,
      "key_role": "foreign_key",
      "value": "UZB",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 23,
      "unique": false,
      "key_role": null,
      "value": "Uzbekistan",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 1,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "L",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Football|FBL",
    "event_code|event_name": "FBLMTEAM11|Men",
    "stage_code|event_stage|stage": "FBLMTEAM11------------GPC-000100--|Men's Group C|Group C",
    "participant_country_code|participant_country": "IRQ|Iraq",
    "participant_code|participant_name": "FBLMTEAM11--IRQ01|Iraq"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Football.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Football') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Football.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 116,
        "total": 116,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Football.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 23,
        "total": 23,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Football.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 28,
        "total": 28,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Football.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 7,
        "total": 7,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Football.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 7,
        "total": 7,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 7/7 distinct labels match venues.csv.venue; 7/7 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `FBLMTEAM11`, `FBLWTEAM11` |
| `event_name` | string | 2 | `Men`, `Women` |
| `stage` | string | 8 | `Bronze Medal Match`, `Gold Medal Match`, `Group A`, `Group B`, `Group C`, `Group D`, `Quarter-final`, `Semi-final` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Football` |
| `discipline_code` | string | 1 | `FBL` |
| `venue` | string | 7 | `Bordeaux Stadium`, `Geoffroy-Guichard Stadium`, `La Beaujoire Stadium`, `Lyon Stadium`, `Marseille Stadium`, `Nice Stadium`, `Parc des Princes` |
| `participant_type` | string | 1 | `Team` |
| `result` | integer | 7 | `0`, `1`, `2`, `3`, `4`, `5`, `6` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 3 | `L`, `T`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 7/7 distinct labels match venues.csv.venue; 7/7 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-golf-csv"></a>

### `results/Golf.csv`

Result rows for Golf (GLF): 599 rows, 2 event_name value(s), participant rows: 599 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 599 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Golf.csv",
  "domain": "results",
  "description": "Result rows for Golf (GLF): 599 rows, 2 event_name value(s), participant rows: 599 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 599,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-01T19:30:00+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GLFMSTROKE------------FNL-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GLFMSTROKE",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Individual Stroke Play",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Individual Stroke Play Round 1",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "value": "Round 1",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Golf",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Golf'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "GLF",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'GLF'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 120,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Le Golf National",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 120,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1961406",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 120,
      "unique": false,
      "key_role": null,
      "value": "MATSUYAMA Hideki",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": "foreign_key",
      "value": "JPN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": null,
      "value": "Japan",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 5,
      "distinct_count": 54,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "integer",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 5,
      "distinct_count": 66,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 63,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "STROKES",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 594,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WD",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "start_order": {
      "position": 20,
      "type": "number",
      "nullable": true,
      "null_count": 120,
      "distinct_count": 60,
      "unique": false,
      "key_role": null,
      "value": 14.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Golf|GLF",
    "event_code|event_name": "GLFMSTROKE|Men's Individual Stroke Play",
    "stage_code|event_stage|stage": "GLFMSTROKE------------------------|Men's Individual Stroke Play|Final Results",
    "participant_country_code|participant_country": "JPN|Japan",
    "participant_code|participant_name": "1572181|KIM Tom"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Golf.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Golf') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Golf.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 599,
        "total": 599,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Golf.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 38,
        "total": 38,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Golf.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 120,
        "total": 120,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Golf.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 120
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM, STROKES."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 8 | `2024-08-01T19:30:00+02:00`, `2024-08-02T17:54:13+02:00`, `2024-08-03T17:49:32+02:00`, `2024-08-04T17:51:04+02:00`, `2024-08-07T18:21:38+02:00`, `2024-08-08T18:18:45+02:00`, `2024-08-09T18:00:58+02:00`, `2024-08-10T17:55:44+02:00` |
| `stage_code` | string | 10 | `GLFMSTROKE------------------------`, `GLFMSTROKE------------FNL-000100--`, `GLFMSTROKE------------FNL-000200--`, `GLFMSTROKE------------FNL-000300--`, `GLFMSTROKE------------FNL-000400--`, `GLFWSTROKE------------------------`, `GLFWSTROKE------------FNL-000100--`, `GLFWSTROKE------------FNL-000200--`, `GLFWSTROKE------------FNL-000300--`, `GLFWSTROKE------------FNL-000400--` |
| `event_code` | string | 2 | `GLFMSTROKE`, `GLFWSTROKE` |
| `event_name` | string | 2 | `Men's Individual Stroke Play`, `Women's Individual Stroke Play` |
| `event_stage` | string | 10 | `Men's Individual Stroke Play`, `Men's Individual Stroke Play Round 1`, `Men's Individual Stroke Play Round 2`, `Men's Individual Stroke Play Round 3`, `Men's Individual Stroke Play Round 4`, `Women's Individual Stroke Play`, `Women's Individual Stroke Play Round 1`, `Women's Individual Stroke Play Round 2`, `Women's Individual Stroke Play Round 3`, `Women's Individual Stroke Play Round 4` |
| `stage` | string | 5 | `Final Results`, `Round 1`, `Round 2`, `Round 3`, `Round 4` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Golf` |
| `discipline_code` | string | 1 | `GLF` |
| `venue` | string | 1 | `Le Golf National` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 2 | `IRM`, `STROKES` |
| `result_IRM` | string | 1 | `WD` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM, STROKES.

<a id="obj-results-handball-csv"></a>

### `results/Handball.csv`

Result rows for Handball (HBL): 152 rows, 2 event_name value(s), participant rows: 152 Team; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 152 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Handball.csv",
  "domain": "results",
  "description": "Result rows for Handball (HBL): 152 rows, 2 event_name value(s), participant rows: 152 Team; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 152,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 76,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T12:30:42+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 76,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "HBLMTEAM7-------------GPB-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "HBLMTEAM7",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Preliminary Round Group B",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": "Preliminary Round Group B",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Handball",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Handball'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "HBL",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'HBL'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "South Paris Arena 6",
      "description": "Venue label for the result row. In this file, 1/2 distinct venue labels match venues.csv.venue and 2/2 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "HBLMTEAM7---HUN01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": "Hungary",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": "foreign_key",
      "value": "HUN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": "Hungary",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 25,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 32,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "L",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Handball|HBL",
    "event_code|event_name": "HBLMTEAM7|Men",
    "stage_code|event_stage|stage": "HBLMTEAM7-------------SFNL000100--|Men's Semifinal|Semifinal",
    "participant_country_code|participant_country": "EGY|Egypt",
    "participant_code|participant_name": "HBLMTEAM7---EGY01|Egypt"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Handball.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Handball') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Handball.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 152,
        "total": 152,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Handball.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 16,
        "total": 16,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Handball.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 24,
        "total": 24,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Handball.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Handball.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "partial",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 2,
        "unmatched": 1,
        "null_rows": 0
      },
      "unmatched_examples": [
        "South Paris Arena 6"
      ],
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 1/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `HBLMTEAM7`, `HBLWTEAM7` |
| `event_name` | string | 2 | `Men`, `Women` |
| `event_stage` | string | 12 | `Men's Bronze Medal Match`, `Men's Gold Medal Match`, `Men's Preliminary Round Group A`, `Men's Preliminary Round Group B`, `Men's Quarterfinal`, `Men's Semifinal`, `Women's Bronze Medal Match`, `Women's Gold Medal Match`, `Women's Preliminary Round Group A`, `Women's Preliminary Round Group B`, `Women's Quarterfinal`, `Women's Semifinal` |
| `stage` | string | 6 | `Bronze Medal Match`, `Gold Medal Match`, `Preliminary Round Group A`, `Preliminary Round Group B`, `Quarterfinal`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Handball` |
| `discipline_code` | string | 1 | `HBL` |
| `venue` | string | 2 | `Pierre Mauroy Stadium`, `South Paris Arena 6` |
| `participant_type` | string | 1 | `Team` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 3 | `L`, `T`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 1/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-hockey-csv"></a>

### `results/Hockey.csv`

Result rows for Hockey (HOC): 152 rows, 2 event_name value(s), participant rows: 152 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 152 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Hockey.csv",
  "domain": "results",
  "description": "Result rows for Hockey (HOC): 152 rows, 2 event_name value(s), participant rows: 152 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 152,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 76,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T11:41:49+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 76,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "HOCMTEAM11------------GPA-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "HOCMTEAM11",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Pool A",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": "Pool A",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Hockey",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Hockey'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "HOC",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'HOC'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Yves-du-Manoir Stadium",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "HOCMTEAM11--GBR01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": "Great Britain",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GBR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": "Great Britain",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 9,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 4,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Hockey|HOC",
    "event_code|event_name": "HOCMTEAM11|Men",
    "stage_code|event_stage|stage": "HOCMTEAM11------------GPA-000100--|Men's Pool A|Pool A",
    "participant_country_code|participant_country": "ESP|Spain",
    "participant_code|participant_name": "HOCMTEAM11--ESP01|Spain"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Hockey.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Hockey') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Hockey.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 152,
        "total": 152,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Hockey.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 15,
        "total": 15,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Hockey.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 24,
        "total": 24,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Hockey.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Hockey.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `HOCMTEAM11`, `HOCWTEAM11` |
| `event_name` | string | 2 | `Men`, `Women` |
| `event_stage` | string | 12 | `Men's Bronze Medal Match`, `Men's Gold Medal Match`, `Men's Pool A`, `Men's Pool B`, `Men's Quarter-final`, `Men's Semi-final`, `Women's Bronze Medal Match`, `Women's Gold Medal Match`, `Women's Pool A`, `Women's Pool B`, `Women's Quarter-final`, `Women's Semi-final` |
| `stage` | string | 6 | `Bronze Medal Match`, `Gold Medal Match`, `Pool A`, `Pool B`, `Quarter-final`, `Semi-final` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Hockey` |
| `discipline_code` | string | 1 | `HOC` |
| `venue` | string | 1 | `Yves-du-Manoir Stadium` |
| `participant_type` | string | 1 | `Team` |
| `result` | integer | 9 | `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 3 | `L`, `T`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-judo-csv"></a>

### `results/Judo.csv`

Result rows for Judo (JUD): 884 rows, 15 event_name value(s), participant rows: 840 Person, 44 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 884 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Judo.csv",
  "domain": "results",
  "description": "Result rows for Judo (JUD): 884 rows, 15 event_name value(s), participant rows: 840 Person, 44 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 884,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 189,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-02T10:50:18+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 442,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "JUDMO100KG------------R32-000400--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "JUDMO100KG",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men +100 kg",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 136,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men +100 kg Elimination Round of 32",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "value": "Elimination Round of 32",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Judo",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Judo'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "JUD",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'JUD'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Champ-de-Mars Arena",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 397,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1972368",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 397,
      "unique": false,
      "key_role": null,
      "value": "KOKAURI Ushangi",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 122,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AZE",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 122,
      "unique": false,
      "key_role": null,
      "value": "Azerbaijan",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 10,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 881,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DSQ",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Judo|JUD",
    "event_code|event_name": "JUDM60KG|Men -60 kg",
    "stage_code|event_stage|stage": "JUDM60KG--------------FNL-000100--|Men -60 kg Final|Final",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1891063|CAI Qi"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Judo.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Judo') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Judo.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 884,
        "total": 884,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Judo.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 122,
        "total": 122,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Judo.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 378,
        "total": 378,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Judo.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 19,
        "total": 19,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Judo.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `stage` | string | 12 | `Bronze Medal of Table A`, `Bronze Medal of Table B`, `Contest for Bronze Medal A`, `Contest for Bronze Medal B`, `Elimination Round of 16`, `Elimination Round of 32`, `Elimination Round of 64`, `Final`, `Quarterfinal`, `Repechage`, `Semifinal of Table A`, `Semifinal of Table B` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Judo` |
| `discipline_code` | string | 1 | `JUD` |
| `venue` | string | 1 | `Champ-de-Mars Arena` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result` | integer | 7 | `0`, `1`, `2`, `3`, `4`, `10`, `11` |
| `result_type` | string | 2 | `IRM_POINTS`, `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `result_IRM` | string | 2 | `DQB`, `DSQ` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS.

<a id="obj-results-marathon-swimming-csv"></a>

### `results/Marathon Swimming.csv`

Result rows for Marathon Swimming (OWS): 55 rows, 2 event_name value(s), participant rows: 55 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 55 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Marathon Swimming.csv",
  "domain": "results",
  "description": "Result rows for Marathon Swimming (OWS): 55 rows, 2 event_name value(s), participant rows: 55 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 55,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-09T09:37:28+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "OWSM10KM--------------FNL-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "OWSM10KM",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's 10km",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's 10km",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Men's 10km",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Marathon Swimming",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Marathon Swimming'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "OWS",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'OWS'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Pont Alexandre III",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 55,
      "unique": true,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1909030",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 55,
      "unique": true,
      "key_role": null,
      "value": "RASOVSZKY Kristof",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 29,
      "unique": false,
      "key_role": "foreign_key",
      "value": "HUN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 29,
      "unique": false,
      "key_role": null,
      "value": "Hungary",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 6,
      "distinct_count": 25,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 6,
      "distinct_count": 49,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "1:50:52.7",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 49,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DNF",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 8,
      "distinct_count": 47,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "+2.1",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 31,
      "unique": false,
      "key_role": null,
      "value": 19.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 22,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 31,
      "unique": false,
      "key_role": null,
      "value": 19.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Marathon Swimming|OWS",
    "event_code|event_name": "OWSM10KM|Men's 10km",
    "stage_code|event_stage|stage": "OWSM10KM--------------FNL-000100--|Men's 10km|Men's 10km",
    "participant_country_code|participant_country": "PER|Peru",
    "participant_code|participant_name": "1898298|XIN Xin"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Marathon Swimming.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Marathon Swimming') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Marathon Swimming.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 55,
        "total": 55,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Marathon Swimming.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 29,
        "total": 29,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Marathon Swimming.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 55,
        "total": 55,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Marathon Swimming.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Marathon Swimming.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 2 | `2024-08-08T09:59:06+02:00`, `2024-08-09T09:37:28+02:00` |
| `stage_code` | string | 2 | `OWSM10KM--------------FNL-000100--`, `OWSW10KM--------------FNL-000100--` |
| `event_code` | string | 2 | `OWSM10KM`, `OWSW10KM` |
| `event_name` | string | 2 | `Men's 10km`, `Women's 10km` |
| `event_stage` | string | 2 | `Men's 10km`, `Women's 10km` |
| `stage` | string | 2 | `Men's 10km`, `Women's 10km` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Marathon Swimming` |
| `discipline_code` | string | 1 | `OWS` |
| `venue` | string | 1 | `Pont Alexandre III` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 2 | `IRM`, `TIME` |
| `result_IRM` | string | 2 | `DNF`, `DNS` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, TIME.

<a id="obj-results-modern-pentathlon-csv"></a>

### `results/Modern Pentathlon.csv`

Result rows for Modern Pentathlon (MPN): 540 rows, 2 event_name value(s), participant rows: 540 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 540 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Modern Pentathlon.csv",
  "domain": "results",
  "description": "Result rows for Modern Pentathlon (MPN): 540 rows, 2 event_name value(s), participant rows: 540 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 540,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-08T14:45:35+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 40,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "MPNMINDIVID-----------RANK0001FE--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "MPNMINDIVID",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Individual",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 40,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Individual, Fencing Ranking Round",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "value": "Fencing Ranking Round",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Modern Pentathlon",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Modern Pentathlon'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "MPN",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'MPN'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 36,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "North Paris Arena",
      "description": "Venue label for the result row. In this file, 2/2 distinct venue labels match venues.csv.venue and 2/2 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 72,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1897671",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 72,
      "unique": false,
      "key_role": null,
      "value": "TOVKAI Oleksandr",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 31,
      "unique": false,
      "key_role": "foreign_key",
      "value": "UKR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 31,
      "unique": false,
      "key_role": null,
      "value": "Ukraine",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 108,
      "distinct_count": 36,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 251,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "245",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 532,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "EL",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 504,
      "distinct_count": 30,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "0:00",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": true,
      "null_count": 36,
      "distinct_count": 36,
      "unique": false,
      "key_role": null,
      "value": 27.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 22,
      "type": "number",
      "nullable": true,
      "null_count": 108,
      "distinct_count": 36,
      "unique": false,
      "key_role": null,
      "value": 27.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Modern Pentathlon|MPN",
    "event_code|event_name": "MPNMINDIVID|Men's Individual",
    "stage_code|event_stage|stage": "MPNMINDIVID-----------FNL---------|Men's Individual Final|Final Results",
    "participant_country_code|participant_country": "CUB|Cuba",
    "participant_code|participant_name": "1914059|LUO Shuai"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Modern Pentathlon.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Modern Pentathlon') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Modern Pentathlon.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 540,
        "total": 540,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Modern Pentathlon.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 31,
        "total": 31,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Modern Pentathlon.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 72,
        "total": 72,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Modern Pentathlon.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 36
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Modern Pentathlon.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 36
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM_POINTS, POINTS, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `MPNMINDIVID`, `MPNWINDIVID` |
| `event_name` | string | 2 | `Men's Individual`, `Women's Individual` |
| `stage` | string | 8 | `Fencing Bonus Round`, `Fencing Ranking Round`, `Final Results`, `Laser Run`, `Riding Show Jumping`, `Swimming Heat 1`, `Swimming Heat 2`, `Swimming Heat 3` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Modern Pentathlon` |
| `discipline_code` | string | 1 | `MPN` |
| `venue` | string | 2 | `Château de Versailles`, `North Paris Arena` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 3 | `IRM_POINTS`, `POINTS`, `TIME` |
| `result_IRM` | string | 3 | `DNF`, `DNS`, `EL` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM_POINTS, POINTS, TIME.

<a id="obj-results-rhythmic-gymnastics-csv"></a>

### `results/Rhythmic Gymnastics.csv`

Result rows for Rhythmic Gymnastics (GRY): 198 rows, 2 event_name value(s), participant rows: 146 Person, 52 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 198 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Rhythmic Gymnastics.csv",
  "domain": "results",
  "description": "Result rows for Rhythmic Gymnastics (GRY): 198 rows, 2 event_name value(s), participant rows: 146 Person, 52 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 198,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-09T11:36:03+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GRYW5AA---------------QUALA0000101",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GRYW5AA",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Group All-Around",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Group All-Around Qualification - Part 1 of 2",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 11,
      "unique": false,
      "key_role": null,
      "value": "Qualification - Part 1 of 2",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Rhythmic Gymnastics",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Rhythmic Gymnastics'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "GRY",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'GRY'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 18,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "La Chapelle Arena",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "GRYW5AA-----CHN01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 38,
      "unique": false,
      "key_role": null,
      "value": "People's Republic of China",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 21,
      "unique": false,
      "key_role": "foreign_key",
      "value": "CHN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 21,
      "unique": false,
      "key_role": null,
      "value": "China",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 180,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 145,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 35.5,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_diff": {
      "position": 19,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 182,
      "distinct_count": 16,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": 0.95,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "start_order": {
      "position": 20,
      "type": "number",
      "nullable": true,
      "null_count": 18,
      "distinct_count": 24,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Rhythmic Gymnastics|GRY",
    "event_code|event_name": "GRYW5AA|Group All-Around",
    "stage_code|event_stage|stage": "GRYW5AA---------------FNL---------|Group All-Around Final|Final Results",
    "participant_country_code|participant_country": "CHN|China",
    "participant_code|participant_name": "1927514|WANG Zilu"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Rhythmic Gymnastics.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Rhythmic Gymnastics') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Rhythmic Gymnastics.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 198,
        "total": 198,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Rhythmic Gymnastics.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 21,
        "total": 21,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Rhythmic Gymnastics.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 24,
        "total": 24,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Rhythmic Gymnastics.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 14,
        "total": 14,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Rhythmic Gymnastics.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 18
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 5 | `2024-08-08T18:49:44+02:00`, `2024-08-09T11:36:03+02:00`, `2024-08-09T13:05:28+02:00`, `2024-08-09T17:44:00+02:00`, `2024-08-10T15:58:14+02:00` |
| `event_code` | string | 2 | `GRYW1AA`, `GRYW5AA` |
| `event_name` | string | 2 | `Group All-Around`, `Individual All-Around` |
| `stage` | string | 11 | `Final - Rotation 1`, `Final - Rotation 2`, `Final - Rotation 3`, `Final - Rotation 4`, `Final Results`, `Qualification - Part 1 of 2`, `Qualification - Part 2 of 2`, `Qualification - Rotation 1`, `Qualification - Rotation 2`, `Qualification - Rotation 3`, `Qualification - Rotation 4` |
| `gender` | string | 1 | `W` |
| `discipline_name` | string | 1 | `Rhythmic Gymnastics` |
| `discipline_code` | string | 1 | `GRY` |
| `venue` | string | 1 | `La Chapelle Arena` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `rank` | number | 10 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0`, `9.0`, `10.0` |
| `result_type` | string | 1 | `POINTS` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: POINTS.

<a id="obj-results-rowing-csv"></a>

### `results/Rowing.csv`

Result rows for Rowing (ROW): 629 rows, 14 event_name value(s), participant rows: 374 Team, 255 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 629 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Rowing.csv",
  "domain": "results",
  "description": "Result rows for Rowing (ROW): 629 rows, 14 event_name value(s), participant rows: 374 Team, 255 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 629,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 117,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-28T12:09:19+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 121,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "ROWMSCULL2-L----------HEAT000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "ROWMSCULL2-L",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Lightweight Men's Double Sculls",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 121,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Lightweight Men's Double Sculls Heat 1",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 25,
      "unique": false,
      "key_role": null,
      "value": "Heat 1",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Rowing",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Rowing'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "ROW",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'ROW'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Nautical St - Flat water",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 199,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "ROWMSCULL2-LSUI01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 101,
      "unique": false,
      "key_role": null,
      "value": "Switzerland",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 66,
      "unique": false,
      "key_role": "foreign_key",
      "value": "SUI",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 66,
      "unique": false,
      "key_role": null,
      "value": "Switzerland",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 1,
      "distinct_count": 617,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "6:24.88",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 628,
      "distinct_count": 1,
      "unique": true,
      "key_role": null,
      "complex": true,
      "value": "BUW",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 123,
      "distinct_count": 458,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 4.04,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "qualification_mark": {
      "position": 21,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 193,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SA/B",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 22,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "value": 4.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Rowing|ROW",
    "event_code|event_name": "ROWMNOCOX4|Men's Four",
    "stage_code|event_stage|stage": "ROWMNOCOX4------------HEAT000100--|Men's Four Heat 1|Heat 1",
    "participant_country_code|participant_country": "AIN|AIN",
    "participant_code|participant_name": "1950662|Memo"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Rowing.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Rowing') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Rowing.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 629,
        "total": 629,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Rowing.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 66,
        "total": 66,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Rowing.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 65,
        "total": 65,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Rowing.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 134,
        "total": 134,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Rowing.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM_RANK, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Rowing` |
| `discipline_code` | string | 1 | `ROW` |
| `venue` | string | 1 | `Nautical St - Flat water` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `rank` | number | 6 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0` |
| `result_type` | string | 2 | `IRM_RANK`, `TIME` |
| `result_IRM` | string | 1 | `BUW` |
| `qualification_mark` | string | 12 | `ELM`, `FA`, `FB`, `FC`, `FD`, `FE`, `FF`, `Q`, `R`, `SA/B`, `SC/D`, `SE/F` |
| `start_order` | number | 6 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM_RANK, TIME.

<a id="obj-results-rugby-sevens-csv"></a>

### `results/Rugby Sevens.csv`

Result rows for Rugby Sevens (RU7): 136 rows, 2 event_name value(s), participant rows: 136 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 136 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Rugby Sevens.csv",
  "domain": "results",
  "description": "Result rows for Rugby Sevens (RU7): 136 rows, 2 event_name value(s), participant rows: 136 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 136,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 64,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-24T22:34:32+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 68,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "RU7MTEAM7-------------GPB-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "RU7MTEAM7",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 26,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Pool B",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "value": "Pool B",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Rugby Sevens",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Rugby Sevens'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "RU7",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'RU7'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Stade de France",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "RU7MTEAM7---AUS01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AUS",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 26,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 21,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Rugby Sevens|RU7",
    "event_code|event_name": "RU7MTEAM7|Men",
    "stage_code|event_stage|stage": "RU7MTEAM7-------------GPB-000100--|Men's Pool B|Pool B",
    "participant_country_code|participant_country": "FIJ|Fiji",
    "participant_code|participant_name": "RU7MTEAM7---FIJ01|Fiji"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Rugby Sevens.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Rugby Sevens') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Rugby Sevens.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 136,
        "total": 136,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Rugby Sevens.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 16,
        "total": 16,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Rugby Sevens.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 24,
        "total": 24,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Rugby Sevens.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Rugby Sevens.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `RU7MTEAM7`, `RU7WTEAM7` |
| `event_name` | string | 2 | `Men`, `Women` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Rugby Sevens` |
| `discipline_code` | string | 1 | `RU7` |
| `venue` | string | 1 | `Stade de France` |
| `participant_type` | string | 1 | `Team` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 3 | `L`, `T`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-sailing-csv"></a>

### `results/Sailing.csv`

Result rows for Sailing (SAL): 2879 rows, 10 event_name value(s), participant rows: 1901 Person, 978 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 2,879 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Sailing.csv",
  "domain": "results",
  "description": "Result rows for Sailing (SAL): 2879 rows, 10 event_name value(s), participant rows: 1901 Person, 978 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 2879,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 123,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-01T14:27:00+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 133,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SALMILCA7-------------PREL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SALMILCA7",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Dinghy",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 133,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Dinghy - Race 1",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 25,
      "unique": false,
      "key_role": null,
      "value": "Opening Series - Race 1",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Sailing",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Sailing'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "SAL",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'SAL'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 252,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Marseille Marina",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 252,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1970524",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 252,
      "unique": false,
      "key_role": null,
      "value": "BOS Duko",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 65,
      "unique": false,
      "key_role": "foreign_key",
      "value": "NED",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 65,
      "unique": false,
      "key_role": null,
      "value": "Netherlands",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 124,
      "distinct_count": 43,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 190,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 1.0,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 2730,
      "distinct_count": 11,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "UFD",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "qualification_mark": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 2779,
      "distinct_count": 6,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "MR",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Sailing|SAL",
    "event_code|event_name": "SALM49ER|Men's Skiff",
    "stage_code|event_stage|stage": "SALMFORMKITE----------------------|Men's Kite|Final Results",
    "participant_country_code|participant_country": "PER|Peru",
    "participant_code|participant_name": "1961669|GU Min"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Sailing.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Sailing') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Sailing.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 2879,
        "total": 2879,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Sailing.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 65,
        "total": 65,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Sailing.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 174,
        "total": 174,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Sailing.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 78,
        "total": 78,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Sailing.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 252
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Sailing.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 252
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: IRM_POINTS, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 10 | `SALM49ER`, `SALMFORMKITE`, `SALMILCA7`, `SALMIQFOIL`, `SALW49ERFX`, `SALWFORMKITE`, `SALWILCA6`, `SALWIQFOIL`, `SALX470`, `SALXNACRA17` |
| `event_name` | string | 10 | `Men's Dinghy`, `Men's Kite`, `Men's Skiff`, `Men's Windsurfing`, `Mixed Dinghy`, `Mixed Multihull`, `Women's Dinghy`, `Women's Kite`, `Women's Skiff`, `Women's Windsurfing` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Sailing` |
| `discipline_code` | string | 1 | `SAL` |
| `venue` | string | 1 | `Marseille Marina` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 2 | `IRM_POINTS`, `POINTS` |
| `result_IRM` | string | 11 | `BFD`, `DNC`, `DNF`, `DNS`, `DPI`, `DSQ`, `OCS`, `RDG`, `RET`, `SCP`, `UFD` |
| `qualification_mark` | string | 6 | `F`, `MR`, `Q`, `S`, `SA`, `SB` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: IRM_POINTS, POINTS.

<a id="obj-results-shooting-csv"></a>

### `results/Shooting.csv`

Result rows for Shooting (SHO): 781 rows, 15 event_name value(s), participant rows: 709 Person, 72 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 781 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Shooting.csv",
  "domain": "results",
  "description": "Result rows for Shooting (SHO): 781 rows, 15 event_name value(s), participant rows: 709 Person, 72 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 781,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 39,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T11:59:19+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 39,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SHOMAPM---------------QUAL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SHOMAPM",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "10m Air Pistol Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 39,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "10m Air Pistol Men's Qualification",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "value": "Qualification",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Shooting",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Shooting'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "SHO",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'SHO'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Chateauroux Shooting Ctr",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 402,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1956356",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 390,
      "unique": false,
      "key_role": null,
      "value": "MIKEC Damir",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 82,
      "unique": false,
      "key_role": "foreign_key",
      "value": "SRB",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 82,
      "unique": false,
      "key_role": null,
      "value": "Serbia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 49,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 256,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 584.0,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 778,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DNF",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "qualification_mark": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 683,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 49,
      "unique": false,
      "key_role": null,
      "value": 25.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 22,
      "type": "number",
      "nullable": true,
      "null_count": 72,
      "distinct_count": 342,
      "unique": false,
      "key_role": null,
      "value": 1823.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Shooting|SHO",
    "event_code|event_name": "SHOMTRM|Trap Men",
    "stage_code|event_stage|stage": "SHOMTRM---------------FNL-000100--|Trap Men's Final|Final",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1913907|XIE Yu"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Shooting.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Shooting') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Shooting.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 781,
        "total": 781,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Shooting.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 82,
        "total": 82,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Shooting.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 342,
        "total": 342,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Shooting.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 60,
        "total": 60,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Shooting.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: IRM, IRM_POINTS, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `stage` | string | 10 | `Bronze Medal Match`, `Final`, `Gold Medal Match`, `Qualification`, `Qualification - Day 1`, `Qualification - Day 2`, `Qualification Precision`, `Qualification Rapid`, `Stage 1`, `Stage 2` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Shooting` |
| `discipline_code` | string | 1 | `SHO` |
| `venue` | string | 1 | `Chateauroux Shooting Ctr` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 3 | `IRM`, `IRM_POINTS`, `POINTS` |
| `result_IRM` | string | 2 | `DNF`, `DNS` |
| `qualification_mark` | string | 3 | `Q`, `QB`, `QG` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: IRM, IRM_POINTS, POINTS.

<a id="obj-results-skateboarding-csv"></a>

### `results/Skateboarding.csv`

Result rows for Skateboarding (SKB): 120 rows, 4 event_name value(s), participant rows: 120 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 120 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Skateboarding.csv",
  "domain": "results",
  "description": "Result rows for Skateboarding (SKB): 120 rows, 4 event_name value(s), participant rows: 120 Person; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 120,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-07T15:39:06+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SKBMPARK--------------QUAL--------",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SKBMPARK",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Park",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Park Prelims",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Prelims",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Skateboarding",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Skateboarding'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "SKB",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'SKB'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "La Concorde 4",
      "description": "Venue label for the result row. In this file, 0/2 distinct venue labels match venues.csv.venue and 2/2 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 88,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1946074",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 88,
      "unique": false,
      "key_role": null,
      "value": "PALMER Keegan",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 23,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AUS",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 23,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 118,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 93.78,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "qualification_mark": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 88,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 20,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "value": 3.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Skateboarding|SKB",
    "event_code|event_name": "SKBMPARK|Men's Park",
    "stage_code|event_stage|stage": "SKBMPARK--------------FNL-000100--|Men's Park Final|Final",
    "participant_country_code|participant_country": "ITA|Italy",
    "participant_code|participant_name": "1544123|BROWN Sky"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Skateboarding.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Skateboarding') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Skateboarding.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 120,
        "total": 120,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Skateboarding.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 23,
        "total": 23,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Skateboarding.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 88,
        "total": 88,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Skateboarding.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 8 | `2024-07-28T15:55:34+02:00`, `2024-07-28T18:24:11+02:00`, `2024-07-29T15:56:54+02:00`, `2024-07-29T18:28:14+02:00`, `2024-08-06T15:33:49+02:00`, `2024-08-06T18:20:53+02:00`, `2024-08-07T15:39:06+02:00`, `2024-08-07T18:23:30+02:00` |
| `stage_code` | string | 8 | `SKBMPARK--------------FNL-000100--`, `SKBMPARK--------------QUAL--------`, `SKBMSTREET------------FNL-000100--`, `SKBMSTREET------------QUAL--------`, `SKBWPARK--------------FNL-000100--`, `SKBWPARK--------------QUAL--------`, `SKBWSTREET------------FNL-000100--`, `SKBWSTREET------------QUAL--------` |
| `event_code` | string | 4 | `SKBMPARK`, `SKBMSTREET`, `SKBWPARK`, `SKBWSTREET` |
| `event_name` | string | 4 | `Men's Park`, `Men's Street`, `Women's Park`, `Women's Street` |
| `event_stage` | string | 8 | `Men's Park Final`, `Men's Park Prelims`, `Men's Street Final`, `Men's Street Prelims`, `Women's Park Final`, `Women's Park Prelims`, `Women's Street Final`, `Women's Street Prelims` |
| `stage` | string | 2 | `Final`, `Prelims` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Skateboarding` |
| `discipline_code` | string | 1 | `SKB` |
| `venue` | string | 2 | `La Concorde 3`, `La Concorde 4` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 1 | `POINTS` |
| `qualification_mark` | string | 1 | `Q` |
| `start_order` | number | 8 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: POINTS.

<a id="obj-results-sport-climbing-csv"></a>

### `results/Sport Climbing.csv`

Result rows for Sport Climbing (CLB): 216 rows, 4 event_name value(s), participant rows: 216 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 216 · **Attributes:** 23 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Sport Climbing.csv",
  "domain": "results",
  "description": "Result rows for Sport Climbing (CLB): 216 rows, 4 event_name value(s), participant rows: 216 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 216,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-05T12:17:53+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 42,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CLBMBLCOMB------------SFNL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "CLBMBLCOMB",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Boulder & Lead",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Boulder & Lead, Semifinal Boulder",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": "Semifinal - Boulder",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Sport Climbing",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Sport Climbing'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "CLB",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'CLB'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": true,
      "null_count": 16,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Le Bourget Climbing Venue",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 68,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1892022",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 68,
      "unique": false,
      "key_role": null,
      "value": "ANRAKU Sorato",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": "foreign_key",
      "value": "JPN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": null,
      "value": "Japan",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 60,
      "distinct_count": 20,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 3,
      "distinct_count": 166,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 69.0,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 156,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "result_IRM": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 213,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "FS",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "qualification_mark": {
      "position": 21,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 184,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 22,
      "type": "number",
      "nullable": true,
      "null_count": 16,
      "distinct_count": 20,
      "unique": false,
      "key_role": null,
      "value": 20.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 23,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 20,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Sport Climbing|CLB",
    "event_code|event_name": "CLBMSPEED|Men's Speed",
    "stage_code|event_stage|stage": "CLBMSPEED-------------FNL-000100--|Men's Speed, Big Final|Big Final",
    "participant_country_code|participant_country": "JPN|Japan",
    "participant_code|participant_name": "1913699|WU Peng"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Sport Climbing.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Sport Climbing') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Sport Climbing.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 216,
        "total": 216,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Sport Climbing.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 22,
        "total": 22,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Sport Climbing.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 68,
        "total": 68,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Sport Climbing.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 16
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: IRM_TIME, POINTS, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 4 | `CLBMBLCOMB`, `CLBMSPEED`, `CLBWBLCOMB`, `CLBWSPEED` |
| `event_name` | string | 4 | `Men's Boulder & Lead`, `Men's Speed`, `Women's Boulder & Lead`, `Women's Speed` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Sport Climbing` |
| `discipline_code` | string | 1 | `CLB` |
| `venue` | string | 1 | `Le Bourget Climbing Venue` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 3 | `IRM_TIME`, `POINTS`, `TIME` |
| `result_WLT` | string | 2 | `L`, `W` |
| `result_IRM` | string | 2 | `FS`, `Fall` |
| `qualification_mark` | string | 2 | `Q`, `q` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: IRM_TIME, POINTS, TIME.

<a id="obj-results-surfing-csv"></a>

### `results/Surfing.csv`

Result rows for Surfing (SRF): 144 rows, 2 event_name value(s), participant rows: 144 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 144 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Surfing.csv",
  "domain": "results",
  "description": "Result rows for Surfing (SRF): 144 rows, 2 event_name value(s), participant rows: 144 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 144,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 63,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T07:34:41+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 64,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SRFMSHORTBRD----------PREL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SRFMSHORTBRD",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 64,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Round 1 - Heat 1",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 32,
      "unique": false,
      "key_role": null,
      "value": "Round 1 - Heat 1",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Surfing",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Surfing'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "SRF",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'SRF'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Teahupo'o, Tahiti",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1946128",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 48,
      "unique": false,
      "key_role": null,
      "value": "EWING Ethan",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 21,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AUS",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 21,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 126,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 9.9,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 48,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "qualification_mark": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 96,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q3",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "bib": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": null,
      "value": 8.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Surfing|SRF",
    "event_code|event_name": "SRFMSHORTBRD|Men",
    "stage_code|event_stage|stage": "SRFMSHORTBRD----------PREL000100--|Men's Round 1 - Heat 1|Round 1 - Heat 1",
    "participant_country_code|participant_country": "PER|Peru",
    "participant_code|participant_name": "1556615|ELTER Tim"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Surfing.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Surfing') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Surfing.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 144,
        "total": 144,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Surfing.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 21,
        "total": 21,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Surfing.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 48,
        "total": 48,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Surfing.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Surfing.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `SRFMSHORTBRD`, `SRFWSHORTBRD` |
| `event_name` | string | 2 | `Men`, `Women` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Surfing` |
| `discipline_code` | string | 1 | `SRF` |
| `venue` | string | 1 | `Teahupo'o, Tahiti` |
| `participant_type` | string | 1 | `Person` |
| `rank` | number | 3 | `1.0`, `2.0`, `3.0` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `qualification_mark` | string | 2 | `Q2`, `Q3` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: POINTS.

<a id="obj-results-swimming-csv"></a>

### `results/Swimming.csv`

Result rows for Swimming (SWM): 1654 rows, 35 event_name value(s), participant rows: 1485 Person, 169 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 1,654 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Swimming.csv",
  "domain": "results",
  "description": "Result rows for Swimming (SWM): 1654 rows, 35 event_name value(s), participant rows: 1485 Person, 169 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 1654,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 218,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-28T11:52:50+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 218,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SWMM100MBA------------HEAT000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SWMM100MBA",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 35,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's 100m Backstroke",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 218,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's 100m Backstroke - Heat 1",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "value": "Heat 1",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Swimming",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Swimming'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "SWM",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'SWM'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Paris La Defense Arena",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 808,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1901276",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 725,
      "unique": false,
      "key_role": null,
      "value": "HARVEY Jack",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 189,
      "unique": false,
      "key_role": "foreign_key",
      "value": "BER",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 189,
      "unique": false,
      "key_role": null,
      "value": "Bermuda",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 22,
      "distinct_count": 9,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 22,
      "distinct_count": 1466,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "55.78",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 1632,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DSQ",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 241,
      "distinct_count": 591,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "1.83",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 9,
      "unique": false,
      "key_role": null,
      "value": 4.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Swimming|SWM",
    "event_code|event_name": "SWMM50MFR|Men's 50m Freestyle",
    "stage_code|event_stage|stage": "SWMM50MFR-------------FNL-000100--|Men's 50m Freestyle Final|Final",
    "participant_country_code|participant_country": "AIN|AIN",
    "participant_code|participant_name": "1945132|XU Jiayu"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Swimming.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Swimming') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Swimming.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 1654,
        "total": 1654,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Swimming.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 189,
        "total": 189,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Swimming.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 696,
        "total": 696,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Swimming.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 112,
        "total": 112,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Swimming.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Swimming.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Swimming` |
| `discipline_code` | string | 1 | `SWM` |
| `venue` | string | 1 | `Paris La Defense Arena` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `rank` | number | 9 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0`, `9.0` |
| `result_type` | string | 2 | `IRM`, `TIME` |
| `result_IRM` | string | 2 | `DNS`, `DSQ` |
| `start_order` | number | 9 | `0.0`, `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, TIME.

<a id="obj-results-table-tennis-csv"></a>

### `results/Table Tennis.csv`

Result rows for Table Tennis (TTE): 364 rows, 5 event_name value(s), participant rows: 268 Person, 96 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 364 · **Attributes:** 18 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Table Tennis.csv",
  "domain": "results",
  "description": "Result rows for Table Tennis (TTE): 364 rows, 5 event_name value(s), participant rows: 268 Person, 96 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 364,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 182,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T15:40:51+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 182,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TTEMSINGLES-----------R128005800--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TTEMSINGLES",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Singles",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 31,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Singles Preliminary Round",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "value": "Preliminary Round",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Table Tennis",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Table Tennis'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "TTE",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'TTE'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "South Paris Arena 4",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 182,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1930828",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 171,
      "unique": false,
      "key_role": null,
      "value": "JHA Kanak",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 60,
      "unique": false,
      "key_role": "foreign_key",
      "value": "USA",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 60,
      "unique": false,
      "key_role": null,
      "value": "United States",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 4,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Table Tennis|TTE",
    "event_code|event_name": "TTEMTEAM|Men's Team",
    "stage_code|event_stage|stage": "TTEMTEAM--------------SFNL00020000|Men's Team Semifinal|Semifinal",
    "participant_country_code|participant_country": "CUB|Cuba",
    "participant_code|participant_name": "1937378|YU Fu"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Table Tennis.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Table Tennis') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Table Tennis.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 364,
        "total": 364,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Table Tennis.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 60,
        "total": 60,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Table Tennis.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 134,
        "total": 134,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Table Tennis.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 48,
        "total": 48,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Table Tennis.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 5 | `TTEMSINGLES`, `TTEMTEAM`, `TTEWSINGLES`, `TTEWTEAM`, `TTEXDOUBLES` |
| `event_name` | string | 5 | `Men's Singles`, `Men's Team`, `Mixed Doubles`, `Women's Singles`, `Women's Team` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Table Tennis` |
| `discipline_code` | string | 1 | `TTE` |
| `venue` | string | 1 | `South Paris Arena 4` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result` | integer | 5 | `0`, `1`, `2`, `3`, `4` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-taekwondo-csv"></a>

### `results/Taekwondo.csv`

Result rows for Taekwondo (TKW): 316 rows, 8 event_name value(s), participant rows: 316 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 316 · **Attributes:** 20 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Taekwondo.csv",
  "domain": "results",
  "description": "Result rows for Taekwondo (TKW): 316 rows, 8 event_name value(s), participant rows: 316 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 316,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 157,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-10T09:16:03+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 158,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TKWMO80KG-------------R32-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TKWMO80KG",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 8,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men +80kg",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 53,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men +80kg Qualification Contest",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "value": "Qualification Contest",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Taekwondo",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Taekwondo'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "TKW",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'TKW'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Grand Palais",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 134,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1936316",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 134,
      "unique": false,
      "key_role": null,
      "value": "MARA Gibson Kaogo",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 62,
      "unique": false,
      "key_role": "foreign_key",
      "value": "PNG",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 62,
      "unique": false,
      "key_role": null,
      "value": "Papua New Guinea",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 6,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 1,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 4,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 2,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "L",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 313,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WDR",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "bib": {
      "position": 20,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 134,
      "unique": false,
      "key_role": null,
      "value": 816.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Taekwondo|TKW",
    "event_code|event_name": "TKWM58KG|Men -58kg",
    "stage_code|event_stage|stage": "TKWMO80KG-------------SFNL000100--|Men +80kg Semifinal|Semifinal",
    "participant_country_code|participant_country": "EOR|EOR",
    "participant_code|participant_name": "1910372|GUO Qing"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Taekwondo.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Taekwondo') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Taekwondo.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 316,
        "total": 316,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Taekwondo.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 62,
        "total": 62,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Taekwondo.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 134,
        "total": 134,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Taekwondo.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Taekwondo.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 8 | `TKWM58KG`, `TKWM68KG`, `TKWM80KG`, `TKWMO80KG`, `TKWW49KG`, `TKWW57KG`, `TKWW67KG`, `TKWWO67KG` |
| `event_name` | string | 8 | `Men +80kg`, `Men -58kg`, `Men -68kg`, `Men -80kg`, `Women +67kg`, `Women -49kg`, `Women -57kg`, `Women -67kg` |
| `stage` | string | 7 | `Bronze Medal Contests`, `Gold Medal Contest`, `Qualification Contest`, `Quarterfinal`, `Repechage`, `Round of 16`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Taekwondo` |
| `discipline_code` | string | 1 | `TKW` |
| `venue` | string | 1 | `Grand Palais` |
| `participant_type` | string | 1 | `Person` |
| `result` | integer | 3 | `0`, `1`, `2` |
| `result_type` | string | 2 | `IRM_POINTS`, `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `result_IRM` | string | 1 | `WDR` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM_POINTS, POINTS.

<a id="obj-results-tennis-csv"></a>

### `results/Tennis.csv`

Result rows for Tennis (TEN): 416 rows, 5 event_name value(s), participant rows: 256 Person, 160 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 416 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Tennis.csv",
  "domain": "results",
  "description": "Result rows for Tennis (TEN): 416 rows, 5 event_name value(s), participant rows: 256 Person, 160 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 416,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 173,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-28T21:22:43+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 208,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TENMDOUBLES-----------R32-000300--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TENMDOUBLES",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 5,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Doubles",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 31,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Doubles First Round",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "value": "First Round",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Tennis",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Tennis'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "TEN",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'TEN'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Roland-Garros Stadium",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 208,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "TENMDOUBLES-GRE01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 208,
      "unique": false,
      "key_role": null,
      "value": "Tsitsipas / Tsitsipas",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 41,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GRE",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 41,
      "unique": false,
      "key_role": null,
      "value": "Greece",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 4,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 1,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "SCORE",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "L",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 412,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "W/O",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Tennis|TEN",
    "event_code|event_name": "TENMDOUBLES|Men's Doubles",
    "stage_code|event_stage|stage": "TENMDOUBLES-----------SFNL000200--|Men's Doubles Semi-final|Semi-final",
    "participant_country_code|participant_country": "AIN|AIN",
    "participant_code|participant_name": "1927711|YUAN Yue"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Tennis.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Tennis') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Tennis.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 416,
        "total": 416,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Tennis.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 41,
        "total": 41,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Tennis.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 128,
        "total": 128,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Tennis.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 80,
        "total": 80,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Tennis.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM, SCORE."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 5 | `TENMDOUBLES`, `TENMSINGLES`, `TENWDOUBLES`, `TENWSINGLES`, `TENXDOUBLES` |
| `event_name` | string | 5 | `Men's Doubles`, `Men's Singles`, `Mixed Doubles`, `Women's Doubles`, `Women's Singles` |
| `stage` | string | 7 | `Bronze Medal Match`, `First Round`, `Gold Medal Match`, `Quarter-final`, `Second Round`, `Semi-final`, `Third Round` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Tennis` |
| `discipline_code` | string | 1 | `TEN` |
| `venue` | string | 1 | `Roland-Garros Stadium` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result` | integer | 3 | `0`, `1`, `2` |
| `result_type` | string | 2 | `IRM`, `SCORE` |
| `result_WLT` | string | 2 | `L`, `W` |
| `result_IRM` | string | 2 | `RET`, `W/O` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM, SCORE.

<a id="obj-results-trampoline-gymnastics-csv"></a>

### `results/Trampoline Gymnastics.csv`

Result rows for Trampoline Gymnastics (GTR): 52 rows, 2 event_name value(s), participant rows: 52 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 52 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Trampoline Gymnastics.csv",
  "domain": "results",
  "description": "Result rows for Trampoline Gymnastics (GTR): 52 rows, 2 event_name value(s), participant rows: 52 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 52,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-02T19:37:20+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GTRM1TRA--------------QUAL000001--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "GTRM1TRA",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Qualification",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Qualification",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Trampoline Gymnastics",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Trampoline Gymnastics'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "GTR",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'GTR'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Bercy Arena",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 32,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1937347",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 32,
      "unique": false,
      "key_role": null,
      "value": "LITVINOVICH Ivan",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AIN",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": null,
      "value": "AIN",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 4,
      "distinct_count": 16,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "number",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 4,
      "distinct_count": 46,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 63.42,
      "description": "Raw numeric result stored as number in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_diff": {
      "position": 19,
      "type": "number",
      "format": "numeric-delta",
      "nullable": true,
      "null_count": 8,
      "distinct_count": 43,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 1.19,
      "description": "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
    },
    "qualification_mark": {
      "position": 20,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 32,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Q",
      "description": "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below."
    },
    "start_order": {
      "position": 21,
      "type": "string",
      "format": "text",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "value": "13",
      "description": "Start order / lane / bout order within the stage. Nullable in some files. Stored as text in this file (contains non-numeric values)."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Trampoline Gymnastics|GTR",
    "event_code|event_name": "GTRM1TRA|Men",
    "stage_code|event_stage|stage": "GTRM1TRA--------------FNL-000001--|Men's Final|Final",
    "participant_country_code|participant_country": "AIN|AIN",
    "participant_code|participant_name": "1918790|WANG Zisai"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Trampoline Gymnastics.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Trampoline Gymnastics') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Trampoline Gymnastics.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 52,
        "total": 52,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Trampoline Gymnastics.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 19,
        "total": 19,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Trampoline Gymnastics.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 32,
        "total": 32,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Trampoline Gymnastics.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Trampoline Gymnastics.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as number; result_type values in this file: NO_SCORE, POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 4 | `2024-08-02T13:35:08+02:00`, `2024-08-02T14:22:42+02:00`, `2024-08-02T19:37:20+02:00`, `2024-08-02T20:26:19+02:00` |
| `stage_code` | string | 4 | `GTRM1TRA--------------FNL-000001--`, `GTRM1TRA--------------QUAL000001--`, `GTRW1TRA--------------FNL-000001--`, `GTRW1TRA--------------QUAL000001--` |
| `event_code` | string | 2 | `GTRM1TRA`, `GTRW1TRA` |
| `event_name` | string | 2 | `Men`, `Women` |
| `event_stage` | string | 4 | `Men's Final`, `Men's Qualification`, `Women's Final`, `Women's Qualification` |
| `stage` | string | 2 | `Final`, `Qualification` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Trampoline Gymnastics` |
| `discipline_code` | string | 1 | `GTR` |
| `venue` | string | 1 | `Bercy Arena` |
| `participant_type` | string | 1 | `Person` |
| `result_type` | string | 2 | `NO_SCORE`, `POINTS` |
| `qualification_mark` | string | 3 | `Q`, `R1`, `R2` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as number; result_type values in this file: NO_SCORE, POINTS.

<a id="obj-results-triathlon-csv"></a>

### `results/Triathlon.csv`

Result rows for Triathlon (TRI): 125 rows, 3 event_name value(s), participant rows: 110 Person, 15 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 125 · **Attributes:** 22 · **Primary key:** none declared · **Foreign keys:** 7

```json
{
  "file": "results/Triathlon.csv",
  "domain": "results",
  "description": "Result rows for Triathlon (TRI): 125 rows, 3 event_name value(s), participant rows: 110 Person, 15 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 125,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-31T12:48:33+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TRIMOLYMPIC-----------FNL-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TRIMOLYMPIC",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Individual",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Individual",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "Men's Individual",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 3,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Triathlon",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Triathlon'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "TRI",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'TRI'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Pont Alexandre III",
      "description": "Venue label for the result row. In this file, 1/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 125,
      "unique": true,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1904251",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 125,
      "unique": true,
      "key_role": null,
      "value": "YEE Alex",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 42,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GBR",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 42,
      "unique": false,
      "key_role": null,
      "value": "Great Britain",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 10,
      "distinct_count": 51,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "string",
      "format": "text-result",
      "nullable": true,
      "null_count": 10,
      "distinct_count": 110,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "1:43:33",
      "description": "Raw result stored as text in this file; interpretation depends on `result_type` (e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "TIME",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 115,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DNF",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "result_diff": {
      "position": 20,
      "type": "string",
      "format": "text-delta",
      "nullable": true,
      "null_count": 13,
      "distinct_count": 98,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "+0:06",
      "description": "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
    },
    "start_order": {
      "position": 21,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 55,
      "unique": false,
      "key_role": null,
      "value": 27.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 22,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 55,
      "unique": false,
      "key_role": null,
      "value": 56.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Triathlon|TRI",
    "event_code|event_name": "TRIXTEAM4|Mixed Relay",
    "stage_code|event_stage|stage": "TRIXTEAM4-------------FNL-000100--|Mixed Relay|Mixed Relay",
    "participant_country_code|participant_country": "TOG|Togo",
    "participant_code|participant_name": "1904251|YEE Alex"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Triathlon.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Triathlon') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Triathlon.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 125,
        "total": 125,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Triathlon.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 42,
        "total": 42,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Triathlon.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 110,
        "total": 110,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Triathlon.csv:participant_code->teams.csv:code#4",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 15,
        "total": 15,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Triathlon.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Triathlon.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.",
    "Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as string; result_type values in this file: IRM, TIME."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 3 | `2024-07-31T10:28:52+02:00`, `2024-07-31T12:48:33+02:00`, `2024-08-05T09:40:52+02:00` |
| `stage_code` | string | 3 | `TRIMOLYMPIC-----------FNL-000100--`, `TRIWOLYMPIC-----------FNL-000100--`, `TRIXTEAM4-------------FNL-000100--` |
| `event_code` | string | 3 | `TRIMOLYMPIC`, `TRIWOLYMPIC`, `TRIXTEAM4` |
| `event_name` | string | 3 | `Men's Individual`, `Mixed Relay`, `Women's Individual` |
| `event_stage` | string | 3 | `Men's Individual`, `Mixed Relay`, `Women's Individual` |
| `stage` | string | 3 | `Men's Individual`, `Mixed Relay`, `Women's Individual` |
| `gender` | string | 3 | `M`, `W`, `X` |
| `discipline_name` | string | 1 | `Triathlon` |
| `discipline_code` | string | 1 | `TRI` |
| `venue` | string | 1 | `Pont Alexandre III` |
| `participant_type` | string | 2 | `Person`, `Team` |
| `result_type` | string | 2 | `IRM`, `TIME` |
| `result_IRM` | string | 2 | `DNF`, `LAP` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- `participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.
- Venue coverage: 1/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as string; result_type values in this file: IRM, TIME.

<a id="obj-results-volleyball-csv"></a>

### `results/Volleyball.csv`

Result rows for Volleyball (VVO): 104 rows, 2 event_name value(s), participant rows: 104 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 104 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Volleyball.csv",
  "domain": "results",
  "description": "Result rows for Volleyball (VVO): 104 rows, 2 event_name value(s), participant rows: 104 Team; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 104,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 52,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-27T22:38:19+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 52,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "VVOMTEAM6-------------GPC-000200--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "VVOMTEAM6",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 14,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Preliminary Round - Pool C",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "value": "Preliminary Round - Pool C",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Volleyball",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Volleyball'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "VVO",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'VVO'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "South Paris Arena 1",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 24,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "VVOMTEAM6---USA01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": null,
      "value": "United States of America",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": "foreign_key",
      "value": "USA",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 17,
      "unique": false,
      "key_role": null,
      "value": "United States",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 4,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 3,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Volleyball|VVO",
    "event_code|event_name": "VVOMTEAM6|Men",
    "stage_code|event_stage|stage": "VVOMTEAM6-------------SFNL000200--|Men's Semifinals|Semifinals",
    "participant_country_code|participant_country": "ITA|Italy",
    "participant_code|participant_name": "VVOMTEAM6---ITA01|Italy"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Volleyball.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Volleyball') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Volleyball.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 104,
        "total": 104,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Volleyball.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 17,
        "total": 17,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Volleyball.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 24,
        "total": 24,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Volleyball.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `VVOMTEAM6`, `VVOWTEAM6` |
| `event_name` | string | 2 | `Men`, `Women` |
| `stage` | string | 7 | `Bronze Medal Match`, `Gold Medal Match`, `Preliminary Round - Pool A`, `Preliminary Round - Pool B`, `Preliminary Round - Pool C`, `Quarterfinals`, `Semifinals` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Volleyball` |
| `discipline_code` | string | 1 | `VVO` |
| `venue` | string | 1 | `South Paris Arena 1` |
| `participant_type` | string | 1 | `Team` |
| `result` | integer | 4 | `0`, `1`, `2`, `3` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-water-polo-csv"></a>

### `results/Water Polo.csv`

Result rows for Water Polo (WPO): 148 rows, 2 event_name value(s), participant rows: 148 Team; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 148 · **Attributes:** 19 · **Primary key:** none declared · **Foreign keys:** 6

```json
{
  "file": "results/Water Polo.csv",
  "domain": "results",
  "description": "Result rows for Water Polo (WPO): 148 rows, 2 event_name value(s), participant rows: 148 Team; 2 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 148,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 74,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-07-29T13:47:43+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 74,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WPOMTEAM7-------------GPB-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WPOMTEAM7",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Preliminary Round - Group B",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 9,
      "unique": false,
      "key_role": null,
      "value": "Preliminary Round - Group B",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Water Polo",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Water Polo'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "WPO",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'WPO'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Aquatics Centre",
      "description": "Venue label for the result row. In this file, 2/2 distinct venue labels match venues.csv.venue and 2/2 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 22,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "WPOMTEAM7---AUS01",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Team",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": "foreign_key",
      "value": "AUS",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 15,
      "unique": false,
      "key_role": null,
      "value": "Australia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 19,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 5,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "POINTS",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_WLT": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "L",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "start_order": {
      "position": 19,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Water Polo|WPO",
    "event_code|event_name": "WPOMTEAM7|Men",
    "stage_code|event_stage|stage": "WPOMTEAM7-------------SFNL000100--|Men's Semifinal|Semifinal",
    "participant_country_code|participant_country": "ESP|Spain",
    "participant_code|participant_name": "WPOMTEAM7---ESP01|Spain"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Water Polo.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Water Polo') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Water Polo.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 148,
        "total": 148,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Water Polo.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 15,
        "total": 15,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Water Polo.csv:participant_code->teams.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "teams.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Team'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 22,
        "total": 22,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Team participant_code -> teams.code. Complete for Team rows in this file."
    },
    {
      "id": "results/Water Polo.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    },
    {
      "id": "results/Water Polo.csv:venue->venues.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "venues.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 2,
        "total": 2,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Team participants; `participant_code` -> teams.csv.code.",
    "Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: POINTS."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `event_code` | string | 2 | `WPOMTEAM7`, `WPOWTEAM7` |
| `event_name` | string | 2 | `Men`, `Women` |
| `stage` | string | 9 | `Bronze Medal Match`, `Classification 5th-6th`, `Classification 5th-8th`, `Classification 7th-8th`, `Gold Medal Match`, `Preliminary Round - Group A`, `Preliminary Round - Group B`, `Quarterfinal`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Water Polo` |
| `discipline_code` | string | 1 | `WPO` |
| `venue` | string | 2 | `Aquatics Centre`, `Paris La Defense Arena` |
| `participant_type` | string | 1 | `Team` |
| `result_type` | string | 1 | `POINTS` |
| `result_WLT` | string | 2 | `L`, `W` |
| `start_order` | number | 2 | `1.0`, `2.0` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Team participants; `participant_code` -> teams.csv.code.
- Venue coverage: 2/2 distinct labels match venues.csv.venue; 2/2 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: POINTS.

<a id="obj-results-weightlifting-csv"></a>

### `results/Weightlifting.csv`

Result rows for Weightlifting (WLF): 122 rows, 10 event_name value(s), participant rows: 122 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 122 · **Attributes:** 21 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Weightlifting.csv",
  "domain": "results",
  "description": "Result rows for Weightlifting (WLF): 122 rows, 10 event_name value(s), participant rows: 122 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 122,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-10T22:33:43+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WLFMO102KG------------FNL-000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WLFMO102KG",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's +102kg",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's +102kg",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 10,
      "unique": false,
      "key_role": null,
      "value": "Men's +102kg",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Weightlifting",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Weightlifting'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "WLF",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'WLF'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "South Paris Arena 6",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 122,
      "unique": true,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1551443",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 122,
      "unique": true,
      "key_role": null,
      "value": "TALAKHADZE Lasha",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 59,
      "unique": false,
      "key_role": "foreign_key",
      "value": "GEO",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 59,
      "unique": false,
      "key_role": null,
      "value": "Georgia",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "rank": {
      "position": 16,
      "type": "number",
      "nullable": true,
      "null_count": 20,
      "distinct_count": 12,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."
    },
    "result": {
      "position": 17,
      "type": "integer",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 20,
      "distinct_count": 88,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 470,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_type": {
      "position": 18,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WEIGHT",
      "description": "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below."
    },
    "result_IRM": {
      "position": 19,
      "type": "string",
      "format": "enum",
      "nullable": true,
      "null_count": 102,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "DNF",
      "description": "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below."
    },
    "start_order": {
      "position": 20,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "value": 2.0,
      "description": "Start order / lane / bout order within the stage. Nullable in some files."
    },
    "bib": {
      "position": 21,
      "type": "number",
      "nullable": true,
      "null_count": 12,
      "distinct_count": 13,
      "unique": false,
      "key_role": null,
      "value": 2.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Weightlifting|WLF",
    "event_code|event_name": "WLFM61KG|Men's 61kg",
    "stage_code|event_stage|stage": "WLFM61KG--------------FNL-000100--|Men's 61kg|Men's 61kg",
    "participant_country_code|participant_country": "AIN|AIN",
    "participant_code|participant_name": "1918372|LI Fabin"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Weightlifting.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Weightlifting') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Weightlifting.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 122,
        "total": 122,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Weightlifting.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 59,
        "total": 59,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Weightlifting.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 122,
        "total": 122,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Weightlifting.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: IRM, WEIGHT."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `date` | string | 10 | `2024-08-08T18:39:14+02:00`, `2024-08-08T18:39:21+02:00`, `2024-08-08T18:40:07+02:00`, `2024-08-08T21:52:21+02:00`, `2024-08-09T17:18:26+02:00`, `2024-08-09T21:38:59+02:00`, `2024-08-10T13:41:55+02:00`, `2024-08-10T18:13:59+02:00`, `2024-08-10T22:33:43+02:00`, `2024-08-11T13:42:57+02:00` |
| `stage_code` | string | 10 | `WLFM102KG-------------FNL-000100--`, `WLFM61KG--------------FNL-000100--`, `WLFM73KG--------------FNL-000100--`, `WLFM89KG--------------FNL-000100--`, `WLFMO102KG------------FNL-000100--`, `WLFW49KG--------------FNL-000100--`, `WLFW59KG--------------FNL-000100--`, `WLFW71KG--------------FNL-000100--`, `WLFW81KG--------------FNL-000100--`, `WLFWO81KG-------------FNL-000100--` |
| `event_code` | string | 10 | `WLFM102KG`, `WLFM61KG`, `WLFM73KG`, `WLFM89KG`, `WLFMO102KG`, `WLFW49KG`, `WLFW59KG`, `WLFW71KG`, `WLFW81KG`, `WLFWO81KG` |
| `event_name` | string | 10 | `Men's +102kg`, `Men's 102kg`, `Men's 61kg`, `Men's 73kg`, `Men's 89kg`, `Women's +81kg`, `Women's 49kg`, `Women's 59kg`, `Women's 71kg`, `Women's 81kg` |
| `event_stage` | string | 10 | `Men's +102kg`, `Men's 102kg`, `Men's 61kg`, `Men's 73kg`, `Men's 89kg`, `Women's +81kg`, `Women's 49kg`, `Women's 59kg`, `Women's 71kg`, `Women's 81kg` |
| `stage` | string | 10 | `Men's +102kg`, `Men's 102kg`, `Men's 61kg`, `Men's 73kg`, `Men's 89kg`, `Women's +81kg`, `Women's 49kg`, `Women's 59kg`, `Women's 71kg`, `Women's 81kg` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Weightlifting` |
| `discipline_code` | string | 1 | `WLF` |
| `venue` | string | 1 | `South Paris Arena 6` |
| `participant_type` | string | 1 | `Person` |
| `rank` | number | 12 | `1.0`, `2.0`, `3.0`, `4.0`, `5.0`, `6.0`, `7.0`, `8.0`, `9.0`, `10.0`, `11.0`, `12.0` |
| `result_type` | string | 2 | `IRM`, `WEIGHT` |
| `result_IRM` | string | 1 | `DNF` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: IRM, WEIGHT.

<a id="obj-results-wrestling-csv"></a>

### `results/Wrestling.csv`

Result rows for Wrestling (WRE): 688 rows, 18 event_name value(s), participant rows: 688 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.

**Domain:** results · **Rows:** 688 · **Attributes:** 18 · **Primary key:** none declared · **Foreign keys:** 5

```json
{
  "file": "results/Wrestling.csv",
  "domain": "results",
  "description": "Result rows for Wrestling (WRE): 688 rows, 18 event_name value(s), participant rows: 688 Person; 1 venue label(s). One row is a competitor's entry/result in an event stage. No declared primary key.",
  "row_count": 688,
  "primary_key": null,
  "attributes": {
    "date": {
      "position": 1,
      "type": "string",
      "format": "iso-datetime-offset",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 344,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "2024-08-09T11:27:40+02:00",
      "description": "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset)."
    },
    "stage_code": {
      "position": 2,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 344,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WREMFS125KG-----------8FNL000100--",
      "description": "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key."
    },
    "event_code": {
      "position": 3,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "WREMFS125KG",
      "description": "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`)."
    },
    "event_name": {
      "position": 4,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": "foreign_key_component",
      "complex": true,
      "value": "Men's Freestyle 125kg",
      "description": "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`)."
    },
    "event_stage": {
      "position": 5,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 110,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": "Men's Freestyle 125kg 1/8 Final",
      "description": "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key."
    },
    "stage": {
      "position": 6,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 7,
      "unique": false,
      "key_role": null,
      "value": "1/8 Final",
      "description": "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."
    },
    "gender": {
      "position": 7,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "M",
      "description": "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below."
    },
    "discipline_name": {
      "position": 8,
      "type": "string",
      "format": "enum-like",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "value": "Wrestling",
      "description": "Sport/discipline display name; constant within a result file. FK -> events.csv.sport. Constant in this file: 'Wrestling'."
    },
    "discipline_code": {
      "position": 9,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key_component",
      "value": "WRE",
      "description": "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event). Constant in this file: 'WRE'."
    },
    "venue": {
      "position": 10,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "Champ-de-Mars Arena",
      "description": "Venue label for the result row. In this file, 0/1 distinct venue labels match venues.csv.venue and 1/1 match schedules.csv.venue. All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
    },
    "participant_code": {
      "position": 11,
      "type": "string",
      "format": "polymorphic-id",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 291,
      "unique": false,
      "key_role": "foreign_key",
      "complex": true,
      "value": "1543088",
      "description": "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric."
    },
    "participant_name": {
      "position": 12,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 291,
      "unique": false,
      "key_role": null,
      "value": "ZARE Amir Hossein",
      "description": "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."
    },
    "participant_type": {
      "position": 13,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 1,
      "unique": false,
      "key_role": null,
      "value": "Person",
      "description": "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`."
    },
    "participant_country_code": {
      "position": 14,
      "type": "string",
      "format": "code",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 62,
      "unique": false,
      "key_role": "foreign_key",
      "value": "IRI",
      "description": "NOC/delegation code of the participant. FK -> nocs.csv.code."
    },
    "participant_country": {
      "position": 15,
      "type": "string",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 62,
      "unique": false,
      "key_role": null,
      "value": "IR Iran",
      "description": "Country display name corresponding to `participant_country_code`."
    },
    "result": {
      "position": 16,
      "type": "integer",
      "format": "numeric-result",
      "nullable": true,
      "null_count": 10,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "complex": true,
      "value": 5,
      "description": "Raw numeric result stored as integer in this file; interpretation depends on `result_type` (values of result_type are listed in low-cardinality values). Null means no valid numeric result."
    },
    "result_WLT": {
      "position": 17,
      "type": "string",
      "format": "enum",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 2,
      "unique": false,
      "key_role": null,
      "value": "W",
      "description": "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present)."
    },
    "bib": {
      "position": 18,
      "type": "number",
      "nullable": false,
      "null_count": 0,
      "distinct_count": 18,
      "unique": false,
      "key_role": null,
      "value": 1.0,
      "description": "Bib/competition number worn by the participant. Nullable in some files."
    }
  },
  "column_groups": {
    "discipline_name|discipline_code": "Wrestling|WRE",
    "event_code|event_name": "WREMFS57KG|Men's Freestyle 57kg",
    "stage_code|event_stage|stage": "WREMFS57KG------------FNL-000100--|Men's Freestyle 57kg Final|Final",
    "participant_country_code|participant_country": "AIN|AIN",
    "participant_code|participant_name": "1919992|LU Feng"
  },
  "column_group_descriptions": {
    "discipline_name|discipline_code": "Sport/discipline display name and its 3-letter code (constant within a result file).",
    "event_code|event_name": "Opaque source event code and the event display name for the same event within this discipline.",
    "stage_code|event_stage|stage": "Opaque stage code, full stage label and short stage label for the same stage.",
    "participant_country_code|participant_country": "NOC code and country display name for the participant's delegation.",
    "participant_code|participant_name": "Participant identifier and display name for the same competitor."
  },
  "foreign_keys": [
    {
      "id": "results/Wrestling.csv:discipline_name->events.csv:sport",
      "columns": [
        "discipline_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Discipline display name (constant 'Wrestling') -> events.sport. Complete for this file."
    },
    {
      "id": "results/Wrestling.csv:discipline_code+event_name->events.csv:sport_code+event",
      "columns": [
        "discipline_code",
        "event_name"
      ],
      "references": {
        "object": "events.csv",
        "columns": [
          "sport_code",
          "event"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "rows",
        "matched": 688,
        "total": 688,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file."
    },
    {
      "id": "results/Wrestling.csv:participant_country_code->nocs.csv:code",
      "columns": [
        "participant_country_code"
      ],
      "references": {
        "object": "nocs.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 62,
        "total": 62,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file."
    },
    {
      "id": "results/Wrestling.csv:participant_code->athletes.csv:code#3",
      "columns": [
        "participant_code"
      ],
      "references": {
        "object": "athletes.csv",
        "columns": [
          "code"
        ]
      },
      "relationship": "many_to_one",
      "kind": "foreign_key",
      "condition": "participant_type == 'Person'",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 291,
        "total": 291,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv."
    },
    {
      "id": "results/Wrestling.csv:venue->schedules.csv:venue",
      "columns": [
        "venue"
      ],
      "references": {
        "object": "schedules.csv",
        "columns": [
          "venue"
        ]
      },
      "relationship": "many_to_one",
      "kind": "lookup",
      "status": "verified",
      "integrity": {
        "unit": "distinct_values",
        "matched": 1,
        "total": 1,
        "unmatched": 0,
        "null_rows": 0
      },
      "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv."
    }
  ],
  "notes": [
    "No primary key is declared; participants can have multiple rows across stages, rounds and events.",
    "Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.",
    "All rows are Person participants; `participant_code` -> athletes.csv.code.",
    "Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.",
    "`result` is stored as integer; result_type values in this file: (column absent)."
  ]
}
```

**Low-cardinality values (≤ 12 distinct non-null values)**

| Attribute | Type | Distinct | All distinct values |
|---|---|---:|---|
| `stage` | string | 7 | `1/4 Final`, `1/8 Final`, `Bronze Medal Match`, `Final`, `Qualification`, `Repechage`, `Semifinal` |
| `gender` | string | 2 | `M`, `W` |
| `discipline_name` | string | 1 | `Wrestling` |
| `discipline_code` | string | 1 | `WRE` |
| `venue` | string | 1 | `Champ-de-Mars Arena` |
| `participant_type` | string | 1 | `Person` |
| `result_WLT` | string | 2 | `L`, `W` |

**Notes**

- No primary key is declared; participants can have multiple rows across stages, rounds and events.
- Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.
- All rows are Person participants; `participant_code` -> athletes.csv.code.
- Venue coverage: 0/1 distinct labels match venues.csv.venue; 1/1 match schedules.csv.venue.
- `result` is stored as integer; result_type values in this file: (column absent).

## Appendix: Foreign-key index

All foreign-key and lookup entries, grouped in object order. Integrity is computed from the local snapshot; see each object's JSON above for descriptions and unmatched examples.

| Source | Source columns | Target | Target columns | Status | Integrity | Condition |
|---|---|---|---|---|---|---|
| [venues.csv](#obj-venues-csv) | `sports` | [events.csv](#obj-events-csv) | `sport` | partial | 43/45 distinct list elements (2 unmatched) |  |
| [athletes.csv](#obj-athletes-csv) | `country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 206/206 distinct values |  |
| [athletes.csv](#obj-athletes-csv) | `nationality_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 197/197 distinct values; 3 null rows |  |
| [athletes.csv](#obj-athletes-csv) | `disciplines` | [events.csv](#obj-events-csv) | `sport` | verified | 45/45 distinct list elements |  |
| [coaches.csv](#obj-coaches-csv) | `country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 98/98 distinct values |  |
| [coaches.csv](#obj-coaches-csv) | `disciplines` | [events.csv](#obj-events-csv) | `sport` | verified | 12/12 distinct values |  |
| [technical_officials.csv](#obj-technical-officials-csv) | `organisation_code` | [nocs.csv](#obj-nocs-csv) | `code` | partial | 93/107 distinct values (14 unmatched) |  |
| [technical_officials.csv](#obj-technical-officials-csv) | `disciplines` | [events.csv](#obj-events-csv) | `sport` | verified | 25/25 distinct list elements |  |
| [teams.csv](#obj-teams-csv) | `country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 104/104 distinct values |  |
| [teams.csv](#obj-teams-csv) | `discipline` | [events.csv](#obj-events-csv) | `sport` | verified | 28/28 distinct values |  |
| [teams.csv](#obj-teams-csv) | `disciplines_code` | [events.csv](#obj-events-csv) | `sport_code` | verified | 28/28 distinct values |  |
| [teams.csv](#obj-teams-csv) | `disciplines_code` + `events` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 1,377/1,377 rows; 321 null rows |  |
| [teams.csv](#obj-teams-csv) | `athletes_codes` | [athletes.csv](#obj-athletes-csv) | `code` | partial | 6,055/6,534 distinct list elements (479 unmatched); 3 null rows |  |
| [teams.csv](#obj-teams-csv) | `coaches_codes` | [coaches.csv](#obj-coaches-csv) | `code` | partial | 497/1,002 distinct list elements (505 unmatched); 1,452 null rows |  |
| [schedules.csv](#obj-schedules-csv) | `discipline_code` | [events.csv](#obj-events-csv) | `sport_code` | partial | 45/46 distinct values (1 unmatched) |  |
| [schedules.csv](#obj-schedules-csv) | `discipline_code` + `event` | [events.csv](#obj-events-csv) | `sport_code` + `event` | partial | 3,885/3,893 rows (8 unmatched); 2 null rows |  |
| [schedules.csv](#obj-schedules-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | partial | 23/40 distinct values (17 unmatched); 2 null rows |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `tag` | [events.csv](#obj-events-csv) | `tag` | verified | 45/45 distinct values |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `sport_code` | [events.csv](#obj-events-csv) | `sport_code` | verified | 45/45 distinct values |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `sport` | [events.csv](#obj-events-csv) | `sport` | partial | 42/45 distinct values (3 unmatched) |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `venue_code` | [schedules.csv](#obj-schedules-csv) | `venue_code` | verified | 35/35 distinct values; 82 null rows |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `description` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 35/35 distinct values | `venue_code.notna()` |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `discription_other` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 10/10 distinct values; 2,216 null rows |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `venue_code_other` | [schedules.csv](#obj-schedules-csv) | `venue_code` | verified | 10/10 distinct values; 2,216 null rows |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `team_1_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 43/43 distinct values; 2,086 null rows |  |
| [schedules_preliminary.csv](#obj-schedules-preliminary-csv) | `team_2_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 43/43 distinct values; 2,086 null rows |  |
| [medallists.csv](#obj-medallists-csv) | `code_athlete` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 2,054/2,054 distinct values |  |
| [medallists.csv](#obj-medallists-csv) | `code_team` | [teams.csv](#obj-teams-csv) | `code` | verified | 284/284 distinct values; 760 null rows |  |
| [medallists.csv](#obj-medallists-csv) | `country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 92/92 distinct values |  |
| [medallists.csv](#obj-medallists-csv) | `nationality_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 92/92 distinct values; 1 null rows |  |
| [medallists.csv](#obj-medallists-csv) | `discipline` | [events.csv](#obj-events-csv) | `sport` | verified | 45/45 distinct values |  |
| [medallists.csv](#obj-medallists-csv) | `discipline` + `event` | [events.csv](#obj-events-csv) | `sport` + `event` | verified | 2,315/2,315 rows |  |
| [medals.csv](#obj-medals-csv) | `code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 708/708 distinct values | `event_type in ['ATH', 'HATH']` |
| [medals.csv](#obj-medals-csv) | `code` | [teams.csv](#obj-teams-csv) | `code` | verified | 284/284 distinct values | `event_type in ['TEAM', 'HTEAM', 'COUP', 'HCOUP']` |
| [medals.csv](#obj-medals-csv) | `country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 92/92 distinct values |  |
| [medals.csv](#obj-medals-csv) | `discipline` | [events.csv](#obj-events-csv) | `sport` | verified | 45/45 distinct values |  |
| [medals.csv](#obj-medals-csv) | `discipline` + `event` | [events.csv](#obj-events-csv) | `sport` + `event` | verified | 1,044/1,044 rows |  |
| [medals_total.csv](#obj-medals-total-csv) | `country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 92/92 distinct values |  |
| [results/3x3 Basketball.csv](#obj-results-3x3-basketball-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/3x3 Basketball.csv](#obj-results-3x3-basketball-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 136/136 rows |  |
| [results/3x3 Basketball.csv](#obj-results-3x3-basketball-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 13/13 distinct values |  |
| [results/3x3 Basketball.csv](#obj-results-3x3-basketball-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 16/16 distinct values | `participant_type == 'Team'` |
| [results/3x3 Basketball.csv](#obj-results-3x3-basketball-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Archery.csv](#obj-results-archery-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Archery.csv](#obj-results-archery-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 515/515 rows |  |
| [results/Archery.csv](#obj-results-archery-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 53/53 distinct values |  |
| [results/Archery.csv](#obj-results-archery-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 128/128 distinct values | `participant_type == 'Person'` |
| [results/Archery.csv](#obj-results-archery-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 51/51 distinct values | `participant_type == 'Team'` |
| [results/Archery.csv](#obj-results-archery-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Archery.csv](#obj-results-archery-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 247/247 rows |  |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 35/35 distinct values |  |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 106/106 distinct values | `participant_type == 'Person'` |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 16/16 distinct values | `participant_type == 'Team'` |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 64 null rows |  |
| [results/Artistic Gymnastics.csv](#obj-results-artistic-gymnastics-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values; 64 null rows |  |
| [results/Artistic Swimming.csv](#obj-results-artistic-swimming-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Artistic Swimming.csv](#obj-results-artistic-swimming-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 93/93 rows |  |
| [results/Artistic Swimming.csv](#obj-results-artistic-swimming-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 18/18 distinct values |  |
| [results/Artistic Swimming.csv](#obj-results-artistic-swimming-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 28/28 distinct values | `participant_type == 'Team'` |
| [results/Artistic Swimming.csv](#obj-results-artistic-swimming-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 28 null rows |  |
| [results/Artistic Swimming.csv](#obj-results-artistic-swimming-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values; 28 null rows |  |
| [results/Athletics.csv](#obj-results-athletics-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Athletics.csv](#obj-results-athletics-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 3,339/3,339 rows |  |
| [results/Athletics.csv](#obj-results-athletics-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 199/199 distinct values |  |
| [results/Athletics.csv](#obj-results-athletics-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 1,683/1,683 distinct values | `participant_type == 'Person'` |
| [results/Athletics.csv](#obj-results-athletics-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 105/105 distinct values | `participant_type == 'Team'` |
| [results/Athletics.csv](#obj-results-athletics-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 3/3 distinct values; 45 null rows |  |
| [results/Athletics.csv](#obj-results-athletics-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 3/3 distinct values; 45 null rows |  |
| [results/Badminton.csv](#obj-results-badminton-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Badminton.csv](#obj-results-badminton-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 404/404 rows |  |
| [results/Badminton.csv](#obj-results-badminton-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 49/49 distinct values |  |
| [results/Badminton.csv](#obj-results-badminton-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 80/80 distinct values | `participant_type == 'Person'` |
| [results/Badminton.csv](#obj-results-badminton-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 48/48 distinct values | `participant_type == 'Team'` |
| [results/Badminton.csv](#obj-results-badminton-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Basketball.csv](#obj-results-basketball-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Basketball.csv](#obj-results-basketball-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 104/104 rows |  |
| [results/Basketball.csv](#obj-results-basketball-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 15/15 distinct values |  |
| [results/Basketball.csv](#obj-results-basketball-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 24/24 distinct values | `participant_type == 'Team'` |
| [results/Basketball.csv](#obj-results-basketball-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Basketball.csv](#obj-results-basketball-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Beach Volleyball.csv](#obj-results-beach-volleyball-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Beach Volleyball.csv](#obj-results-beach-volleyball-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 216/216 rows |  |
| [results/Beach Volleyball.csv](#obj-results-beach-volleyball-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 25/25 distinct values |  |
| [results/Beach Volleyball.csv](#obj-results-beach-volleyball-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 48/48 distinct values | `participant_type == 'Team'` |
| [results/Beach Volleyball.csv](#obj-results-beach-volleyball-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Beach Volleyball.csv](#obj-results-beach-volleyball-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Boxing.csv](#obj-results-boxing-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Boxing.csv](#obj-results-boxing-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 470/470 rows |  |
| [results/Boxing.csv](#obj-results-boxing-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 69/69 distinct values |  |
| [results/Boxing.csv](#obj-results-boxing-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 248/248 distinct values | `participant_type == 'Person'` |
| [results/Boxing.csv](#obj-results-boxing-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Boxing.csv](#obj-results-boxing-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | partial | 1/2 distinct values (1 unmatched) |  |
| [results/Breaking.csv](#obj-results-breaking-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Breaking.csv](#obj-results-breaking-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 130/130 rows |  |
| [results/Breaking.csv](#obj-results-breaking-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 16/16 distinct values |  |
| [results/Breaking.csv](#obj-results-breaking-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 33/33 distinct values | `participant_type == 'Person'` |
| [results/Breaking.csv](#obj-results-breaking-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Canoe Slalom.csv](#obj-results-canoe-slalom-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Canoe Slalom.csv](#obj-results-canoe-slalom-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 613/613 rows |  |
| [results/Canoe Slalom.csv](#obj-results-canoe-slalom-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 32/32 distinct values |  |
| [results/Canoe Slalom.csv](#obj-results-canoe-slalom-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 84/84 distinct values | `participant_type == 'Person'` |
| [results/Canoe Slalom.csv](#obj-results-canoe-slalom-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Canoe Sprint.csv](#obj-results-canoe-sprint-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Canoe Sprint.csv](#obj-results-canoe-sprint-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 642/642 rows |  |
| [results/Canoe Sprint.csv](#obj-results-canoe-sprint-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 50/50 distinct values |  |
| [results/Canoe Sprint.csv](#obj-results-canoe-sprint-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 126/126 distinct values | `participant_type == 'Person'` |
| [results/Canoe Sprint.csv](#obj-results-canoe-sprint-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 87/87 distinct values | `participant_type == 'Team'` |
| [results/Canoe Sprint.csv](#obj-results-canoe-sprint-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Cycling BMX Freestyle.csv](#obj-results-cycling-bmx-freestyle-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Cycling BMX Freestyle.csv](#obj-results-cycling-bmx-freestyle-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 42/42 rows |  |
| [results/Cycling BMX Freestyle.csv](#obj-results-cycling-bmx-freestyle-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 17/17 distinct values |  |
| [results/Cycling BMX Freestyle.csv](#obj-results-cycling-bmx-freestyle-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 24/24 distinct values | `participant_type == 'Person'` |
| [results/Cycling BMX Freestyle.csv](#obj-results-cycling-bmx-freestyle-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Cycling BMX Racing.csv](#obj-results-cycling-bmx-racing-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Cycling BMX Racing.csv](#obj-results-cycling-bmx-racing-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 272/272 rows |  |
| [results/Cycling BMX Racing.csv](#obj-results-cycling-bmx-racing-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 23/23 distinct values |  |
| [results/Cycling BMX Racing.csv](#obj-results-cycling-bmx-racing-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 48/48 distinct values | `participant_type == 'Person'` |
| [results/Cycling BMX Racing.csv](#obj-results-cycling-bmx-racing-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Cycling Mountain Bike.csv](#obj-results-cycling-mountain-bike-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Cycling Mountain Bike.csv](#obj-results-cycling-mountain-bike-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 72/72 rows |  |
| [results/Cycling Mountain Bike.csv](#obj-results-cycling-mountain-bike-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 38/38 distinct values |  |
| [results/Cycling Mountain Bike.csv](#obj-results-cycling-mountain-bike-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | partial | 70/72 distinct values (2 unmatched) | `participant_type == 'Person'` |
| [results/Cycling Mountain Bike.csv](#obj-results-cycling-mountain-bike-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Cycling Mountain Bike.csv](#obj-results-cycling-mountain-bike-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Cycling Road.csv](#obj-results-cycling-road-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Cycling Road.csv](#obj-results-cycling-road-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 251/251 rows |  |
| [results/Cycling Road.csv](#obj-results-cycling-road-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 70/70 distinct values |  |
| [results/Cycling Road.csv](#obj-results-cycling-road-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | partial | 188/189 distinct values (1 unmatched) | `participant_type == 'Person'` |
| [results/Cycling Road.csv](#obj-results-cycling-road-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Cycling Road.csv](#obj-results-cycling-road-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Cycling Track.csv](#obj-results-cycling-track-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Cycling Track.csv](#obj-results-cycling-track-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 788/788 rows |  |
| [results/Cycling Track.csv](#obj-results-cycling-track-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 35/35 distinct values |  |
| [results/Cycling Track.csv](#obj-results-cycling-track-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 111/111 distinct values | `participant_type == 'Person'` |
| [results/Cycling Track.csv](#obj-results-cycling-track-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 66/66 distinct values | `participant_type == 'Team'` |
| [results/Cycling Track.csv](#obj-results-cycling-track-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 44 null rows |  |
| [results/Diving.csv](#obj-results-diving-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Diving.csv](#obj-results-diving-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 260/260 rows |  |
| [results/Diving.csv](#obj-results-diving-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 32/32 distinct values |  |
| [results/Diving.csv](#obj-results-diving-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 106/106 distinct values | `participant_type == 'Person'` |
| [results/Diving.csv](#obj-results-diving-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 32/32 distinct values | `participant_type == 'Team'` |
| [results/Diving.csv](#obj-results-diving-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Diving.csv](#obj-results-diving-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 564/564 rows |  |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 48/48 distinct values |  |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 204/204 distinct values | `participant_type == 'Person'` |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 46/46 distinct values | `participant_type == 'Team'` |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 80 null rows |  |
| [results/Equestrian.csv](#obj-results-equestrian-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values; 80 null rows |  |
| [results/Fencing.csv](#obj-results-fencing-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Fencing.csv](#obj-results-fencing-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 568/568 rows |  |
| [results/Fencing.csv](#obj-results-fencing-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 53/53 distinct values |  |
| [results/Fencing.csv](#obj-results-fencing-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 212/212 distinct values | `participant_type == 'Person'` |
| [results/Fencing.csv](#obj-results-fencing-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 48/48 distinct values | `participant_type == 'Team'` |
| [results/Fencing.csv](#obj-results-fencing-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Fencing.csv](#obj-results-fencing-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Football.csv](#obj-results-football-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Football.csv](#obj-results-football-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 116/116 rows |  |
| [results/Football.csv](#obj-results-football-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 23/23 distinct values |  |
| [results/Football.csv](#obj-results-football-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 28/28 distinct values | `participant_type == 'Team'` |
| [results/Football.csv](#obj-results-football-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 7/7 distinct values |  |
| [results/Football.csv](#obj-results-football-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 7/7 distinct values |  |
| [results/Golf.csv](#obj-results-golf-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Golf.csv](#obj-results-golf-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 599/599 rows |  |
| [results/Golf.csv](#obj-results-golf-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 38/38 distinct values |  |
| [results/Golf.csv](#obj-results-golf-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 120/120 distinct values | `participant_type == 'Person'` |
| [results/Golf.csv](#obj-results-golf-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 120 null rows |  |
| [results/Handball.csv](#obj-results-handball-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Handball.csv](#obj-results-handball-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 152/152 rows |  |
| [results/Handball.csv](#obj-results-handball-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 16/16 distinct values |  |
| [results/Handball.csv](#obj-results-handball-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 24/24 distinct values | `participant_type == 'Team'` |
| [results/Handball.csv](#obj-results-handball-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Handball.csv](#obj-results-handball-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | partial | 1/2 distinct values (1 unmatched) |  |
| [results/Hockey.csv](#obj-results-hockey-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Hockey.csv](#obj-results-hockey-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 152/152 rows |  |
| [results/Hockey.csv](#obj-results-hockey-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 15/15 distinct values |  |
| [results/Hockey.csv](#obj-results-hockey-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 24/24 distinct values | `participant_type == 'Team'` |
| [results/Hockey.csv](#obj-results-hockey-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Hockey.csv](#obj-results-hockey-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Judo.csv](#obj-results-judo-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Judo.csv](#obj-results-judo-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 884/884 rows |  |
| [results/Judo.csv](#obj-results-judo-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 122/122 distinct values |  |
| [results/Judo.csv](#obj-results-judo-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 378/378 distinct values | `participant_type == 'Person'` |
| [results/Judo.csv](#obj-results-judo-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 19/19 distinct values | `participant_type == 'Team'` |
| [results/Judo.csv](#obj-results-judo-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Marathon Swimming.csv](#obj-results-marathon-swimming-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Marathon Swimming.csv](#obj-results-marathon-swimming-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 55/55 rows |  |
| [results/Marathon Swimming.csv](#obj-results-marathon-swimming-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 29/29 distinct values |  |
| [results/Marathon Swimming.csv](#obj-results-marathon-swimming-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 55/55 distinct values | `participant_type == 'Person'` |
| [results/Marathon Swimming.csv](#obj-results-marathon-swimming-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Marathon Swimming.csv](#obj-results-marathon-swimming-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Modern Pentathlon.csv](#obj-results-modern-pentathlon-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Modern Pentathlon.csv](#obj-results-modern-pentathlon-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 540/540 rows |  |
| [results/Modern Pentathlon.csv](#obj-results-modern-pentathlon-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 31/31 distinct values |  |
| [results/Modern Pentathlon.csv](#obj-results-modern-pentathlon-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 72/72 distinct values | `participant_type == 'Person'` |
| [results/Modern Pentathlon.csv](#obj-results-modern-pentathlon-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 2/2 distinct values; 36 null rows |  |
| [results/Modern Pentathlon.csv](#obj-results-modern-pentathlon-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 2/2 distinct values; 36 null rows |  |
| [results/Rhythmic Gymnastics.csv](#obj-results-rhythmic-gymnastics-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Rhythmic Gymnastics.csv](#obj-results-rhythmic-gymnastics-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 198/198 rows |  |
| [results/Rhythmic Gymnastics.csv](#obj-results-rhythmic-gymnastics-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 21/21 distinct values |  |
| [results/Rhythmic Gymnastics.csv](#obj-results-rhythmic-gymnastics-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 24/24 distinct values | `participant_type == 'Person'` |
| [results/Rhythmic Gymnastics.csv](#obj-results-rhythmic-gymnastics-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 14/14 distinct values | `participant_type == 'Team'` |
| [results/Rhythmic Gymnastics.csv](#obj-results-rhythmic-gymnastics-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 18 null rows |  |
| [results/Rowing.csv](#obj-results-rowing-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Rowing.csv](#obj-results-rowing-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 629/629 rows |  |
| [results/Rowing.csv](#obj-results-rowing-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 66/66 distinct values |  |
| [results/Rowing.csv](#obj-results-rowing-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 65/65 distinct values | `participant_type == 'Person'` |
| [results/Rowing.csv](#obj-results-rowing-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 134/134 distinct values | `participant_type == 'Team'` |
| [results/Rowing.csv](#obj-results-rowing-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Rugby Sevens.csv](#obj-results-rugby-sevens-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Rugby Sevens.csv](#obj-results-rugby-sevens-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 136/136 rows |  |
| [results/Rugby Sevens.csv](#obj-results-rugby-sevens-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 16/16 distinct values |  |
| [results/Rugby Sevens.csv](#obj-results-rugby-sevens-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 24/24 distinct values | `participant_type == 'Team'` |
| [results/Rugby Sevens.csv](#obj-results-rugby-sevens-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Rugby Sevens.csv](#obj-results-rugby-sevens-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Sailing.csv](#obj-results-sailing-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Sailing.csv](#obj-results-sailing-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 2,879/2,879 rows |  |
| [results/Sailing.csv](#obj-results-sailing-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 65/65 distinct values |  |
| [results/Sailing.csv](#obj-results-sailing-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 174/174 distinct values | `participant_type == 'Person'` |
| [results/Sailing.csv](#obj-results-sailing-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 78/78 distinct values | `participant_type == 'Team'` |
| [results/Sailing.csv](#obj-results-sailing-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 252 null rows |  |
| [results/Sailing.csv](#obj-results-sailing-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values; 252 null rows |  |
| [results/Shooting.csv](#obj-results-shooting-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Shooting.csv](#obj-results-shooting-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 781/781 rows |  |
| [results/Shooting.csv](#obj-results-shooting-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 82/82 distinct values |  |
| [results/Shooting.csv](#obj-results-shooting-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 342/342 distinct values | `participant_type == 'Person'` |
| [results/Shooting.csv](#obj-results-shooting-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 60/60 distinct values | `participant_type == 'Team'` |
| [results/Shooting.csv](#obj-results-shooting-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Skateboarding.csv](#obj-results-skateboarding-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Skateboarding.csv](#obj-results-skateboarding-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 120/120 rows |  |
| [results/Skateboarding.csv](#obj-results-skateboarding-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 23/23 distinct values |  |
| [results/Skateboarding.csv](#obj-results-skateboarding-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 88/88 distinct values | `participant_type == 'Person'` |
| [results/Skateboarding.csv](#obj-results-skateboarding-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Sport Climbing.csv](#obj-results-sport-climbing-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Sport Climbing.csv](#obj-results-sport-climbing-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 216/216 rows |  |
| [results/Sport Climbing.csv](#obj-results-sport-climbing-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 22/22 distinct values |  |
| [results/Sport Climbing.csv](#obj-results-sport-climbing-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 68/68 distinct values | `participant_type == 'Person'` |
| [results/Sport Climbing.csv](#obj-results-sport-climbing-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values; 16 null rows |  |
| [results/Surfing.csv](#obj-results-surfing-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Surfing.csv](#obj-results-surfing-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 144/144 rows |  |
| [results/Surfing.csv](#obj-results-surfing-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 21/21 distinct values |  |
| [results/Surfing.csv](#obj-results-surfing-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 48/48 distinct values | `participant_type == 'Person'` |
| [results/Surfing.csv](#obj-results-surfing-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Surfing.csv](#obj-results-surfing-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Swimming.csv](#obj-results-swimming-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Swimming.csv](#obj-results-swimming-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 1,654/1,654 rows |  |
| [results/Swimming.csv](#obj-results-swimming-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 189/189 distinct values |  |
| [results/Swimming.csv](#obj-results-swimming-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 696/696 distinct values | `participant_type == 'Person'` |
| [results/Swimming.csv](#obj-results-swimming-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 112/112 distinct values | `participant_type == 'Team'` |
| [results/Swimming.csv](#obj-results-swimming-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Swimming.csv](#obj-results-swimming-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Table Tennis.csv](#obj-results-table-tennis-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Table Tennis.csv](#obj-results-table-tennis-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 364/364 rows |  |
| [results/Table Tennis.csv](#obj-results-table-tennis-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 60/60 distinct values |  |
| [results/Table Tennis.csv](#obj-results-table-tennis-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 134/134 distinct values | `participant_type == 'Person'` |
| [results/Table Tennis.csv](#obj-results-table-tennis-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 48/48 distinct values | `participant_type == 'Team'` |
| [results/Table Tennis.csv](#obj-results-table-tennis-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Taekwondo.csv](#obj-results-taekwondo-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Taekwondo.csv](#obj-results-taekwondo-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 316/316 rows |  |
| [results/Taekwondo.csv](#obj-results-taekwondo-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 62/62 distinct values |  |
| [results/Taekwondo.csv](#obj-results-taekwondo-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 134/134 distinct values | `participant_type == 'Person'` |
| [results/Taekwondo.csv](#obj-results-taekwondo-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Taekwondo.csv](#obj-results-taekwondo-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Tennis.csv](#obj-results-tennis-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Tennis.csv](#obj-results-tennis-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 416/416 rows |  |
| [results/Tennis.csv](#obj-results-tennis-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 41/41 distinct values |  |
| [results/Tennis.csv](#obj-results-tennis-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 128/128 distinct values | `participant_type == 'Person'` |
| [results/Tennis.csv](#obj-results-tennis-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 80/80 distinct values | `participant_type == 'Team'` |
| [results/Tennis.csv](#obj-results-tennis-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Trampoline Gymnastics.csv](#obj-results-trampoline-gymnastics-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Trampoline Gymnastics.csv](#obj-results-trampoline-gymnastics-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 52/52 rows |  |
| [results/Trampoline Gymnastics.csv](#obj-results-trampoline-gymnastics-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 19/19 distinct values |  |
| [results/Trampoline Gymnastics.csv](#obj-results-trampoline-gymnastics-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 32/32 distinct values | `participant_type == 'Person'` |
| [results/Trampoline Gymnastics.csv](#obj-results-trampoline-gymnastics-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Trampoline Gymnastics.csv](#obj-results-trampoline-gymnastics-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 125/125 rows |  |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 42/42 distinct values |  |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 110/110 distinct values | `participant_type == 'Person'` |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 15/15 distinct values | `participant_type == 'Team'` |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Triathlon.csv](#obj-results-triathlon-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Volleyball.csv](#obj-results-volleyball-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Volleyball.csv](#obj-results-volleyball-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 104/104 rows |  |
| [results/Volleyball.csv](#obj-results-volleyball-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 17/17 distinct values |  |
| [results/Volleyball.csv](#obj-results-volleyball-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 24/24 distinct values | `participant_type == 'Team'` |
| [results/Volleyball.csv](#obj-results-volleyball-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Water Polo.csv](#obj-results-water-polo-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Water Polo.csv](#obj-results-water-polo-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 148/148 rows |  |
| [results/Water Polo.csv](#obj-results-water-polo-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 15/15 distinct values |  |
| [results/Water Polo.csv](#obj-results-water-polo-csv) | `participant_code` | [teams.csv](#obj-teams-csv) | `code` | verified | 22/22 distinct values | `participant_type == 'Team'` |
| [results/Water Polo.csv](#obj-results-water-polo-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Water Polo.csv](#obj-results-water-polo-csv) | `venue` | [venues.csv](#obj-venues-csv) | `venue` | verified | 2/2 distinct values |  |
| [results/Weightlifting.csv](#obj-results-weightlifting-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Weightlifting.csv](#obj-results-weightlifting-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 122/122 rows |  |
| [results/Weightlifting.csv](#obj-results-weightlifting-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 59/59 distinct values |  |
| [results/Weightlifting.csv](#obj-results-weightlifting-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 122/122 distinct values | `participant_type == 'Person'` |
| [results/Weightlifting.csv](#obj-results-weightlifting-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |
| [results/Wrestling.csv](#obj-results-wrestling-csv) | `discipline_name` | [events.csv](#obj-events-csv) | `sport` | verified | 1/1 distinct values |  |
| [results/Wrestling.csv](#obj-results-wrestling-csv) | `discipline_code` + `event_name` | [events.csv](#obj-events-csv) | `sport_code` + `event` | verified | 688/688 rows |  |
| [results/Wrestling.csv](#obj-results-wrestling-csv) | `participant_country_code` | [nocs.csv](#obj-nocs-csv) | `code` | verified | 62/62 distinct values |  |
| [results/Wrestling.csv](#obj-results-wrestling-csv) | `participant_code` | [athletes.csv](#obj-athletes-csv) | `code` | verified | 291/291 distinct values | `participant_type == 'Person'` |
| [results/Wrestling.csv](#obj-results-wrestling-csv) | `venue` | [schedules.csv](#obj-schedules-csv) | `venue` | verified | 1/1 distinct values |  |

---

_Generated by `schema/build_schema.py` on 2026-12-18. Source: <https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games?resource=download> (license CC BY-NC-SA 4.0)._
