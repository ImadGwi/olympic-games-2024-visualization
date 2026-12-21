from __future__ import annotations

import pandas as pd

from src.data.load_data import get_data

ID_COLUMN = "athlete_code"
TARGET_COLUMN = "won_medal"
GROUP_COLUMN = "group_id"
FEATURE_COLUMNS = ["age", "height", "gender", "sport", "country_code"]
NUMERIC_COLUMNS = ["age", "height"]
CATEGORICAL_COLUMNS = ["gender", "sport", "country_code"]


def build_training_table(data: dict | None = None, include_alternates: bool = True) -> pd.DataFrame:
    """Return one row per athlete and a label based only on true medallist records."""
    data = get_data() if data is None else data
    athletes = data["athletes"].copy()
    medallists = data["medallists"].copy()
    required_athlete = {"code", *FEATURE_COLUMNS, "function"}
    required_medallist = {"code_athlete", "is_medallist"}
    if not required_athlete.issubset(athletes.columns):
        raise ValueError(f"athletes missing columns: {sorted(required_athlete - set(athletes.columns))}")
    if not required_medallist.issubset(medallists.columns):
        raise ValueError(f"medallists missing columns: {sorted(required_medallist - set(medallists.columns))}")

    flag = medallists["is_medallist"].astype("string").str.casefold().eq("true")
    true_codes = set(
        pd.to_numeric(medallists.loc[flag, "code_athlete"], errors="raise")
        .dropna().astype("int64")
    )
    athlete_codes = set(pd.to_numeric(athletes["code"], errors="raise").astype("int64"))
    missing = true_codes - athlete_codes
    if missing:
        raise ValueError(f"true medallist codes absent from athletes: {sorted(missing)[:10]}")

    table = athletes[["code", *FEATURE_COLUMNS, "function"]].copy()
    table = table.rename(columns={"code": ID_COLUMN})
    table[ID_COLUMN] = pd.to_numeric(table[ID_COLUMN], errors="raise").astype("int64")
    table["age"] = pd.to_numeric(table["age"], errors="coerce").astype("float64")
    table["height"] = pd.to_numeric(table["height"], errors="coerce")
    table["height"] = table["height"].mask(table["height"].eq(0))
    table["gender"] = table["gender"].astype("string").fillna("Unknown").str.strip()
    table["sport"] = table["sport"].astype("string").fillna("Unknown").str.strip()
    table["country_code"] = table["country_code"].astype("string").fillna("Unknown").str.strip()
    table[TARGET_COLUMN] = table[ID_COLUMN].isin(true_codes).astype("int8")
    table[GROUP_COLUMN] = table["country_code"] + "::" + table["sport"]

    if not include_alternates:
        table = table.loc[table["function"].eq("Athlete")].copy()
    table = table.drop(columns="function").reset_index(drop=True)
    if table[ID_COLUMN].isna().any() or not table[ID_COLUMN].is_unique:
        raise ValueError("training table must have one non-null row per athlete code")
    if table[TARGET_COLUMN].nunique() != 2:
        raise ValueError("training target must contain both classes")
    return table[[ID_COLUMN, *FEATURE_COLUMNS, GROUP_COLUMN, TARGET_COLUMN]]
