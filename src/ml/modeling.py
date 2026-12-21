from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.ml.dataset import CATEGORICAL_COLUMNS, FEATURE_COLUMNS, NUMERIC_COLUMNS

SEED = 42


def make_preprocessor() -> ColumnTransformer:
    numeric = Pipeline([
        ("impute", SimpleImputer(strategy="median", add_indicator=True)),
        ("scale", StandardScaler()),
    ])
    categorical = Pipeline([
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", min_frequency=2)),
    ])
    return ColumnTransformer([
        ("numeric", numeric, NUMERIC_COLUMNS),
        ("categorical", categorical, CATEGORICAL_COLUMNS),
    ])


def make_model(kind: str, params: dict | None = None) -> Pipeline:
    params = {} if params is None else dict(params)
    if kind == "logistic":
        classifier = LogisticRegression(
            class_weight="balanced", max_iter=2000, random_state=SEED,
            solver="lbfgs", alpha=float(params.get("alpha", 1.0)),
        )
    elif kind == "random_forest":
        class_weight = params.get("class_weight", "balanced_subsample")
        if class_weight == "none":
            class_weight = None
        classifier = RandomForestClassifier(
            n_estimators=int(params.get("n_estimators", 200)),
            max_depth=int(params.get("max_depth", 12)),
            min_samples_leaf=int(params.get("min_samples_leaf", 5)),
            max_features=params.get("max_features", "sqrt"),
            class_weight=class_weight,
            random_state=SEED,
            n_jobs=1,
        )
    else:
        raise ValueError("kind must be 'logistic' or 'random_forest'")
    return Pipeline([("preprocess", make_preprocessor()), ("model", classifier)])


def grouped_holdout_indices(table: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    x = table[FEATURE_COLUMNS]
    y = table["won_medal"].to_numpy()
    groups = table["group_id"].to_numpy()
    splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
    train_idx, test_idx = next(splitter.split(x, y, groups))
    if set(groups[train_idx]) & set(groups[test_idx]):
        raise AssertionError("NOC/sport group leaked across the holdout")
    if set(y[train_idx]) != {0, 1} or set(y[test_idx]) != {0, 1}:
        raise ValueError("both classes must appear in train and test")
    return train_idx, test_idx


def grouped_cv_average_precision(
    kind: str,
    x: pd.DataFrame,
    y: np.ndarray,
    groups: np.ndarray,
    params: dict | None = None,
    n_splits: int = 5,
) -> np.ndarray:
    splitter = StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=SEED)
    model = make_model(kind, params)
    return cross_val_score(
        model, x[FEATURE_COLUMNS], y, groups=groups,
        cv=splitter, scoring="average_precision", n_jobs=1,
        error_score="raise",
    )


def grouped_oof_probabilities(
    kind: str,
    x: pd.DataFrame,
    y: np.ndarray,
    groups: np.ndarray,
    params: dict | None = None,
    n_splits: int = 5,
) -> np.ndarray:
    splitter = StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=SEED)
    model = make_model(kind, params)
    probabilities = cross_val_predict(
        model, x[FEATURE_COLUMNS], y, groups=groups,
        cv=splitter, method="predict_proba", n_jobs=1,
    )[:, 1]
    return probabilities


def best_f1_threshold(y_true: np.ndarray, probabilities: np.ndarray) -> tuple[float, float]:
    precision, recall, thresholds = precision_recall_curve(y_true, probabilities)
    if thresholds.size == 0:
        return 0.5, float(f1_score(y_true, probabilities >= 0.5, zero_division=0))
    denominator = precision[:-1] + recall[:-1]
    f1 = np.divide(
        2 * precision[:-1] * recall[:-1], denominator,
        out=np.zeros_like(denominator), where=denominator != 0,
    )
    best_index = int(np.argmax(f1))
    return float(thresholds[best_index]), float(f1[best_index])


def evaluate(
    model: Pipeline,
    x_test: pd.DataFrame,
    y_test: np.ndarray,
    threshold: float = 0.5,
) -> dict:
    probabilities = model.predict_proba(x_test[FEATURE_COLUMNS])[:, 1]
    predictions = (probabilities >= threshold).astype("int8")
    predictions_at_0_5 = (probabilities >= 0.5).astype("int8")
    cm = confusion_matrix(y_test, predictions, labels=[0, 1])
    cm_at_0_5 = confusion_matrix(y_test, predictions_at_0_5, labels=[0, 1])
    return {
        "average_precision": float(average_precision_score(y_test, probabilities)),
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
        "threshold": float(threshold),
        "accuracy_at_threshold": float(np.mean(predictions == y_test)),
        "precision_at_threshold": float(precision_score(y_test, predictions, zero_division=0)),
        "recall_at_threshold": float(recall_score(y_test, predictions, zero_division=0)),
        "f1_at_threshold": float(f1_score(y_test, predictions, zero_division=0)),
        "precision_at_0_5": float(precision_score(y_test, predictions_at_0_5, zero_division=0)),
        "recall_at_0_5": float(recall_score(y_test, predictions_at_0_5, zero_division=0)),
        "f1_at_0_5": float(f1_score(y_test, predictions_at_0_5, zero_division=0)),
        "brier_score": float(brier_score_loss(y_test, probabilities)),
        "test_prevalence": float(np.mean(y_test)),
        "confusion_matrix": cm.tolist(),
        "confusion_matrix_at_0_5": cm_at_0_5.tolist(),
        "probabilities": probabilities,
        "predictions": predictions,
    }
