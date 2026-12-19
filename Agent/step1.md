# STEP 1 — Data Layer + Analytics Dashboard (Gradio Tabs 1–4)

> **Audience:** an AI coding agent that will implement Step 1 alone.
> **Rule of this document:** everything here was checked against the real dataset. The code in sections 9–12 was **executed**: 76 automated tests pass, the Gradio 6 server starts, and all endpoints answer. Copy it, then adapt it. Do not "improve" it before the tests pass.

---

## 0. Rules for the agent (read first)

1. **Read the whole file before writing code.** Sections 3 (questions) and 8 (traps) change how you code.
2. **Work in phases A → F.** Each phase ends with a **CHECKPOINT**. If a checkpoint fails, fix it before moving on.
3. **Never guess.** If the data in `./data` differs from section 7, **stop and ask the user**.
4. **Ask the user** at every place marked 🙋 **ASK USER**. Wait for the answer. If no answer comes, use the stated default and write it in `README.md` under "Assumptions".
5. **No scope creep.** Build only what section 1 lists. Extra pages are allowed only after everything passes and the user agrees.
6. **Keep interfaces stable.** Step 2 and Step 3 import `get_data()` and `filter_data()`. Do not rename them (section 17).
7. **After finishing, do your own research** (section 16). Better ideas may exist. Propose them to the user; do not silently replace working code.
8. **Academic integrity.** This is a graded team project. Use public repos for *ideas*. Write your own code. Credit inspirations in the README.

---

## 1. Goal and Definition of Done

Build the **analytics half** of a Gradio app for the Paris 2024 Olympics, as a clean Python package.

### Deliverables of Step 1
| # | Deliverable | Done when |
|---|---|---|
| 1 | Data layer (`src/data/`) | `get_data()` returns clean tables; `scripts/check_data.py` passes |
| 2 | One filter function | `filter_data()` drives every tab |
| 3 | Tab 1 Overview | 5 KPI cards, medal donut, Top-10 bar |
| 4 | Tab 2 Global & Continental | choropleth, sunburst, 2 grouped bars |
| 5 | Tab 3 Athletes | search → profile card, age violin, gender charts |
| 6 | Tab 4 Arena & Schedule | Gantt timeline, venue map |
| 7 | `app.py` | runs with `python app.py`; filters update all tabs |
| 8 | Tests | `pytest` is green |
| 9 | `requirements.txt`, `README.md` | a fresh machine can run the app |

### Out of scope for Step 1
Tab 5 (AI), W&B, model training, deployment. Leave an empty placeholder tab only if the user asks.

---

## 2. Context

- **Course project:** "Post-Winter Break Team Project: Advanced ML Deployment & Rich Analytics with Gradio & W&B" (SEDS 2026).
- **Required Step-1 features** (from the assignment):
  - Global filters: multiselect Country (NOC), multiselect Sport, checkboxes Gold/Silver/Bronze. They must update **all** tabs.
  - Tab 1: KPIs (Athletes, Countries, Sports, Medals, Events), medal donut, Top-10 standings bar.
  - Tab 2: choropleth map, hierarchy Continent → Country → Sport → Medal, side-by-side grouped bars.
  - Tab 3: athlete search/dropdown → **Athlete Profile Card** (full name, NOC, height, weight, coach, disciplines, **profile image**); age violin/box plots; gender distribution.
  - Tab 4: event schedule as Gantt/timeline; Paris venue map ("scatter mapbox").
- **Dataset (Kaggle):** https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games
  - Data tab: https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games/data
  - ⚠️ Do **not** confuse it with `sajkazmi/paris-olympics-2024-games-dataset-updated-daily` (different dataset, different columns).
- The CSVs are already in `./data` (the user said so).

---

## 3. 🙋 Questions for the user (ask BEFORE coding)

Ask them **in one message**. Show the default so the user can just answer "ok".

| ID | Question | Default if no answer |
|---|---|---|
| D1 | Python version available? (need **3.10+**, tested on 3.12) | use the installed one if ≥ 3.10 |
| D2 | Count **alternate athletes** (189 rows with `function = "Alternate Athlete"`) in the Athletes KPI? | **Yes**, count all 11,113 rows; note it in the README |
| D3 | Should the Medal checkboxes also shrink the athlete charts? | **No.** They only filter medal tables/charts. A caption says so |
| D4 | Filters as **left sidebar** (`gr.Sidebar`) or a **top bar**? | Sidebar |
| D5 | Athlete **photos**: allow runtime requests to Wikidata/Wikimedia Commons (best effort, ~50% hit rate, fallback = initials avatar)? | Yes, with fallback |
| D6 | Continent rule for Turkey, Cyprus, Armenia, Azerbaijan, Georgia, Kazakhstan: keep library default (**Asia**) or force **Europe**? | Keep default; note it in README |
| D7 | Is it OK to take **ideas** from public repos listed in section 16 (code not copied)? | Yes, ideas only |
| D8 | Is `./data` the unmodified Kaggle download (same version for the whole team)? | Assume yes; `check_data.py` verifies |

> If the user wants a different default, change only the matching place: D2/D3 → `filters.py` and `overview.py`; D4 → `app.py`; D6 → `CONTINENT_OVERRIDES` in `constants.py`.

---

## 4. Environment and tools

### 4.1 Packages (tested versions in the last column)
| Package | Why | Tested with |
|---|---|---|
| `gradio` | the web app (**v6 API**, see trap T19) | 6.34.0 |
| `plotly` | all charts; use `px.scatter_map` (NOT `scatter_mapbox`) | 7.2.0 |
| `pandas` | tables (**pandas 3**: string dtype, copy-on-write) | 3.0.6 |
| `numpy` | NaN handling | (comes with pandas) |
| `pycountry` | ISO country data | latest |
| `pycountry-convert` | country → continent | latest |
| `requests` | photo lookup (Wikidata) | latest |
| `pytest` | tests | latest |

Optional: `geopy` (only to verify venue coordinates), `kaggle` (only if `./data` is missing).

### 4.2 Commands
```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install "gradio>=6,<7" "plotly>=6" "pandas>=2.2" numpy pycountry pycountry-convert requests pytest
pip freeze > requirements.lock.txt   # keep for reproducibility
```

`requirements.txt` (what Hugging Face will install later; loose ranges, no dev tools):
```
gradio>=6,<7
plotly>=6
pandas>=2.2
numpy
pycountry
pycountry-convert
requests
```
> Plotly 5.24+ has `px.scatter_map`. Plotly 7 **removed** `scatter_mapbox` and `ff.create_gantt`. Use `px.scatter_map` and `px.timeline`.

### 4.3 If `./data` is empty or missing
Ask the user to run (needs their Kaggle API token in `~/.kaggle/kaggle.json`):
```bash
pip install kaggle
kaggle datasets download -d piterfm/paris-2024-olympic-summer-games -p data --unzip
```
Or download manually from the Kaggle page (button *Download*) and unzip into `./data`.

---

## 5. Project structure (create exactly this)

```
paris2024-olympics/
├── app.py                         # Gradio app (section 12)
├── requirements.txt
├── README.md
├── data/                          # Kaggle CSVs (+ photo_cache.json created at runtime)
├── docs/
│   └── data_notes.md              # your discovery notes (phase A)
├── scripts/
│   ├── check_data.py              # schema guard (section 6)
│   └── profile_data.py            # profiler (section 6)
├── src/
│   ├── __init__.py
│   ├── data/
│   │   ├── __init__.py
│   │   ├── constants.py           # lookup tables (section 9.1)
│   │   ├── load_data.py           # load + clean + master tables (9.2)
│   │   └── filters.py             # filter_data() (9.3)
│   └── tabs/
│       ├── __init__.py
│       ├── common.py              # empty_fig, medal_table (11.1)
│       ├── overview.py            # Tab 1 (11.2)
│       ├── global_analysis.py     # Tab 2 (11.3)
│       ├── athletes.py            # Tab 3 (11.4)
│       ├── photos.py              # Tab 3 photos (11.5)
│       └── arena.py               # Tab 4 (11.6)
└── tests/
    ├── test_data_and_filters.py
    └── test_figures_smoke.py
```
Every `__init__.py` is an **empty file**. Run all commands from the project root (imports start with `src.`).

---

## 6. Phase A — Discover the data (do this before any coding)

**Goal:** know every file, key, and trap yourself. Do not trust this document blindly.

### A1. Run the guard and the profiler
Create `scripts/check_data.py` and `scripts/profile_data.py` (code below), then:
```bash
python scripts/check_data.py       # must print "All files look as expected."
python scripts/profile_data.py     # writes docs/data_profile.txt
```
If `check_data.py` fails → **stop, show the output to the user** (old Kaggle version? renamed file?).

### A2. Manual exploration checklist (write findings in `docs/data_notes.md`)
For **each** CSV, answer in the notes:
1. Shape, columns, dtypes (`df.info()`).
2. Primary key? Test: `df["code"].is_unique`.
3. Null count per column; **zeros that mean "missing"** (`(df == 0).sum()`).
4. Columns that hold **stringified lists** (`disciplines`, `events`, `sports`, `athletes`).
5. Every small categorical: `value_counts(dropna=False)`.
6. Join keys between files and the **match rate** (`isin`).
7. Two different spellings of the same thing (country names, venue names, gender codes).

Useful one-liners:
```python
import pandas as pd
df = pd.read_csv("data/athletes.csv", low_memory=False)
df.info(); df.describe(include="all").T.head(40)
df["height"].eq(0).sum()                         # zeros = unknown?
df["disciplines"].str.contains(",").sum()        # multi-sport athletes
set(medallists["code_athlete"]) - set(df["code"])  # join coverage -> should be empty
```

### A3. `scripts/check_data.py`
```python
# scripts/check_data.py
"""Run FIRST:  python scripts/check_data.py   -> exits 1 and prints every mismatch with the expected schema."""
import sys
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
EXPECTED = {   # file: (min_rows, required columns)
    "athletes.csv": (11000, ["code", "name", "name_tv", "gender", "function", "country_code", "country", "height", "weight",
                              "disciplines", "events", "birth_date", "coach", "current"]),
    "medals.csv": (1000, ["medal_type", "medal_date", "name", "gender", "discipline", "event", "event_type", "code", "country_code", "country"]),
    "medallists.csv": (2000, ["medal_type", "name", "gender", "country_code", "discipline", "event", "code_athlete", "code_team", "is_medallist"]),
    "medals_total.csv": (90, ["country_code", "country", "Gold Medal", "Silver Medal", "Bronze Medal", "Total"]),
    "events.csv": (300, ["event", "sport", "sport_code", "tag"]),
    "schedules.csv": (3800, ["start_date", "end_date", "day", "status", "discipline", "event", "event_medal", "phase", "venue", "venue_code"]),
    "venues.csv": (30, ["venue", "sports", "date_start", "date_end", "tag"]),
    "nocs.csv": (200, ["code", "country", "country_long", "tag", "note"]),
    "coaches.csv": (900, ["code", "name", "country_code", "disciplines"]),
    "teams.csv": (1600, ["code", "team", "country_code", "discipline", "athletes"]),
}
problems = []
for fname, (min_rows, cols) in EXPECTED.items():
    p = DATA / fname
    if not p.exists():
        problems.append(f"MISSING FILE {p}")
        continue
    df = pd.read_csv(p, low_memory=False, nrows=None)
    miss = [c for c in cols if c not in df.columns]
    if miss:
        problems.append(f"{fname}: missing columns {miss}. Actual columns: {list(df.columns)}")
    if len(df) < min_rows:
        problems.append(f"{fname}: only {len(df)} rows (expected >= {min_rows}) - old/partial download?")
    print(f"[ok] {fname:18s} rows={len(df):6d} cols={df.shape[1]}")
if problems:
    print("\nPROBLEMS:\n - " + "\n - ".join(problems))
    sys.exit(1)
print("\nAll files look as expected.")
```

### A4. `scripts/profile_data.py`
```python
# scripts/profile_data.py
"""Generic profiler: python scripts/profile_data.py  -> prints a data profile for every CSV in ./data and writes docs/data_profile.txt"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
OUT = Path(__file__).resolve().parents[1] / "docs"; OUT.mkdir(exist_ok=True)
lines = []
for p in sorted(DATA.glob("*.csv")):
    df = pd.read_csv(p, low_memory=False)
    lines += ["=" * 90, f"{p.name}  shape={df.shape}  duplicated_rows={df.duplicated().sum()}"]
    prof = pd.DataFrame({"dtype": df.dtypes.astype(str), "nulls": df.isna().sum(), "zeros": (df.select_dtypes("number") == 0).sum(),
                         "nunique": df.nunique(), "example": df.iloc[0].astype(str).str[:50]})
    lines.append(prof.to_string())
    for c in df.columns:                                   # show the values of every small categorical column
        if df[c].nunique() <= 8:
            lines.append(f"  values[{c}] = {df[c].value_counts(dropna=False).to_dict()}")
text = "\n".join(lines)
print(text)
(OUT / "data_profile.txt").write_text(text, encoding="utf-8")
```

### A5. ✅ CHECKPOINT A
- `check_data.py` passes.
- `docs/data_notes.md` exists and lists at least the traps of section 8 that you confirmed yourself.
- You asked the user the questions of section 3.

---

## 7. Data dictionary (verified)

Numbers come from a full copy of the dataset profiled with pandas 3. If yours differ slightly, note it; if they differ a lot, ask the user.

| File | Rows × Cols | One row = | Key columns | Use in Step 1 |
|---|---|---|---|---|
| `athletes.csv` | 11,113 × 36 | one person | `code` (int, unique), `name`, `name_tv`, `gender` (Male/Female), `function`, `country_code`, `country`, `height`, `weight`, `disciplines`, `events`, `birth_date`, `coach` | KPIs, Tab 3 |
| `medals.csv` | 1,044 × 13 | **one medal awarded** (team medal = 1 row) | `medal_type`, `discipline`, `event`, `country_code`, `country`, `medal_date`, `code` | **all medal counts** |
| `medallists.csv` | 2,315 × 21 | one athlete × one medal (team medal = many rows) | `code_athlete` (joins `athletes.code`), `code_team`, `medal_type`, `discipline`, `event` | athlete medal list on the profile card |
| `medals_total.csv` | 92 × 7 | one country | `country_code`, `Gold Medal`, `Silver Medal`, `Bronze Medal`, `Total` | **reference only** (trap T6) |
| `events.csv` | 329 × 5 | one medal event | `event`, `sport`, `sport_code`, `tag` | Events KPI, sport list |
| `schedules.csv` | 3,895 × 16 | one session | `start_date`, `end_date`, `day`, `status`, `discipline`, `event`, `phase`, `event_medal`, `venue`, `venue_code` | Tab 4 Gantt |
| `venues.csv` | 35 × 6 | one venue | `venue`, `sports` (list text), `date_start`, `date_end` — **no coordinates** | Tab 4 map |
| `nocs.csv` | 224 × 5 | one NOC | `code`, `country`, `note` (P/H/NP) — includes historic NOCs | not needed |
| `coaches.csv` | 974 × 12 | one coach | `code`, `name`, `country_code`, `disciplines` | not needed (the card uses `athletes.coach`) |
| `teams.csv` | 1,698 × 16 | one team entry | `code`, `team`, `country_code`, `discipline`, `athletes` | not needed (maybe Step 2) |

Other files may exist in `./data` (`schedules_preliminary.csv`, `technical_officials.csv`, `torch_route.csv`, a `results/` folder). Step 1 does **not** need them. Ignore them.

### Facts you will need
- **45 sports** in `events.csv`; 47 `discipline` values in `schedules.csv` (adds *Opening/Closing Ceremony*).
- **206 country codes** among athletes; only **92** countries won medals (+ `AIN`, `EOR`).
- Medals by type in `medals.csv`: **Gold 329, Silver 330, Bronze 385 = 1,044**.
- `medals.csv` and `medallists.csv` use the **same** sport names as `events.csv` (checked).
- `schedules.csv` timestamps all carry `+02:00` (Paris summer time). Status: FINISHED 3,824 · CANCELLED 70 · SCHEDULED 1.

---

## 8. Known traps (symptom → cause → fix)

| # | Trap | Cause | Fix (already in the code) |
|---|---|---|---|
| T1 | Height/weight charts look absurd (mean height 82 cm) | `0.0` means **unknown**: height 0 in 6,032 rows, weight 0 in 10,792 rows | `replace(0, np.nan)`. Result: height missing 54%, **weight missing 97%** |
| T2 | `ast.literal_eval` crashes | 3 rows have **unquoted** lists: `[Athletics]`, `[4 x 400m Relay Mixed]` | `parse_list()` with a fallback parser |
| T3 | **Choropleth is missing Germany, Netherlands, Switzerland, …** | CSVs use **IOC** codes; Plotly needs **ISO-3**. **86 codes differ** | `IOC2ISO` dict, applied in **one pass** |
| T3b | Bahrain shows as Brunei | IOC `BRN`=Bahrain but ISO `BRN`=Brunei; IOC `BRU`=Brunei | single-pass `dict.get`, **never chained `.replace`** |
| T4 | Continent = "Unknown" for 4 codes | `AIN`, `EOR` are not countries; `TLS`, `KOS` unknown to the library | `CONTINENT_OVERRIDES` (`Neutral / Refugee`, Asia, Europe) |
| T5 | Medal totals too high (≈2,315) | `medallists.csv` has one row **per athlete**; a team medal repeats | count medals from **`medals.csv`** only |
| T6 | Table differs from `medals_total.csv` by 1 | `medals_total.csv` lacks **1 bronze for Indonesia** (badminton, Tunjung; her row has `medal_code = NaN`). `medals.csv` has it | use `medals.csv` (1,044); mention it in the README |
| T7 | Merge/rename errors | `medal_type` = `"Gold Medal"`; `medals_total` columns contain spaces | strip `" Medal"` → `Gold/Silver/Bronze` |
| T8 | Gender filters return nothing | `athletes`: Male/Female · `medals.csv`: **M/W/X/O** · `schedules`: M/W/X/O | never mix; use `athletes.gender` for people |
| T9 | Names do not match across files | `ALEKSANYAN Artur` (athletes, medallists) vs `Artur ALEKSANYAN` (medals) | **join on codes, never on names**; show `name_tv` |
| T10 | Wrong athlete selected | 10 duplicated names are **different people** | the dropdown value is `code`, not the name |
| T11 | `medals.code` join fails | `medals.code` is an **athlete code** for individual events but a **team code** (`DIVW3MTEAM2-CHN01`) for team events | do not join `medals` to `athletes` |
| T12 | Venues not found in the schedule | **17 venue names differ** (`Roland-Garros Stadium` vs `Stade Roland-Garros`, `La Concorde 1..4`, …); `'Cycling Track '` has a trailing space | `VENUE_ALIASES`, `.strip()` |
| T13 | Map crashes / empty | `venues.csv` has **no lat/lon**; Tahiti is 15,700 km away; `scatter_mapbox` removed in Plotly 7 | `VENUE_COORDS` + `px.scatter_map` + a "Map area" selector |
| T14 | Gantt freezes the browser | 3,895 bars; 2 rows have no `end_date`; some sessions last 0 min | cap at 400 bars, sort by start, fill missing ends (+2 h for ceremonies), give 0-minute sessions 5 min |
| T15 | Sport filter drops athletes | 32 athletes have **two** sports (`['Cycling Road','Triathlon']`) | filter with `any(sport in selected)`; use `sports[0]` as the primary `sport` for violins |
| T16 | Browser lags on Tab 3 | dropdown with 11,113 choices | **search box → ≤50 matches → dropdown** |
| T17 | Card layout breaks | `coach` text contains `<br>`, quotes, `&` | `html.escape()` every field |
| T18 | `FutureWarning` / odd dtypes | pandas 3: `str` dtype, copy-on-write, no chained assignment | assign with `df["c"] = ...`; use `pd.isna`; `Float64` for age |
| T19 | `TypeError: Blocks() got an unexpected keyword 'theme'` | **Gradio 6** moved `theme`, `css`, `js`, `head` to `demo.launch()` | `gr.Blocks()` has **no** arguments |
| T20 | Sunburst parents show a weird colour | Plotly uses key `"(?)"` for mixed parents | add `"(?)": "#d9d9d9"` to `color_discrete_map` |
| T21 | Crash when filters match nothing | empty DataFrames | every chart function starts with `if df.empty: return empty_fig()` |
| T22 | Neutral athletes / Refugee team not on the map | `AIN`, `EOR` have no polygon (Kosovo may also not draw) | removed from the map; the number is still in the other charts. Say so in a caption |
| T23 | Continent counts look odd | `pycountry-convert` puts Turkey, Cyprus, Armenia, Azerbaijan, Georgia, Kazakhstan in **Asia** | decision D6; document it |
| T24 | Age outliers | ages 11–69 are **real** (skateboarders, equestrian riders) | keep them; age is computed at **2024-07-26** |
| T25 | Hugging Face rejects big files later | files > 10 MB need Git LFS | largest CSV is 7.2 MB → plain git is fine |

---

## 9. Phase B — Data layer

> Create the files **exactly** as below. Each is short and has a single job.

### 9.1 `src/data/constants.py` — lookup tables
Contains: medal colours, `IOC2ISO` (86 codes), `NO_MAP_CODES`, `CONTINENT_OVERRIDES`, `VENUE_ALIASES` (17), `VENUE_COORDS` (35 venues).

```python
# src/data/constants.py
"""Static lookup tables. Verified against the Kaggle files (see step1.md section 7)."""

MEDAL_ORDER = ["Gold", "Silver", "Bronze"]
MEDAL_COLORS = {"Gold": "#D4AF37", "Silver": "#A8A9AD", "Bronze": "#CD7F32"}
GENDER_COLORS = {"Male": "#1f77b4", "Female": "#e377c2"}
OLYMPICS_START = "2024-07-26"          # age reference date

# IOC code (used in the CSVs)  ->  ISO-3166 alpha-3 (needed by Plotly choropleth).
# Apply with ONE pass: df["country_code"].map(lambda c: IOC2ISO.get(c, c)).
# NEVER chain replacements: BRN (Bahrain in IOC) -> BHR, but BRU (Brunei) -> BRN.
IOC2ISO = {
    "GAM": "GMB", "UAE": "ARE", "IRI": "IRN", "MAW": "MWI", "MAS": "MYS", "MTN": "MRT",
    "SKN": "KNA", "CGO": "COG", "PUR": "PRI", "ISV": "VIR", "OMA": "OMN", "LBA": "LBY",
    "ALG": "DZA", "CAY": "CYM", "VIN": "VCT", "BER": "BMU", "ARU": "ABW", "CRO": "HRV",
    "PAR": "PRY", "KUW": "KWT", "GER": "DEU", "VAN": "VUT", "BHU": "BTN", "BAN": "BGD",
    "CAM": "KHM", "LES": "LSO", "VIE": "VNM", "TPE": "TWN", "KOS": "XKX", "FIJ": "FJI",
    "CRC": "CRI", "BUL": "BGR", "MRI": "MUS", "BUR": "BFA", "GRN": "GRD", "BAR": "BRB",
    "SEY": "SYC", "MON": "MCO", "ANT": "ATG", "CHI": "CHL", "NIG": "NER", "CHA": "TCD",
    "NGR": "NGA", "BIZ": "BLZ", "GBS": "GNB", "MGL": "MNG", "ZIM": "ZWE", "IVB": "VGB",
    "GUI": "GIN", "ESA": "SLV", "SOL": "SLB", "SUD": "SDN", "RSA": "ZAF", "INA": "IDN",
    "DEN": "DNK", "ANG": "AGO", "TAN": "TZA", "ZAM": "ZMB", "KSA": "SAU", "TOG": "TGO",
    "HAI": "HTI", "BAH": "BHS", "BRU": "BRN", "URU": "URY", "MAD": "MDG", "POR": "PRT",
    "NEP": "NPL", "HON": "HND", "PLE": "PSE", "SRI": "LKA", "NED": "NLD", "MYA": "MMR",
    "BOT": "BWA", "LAT": "LVA", "TGA": "TON", "NCA": "NIC", "GEQ": "GNQ", "GUA": "GTM",
    "GRE": "GRC", "ASA": "ASM", "SAM": "WSM", "PHI": "PHL", "SUI": "CHE", "SLO": "SVN",
    "BRN": "BHR",
}

# Codes with no ISO country -> no map location. They still count everywhere else.
NO_MAP_CODES = {"AIN": "Individual Neutral Athletes", "EOR": "Refugee Olympic Team"}

# pycountry_convert cannot place these.
CONTINENT_OVERRIDES = {
    "TLS": "Asia", "XKX": "Europe", "KOS": "Europe",
    "AIN": "Neutral / Refugee", "EOR": "Neutral / Refugee",
}

# schedules.csv uses venue names that differ from venues.csv -> map to the venues.csv name.
VENUE_ALIASES = {
    "BMX Stadium": "Saint-Quentin-en-Yvelines BMX Stadium",
    "Champ-de-Mars Arena": "Champ de Mars Arena",
    "Chateauroux Shooting Ctr": "Chateauroux Shooting Centre",
    "La Chapelle Arena": "Porte de La Chapelle Arena",
    "La Concorde 1": "La Concorde", "La Concorde 2": "La Concorde",
    "La Concorde 3": "La Concorde", "La Concorde 4": "La Concorde",
    "Le Bourget Climbing Venue": "Le Bourget Sport Climbing Venue",
    "Le Golf National": "Golf National",
    "National Velodrome": "Saint-Quentin-en-Yvelines Velodrome",
    "Nautical St - Flat water": "Vaires-sur-Marne Nautical Stadium",
    "Nautical St - White water": "Vaires-sur-Marne Nautical Stadium",
    "Roland-Garros Stadium": "Stade Roland-Garros",
    "South Paris Arena 1": "South Paris Arena", "South Paris Arena 4": "South Paris Arena",
    "South Paris Arena 6": "South Paris Arena",
}

# venues.csv has NO coordinates -> hard-code (name -> lat, lon, city, region).
# region: "paris" = Ile-de-France cluster, "france" = other French city, "tahiti" = overseas.
VENUE_COORDS = {
    "Aquatics Centre": (48.9246, 2.3567, "Saint-Denis", "paris"),
    "Bercy Arena": (48.8387, 2.3786, "Paris", "paris"),
    "Bordeaux Stadium": (44.8975, -0.5617, "Bordeaux", "france"),
    "Champ de Mars Arena": (48.8556, 2.2986, "Paris", "paris"),
    "Château de Versailles": (48.8049, 2.1204, "Versailles", "paris"),
    "Chateauroux Shooting Centre": (46.8103, 1.6913, "Châteauroux", "france"),  # VERIFY
    "Eiffel Tower Stadium": (48.8556, 2.2906, "Paris", "paris"),
    "Elancourt Hill": (48.7839, 1.9589, "Élancourt", "paris"),                  # VERIFY
    "Geoffroy-Guichard Stadium": (45.4608, 4.3903, "Saint-Étienne", "france"),
    "Grand Palais": (48.8662, 2.3125, "Paris", "paris"),
    "Hôtel de Ville": (48.8566, 2.3522, "Paris", "paris"),
    "Invalides": (48.8567, 2.3125, "Paris", "paris"),
    "La Beaujoire Stadium": (47.2559, -1.5253, "Nantes", "france"),
    "La Concorde": (48.8656, 2.3212, "Paris", "paris"),
    "Le Bourget Sport Climbing Venue": (48.9372, 2.4253, "Le Bourget", "paris"),  # VERIFY
    "Golf National": (48.7544, 2.0739, "Guyancourt", "paris"),
    "Lyon Stadium": (45.7653, 4.9822, "Décines-Charpieu (Lyon)", "france"),
    "Marseille Marina": (43.2755, 5.3589, "Marseille", "france"),                 # VERIFY
    "Marseille Stadium": (43.2699, 5.3959, "Marseille", "france"),
    "Nice Stadium": (43.7052, 7.1927, "Nice", "france"),
    "North Paris Arena": (48.9737, 2.5155, "Villepinte", "paris"),
    "Parc des Princes": (48.8414, 2.2530, "Paris", "paris"),
    "Paris La Defense Arena": (48.8957, 2.2297, "Nanterre", "paris"),
    "Pierre Mauroy Stadium": (50.6119, 3.1305, "Villeneuve-d'Ascq (Lille)", "france"),
    "Pont Alexandre III": (48.8638, 2.3135, "Paris", "paris"),
    "Porte de La Chapelle Arena": (48.8987, 2.3592, "Paris", "paris"),
    "Stade Roland-Garros": (48.8470, 2.2530, "Paris", "paris"),
    "Saint-Quentin-en-Yvelines BMX Stadium": (48.7866, 2.0352, "Montigny-le-Bretonneux", "paris"),  # VERIFY
    "Saint-Quentin-en-Yvelines Velodrome": (48.7877, 2.0456, "Montigny-le-Bretonneux", "paris"),    # VERIFY
    "South Paris Arena": (48.8322, 2.2878, "Paris", "paris"),
    "Stade de France": (48.9245, 2.3601, "Saint-Denis", "paris"),
    "Teahupo'o, Tahiti": (-17.8450, -149.2680, "Teahupo'o (Tahiti)", "tahiti"),
    "Trocadéro": (48.8616, 2.2893, "Paris", "paris"),
    "Vaires-sur-Marne Nautical Stadium": (48.8635, 2.6372, "Vaires-sur-Marne", "paris"),  # VERIFY
    "Yves-du-Manoir Stadium": (48.9302, 2.2492, "Colombes", "paris"),
}
```

#### ⚠️ Venue coordinates — verification required
`VENUE_COORDS` is hand-written because the CSV has no coordinates. Lines marked `# VERIFY` are the ones with lower confidence (a reference repo and this table disagree, or the site is large).
1. Plot them (Tab 4) and compare with OpenStreetMap by eye.
2. For every `# VERIFY` venue, search the name on https://www.openstreetmap.org (or Google Maps), and copy the centre of the venue.
3. Accept a position within ~1.5 km. Fix the others in `constants.py`, then remove the `# VERIFY` comment.
4. Optional automatic check with `geopy` (Nominatim): one request per second, set a `user_agent`, cache the result in `data/venue_coordinates.csv`.

### 9.2 `src/data/load_data.py` — load, clean, build master tables
What it builds:

| Table | Source | Added columns |
|---|---|---|
| `athletes` | `athletes.csv` | `sports` (list), `sport` (first), `events_list`, `age` (at 2024-07-26), `display_name`, `iso3`, `continent`; height/weight 0 → NaN |
| `medals` | `medals.csv` | `sport` (renamed), `medal` (Gold/Silver/Bronze), `iso3`, `continent` |
| `medallists` | `medallists.csv` | `sport`, `medal`, `height`, `weight`, `age` (merged from athletes) |
| `schedule` | `schedules.csv` | `start`, `end` (Paris local time, never NaT), `sport`, `venue_std`, `is_medal_event` |
| `venues` | `venues.csv` | `sports_list`, `sports_text`, `lat`, `lon`, `city`, `region` |

`get_data()` is cached with `lru_cache` → the CSVs are read **once** (~0.6 s).

```python
# src/data/load_data.py
"""Load + clean + build the master tables. Import `get_data()` everywhere; never re-read CSVs."""
import ast
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
import pycountry_convert as pcc

from src.data.constants import (CONTINENT_OVERRIDES, IOC2ISO, OLYMPICS_START,
                                VENUE_ALIASES, VENUE_COORDS)

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


# ---------- helpers ----------
def parse_list(x) -> list:
    """Parse "['A', 'B']" safely. 3 rows in athletes.csv are UNQUOTED: "[Athletics]"."""
    if pd.isna(x):
        return []
    s = str(x).strip()
    try:
        v = ast.literal_eval(s)
        if isinstance(v, (list, tuple)):
            return [str(i).strip() for i in v]
    except (ValueError, SyntaxError):
        pass
    return [p.strip().strip("'\"") for p in s.strip("[]").split(",") if p.strip()]


def to_iso3(ioc: str) -> str:
    return IOC2ISO.get(ioc, ioc)          # single pass, never chained


def continent_of(ioc: str) -> str:
    iso = to_iso3(ioc)
    if iso in CONTINENT_OVERRIDES:
        return CONTINENT_OVERRIDES[iso]
    if ioc in CONTINENT_OVERRIDES:
        return CONTINENT_OVERRIDES[ioc]
    try:
        a2 = pcc.country_alpha3_to_country_alpha2(iso)
        return pcc.convert_continent_code_to_continent_name(pcc.country_alpha2_to_continent_code(a2))
    except Exception:
        return "Unknown"


def _read(name: str) -> pd.DataFrame:
    path = DATA_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Put the Kaggle CSVs in ./data (see step1.md section 4).")
    return pd.read_csv(path, low_memory=False)


# ---------- builders ----------
def _build_athletes(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.copy()
    df["height"] = df["height"].replace(0, np.nan)          # 0 means "unknown" (6,032 rows!)
    df["weight"] = df["weight"].replace(0, np.nan)          # 10,792 rows
    df["sports"] = df["disciplines"].map(parse_list)
    df["events_list"] = df["events"].map(parse_list)
    df["sport"] = df["sports"].map(lambda l: l[0] if l else "Unknown")   # primary sport
    bd = pd.to_datetime(df["birth_date"], errors="coerce")
    ref = pd.Timestamp(OLYMPICS_START)
    df["age"] = ((ref - bd).dt.days // 365.25).astype("Float64")
    df["display_name"] = df["name_tv"].fillna(df["name"])
    df["iso3"] = df["country_code"].map(to_iso3)
    df["continent"] = df["country_code"].map(continent_of)
    return df


def _build_medals(raw: pd.DataFrame) -> pd.DataFrame:
    """medals.csv = ONE ROW PER MEDAL AWARDED (team medal = 1 row). 1,044 rows."""
    df = raw.rename(columns={"discipline": "sport"}).copy()
    df["medal"] = df["medal_type"].str.replace(" Medal", "", regex=False)
    df["iso3"] = df["country_code"].map(to_iso3)
    df["continent"] = df["country_code"].map(continent_of)
    df["medal_date"] = pd.to_datetime(df["medal_date"])
    return df


def _build_medallists(raw: pd.DataFrame, athletes: pd.DataFrame) -> pd.DataFrame:
    """medallists.csv = ONE ROW PER ATHLETE PER MEDAL (team medal = many rows). 2,315 rows."""
    df = raw.rename(columns={"discipline": "sport"}).copy()
    df["medal"] = df["medal_type"].str.replace(" Medal", "", regex=False)
    df = df.merge(athletes[["code", "height", "weight", "age"]], left_on="code_athlete",
                  right_on="code", how="left").drop(columns="code")
    return df


def _build_schedule(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.copy()
    df["start"] = pd.to_datetime(df["start_date"], utc=True).dt.tz_convert("Europe/Paris").dt.tz_localize(None)
    df["end"] = pd.to_datetime(df["end_date"], utc=True).dt.tz_convert("Europe/Paris").dt.tz_localize(None)
    df["end"] = df["end"].fillna(df["start"] + pd.Timedelta(hours=2))      # 2 ceremonies have no end
    df["end"] = df["end"].where(df["end"] > df["start"], df["start"] + pd.Timedelta(minutes=5))  # 0-min rows
    df["sport"] = df["discipline"]
    df["venue_std"] = df["venue"].map(lambda v: VENUE_ALIASES.get(v, v) if pd.notna(v) else v)
    df["is_medal_event"] = df["event_medal"] > 0
    return df


def _build_venues(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.copy()
    df["sports_list"] = df["sports"].map(lambda x: [s.strip() for s in parse_list(x)])  # 'Cycling Track ' has a trailing space
    coords = pd.DataFrame.from_dict(VENUE_COORDS, orient="index", columns=["lat", "lon", "city", "region"])
    df = df.merge(coords, left_on="venue", right_index=True, how="left")
    if df["lat"].isna().any():
        raise ValueError(f"Venues without coordinates: {df.loc[df.lat.isna(), 'venue'].tolist()}")
    df["sports_text"] = df["sports_list"].map(", ".join)
    return df


@lru_cache(maxsize=1)
def get_data() -> dict:
    athletes = _build_athletes(_read("athletes.csv"))
    d = {
        "athletes": athletes,
        "medals": _build_medals(_read("medals.csv")),
        "medallists": _build_medallists(_read("medallists.csv"), athletes),
        "events": _read("events.csv"),
        "schedule": _build_schedule(_read("schedules.csv")),
        "venues": _build_venues(_read("venues.csv")),
        "nocs": _read("nocs.csv"),
        "coaches": _read("coaches.csv"),
        "teams": _read("teams.csv"),
        "medals_total": _read("medals_total.csv"),   # reference only, do NOT use for charts (see traps)
    }
    return d
```

### 9.3 `src/data/filters.py` — the ONE filter function

Semantics (write them in the README):

| Filter | Applies to | Does NOT apply to |
|---|---|---|
| Country (NOC) — empty = all | athletes, medals, medallists | schedule, events, venues (they have no country column) |
| Sport — empty = all | athletes (any of their sports), medals, medallists, schedule, events, venues | — |
| Medal checkboxes | medals, medallists only (decision D3) | athletes, schedule, events, venues |
| All 3 medals unchecked | medal tables become **empty** → charts show "No data" | — |

Show a one-line caption in the UI: *"Country filter does not affect the schedule and venues (the data has no country there)."*

```python
# src/data/filters.py
"""ONE filter function used by every tab. Empty country/sport selection == 'all'."""
from dataclasses import dataclass

import pandas as pd

from src.data.load_data import get_data
from src.data.constants import MEDAL_ORDER


@dataclass
class Filtered:
    athletes: pd.DataFrame
    medals: pd.DataFrame
    medallists: pd.DataFrame
    schedule: pd.DataFrame
    events: pd.DataFrame
    venues: pd.DataFrame
    countries: list
    sports: list
    medal_types: list


def filter_data(countries=None, sports=None, medals=None) -> Filtered:
    d = get_data()
    countries = list(countries or [])
    sports = list(sports or [])
    medal_types = [m for m in MEDAL_ORDER if m in (MEDAL_ORDER if medals is None else medals)]

    ath, med, mdl, sch, evt, ven = (d["athletes"], d["medals"], d["medallists"],
                                    d["schedule"], d["events"], d["venues"])
    if countries:
        ath = ath[ath["country_code"].isin(countries)]
        med = med[med["country_code"].isin(countries)]
        mdl = mdl[mdl["country_code"].isin(countries)]
        # schedule / events / venues have NO country column -> country filter does not apply to them
    if sports:
        ath = ath[ath["sports"].map(lambda l: any(s in sports for s in l))]   # athlete may have 2 sports
        med = med[med["sport"].isin(sports)]
        mdl = mdl[mdl["sport"].isin(sports)]
        sch = sch[sch["sport"].isin(sports)]
        evt = evt[evt["sport"].isin(sports)]
        ven = ven[ven["sports_list"].map(lambda l: any(s in sports for s in l))]
    # medal checkboxes ONLY affect medal tables (decision D3 in step1.md)
    med = med[med["medal"].isin(medal_types)]
    mdl = mdl[mdl["medal"].isin(medal_types)]
    return Filtered(ath, med, mdl, sch, evt, ven, countries, sports, medal_types)
```

### 9.4 Counting rules (use them everywhere)
- **Medals** = number of rows in `filtered.medals` (1 row = 1 medal awarded; a team medal counts once).
- **Country ranking** = sort by Gold, then Silver, then Bronze (official Olympic order), not by total.
- **Athletes** = rows of `filtered.athletes` (decision D2 says whether alternates are included).
- **Countries** = distinct `country_code` in `filtered.athletes`.
- **Sports** = distinct values across the `sports` lists of `filtered.athletes`.
- **Events** = rows of `filtered.events` (329 medal events; reacts to the Sport filter only).

### 9.5 ✅ CHECKPOINT B — run `pytest tests/test_data_and_filters.py`
Expected regression numbers (use them as your own sanity check):

| Call | Expected |
|---|---|
| `filter_data()` | 11,113 athletes · 206 countries · 45 sports · 1,044 medals · 329 events |
| Medal table top 5 | USA 40-44-42 =126 · CHN 40-27-24 =91 · JPN 20-12-13 =45 · AUS 18-19-16 =53 · FRA 16-26-22 =64 |
| `filter_data(["FRA"])` | 64 medals (16 gold) · 601 athletes |
| `filter_data(["FRA","USA"], ["Swimming"], ["Gold"])` | 75 athletes · 12 medals · 35 events |
| `filter_data(["AIN"])` | 5 medals · 32 athletes · `filter_data(["EOR"])` → 1 medal · 37 athletes |
| `filter_data(sports=["Judo"])` | 60 medals · 15 events · 378 athletes |
| `filter_data(medals=[])` | 0 medals, no exception |
| Only difference vs `medals_total.csv` | Indonesia: 1 extra bronze |

---

## 10. Design rules for all charts

1. **One colour language:** Gold `#D4AF37`, Silver `#A8A9AD`, Bronze `#CD7F32`; Male `#1f77b4`, Female `#e377c2`. Use the dicts in `constants.py`.
2. **Template** `plotly_white`; every chart has a **title**, readable axis titles, and hover text.
3. **Every function** takes the `Filtered` object, returns **one** Plotly figure (or an HTML string), and returns `empty_fig()` when there is no data.
4. **No global state** inside chart functions. They only read `f`.
5. **Do not plot more than ~12 categories** in violins or ~400 bars in a Gantt (readability and speed).
6. **Heights/weights are mostly missing.** Do not build a height/weight chart without a caption "n = X athletes with data".

---

## 11. Phase C — The four tabs

### 11.1 `src/tabs/common.py`
`empty_fig()` is the placeholder chart. `medal_table()` builds the country medal table used by Tabs 1 and 2.

```python
# src/tabs/common.py
import plotly.graph_objects as go
from src.data.constants import MEDAL_COLORS, MEDAL_ORDER

TEMPLATE = "plotly_white"


def empty_fig(msg="No data for the current filters"):
    fig = go.Figure()
    fig.add_annotation(text=msg, x=0.5, y=0.5, xref="paper", yref="paper", showarrow=False, font=dict(size=16))
    fig.update_xaxes(visible=False); fig.update_yaxes(visible=False)
    fig.update_layout(template=TEMPLATE, height=360)
    return fig


def medal_table(medals_df):
    """Country medal table from medals.csv rows (1 row = 1 medal). Olympic ranking: G, then S, then B."""
    if medals_df.empty:
        return medals_df.assign(Gold=[], Silver=[], Bronze=[], Total=[])
    t = (medals_df.groupby(["country_code", "country", "iso3", "continent", "medal"]).size()
         .unstack("medal", fill_value=0).reset_index())
    for m in MEDAL_ORDER:
        if m not in t:
            t[m] = 0
    t["Total"] = t[MEDAL_ORDER].sum(axis=1)
    return t.sort_values(["Gold", "Silver", "Bronze"], ascending=False).reset_index(drop=True)
```

### 11.2 Tab 1 — Overview (`src/tabs/overview.py`)
- **KPI cards** (HTML, styled by the CSS in `app.py`): Athletes, Countries, Sports, Medals, Events.
- **Donut:** medal types, `hole=0.55`.
- **Top-10 bar:** stacked horizontal Gold/Silver/Bronze, ordered by Olympic ranking.

```python
# src/tabs/overview.py
import plotly.express as px
from src.data.constants import MEDAL_COLORS, MEDAL_ORDER
from src.tabs.common import TEMPLATE, empty_fig, medal_table


def kpi_html(f) -> str:
    cards = [
        ("Athletes", f"{len(f.athletes):,}"),
        ("Countries", f"{f.athletes['country_code'].nunique():,}"),
        ("Sports", f"{len(set(s for l in f.athletes['sports'] for s in l)):,}"),
        ("Medals", f"{len(f.medals):,}"),
        ("Events", f"{len(f.events):,}"),
    ]
    html = "".join(f'<div class="kpi"><div class="kpi-v">{v}</div><div class="kpi-l">{k}</div></div>' for k, v in cards)
    return f'<div class="kpi-row">{html}</div>'


def donut(f):
    if f.medals.empty:
        return empty_fig()
    c = f.medals["medal"].value_counts().reindex(MEDAL_ORDER).dropna().reset_index()
    c.columns = ["medal", "count"]
    fig = px.pie(c, names="medal", values="count", hole=0.55, color="medal", color_discrete_map=MEDAL_COLORS,
                 category_orders={"medal": MEDAL_ORDER}, template=TEMPLATE, title="Medal distribution")
    fig.update_traces(textinfo="label+value+percent", sort=False)
    return fig


def top10_bar(f):
    t = medal_table(f.medals).head(10)
    if t.empty:
        return empty_fig()
    long = t.melt(id_vars=["country"], value_vars=MEDAL_ORDER, var_name="medal", value_name="count")
    fig = px.bar(long, y="country", x="count", color="medal", orientation="h", barmode="stack",
                 color_discrete_map=MEDAL_COLORS, category_orders={"medal": MEDAL_ORDER, "country": t["country"].tolist()},
                 template=TEMPLATE, title="Top 10 medal standings")
    fig.update_yaxes(autorange="reversed", title=None); fig.update_xaxes(title="Medals")
    return fig
```

### 11.3 Tab 2 — Global & Continental (`src/tabs/global_analysis.py`)
- **Choropleth** coloured by total medals; hover shows G/S/B. Uses `iso3`, `locationmode="ISO-3"`.
- **Sunburst** Continent → Country → Sport → Medal (`maxdepth=3` keeps it readable; users click to drill down). A **treemap** is an allowed alternative (`px.treemap`, same arguments).
- **Two grouped bars:** top-10 countries (G/S/B side by side) and medals by continent.
- Caption under the map: *"Neutral athletes (AIN) and the Refugee team (EOR) have no map position; their medals appear in the other charts."*

```python
# src/tabs/global_analysis.py
import plotly.express as px
from src.data.constants import MEDAL_COLORS, MEDAL_ORDER, NO_MAP_CODES
from src.tabs.common import TEMPLATE, empty_fig, medal_table


def choropleth(f):
    t = medal_table(f.medals)
    t = t[~t["country_code"].isin(NO_MAP_CODES)]            # AIN / EOR have no map polygon
    if t.empty:
        return empty_fig()
    fig = px.choropleth(t, locations="iso3", locationmode="ISO-3", color="Total", hover_name="country",
                        hover_data={"iso3": False, "Gold": True, "Silver": True, "Bronze": True, "Total": True},
                        color_continuous_scale="YlOrRd", template=TEMPLATE, title="Medals by country")
    fig.update_geos(showframe=False, showcoastlines=False, projection_type="natural earth", showcountries=True)
    fig.update_layout(margin=dict(l=0, r=0, t=50, b=0), height=520)
    return fig


def sunburst(f):
    if f.medals.empty:
        return empty_fig()
    fig = px.sunburst(f.medals, path=["continent", "country", "sport", "medal"],
                      color="medal", color_discrete_map={**MEDAL_COLORS, "(?)": "#d9d9d9"},
                      template=TEMPLATE, title="Continent → Country → Sport → Medal")
    fig.update_traces(maxdepth=3, insidetextorientation="radial")   # 1,044 leaves: keep 3 rings visible
    fig.update_layout(height=620, margin=dict(l=0, r=0, t=50, b=0))
    return fig


def grouped_bar_countries(f, n=10):
    t = medal_table(f.medals).head(n)
    if t.empty:
        return empty_fig()
    long = t.melt(id_vars="country", value_vars=MEDAL_ORDER, var_name="medal", value_name="count")
    fig = px.bar(long, x="country", y="count", color="medal", barmode="group", color_discrete_map=MEDAL_COLORS,
                 category_orders={"medal": MEDAL_ORDER, "country": t["country"].tolist()},
                 template=TEMPLATE, title=f"Gold / Silver / Bronze — top {n} countries")
    fig.update_xaxes(title=None)
    return fig


def grouped_bar_continents(f):
    if f.medals.empty:
        return empty_fig()
    c = f.medals.groupby(["continent", "medal"]).size().reset_index(name="count")
    fig = px.bar(c, x="continent", y="count", color="medal", barmode="group", color_discrete_map=MEDAL_COLORS,
                 category_orders={"medal": MEDAL_ORDER}, template=TEMPLATE, title="Medals by continent")
    fig.update_xaxes(title=None)
    return fig
```

### 11.4 Tab 3 — Athletes (`src/tabs/athletes.py`)
- **Search → choose → card.** Type ≥ 2 letters in a textbox; a dropdown shows ≤ 50 matches as `Name — NOC — Sport`; the value is the athlete `code`.
- **Profile card** (HTML): photo/avatar, full name, NOC, gender, age, height, weight, disciplines, coach, medals. Missing numbers show `n/a`.
- **Age violin** (with box inside) by gender for the 12 biggest sports in the current selection.
- **Gender:** donut + grouped bar by continent.

```python
# src/tabs/athletes.py
import html
import pandas as pd
import plotly.express as px
from src.data.constants import GENDER_COLORS
from src.data.load_data import get_data
from src.tabs.common import TEMPLATE, empty_fig


def search_choices(query: str, limit: int = 50):
    """Return [(label, athlete_code)] for the Dropdown. Never send all 11k names to the browser."""
    a = get_data()["athletes"]
    q = (query or "").strip()
    if len(q) < 2:
        return []
    m = a[a["name"].str.contains(q, case=False, na=False, regex=False)
          | a["display_name"].str.contains(q, case=False, na=False, regex=False)].head(limit)
    return [(f"{r.display_name} — {r.country_code} — {', '.join(r.sports)}", int(r.code)) for r in m.itertuples()]


def _initials_svg(name: str) -> str:
    ini = "".join(w[0] for w in name.replace("-", " ").split()[:2]).upper() or "?"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160"><rect width="160" height="160" rx="80" '
           f'fill="#0b3d91"/><text x="80" y="98" font-size="56" text-anchor="middle" fill="white" '
           f'font-family="Arial">{html.escape(ini)}</text></svg>')
    from urllib.parse import quote
    return "data:image/svg+xml;utf8," + quote(svg)


def _fmt(v, unit=""):
    return "n/a" if pd.isna(v) else f"{int(v)}{unit}"


def profile_card(code, photo_url=None) -> str:
    d = get_data()
    a = d["athletes"]
    row = a[a["code"] == code]
    if row.empty:
        return "<div class='card'>Select an athlete.</div>"
    r = row.iloc[0]
    med = d["medallists"]
    won = med[med["code_athlete"] == code][["medal", "event"]].drop_duplicates()
    medals_txt = ", ".join(f"{m} – {e}" for m, e in won.itertuples(index=False)) or "No medal"
    coach = r["coach"] if pd.notna(r["coach"]) else "n/a"
    coach = html.escape(str(coach).replace("<br>", " | "))              # coach text contains <br> tags!
    img = photo_url or _initials_svg(r["display_name"])
    esc = lambda x: html.escape(str(x))
    return f"""
<div class="card">
  <img src="{img}" alt="photo" width="160" height="160" style="border-radius:50%;object-fit:cover">
  <div>
    <h2>{esc(r['display_name'])}</h2>
    <p><b>NOC:</b> {esc(r['country'])} ({esc(r['country_code'])}) &nbsp; <b>Gender:</b> {esc(r['gender'])} &nbsp; <b>Age:</b> {_fmt(r['age'])}</p>
    <p><b>Height:</b> {_fmt(r['height'], ' cm')} &nbsp; <b>Weight:</b> {_fmt(r['weight'], ' kg')}</p>
    <p><b>Disciplines:</b> {esc(', '.join(r['sports']))}</p>
    <p><b>Coach:</b> {coach}</p>
    <p><b>Medals:</b> {esc(medals_txt)}</p>
  </div>
</div>"""


def age_violin(f):
    a = f.athletes.dropna(subset=["age"])
    if a.empty:
        return empty_fig()
    top = a["sport"].value_counts().head(12).index          # 45 violins are unreadable
    a = a[a["sport"].isin(top)]
    fig = px.violin(a, x="sport", y="age", color="gender", box=True, points=False, color_discrete_map=GENDER_COLORS,
                    template=TEMPLATE, title="Age distribution (12 biggest sports in the current selection)")
    fig.update_xaxes(title=None, tickangle=-35)
    return fig


def gender_chart(f):
    a = f.athletes
    if a.empty:
        return empty_fig()
    fig = px.pie(a, names="gender", hole=0.5, color="gender", color_discrete_map=GENDER_COLORS,
                 template=TEMPLATE, title="Gender distribution")
    return fig


def gender_by_continent(f):
    a = f.athletes
    if a.empty:
        return empty_fig()
    c = a.groupby(["continent", "gender"]).size().reset_index(name="athletes")
    return px.bar(c, x="continent", y="athletes", color="gender", barmode="group",
                  color_discrete_map=GENDER_COLORS, template=TEMPLATE, title="Gender by continent")
```

### 11.5 Athlete photos (`src/tabs/photos.py`)
`athletes.csv` has **no image column** (checked). The assignment asks for a profile image. Approach (used by a public reference dashboard, section 16):
1. Search Wikidata for the athlete (name flipped to `Given Surname`).
2. Keep candidates that have an image (property **P18**); prefer the one whose description mentions the country or sport.
3. **If the name is ambiguous and no hint matches → return nothing** (a missing photo is better than the wrong person).
4. Cache the URL (or `null`) in `data/photo_cache.json` so each athlete is looked up once.
5. If nothing is found → the card shows an **initials avatar** (inline SVG, works offline).

⚠️ This module was **not run against the internet** by the author of this plan (the test sandbox blocks Wikimedia). **You must test it on your machine**: pick 5 famous athletes (e.g. `LEDECKY Katie`, `MARCHAND Leon`, `BILES Simone`, `DUPLANTIS Armand`, `PEATY Adam` — search the data first; if a name is absent, pick another well-known athlete) and confirm that (a) a photo appears for most of them, (b) no exception appears when offline, (c) the call returns in < 12 s.
Wikimedia asks for a descriptive `User-Agent`; keep it, and put the team's contact or course name in it.

```python
# src/tabs/photos.py
"""Best-effort athlete photo via Wikidata (property P18). Never raises. URL cached in data/photo_cache.json."""
import json
from pathlib import Path
from urllib.parse import quote

import requests

CACHE = Path(__file__).resolve().parents[2] / "data" / "photo_cache.json"
API = "https://www.wikidata.org/w/api.php"
HEADERS = {"User-Agent": "ParisOlympicsGradioStudentProject/1.0 (university course project)"}  # Wikimedia requires a UA
_cache = json.loads(CACHE.read_text("utf-8")) if CACHE.exists() else {}


def _search_name(raw: str) -> str:
    """'ALEKSANYAN Artur' -> 'Artur Aleksanyan' (Wikidata labels are 'Given Surname')."""
    toks = str(raw).split()
    sur = [t for t in toks if t.isupper()]
    giv = [t for t in toks if not t.isupper()]
    return " ".join(giv + [t.capitalize() for t in sur]) if sur and giv else str(raw)


def _lookup(name, country, sports):
    try:
        r = requests.get(API, params={"action": "wbsearchentities", "search": _search_name(name), "language": "en",
                                      "format": "json", "type": "item", "limit": 5}, headers=HEADERS, timeout=5)
        r.raise_for_status()
        cands = r.json().get("search", [])
        if not cands:
            return None
        e = requests.get(API, params={"action": "wbgetentities", "ids": "|".join(c["id"] for c in cands),
                                      "format": "json", "props": "claims|descriptions"}, headers=HEADERS, timeout=5)
        e.raise_for_status()
        ents, scored = e.json().get("entities", {}), []
        hints = [country.lower()] + [s.lower() for s in sports]
        for c in cands:
            claims = ents.get(c["id"], {}).get("claims", {})
            if "P18" not in claims:
                continue
            desc = (ents[c["id"]].get("descriptions", {}).get("en", {}).get("value", "") or c.get("description", "")).lower()
            scored.append((sum(h in desc for h in hints if h), claims))
        if not scored:
            return None
        scored.sort(key=lambda t: t[0], reverse=True)
        if scored[0][0] == 0 and len(cands) > 1:        # no hint matched and name is ambiguous -> avoid a WRONG photo
            return None
        fn = scored[0][1]["P18"][0]["mainsnak"]["datavalue"]["value"]
        return f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(fn)}?width=300"
    except (requests.RequestException, KeyError, ValueError, IndexError):
        return None


def get_photo_url(code, name, country, sports):
    key = str(code)
    if key not in _cache:
        _cache[key] = _lookup(name, country, sports)
        try:
            CACHE.write_text(json.dumps(_cache, ensure_ascii=False), "utf-8")
        except OSError:
            pass
    return _cache[key]
```

### 11.6 Tab 4 — Arena & Schedule (`src/tabs/arena.py`)
- **Gantt** with `px.timeline` (`x_start`, `x_end`, `y`). Local controls: sport and day. Medal sessions are gold, others blue. Cancelled sessions are hidden. Max 400 bars.
- **Venue map** with `px.scatter_map` (MapLibre, **no token needed**, OpenStreetMap tiles). Selector "Map area": `paris` (Ile-de-France, 25 venues, zoom 9.2), `france` (9 venues), `all` (includes Tahiti).
- Hover: venue, city, sports.

```python
# src/tabs/arena.py
import pandas as pd
import plotly.express as px
from src.tabs.common import TEMPLATE, empty_fig


def gantt(f, sport=None, day=None, max_rows=400):
    s = f.schedule[f.schedule["status"] != "CANCELLED"].dropna(subset=["start"])
    if sport:
        s = s[s["sport"] == sport]
    if day:
        s = s[s["day"] == day]
    if s.empty:
        return empty_fig("No sessions for this selection")
    s = s.sort_values("start").head(max_rows)               # 3,895 bars freeze the browser
    s = s.assign(label=s["event"].fillna(s["sport"]) + " — " + s["phase"].fillna(""),
                 medal=s["is_medal_event"].map({True: "Medal event", False: "Other session"}))
    fig = px.timeline(s, x_start="start", x_end="end", y="sport" if not sport else "label", color="medal",
                      hover_name="label", hover_data={"venue": True, "start": "|%H:%M %d %b", "end": "|%H:%M", "medal": False},
                      color_discrete_map={"Medal event": "#D4AF37", "Other session": "#4a6fa5"}, template=TEMPLATE,
                      title="Competition schedule (Paris time)")
    fig.update_yaxes(autorange="reversed", title=None)
    fig.update_layout(height=max(420, 22 * s["sport" if not sport else "label"].nunique() + 160))
    return fig


def venue_map(f, region="paris"):
    v = f.venues
    if region != "all":
        v = v[v["region"] == region]
    if v.empty:
        return empty_fig("No venues for this selection")
    zoom = {"paris": 9.2, "france": 4.8, "all": 1.2}[region]
    fig = px.scatter_map(v, lat="lat", lon="lon", hover_name="venue", size_max=18, zoom=zoom,
                         hover_data={"city": True, "sports_text": True, "lat": False, "lon": False},
                         color="region", map_style="open-street-map", title="Olympic venues")
    fig.update_traces(marker=dict(size=14))
    fig.update_layout(margin=dict(l=0, r=0, t=50, b=0), height=560, showlegend=False)
    return fig
```

### 11.7 ✅ CHECKPOINT C — `pytest tests/test_figures_smoke.py`
It builds **every figure for every filter combination** (66 cases), including empty and extreme filters. Must be green **with no Plotly deprecation warnings**:
```bash
python -m pytest -q -W error::DeprecationWarning
```

---

## 12. Phase D — `app.py` (Gradio 6)

### 12.1 Layout
```
Header (title)
├── Sidebar: Country (multiselect) · Sport (multiselect) · Medal type (checkbox group)
└── Tabs
    ├── 1 · Overview
    ├── 2 · Global & Continental
    ├── 3 · Athletes
    └── 4 · Arena & Schedule
```

### 12.2 Wiring pattern (do not change)
- Filters are `FILTERS = [countries, sports, medals]`.
- **One update function per tab**, wired with `gr.on(triggers=[each filter.change ..., demo.load], fn, inputs=FILTERS, outputs=[...])`.
- `demo.load` fills the first view when the page opens.
- Tab 3 has two extra events (`q.change`, `pick.change`). Tab 4 adds three local controls to the trigger list.
- Return the **updated component** (`gr.Dropdown(choices=..., value=...)`), not `gr.update(...)`, to change dropdown choices.

### 12.3 Gradio 6 facts verified while building this plan
- `gr.Blocks()` takes **no** arguments; `theme=` and `css=` go in `demo.launch(...)`.
- `gr.Sidebar()` exists. `gr.Plot` accepts Plotly figures. `gr.HTML` renders the KPI/profile cards.
- The server starts; 6 endpoints (`/upd_overview`, `/upd_global`, `/on_query`, `/on_pick`, `/upd_ath`, `/upd_arena`) answer through `gradio_client`.

```python
# app.py
import gradio as gr

from src.data.constants import MEDAL_ORDER
from src.data.filters import filter_data
from src.data.load_data import get_data
from src.tabs import arena, athletes, global_analysis, overview
from src.tabs.photos import get_photo_url

D = get_data()
COUNTRY_CHOICES = sorted(
    ((f"{r.country} ({r.country_code})", r.country_code)
     for r in D["athletes"][["country", "country_code"]].drop_duplicates().itertuples()))
SPORT_CHOICES = sorted(D["events"]["sport"].unique())

CSS = """
.kpi-row{display:flex;gap:12px;flex-wrap:wrap}
.kpi{flex:1;min-width:140px;border-radius:12px;padding:14px;background:var(--block-background-fill);border:1px solid var(--border-color-primary);text-align:center}
.kpi-v{font-size:2rem;font-weight:700}.kpi-l{opacity:.7}
.card{display:flex;gap:20px;align-items:center;padding:16px;border-radius:12px;border:1px solid var(--border-color-primary)}
"""


def _f(countries, sports, medals):
    return filter_data(countries, sports, medals)


with gr.Blocks(title="Paris 2024 Olympics") as demo:
    gr.Markdown("# 🏅 Paris 2024 Olympics — Analytics & AI")
    with gr.Sidebar():
        gr.Markdown("### 🔍 Global filters")
        countries = gr.Dropdown(COUNTRY_CHOICES, multiselect=True, value=[], label="Country (NOC)", info="empty = all")
        sports = gr.Dropdown(SPORT_CHOICES, multiselect=True, value=[], label="Sport", info="empty = all")
        medals = gr.CheckboxGroup(MEDAL_ORDER, value=MEDAL_ORDER, label="Medal type")
    FILTERS = [countries, sports, medals]
    change_triggers = [c.change for c in FILTERS]

    with gr.Tabs():
        with gr.Tab("1 · Overview"):
            kpis = gr.HTML()
            with gr.Row():
                donut_p = gr.Plot(); top10_p = gr.Plot()

            def upd_overview(c, s, m):
                f = _f(c, s, m); return overview.kpi_html(f), overview.donut(f), overview.top10_bar(f)
            gr.on(change_triggers + [demo.load], upd_overview, FILTERS, [kpis, donut_p, top10_p])

        with gr.Tab("2 · Global & Continental"):
            map_p = gr.Plot(); sun_p = gr.Plot()
            with gr.Row():
                gb1 = gr.Plot(); gb2 = gr.Plot()

            def upd_global(c, s, m):
                f = _f(c, s, m)
                return (global_analysis.choropleth(f), global_analysis.sunburst(f),
                        global_analysis.grouped_bar_countries(f), global_analysis.grouped_bar_continents(f))
            gr.on(change_triggers + [demo.load], upd_global, FILTERS, [map_p, sun_p, gb1, gb2])

        with gr.Tab("3 · Athletes"):
            q = gr.Textbox(label="Search an athlete (type ≥ 2 letters)")
            pick = gr.Dropdown(choices=[], label="Matches", interactive=True)
            card = gr.HTML()
            with gr.Row():
                violin_p = gr.Plot(); gender_p = gr.Plot(); gcont_p = gr.Plot()

            def on_query(text):
                ch = athletes.search_choices(text)
                return gr.Dropdown(choices=ch, value=ch[0][1] if ch else None)
            q.change(on_query, q, pick)

            def on_pick(code):
                if code is None:
                    return "<div class='card'>Search and select an athlete.</div>"
                a = D["athletes"]; r = a[a["code"] == code].iloc[0]
                url = get_photo_url(code, r["name"], r["country"], r["sports"])
                return athletes.profile_card(code, url)
            pick.change(on_pick, pick, card)

            def upd_ath(c, s, m):
                f = _f(c, s, m); return athletes.age_violin(f), athletes.gender_chart(f), athletes.gender_by_continent(f)
            gr.on(change_triggers + [demo.load], upd_ath, FILTERS, [violin_p, gender_p, gcont_p])

        with gr.Tab("4 · Arena & Schedule"):
            with gr.Row():
                g_sport = gr.Dropdown(["(all)"] + SPORT_CHOICES, value="(all)", label="Schedule: sport")
                g_day = gr.Dropdown(["(all)"] + sorted(D["schedule"]["day"].unique()), value="(all)", label="Schedule: day")
                region = gr.Radio(["paris", "france", "all"], value="paris", label="Map area")
            gantt_p = gr.Plot(); venue_p = gr.Plot()

            def upd_arena(c, s, m, gs, gd, rg):
                f = _f(c, s, m)
                return (arena.gantt(f, None if gs == "(all)" else gs, None if gd == "(all)" else gd),
                        arena.venue_map(f, rg))
            gr.on(change_triggers + [g_sport.change, g_day.change, region.change, demo.load], upd_arena,
                  FILTERS + [g_sport, g_day, region], [gantt_p, venue_p])

if __name__ == "__main__":
    demo.launch(css=CSS, theme=gr.themes.Soft())
```

### 12.4 Run
```bash
python app.py        # open http://127.0.0.1:7860
```

### 12.5 ✅ CHECKPOINT D — manual QA in the browser
Tick every line (the author could not click through a browser, so this is **your** job):

**Global**
- [ ] Page loads in < 10 s; no red error toast.
- [ ] Selecting `France` updates **all four tabs**.
- [ ] Unchecking all three medals shows "No data" charts, not a crash.
- [ ] Clearing the country and sport boxes returns to the full data.

**Tab 1**
- [ ] KPIs read 11,113 / 206 / 45 / 1,044 / 329 with no filter.
- [ ] Donut: 329 gold, 330 silver, 385 bronze.
- [ ] Top-10 starts with USA then China; hover works.

**Tab 2**
- [ ] Map: **Germany, Netherlands, Switzerland, Croatia, Bahrain are coloured** (proves the IOC→ISO fix). Bahrain ≠ Brunei.
- [ ] Sunburst: clicking `Europe` drills down; clicking the centre goes back.
- [ ] Grouped bars show 3 bars per country.

**Tab 3**
- [ ] Typing `LEDECKY` offers one match; the card shows name, USA, age, height, disciplines, medals.
- [ ] An athlete without height shows `n/a`, not `nan`.
- [ ] Violin and gender charts follow the sport/country filters.

**Tab 4**
- [ ] Gantt for one sport + one day is readable; hover shows venue and time.
- [ ] Map "paris" shows ~25 venues inside Ile-de-France; "france" shows Lille, Nantes, Lyon, Marseille, Nice, Bordeaux, Saint-Étienne, Châteauroux; "all" includes Tahiti.
- [ ] No venue marker sits in the sea or in a wrong city (check every `# VERIFY` venue).

---

## 13. Phase E — Tests
Files are shown in full so you can create them.

### 13.1 `tests/test_data_and_filters.py`
```python
# tests/test_data_and_filters.py
import pytest
from src.data.filters import filter_data
from src.data.load_data import get_data, parse_list
from src.tabs.common import medal_table


def test_parse_list_handles_unquoted_rows():
    assert parse_list("['A', 'B']") == ["A", "B"]
    assert parse_list("[Athletics]") == ["Athletics"]
    assert parse_list(float("nan")) == []


def test_zero_height_weight_become_nan():
    a = get_data()["athletes"]
    assert (a["height"] == 0).sum() == 0 and (a["weight"] == 0).sum() == 0


def test_medal_counts_match_known_totals():
    m = get_data()["medals"]
    assert len(m) == 1044 and m["medal"].value_counts()["Gold"] == 329


def test_usa_top_of_table():
    t = medal_table(get_data()["medals"])
    assert t.iloc[0]["country_code"] == "USA" and t.iloc[0]["Total"] == 126


def test_ioc_to_iso_no_chaining():
    a = get_data()["medals"].drop_duplicates("country_code").set_index("country_code")["iso3"]
    assert a["GER"] == "DEU" and a["NED"] == "NLD" and a["BRN"] == "BHR"


def test_no_unknown_continent():
    assert "Unknown" not in set(get_data()["athletes"]["continent"])


def test_empty_filters_mean_all():
    f = filter_data()
    assert len(f.medals) == 1044 and len(f.athletes) == len(get_data()["athletes"])


def test_filters_compose():
    f = filter_data(["FRA"], ["Judo"], ["Gold"])
    assert (f.medals["country_code"] == "FRA").all() and (f.medals["sport"] == "Judo").all() and (f.medals["medal"] == "Gold").all()


def test_all_medals_unchecked_gives_empty_not_crash():
    assert len(filter_data(medals=[]).medals) == 0


def test_every_schedule_venue_has_coordinates():
    s = get_data()["schedule"]
    v = get_data()["venues"].set_index("venue")
    assert set(s["venue_std"].dropna()) <= set(v.index)
```

### 13.2 `tests/test_figures_smoke.py`
```python
# tests/test_figures_smoke.py
import itertools
import pytest
from src.data.filters import filter_data
from src.tabs import arena, athletes, global_analysis, overview

FIG_FUNCS = [overview.donut, overview.top10_bar, global_analysis.choropleth, global_analysis.sunburst,
             global_analysis.grouped_bar_countries, global_analysis.grouped_bar_continents, athletes.age_violin,
             athletes.gender_chart, athletes.gender_by_continent, arena.gantt, arena.venue_map]
FILTERS = [dict(), dict(countries=["FRA"]), dict(countries=["AIN"]), dict(sports=["Golf"]),
           dict(countries=["USA", "CHN"], sports=["Swimming"], medals=["Gold"]), dict(medals=[])]


@pytest.mark.parametrize("fn,kw", list(itertools.product(FIG_FUNCS, FILTERS)))
def test_every_figure_survives_every_filter(fn, kw):
    fig = fn(filter_data(**kw))
    assert fig is not None
```

Run:
```bash
python -m pytest -q
```
Expected: **76 passed**. If you add features, add a test for each.

---

## 14. Phase F — Wrap-up

### 14.1 `README.md` must contain
1. Project title + screenshot of each tab (save in `docs/screenshots/`).
2. How to run (`pip install -r requirements.txt`, `python app.py`).
3. **Assumptions** (decisions D2, D3, D6, venue coordinates are hand-verified, photos are best effort).
4. **Data notes:** the 6 most important traps (T1, T3, T5, T6, T9, T13) in one sentence each.
5. Credits for inspirations (section 16) and the Kaggle dataset link.

### 14.2 `.gitignore`
```
.venv/
__pycache__/
*.pyc
.pytest_cache/
data/photo_cache.json
```
(Commit the CSVs: the app needs them and the largest is 7.2 MB.)

### 14.3 Git hygiene
- One branch per tab (`tab1-overview`, …); merge into `main` after the smoke tests pass.
- Commit message style: `tab2: add continent sunburst`.
- Never commit `.venv`, API keys, or `kaggle.json`.

### 14.4 ✅ CHECKPOINT E (final for Step 1)
- [ ] `check_data.py` ✔  [ ] `pytest` ✔ (76)  [ ] manual QA ✔  [ ] README ✔  [ ] fresh-clone run ✔ (clone to a new folder, new venv, `pip install -r requirements.txt`, `python app.py`)

---

## 15. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `FileNotFoundError: .../data/athletes.csv` | wrong working directory or empty `data/` | run from project root; section 4.3 |
| `ModuleNotFoundError: src` | not at project root, or missing `__init__.py` | `cd` to root; create empty `__init__.py` files |
| `TypeError ... unexpected keyword argument 'theme'` / `'css'` | Gradio 5 style code with Gradio 6 | move to `demo.launch(theme=..., css=...)` |
| `AttributeError: module 'plotly.express' has no attribute 'scatter_mapbox'` | Plotly 7 | use `px.scatter_map`, `map_style=` |
| Blank map, no tiles | no internet, or old Plotly (< 5.24) | enable internet; upgrade Plotly |
| Map shows only a tiny dot cluster far away | included Tahiti with zoom for Paris | use the "Map area" selector |
| Choropleth missing some countries | IOC codes not converted | check `iso3` column; `IOC2ISO`; section 8 T3 |
| `ValueError: Venues without coordinates` | new venue name in your data | add it to `VENUE_COORDS` |
| `KeyError` on `end` / NaT in Gantt | schedule rows without end | keep the `fillna` in `_build_schedule` |
| `ValueError: malformed node or string` | unquoted list row | use `parse_list`, never raw `ast.literal_eval` |
| Dropdown very slow | passed all 11k athletes as choices | keep the search-box pattern |
| Charts do not react to filters | filter component missing from `inputs=` or from the trigger list | compare with the wiring in 12.2 |
| Plot appears but is blank in Tab 2 after a filter | all medals filtered out | expected → `empty_fig` message |
| Sunburst slow | too many leaves | keep `maxdepth=3`; or switch to treemap |
| Port in use | previous run still alive | `demo.launch(server_port=7862)` |
| `pycountry_convert` prints warnings | harmless | ignore, or `warnings.filterwarnings("ignore")` for that module only |

---

## 16. Inspiration and research

### 16.1 Reference projects (studied while writing this plan)
| Link | What to learn from it |
|---|---|
| https://github.com/Inesaini/olympics-dashboard (also https://github.com/S4afou/olympics-dashboard) | Streamlit + Plotly version of this **same SEDS assignment**: page split, global filters, geocoding of venues with a CSV cache |
| https://github.com/laponjade/Paris_2024_Olympic_Games_Dashboard_Challenge_V1 | very complete: hard-coded venue-coordinate table, profile card, age violin, top athletes, extra pages (country comparison, quiz) |
| https://github.com/yasser392/Paris-2024-Olympic-Games-Dashboard | cleaning utilities, age at 26 July 2024, continent mapping, Gantt, 3D page, theming |
| https://github.com/mishra-krishna/Olympics-2024-analysis | Streamlit + Plotly packaged with Docker |
| https://github.com/chris-ellis-personal/2024-Paris-Olympics-Dashboard | Dash app; joins everything on **athlete codes**; Wikidata photo lookup with cache; torch-route map |
| https://github.com/Iman-Lebnagria/MedalMind | **Gradio + W&B** project for this same assignment. When checked, mostly an empty skeleton — useful only for the folder layout (`src/data`, `src/tabs`, `src/ml`, `src/monitoring`) |
| https://github.com/kartikpradyumna92/paris2024-olympics-analysis and https://www.kaggle.com/code/kartikpradyumna92/olympics-2024-statistical-and-visual-analysis | statistical storytelling and EDA ideas |
| https://medium.com/@soumavadey/2024-summer-olympics-a-deep-dive-into-the-data-ff01c66152c8 | analysis angles worth a chart |
| https://github.com/arifakram807/Paris-2024-Olympic-Summer-Games-Dashboard- | Power BI/Figma layout ideas (visual design only) |

### 16.2 Official docs (check the *current* version)
- Gradio docs: https://www.gradio.app/docs · Gradio 6 migration: https://www.gradio.app/guides/gradio-6-migration-guide · PyPI: https://pypi.org/project/gradio/
- Plotly maps → MapLibre: https://plotly.com/python/mapbox-to-maplibre/ · Plotly 7 changes: https://plotly.com/python/v7-migration/
- Olympics site: https://olympics.com/en/paris-2024/ · Wikipedia: https://en.wikipedia.org/wiki/2024_Summer_Olympics

### 16.3 🔎 Your own research (do this AFTER Step 1 works)
You may find **better** solutions than this plan. Search, then **propose** to the user before changing anything.

Suggested searches:
- `Paris 2024 olympics dashboard gradio` · `huggingface spaces olympics dashboard` · `paris 2024 olympic dataset kaggle notebook eda`
- `gradio 6 plotly dashboard filters tabs example` · `gradio gr.on multiple triggers`
- `plotly sunburst vs treemap hierarchy olympics` · `plotly timeline gantt many tasks performance`
- `wikidata P18 athlete image lookup` · `olympedia athlete photo` (for better photo coverage)
- Check if the Kaggle dataset page shows a **newer version** or new files (`results/`).

What to look for, and how to judge an idea:
| Look for | Adopt only if |
|---|---|
| better chart choices for the 4 tabs | it uses the same data and stays readable |
| better photo source | free, legal to hotlink, reliable |
| UI polish (themes, layout) | it does not break the filters |
| better venue coordinates | you can verify them on a map |
| anything that contradicts a "fact" in this file | **tell the user**, show the evidence, then update `docs/data_notes.md` |

Record everything you adopt in the README ("Inspirations") with the link.

---

## 17. Handoff to Step 2 and Step 3 (do not break)

Step 2 (ML + W&B) and Step 3 (AI tab + deployment) will import from Step 1:

```python
from src.data.load_data import get_data       # dict of clean DataFrames
from src.data.filters import filter_data      # Filtered object
from src.data.constants import MEDAL_ORDER, MEDAL_COLORS
```

Contract:
- `get_data()["athletes"]` has `code, display_name, gender, country_code, iso3, continent, sports, sport, age, height, weight`.
- `get_data()["medallists"]["code_athlete"]` lets Step 2 build the label *"won a medal"* (`athletes.code.isin(medallists.code_athlete)`).
- `app.py` keeps one `with gr.Blocks()` and a `gr.Tabs()` container. Step 3 adds **Tab 5** inside it.

### ⚠️ Facts the ML team must know (found while profiling)
- **Weight is missing for 97% of athletes** (only ~320 values) → weight is **not usable** as a feature.
- **Height is missing for 54%** (5,078 values) → impute per sport or drop.
- Medallists are ~2,054 of 11,113 athletes (≈18%) → **class imbalance** and **team sports inflate** the positive class (a team medal counts for every team member).
- `medals.csv` is the only source of "medals per country" without double counting.

---

## 18. Suggested order of work and team split

| Order | Task | Who |
|---|---|---|
| 1 | Phase A, questions of section 3 | everyone reads; 1 person asks the user |
| 2 | Phase B (data layer + tests) | one person; **everyone waits for the checkpoint** |
| 3 | Tabs 1–2 | member 1 |
| 3 | Tabs 3–4 + photos + venue verification | member 2 |
| 4 | `app.py` integration + QA + README | member 3 |
| 5 | Section 16.3 research, polish, screenshots | all |

Because the data layer is shared, **merge Phase B first**; the tabs only read from it and rarely conflict.

---

### Final instruction to the agent
When all checkpoints are green, **report to the user**: what was built, the decisions taken (D1–D8), anything that differed from this document, and the ideas found in your own research. Then wait for approval before starting Step 2.