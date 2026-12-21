import numpy as np
import pandas as pd

from src.ml.dataset import FEATURE_COLUMNS
from src.ml.modeling import evaluate, grouped_holdout_indices, make_model


def test_real_grouped_holdout_has_no_group_overlap():
    from src.ml.dataset import build_training_table

    table = build_training_table()
    train_idx, test_idx = grouped_holdout_indices(table)
    train_groups = set(table.iloc[train_idx]["group_id"])
    test_groups = set(table.iloc[test_idx]["group_id"])
    assert train_groups.isdisjoint(test_groups)
    assert set(table.iloc[train_idx]["won_medal"]) == {0, 1}
    assert set(table.iloc[test_idx]["won_medal"]) == {0, 1}
    assert 0.15 <= len(test_idx) / len(table) <= 0.25


def test_logistic_pipeline_fits_missing_and_unseen_values():
    x = pd.DataFrame({
        "age": [20, 24, 28, 32, 19, 35, 22, 30],
        "height": [170, np.nan, 180, 165, 190, np.nan, 174, 181],
        "gender": ["Female", "Male"] * 4,
        "sport": ["Judo", "Judo", "Swimming", "Swimming"] * 2,
        "country_code": ["FRA", "USA", "FRA", "USA"] * 2,
    })[FEATURE_COLUMNS]
    y = np.array([0, 0, 1, 0, 0, 1, 0, 1])
    model = make_model("logistic")
    model.fit(x.iloc[:6], y[:6])
    probabilities = model.predict_proba(
        pd.concat([x.iloc[6:], pd.DataFrame([{
            "age": 26, "height": np.nan, "gender": "Female", "sport": "New Sport",
            "country_code": "NEW",
        }])], ignore_index=True)[FEATURE_COLUMNS]
    )
    assert probabilities.shape == (3, 2)
    assert np.isfinite(probabilities).all()
    assert np.allclose(probabilities.sum(axis=1), 1.0)


def test_metrics_are_finite():
    x = pd.DataFrame({
        "age": [20, 24, 28, 32, 19, 35, 22, 30],
        "height": [170, np.nan, 180, 165, 190, np.nan, 174, 181],
        "gender": ["Female", "Male"] * 4,
        "sport": ["Judo", "Judo", "Swimming", "Swimming"] * 2,
        "country_code": ["FRA", "USA", "FRA", "USA"] * 2,
    })[FEATURE_COLUMNS]
    y = np.array([0, 0, 1, 0, 0, 1, 0, 1])
    model = make_model("logistic").fit(x, y)
    metrics = evaluate(model, x, y)
    for key in ("average_precision", "roc_auc", "precision_at_0_5",
                "recall_at_0_5", "f1_at_0_5", "brier_score"):
        assert np.isfinite(metrics[key])
    assert len(metrics["confusion_matrix"]) == 2
