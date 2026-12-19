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
