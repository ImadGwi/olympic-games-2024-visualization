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
