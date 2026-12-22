"""Pure prediction service for the Step 3 Paris 2024 classifier tab.

This module is deliberately independent of Gradio and W&B: it validates one
hypothetical athlete profile against the exact Step 2 feature contract, builds
a single-row DataFrame, and applies the pipeline stored in the model bundle
with the bundle's own threshold (>= threshold).

Wording contract (Agent/step03.md sections 1-2, 5-6):
- The output is a retrospective dataset classification ("listed medallist in
  the Paris 2024 snapshot"), never a forecast or a medal chance.
- The raw ``predict_proba`` value is an *uncalibrated model score*; it is
  never labelled a confidence or a calibrated probability here.
- Weight is not an input: it was excluded from training (10,792 of 11,113
  values are zero/missing in the source snapshot).

No function in this module logs, persists, or mutates the bundle or the
profile passed in.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Mapping, Optional, Sequence

import numpy as np
import pandas as pd

from src.ml.dataset import FEATURE_COLUMNS

# Exact production contract recorded in docs/ml_data_notes.md / Agent/step03.md s.1.
EXPECTED_FEATURE_COLUMNS = ["age", "height", "gender", "sport", "country_code"]
EXPECTED_THRESHOLD = 0.1495482638
EXPECTED_MODEL_KIND = "random_forest"
_MEDALLIST_LABEL = "Classified as listed medallist in the Paris 2024 dataset"
_NOT_MEDALLIST_LABEL = "Not classified as listed medallist in the Paris 2024 dataset"

# Input bounds derived from the actual training snapshot (11,113 athletes):
#   age    training range 11-69 years (median 26, no missing values)
#   height training range 140-222 cm (median 178; 6,035 missing after the
#          Step 1 zero->missing conversion, i.e. about 54% unknown)
# The UI/service bounds below widen those observed ranges to round numbers.
# Values outside them are rejected with a message - never silently clipped.
TRAINING_AGE_RANGE = (11.0, 69.0)
TRAINING_HEIGHT_RANGE = (140.0, 222.0)
AGE_RANGE = (10.0, 75.0)
HEIGHT_RANGE = (130.0, 230.0)


class ProfileValidationError(ValueError):
    """A user-supplied profile does not satisfy the feature contract."""


class ModelBundleError(ValueError):
    """A loaded bundle does not match the expected production contract."""


@dataclass(frozen=True)
class PredictionResult:
    """One classification result. ``score`` is uncalibrated - see module docstring."""

    predicted_class: int
    label: str
    score: float
    threshold: float
    model_kind: str


def _is_missing(value) -> bool:
    if value is None:
        return True
    if isinstance(value, float) and math.isnan(value):
        return True
    return False


def _clean_numeric(value, *, field: str, bounds: tuple[float, float], unit: str,
                   blank_hint: str) -> float:
    """Return a finite float inside ``bounds``, or NaN for a blank/unknown value."""
    if _is_missing(value) or (isinstance(value, str) and not value.strip()):
        return float("nan")  # unknown: the fitted imputer handles NaN; never 0
    if isinstance(value, bool):
        raise ProfileValidationError(f"{field} must be a number ({unit}).")
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ProfileValidationError(
            f"{field} must be a number ({unit}), or blank if unknown.") from None
    if not math.isfinite(number):
        raise ProfileValidationError(f"{field} must be a finite number ({unit}).")
    low, high = bounds
    if not (low <= number <= high):
        extra = ""
        if field == "Height" and number == 0:
            extra = " In this dataset 0 means 'unknown', so leave height blank instead of entering 0."
        raise ProfileValidationError(
            f"{field} must be between {low:g} and {high:g} {unit} "
            f"(Paris 2024 training range: {_range_text(field)}).{extra} {blank_hint}"
        )
    return number


def _range_text(field: str) -> str:
    if field == "Age":
        return f"{TRAINING_AGE_RANGE[0]:g}-{TRAINING_AGE_RANGE[1]:g} years"
    return f"{TRAINING_HEIGHT_RANGE[0]:g}-{TRAINING_HEIGHT_RANGE[1]:g} cm"


def _clean_categorical(value, *, field: str, allowed: Optional[Sequence[str]],
                       allowed_label: str) -> str:
    if _is_missing(value) or not isinstance(value, str) or not value.strip():
        raise ProfileValidationError(f"{field} is required - {allowed_label}")
    cleaned = value.strip()
    if allowed is not None and cleaned not in set(allowed):
        raise ProfileValidationError(
            f"{field} '{cleaned}' is not one of the Paris 2024 training choices. {allowed_label}"
        )
    return cleaned


def validate_profile(
    profile: Mapping,
    *,
    allowed_genders: Optional[Sequence[str]] = None,
    allowed_sports: Optional[Sequence[str]] = None,
    allowed_countries: Optional[Sequence[str]] = None,
) -> dict:
    """Validate a profile mapping and return a cleaned dict in feature order.

    Only the five training features are accepted. Extra keys (weight, names,
    athlete codes, medal/result fields) are rejected so post-event or leaky
    information can never be fed to the model. Blank age/height become NaN
    (unknown), which the fitted preprocessing imputes - never zero.
    """
    if not isinstance(profile, Mapping):
        raise ProfileValidationError("Profile must be a mapping of the five model inputs.")
    extras = sorted(set(profile) - set(FEATURE_COLUMNS))
    if extras:
        raise ProfileValidationError(
            f"Unexpected input(s): {', '.join(extras)}. The classifier uses only "
            "age, height, gender, sport and country_code - weight was excluded "
            "from training, and names/codes/results are never model inputs."
        )
    return {
        "age": _clean_numeric(
            profile.get("age"), field="Age", bounds=AGE_RANGE, unit="years",
            blank_hint="Leave age blank only if unknown."),
        "height": _clean_numeric(
            profile.get("height"), field="Height", bounds=HEIGHT_RANGE, unit="cm",
            blank_hint="Leave height blank if unknown."),
        "gender": _clean_categorical(
            profile.get("gender"), field="Gender", allowed=allowed_genders,
            allowed_label=("Choose Female or Male, as recorded in the training data."
                           if allowed_genders is None else
                           f"Choose one of: {', '.join(sorted(set(allowed_genders)))}.")),
        "sport": _clean_categorical(
            profile.get("sport"), field="Sport", allowed=allowed_sports,
            allowed_label=("Choose a Paris 2024 primary sport."
                           if allowed_sports is None else
                           f"Choose one of the {len(set(allowed_sports))} Paris 2024 primary sports.")),
        "country_code": _clean_categorical(
            profile.get("country_code"), field="Country (NOC)", allowed=allowed_countries,
            allowed_label=("Choose a Paris 2024 NOC code."
                           if allowed_countries is None else
                           f"Choose one of the {len(set(allowed_countries))} Paris 2024 NOC codes.")),
    }


def build_feature_row(
    profile: Mapping,
    *,
    allowed_genders: Optional[Sequence[str]] = None,
    allowed_sports: Optional[Sequence[str]] = None,
    allowed_countries: Optional[Sequence[str]] = None,
) -> pd.DataFrame:
    """Build exactly one row with the bundle's five features, in declared order."""
    cleaned = validate_profile(
        profile, allowed_genders=allowed_genders,
        allowed_sports=allowed_sports, allowed_countries=allowed_countries)
    row = pd.DataFrame([cleaned], columns=FEATURE_COLUMNS)
    row["age"] = pd.to_numeric(row["age"], errors="raise").astype("float64")
    row["height"] = pd.to_numeric(row["height"], errors="raise").astype("float64")
    return row


def validate_bundle(
    bundle,
    *,
    expected_feature_columns: Sequence[str] = EXPECTED_FEATURE_COLUMNS,
    expected_threshold: Optional[float] = EXPECTED_THRESHOLD,
    expected_model_kind: Optional[str] = None,
    threshold_tolerance: float = 1e-6,
) -> dict:
    """Check a bundle dict against the production contract; return it unchanged.

    Raises ModelBundleError on any mismatch (feature names/order, threshold,
    model kind, target semantics, or a pipeline without ``predict_proba``).
    Pass ``expected_threshold=None`` / ``expected_model_kind=None`` only in
    tests with fixture bundles - production loading uses the defaults above.
    """
    if not isinstance(bundle, Mapping):
        raise ModelBundleError("Model bundle must be a dict saved by src/ml/train.py.")
    for key in ("pipeline", "feature_columns", "threshold"):
        if key not in bundle:
            raise ModelBundleError(f"Model bundle is missing required key '{key}'.")
    features = list(bundle["feature_columns"])
    if features != list(expected_feature_columns):
        raise ModelBundleError(
            f"Feature order mismatch: bundle has {features}, expected "
            f"{list(expected_feature_columns)}.")
    threshold = bundle["threshold"]
    if isinstance(threshold, bool) or not _is_finite_number(threshold):
        raise ModelBundleError("Bundle threshold must be a finite number.")
    threshold = float(threshold)
    if not 0.0 <= threshold <= 1.0:
        raise ModelBundleError(f"Bundle threshold {threshold} is outside [0, 1].")
    if expected_threshold is not None and abs(threshold - float(expected_threshold)) > threshold_tolerance:
        raise ModelBundleError(
            f"Threshold mismatch: bundle has {threshold}, expected "
            f"{float(expected_threshold)} recorded for the production artifact. "
            "Refusing to substitute a different model silently.")
    model_kind = bundle.get("model_kind")
    if expected_model_kind is not None and model_kind != expected_model_kind:
        raise ModelBundleError(
            f"Model kind mismatch: bundle has {model_kind!r}, expected {expected_model_kind!r}.")
    target = bundle.get("target")
    if target is not None and "is_medallist" not in str(target):
        raise ModelBundleError(
            f"Unexpected bundle target {target!r}; expected the is_medallist "
            "Paris 2024 snapshot label.")
    pipeline = bundle["pipeline"]
    if not hasattr(pipeline, "predict_proba"):
        raise ModelBundleError("Bundle pipeline has no predict_proba method.")
    return bundle


def _is_finite_number(value) -> bool:
    try:
        return math.isfinite(float(value))
    except (TypeError, ValueError):
        return False


def _positive_class_index(pipeline) -> int:
    classes = getattr(pipeline, "classes_", None)
    if classes is None:
        try:
            classes = pipeline[-1].classes_
        except Exception:
            classes = [0, 1]
    classes = list(classes)
    if 1 not in classes:
        raise ModelBundleError(f"Pipeline classes {classes} do not include the positive class 1.")
    return classes.index(1)


def predict_profile(
    bundle,
    profile: Mapping,
    *,
    allowed_genders: Optional[Sequence[str]] = None,
    allowed_sports: Optional[Sequence[str]] = None,
    allowed_countries: Optional[Sequence[str]] = None,
) -> PredictionResult:
    """Classify one profile with the bundle's pipeline and stored threshold.

    Uses ``score >= threshold`` exactly (Agent/step03.md s.5.5). The returned
    ``score`` is the raw, uncalibrated ``predict_proba`` value. This function
    has no side effects: it does not mutate the bundle and never logs.
    """
    # Structural check only; the exact production threshold/kind identity is
    # enforced by the loader (validate_bundle with expected values).
    validate_bundle(bundle, expected_threshold=None, expected_model_kind=None)
    pipeline = bundle["pipeline"]
    threshold = float(bundle["threshold"])
    row = build_feature_row(
        profile, allowed_genders=allowed_genders,
        allowed_sports=allowed_sports, allowed_countries=allowed_countries)
    probabilities = np.asarray(pipeline.predict_proba(row), dtype=float)
    index = _positive_class_index(pipeline)
    if probabilities.ndim != 2 or probabilities.shape[0] != 1 or index >= probabilities.shape[1]:
        raise ModelBundleError(f"Unexpected predict_proba output shape {probabilities.shape}.")
    score = float(probabilities[0, index])
    if not math.isfinite(score):
        raise ModelBundleError("Pipeline returned a non-finite score.")
    predicted = 1 if score >= threshold else 0
    return PredictionResult(
        predicted_class=predicted,
        label=_MEDALLIST_LABEL if predicted == 1 else _NOT_MEDALLIST_LABEL,
        score=score,
        threshold=threshold,
        model_kind=str(bundle.get("model_kind", "unknown")),
    )
