"""Step 3 inference tests: fake fitted bundle only - no W&B/network needed."""
import inspect
import sys
import types
from types import SimpleNamespace

import joblib
import numpy as np
import pandas as pd
import pytest

from src.ml import model_loader
from src.ml.dataset import FEATURE_COLUMNS
from src.ml.inference import (
    EXPECTED_THRESHOLD,
    ModelBundleError,
    ProfileValidationError,
    build_feature_row,
    predict_profile,
    validate_bundle,
)
from src.ml.model_loader import ModelUnavailableError
from src.ml.modeling import make_model
from src.ml.monitoring import AggregateMonitor, flush_to_wandb, monitoring_enabled
from src.tabs import predictor

GENDERS = ["Female", "Male"]
SPORTS = ["Judo", "Swimming"]
COUNTRIES = ["FRA", "USA"]
VALID_PROFILE = {"age": 25, "height": None, "gender": "Female",
                 "sport": "Judo", "country_code": "FRA"}


@pytest.fixture(scope="module")
def bundle():
    x = pd.DataFrame({
        "age": [20, 24, 28, 32, 19, 35, 22, 30, 26, 29],
        "height": [170, np.nan, 180, 165, 190, np.nan, 174, 181, 168, 175],
        "gender": ["Female", "Male"] * 5,
        "sport": ["Judo", "Judo", "Swimming", "Swimming"] * 2 + ["Judo", "Swimming"],
        "country_code": ["FRA", "USA"] * 5,
    })[FEATURE_COLUMNS]
    y = np.array([0, 0, 1, 0, 0, 1, 0, 1, 0, 1])
    pipeline = make_model("random_forest",
                          {"n_estimators": 10, "max_depth": 3}).fit(x, y)
    return {
        "pipeline": pipeline,
        "feature_columns": list(FEATURE_COLUMNS),
        "target": "is_medallist == True, unique athlete code",
        "threshold": EXPECTED_THRESHOLD,
        "model_kind": "random_forest",
        "seed": 42,
    }


@pytest.fixture(autouse=True)
def _clear_loader_cache():
    model_loader.clear_cache()
    yield
    model_loader.clear_cache()


class StubPipeline:
    classes_ = np.array([0, 1])

    def __init__(self, score):
        self.score = score
        self.last_columns = None

    def predict_proba(self, row):
        self.last_columns = list(row.columns)
        return np.array([[1.0 - self.score, self.score]])


def _stub_bundle(score):
    return {
        "pipeline": StubPipeline(score),
        "feature_columns": list(FEATURE_COLUMNS),
        "target": "is_medallist == True, unique athlete code",
        "threshold": EXPECTED_THRESHOLD,
        "model_kind": "random_forest",
    }


# ---- bundle contract -------------------------------------------------------

def test_validate_bundle_accepts_production_contract(bundle):
    assert validate_bundle(bundle, expected_model_kind="random_forest") is bundle


@pytest.mark.parametrize("mutate,message", [
    (lambda b: b.update(feature_columns=list(reversed(FEATURE_COLUMNS))), "Feature order mismatch"),
    (lambda b: b.update(threshold=0.5), "Threshold mismatch"),
    (lambda b: b.update(model_kind="logistic"), "Model kind mismatch"),
    (lambda b: b.update(target="won a medal next year"), "Unexpected bundle target"),
    (lambda b: b.pop("pipeline"), "missing required key 'pipeline'"),
])
def test_validate_bundle_rejects_mismatches(bundle, mutate, message):
    broken = dict(bundle)
    mutate(broken)
    with pytest.raises(ModelBundleError, match=message):
        validate_bundle(broken, expected_model_kind="random_forest")


# ---- feature row / prediction ----------------------------------------------

def test_feature_row_exact_columns_and_missing_height_is_nan():
    row = build_feature_row(VALID_PROFILE, allowed_genders=GENDERS,
                            allowed_sports=SPORTS, allowed_countries=COUNTRIES)
    assert list(row.columns) == ["age", "height", "gender", "sport", "country_code"]
    assert row.shape == (1, 5)
    assert row.iloc[0]["age"] == 25
    assert pd.isna(row.iloc[0]["height"])  # unknown -> NaN, never 0


def test_predict_profile_missing_age_and_height(bundle):
    profile = {**VALID_PROFILE, "age": None, "height": None}
    result = predict_profile(bundle, profile, allowed_genders=GENDERS,
                             allowed_sports=SPORTS, allowed_countries=COUNTRIES)
    assert result.threshold == EXPECTED_THRESHOLD
    assert result.model_kind == "random_forest"
    assert 0.0 <= result.score <= 1.0
    assert result.label in {
        "Classified as listed medallist in the Paris 2024 dataset",
        "Not classified as listed medallist in the Paris 2024 dataset",
    }
    assert (result.predicted_class == 1) == (result.score >= result.threshold)


@pytest.mark.parametrize("score,expected_class", [
    (EXPECTED_THRESHOLD, 1),                 # >= threshold -> positive (exact boundary)
    (EXPECTED_THRESHOLD - 1e-9, 0),
    (0.99, 1),
    (0.01, 0),
])
def test_threshold_boundary_uses_gte(score, expected_class):
    result = predict_profile(_stub_bundle(score), VALID_PROFILE,
                             allowed_genders=GENDERS, allowed_sports=SPORTS,
                             allowed_countries=COUNTRIES)
    assert result.predicted_class == expected_class
    assert result.score == score


def test_pipeline_receives_exact_feature_row():
    stub_bundle = _stub_bundle(0.5)
    predict_profile(stub_bundle, VALID_PROFILE, allowed_genders=GENDERS,
                    allowed_sports=SPORTS, allowed_countries=COUNTRIES)
    assert stub_bundle["pipeline"].last_columns == FEATURE_COLUMNS


def test_predict_does_not_mutate_bundle_or_profile(bundle):
    profile = dict(VALID_PROFILE)
    before = dict(bundle)
    predict_profile(bundle, profile, allowed_genders=GENDERS,
                    allowed_sports=SPORTS, allowed_countries=COUNTRIES)
    assert bundle == before
    assert profile == VALID_PROFILE


# ---- validation -------------------------------------------------------------

@pytest.mark.parametrize("patch", [
    {"age": 0}, {"age": 9}, {"age": 76}, {"age": float("inf")}, {"age": "abc"},
    {"age": True},
    {"height": 0}, {"height": 129}, {"height": 231}, {"height": "tall"},
    {"height": 999},
    {"gender": "Other"}, {"gender": None}, {"gender": "  "},
    {"sport": "Quidditch"}, {"sport": None},
    {"country_code": "XXX"}, {"country_code": ""},
    {"weight": 70}, {"athlete_code": 123}, {"name": "Some Athlete"},
    {"is_medallist": True},
])
def test_invalid_profiles_rejected(patch):
    profile = {**VALID_PROFILE, **{k: v for k, v in patch.items()}}
    with pytest.raises(ProfileValidationError):
        build_feature_row(profile, allowed_genders=GENDERS,
                          allowed_sports=SPORTS, allowed_countries=COUNTRIES)


def test_weight_rejection_explains_exclusion():
    with pytest.raises(ProfileValidationError, match="weight was excluded"):
        build_feature_row({**VALID_PROFILE, "weight": 70},
                          allowed_genders=GENDERS, allowed_sports=SPORTS,
                          allowed_countries=COUNTRIES)


def test_height_zero_message_says_leave_blank():
    with pytest.raises(ProfileValidationError, match="leave height blank"):
        build_feature_row({**VALID_PROFILE, "height": 0},
                          allowed_genders=GENDERS, allowed_sports=SPORTS,
                          allowed_countries=COUNTRIES)


# ---- loader -----------------------------------------------------------------

def test_loader_loads_local_bundle_and_caches_it(bundle, tmp_path):
    path = tmp_path / "production_model.joblib"
    joblib.dump(bundle, path)
    info = model_loader.get_cached_model(local_path=path, use_wandb=False)
    assert info.model_kind == "random_forest"
    assert info.threshold == EXPECTED_THRESHOLD
    assert info.feature_columns == tuple(FEATURE_COLUMNS)
    assert str(path) in info.source
    path.unlink()
    assert model_loader.get_cached_model() is info  # cache hit: no reload/download


def test_loader_missing_explicit_path_is_unavailable(tmp_path):
    with pytest.raises(ModelUnavailableError, match="not found"):
        model_loader.load_model(local_path=tmp_path / "missing.joblib", use_wandb=False)


def test_loader_corrupt_bundle_is_unavailable(tmp_path):
    path = tmp_path / "production_model.joblib"
    path.write_text("not a joblib bundle", encoding="utf-8")
    with pytest.raises(ModelUnavailableError, match="Could not load"):
        model_loader.load_model(local_path=path, use_wandb=False)


def test_loader_rejects_wrong_threshold_bundle(bundle, tmp_path):
    path = tmp_path / "production_model.joblib"
    joblib.dump({**bundle, "threshold": 0.5}, path)
    with pytest.raises(ModelUnavailableError, match="Threshold mismatch"):
        model_loader.load_model(local_path=path, use_wandb=False)


def _install_fake_wandb(monkeypatch, bundle, digest=model_loader.EXPECTED_ARTIFACT_DIGEST):
    class FakeArtifact:
        aliases = ["production"]

        def __init__(self):
            self.digest = digest

        def download(self, root=None):
            from pathlib import Path as _P
            target = _P(root) / "production_model.joblib"
            target.parent.mkdir(parents=True, exist_ok=True)
            joblib.dump(bundle, target)
            return str(target)

    class FakeApi:
        def __init__(self, timeout=None):
            pass

        def artifact(self, ref):
            assert ref == "imad1404-esi/paris2024-ml/paris2024-athlete-medal-model:production"
            return FakeArtifact()

    fake = types.ModuleType("wandb")
    fake.Api = FakeApi
    monkeypatch.setitem(sys.modules, "wandb", fake)
    monkeypatch.setenv("WANDB_ENTITY", "imad1404-esi")
    monkeypatch.setenv("WANDB_PROJECT", "paris2024-ml")


def test_loader_downloads_wandb_project_alias(bundle, tmp_path, monkeypatch):
    from pathlib import Path
    _install_fake_wandb(monkeypatch, bundle)
    info = model_loader.load_model(
        use_wandb=True, default_local_path=tmp_path / "absent.joblib",
        download_root=Path(tmp_path) / "cache")
    assert "paris2024-athlete-medal-model:production" in info.source
    assert model_loader.EXPECTED_ARTIFACT_DIGEST in info.source
    assert info.threshold == EXPECTED_THRESHOLD


def test_loader_rejects_unexpected_wandb_digest(bundle, tmp_path, monkeypatch):
    _install_fake_wandb(monkeypatch, bundle, digest="0" * 32)
    with pytest.raises(ModelUnavailableError, match="digest mismatch"):
        model_loader.load_model(
            use_wandb=True, default_local_path=tmp_path / "absent.joblib",
            download_root=tmp_path / "cache", expected_digest="f" * 32)


# ---- monitoring (aggregate-only, off by default) ----------------------------

def test_monitoring_disabled_by_default():
    assert monitoring_enabled({}) is False
    assert monitoring_enabled({"ENABLE_INFERENCE_MONITORING": "false"}) is False
    assert monitoring_enabled({"ENABLE_INFERENCE_MONITORING": "0"}) is False
    assert monitoring_enabled({"ENABLE_INFERENCE_MONITORING": "true"}) is True


def test_flush_when_disabled_never_touches_wandb(monkeypatch):
    class ExplodingWandb(types.ModuleType):
        def __getattr__(self, name):
            raise AssertionError("wandb must not be touched while monitoring is disabled")

    monkeypatch.setitem(sys.modules, "wandb", ExplodingWandb("wandb"))
    assert flush_to_wandb(AggregateMonitor(), environ={}) is False


def test_monitor_summary_has_only_aggregate_keys():
    monitor = AggregateMonitor()
    monitor.record(latency_ms=12.0, success=True, predicted_class=1)
    monitor.record(latency_ms=30.0, success=True, predicted_class=0)
    monitor.record(latency_ms=5.0, success=False)
    summary = monitor.summary()
    assert set(summary) == {
        "day_utc", "total_classifications", "successes", "failures",
        "predicted_not_listed_medallist", "predicted_listed_medallist",
        "mean_latency_ms", "max_latency_ms",
    }
    assert summary["total_classifications"] == 3
    assert summary["predicted_listed_medallist"] == 1
    assert summary["predicted_not_listed_medallist"] == 1
    assert summary["failures"] == 1


def test_monitor_record_signature_cannot_carry_raw_inputs():
    params = set(inspect.signature(AggregateMonitor.record).parameters)
    assert params == {"self", "latency_ms", "success", "predicted_class"}
    with pytest.raises(ValueError):
        AggregateMonitor().record(latency_ms=1.0, success=True, predicted_class=2)


# ---- Tab 5 handler ----------------------------------------------------------

def _run(age=25, height=None, gender="Female", sport="Judo", country="FRA",
         load_model_info=None, monitor=None):
    return predictor.run_classification(
        age, height, gender, sport, country,
        load_model_info=load_model_info,
        allowed_genders=GENDERS, allowed_sports=SPORTS,
        allowed_countries=COUNTRIES, monitor=monitor)


def test_handler_unavailable_state_and_no_profile_echo():
    monitor = AggregateMonitor()

    def no_model():
        raise ModelUnavailableError("No model bundle available in this test.")

    out = _run(load_model_info=no_model, monitor=monitor)
    assert "Prediction unavailable" in out
    assert "Tabs 1-4 are unaffected" in out
    assert "Judo" not in out and "FRA" not in out
    summary = monitor.summary()
    assert summary["failures"] == 1 and summary["successes"] == 0


def test_handler_validation_message(bundle):
    info = SimpleNamespace(bundle=bundle, source="test bundle")
    out = _run(age=200, load_model_info=lambda: info)
    assert "Check the profile" in out
    assert "between 10 and 75 years" in out


def test_handler_success_wording_and_aggregate_monitoring(bundle):
    monitor = AggregateMonitor()
    info = SimpleNamespace(bundle=bundle, source="test bundle")
    out = _run(load_model_info=lambda: info, monitor=monitor)
    assert "Uncalibrated model score" in out
    assert "not** a medal chance" in out
    assert "does not estimate future Olympic performance" in out
    summary = monitor.summary()
    assert summary["successes"] == 1
    assert summary["predicted_listed_medallist"] + summary["predicted_not_listed_medallist"] == 1
    # No raw profile values in anything the monitor could upload.
    assert "Judo" not in str(summary) and "FRA" not in str(summary)
