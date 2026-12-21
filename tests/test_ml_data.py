import pandas as pd

from src.data.load_data import get_data
from src.ml.dataset import FEATURE_COLUMNS, build_training_table


def test_real_training_table_regression_counts():
    table = build_training_table()
    assert len(table) == 11113
    assert table["athlete_code"].is_unique
    assert int(table["won_medal"].sum()) == 2013
    assert int((table["won_medal"] == 0).sum()) == 9100
    assert round(float(table["won_medal"].mean()), 6) == 0.181139
    assert table["country_code"].nunique() == 206
    assert table["sport"].nunique() == 45


def test_label_uses_true_flag_not_any_medallist_code():
    data = get_data()
    medallists = data["medallists"]
    flag = medallists["is_medallist"].astype("string").str.casefold().eq("true")
    true_codes = set(pd.to_numeric(
        medallists.loc[flag, "code_athlete"], errors="raise"
    ).astype("int64"))
    false_codes = set(pd.to_numeric(
        medallists.loc[~flag, "code_athlete"], errors="raise"
    ).astype("int64"))
    false_only = false_codes - true_codes
    table = build_training_table(data=data).set_index("athlete_code")
    assert len(false_only) == 41
    assert int(table.loc[list(false_only), "won_medal"].sum()) == 0


def test_model_inputs_exclude_leaky_or_sparse_columns():
    table = build_training_table()
    assert FEATURE_COLUMNS == ["age", "height", "gender", "sport", "country_code"]
    assert "weight" not in table
    assert "medal_type" not in table
    assert "is_medallist" not in table
    assert "athlete_code" not in FEATURE_COLUMNS
    assert "group_id" not in FEATURE_COLUMNS


def test_alternate_option_is_explicit():
    all_rows = build_training_table(include_alternates=True)
    active_only = build_training_table(include_alternates=False)
    assert len(all_rows) == 11113
    assert len(active_only) == 10924
