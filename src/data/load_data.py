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
