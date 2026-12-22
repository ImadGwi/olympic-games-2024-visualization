# src/tabs/predictor.py
"""Tab 5 logic: turn one hypothetical profile into a result message.

Kept independent of Gradio component construction (app.py builds the
widgets, following the Step 1 pattern) so this handler can be unit-tested
without launching the app or contacting W&B. All copy follows
Agent/step03.md sections 1-2 and 6: retrospective dataset classification
only, raw score always labelled "uncalibrated model score", never a
confidence, chance, or future prediction. No profile data is stored or
logged here; the optional monitor receives aggregates only (latency,
success/failure, predicted-class count).
"""
from __future__ import annotations

import time
from typing import Callable, Optional, Sequence

from src.ml.inference import (
    AGE_RANGE,
    EXPECTED_THRESHOLD,
    HEIGHT_RANGE,
    ProfileValidationError,
    predict_profile,
)
from src.ml.model_loader import ModelUnavailableError
from src.ml.monitoring import monitoring_enabled

LIMITATIONS_NOTE = (
    "Retrospective classroom classifier trained on the single completed "
    "Paris 2024 snapshot. It describes which profile patterns were listed "
    "as medallists in that dataset; it does not estimate future Olympic "
    "performance or any athlete's real chance of winning a medal."
)


def run_classification(age, height, gender, sport, country_code, *,
                       load_model_info: Callable[[], object],
                       allowed_genders: Sequence[str],
                       allowed_sports: Sequence[str],
                       allowed_countries: Sequence[str],
                       monitor=None) -> str:
    """Classify one profile and return user-facing Markdown. Never raises
    for unavailable-model or invalid-input cases; Tab 5 shows a message."""
    start = time.perf_counter()

    def _record(success: bool, predicted_class: Optional[int] = None) -> None:
        if monitor is not None:
            monitor.record(latency_ms=(time.perf_counter() - start) * 1000.0,
                           success=success, predicted_class=predicted_class)

    try:
        info = load_model_info()
    except ModelUnavailableError as exc:
        _record(False)
        return (
            "### \u26a0\ufe0f Prediction unavailable\n\n"
            f"{exc}\n\n"
            "Tabs 1-4 are unaffected. To enable this tab, either run "
            "`python -m src.ml.train` to create "
            "`artifacts/step2/production_model.joblib`, set "
            "`PARIS2024_MODEL_PATH` to a Step 2 bundle, or configure W&B "
            "credentials for the private `paris2024-ml` project yourself."
        )
    profile = {"age": age, "height": height, "gender": gender,
               "sport": sport, "country_code": country_code}
    try:
        result = predict_profile(
            info.bundle, profile,
            allowed_genders=allowed_genders, allowed_sports=allowed_sports,
            allowed_countries=allowed_countries)
    except ProfileValidationError as exc:
        _record(False)
        return (
            "### \u26a0\ufe0f Check the profile\n\n"
            f"{exc}\n\n"
            f"<small>Accepted ranges: age {AGE_RANGE[0]:g}-{AGE_RANGE[1]:g} years "
            f"(blank = unknown), height {HEIGHT_RANGE[0]:g}-{HEIGHT_RANGE[1]:g} cm "
            "(blank = unknown; do not enter 0). Weight is not used by this model.</small>"
        )
    _record(True, predicted_class=result.predicted_class)
    heading = "\u2705 " if result.predicted_class == 1 else ""
    return (
        f"### {heading}{result.label}\n\n"
        f"**Uncalibrated model score:** {result.score:.4f} "
        "(this number is **not** a medal chance and not a confidence value)\n\n"
        f"- Operating threshold stored with the model: {result.threshold:.4f} "
        f"(score at or above it \u2192 classified as listed medallist)\n"
        f"- Model: {result.model_kind} pipeline \u00b7 Source: {info.source}\n\n"
        f"<small>{LIMITATIONS_NOTE}</small>"
    )


def model_about_text(info=None, *, monitoring_on: Optional[bool] = None) -> str:
    """Static help panel for Tab 5, shown before any model is loaded."""
    if monitoring_on is None:
        monitoring_on = monitoring_enabled()
    if info is not None:
        status = (f"Model loaded: {info.model_kind} pipeline from {info.source} "
                  f"\u00b7 stored threshold {info.threshold:.10f}")
    else:
        status = ("Model not loaded yet: this tab first looks for a local bundle "
                  "(`PARIS2024_MODEL_PATH`, else "
                  "`artifacts/step2/production_model.joblib`), then the W&B "
                  "project artifact `paris2024-athlete-medal-model:production`. "
                  "If neither is available, classification shows an unavailable "
                  "message and Tabs 1-4 keep working. The loaded source and "
                  "stored threshold are shown with every result.")
    monitoring = (
        "Aggregate monitoring is **enabled**: only day-bucket counts, latency "
        "aggregates and predicted-class counts may be logged to W&B - never "
        "your profile inputs or individual scores."
        if monitoring_on else
        "Aggregate monitoring is **off** (default): nothing about your profile "
        "or result is uploaded anywhere. Operators may enable aggregate-only "
        "logging with `ENABLE_INFERENCE_MONITORING=true`."
    )
    return (
        f"<small>{status} \u00b7 Features: `age`, `height`, `gender`, `sport`, "
        f"`country_code` (weight excluded). Stored threshold: "
        f"{EXPECTED_THRESHOLD:.10f}, selected on training-only grouped "
        "out-of-fold predictions; it is not a calibrated probability cutoff. "
        f"{monitoring} {LIMITATIONS_NOTE}</small>"
    )
