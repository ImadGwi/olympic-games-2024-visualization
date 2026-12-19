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
