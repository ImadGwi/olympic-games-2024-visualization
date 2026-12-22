"""Model loader for the Step 3 prediction tab (Agent/step03.md s.4).

Resolution order (also documented in README/docs):
1. An explicitly configured local bundle: the ``local_path`` argument, else
   the ``PARIS2024_MODEL_PATH`` environment variable, else the default
   ``artifacts/step2/production_model.joblib`` produced by
   ``python -m src.ml.train`` (gitignored; never committed).
2. The approved W&B *project* artifact alias
   ``<entity>/<project>/paris2024-athlete-medal-model:production``
   (entity/project from ``WANDB_ENTITY``/``WANDB_PROJECT``, defaulting to
   ``imad1404-esi``/``paris2024-ml``). There is no organization Registry:
   Registry creation was unavailable on the Step 2 plan, and the user
   accepted the project-level alias instead.

Guarantees:
- ``wandb`` is imported lazily, inside the download function only, so
  importing this module (and therefore starting Tabs 1-4) never requires
  W&B credentials or network access.
- A successfully loaded bundle is cached for the process; the artifact is
  not downloaded on every prediction. Failures are not cached, so fixing
  configuration and retrying works without restarting the app.
- Every loaded bundle is validated against the production contract
  (exact features/order, recorded threshold, model kind, target semantics)
  before use. A mismatch raises instead of silently substituting a model.
- Credentials are read from the environment by the W&B SDK only; they are
  never read, printed, or logged by this module. Configure them yourself
  (``wandb login`` locally, or the host's secret manager when deployed).

Step 2 handoff identity (docs/ml_data_notes.md): artifact v1, digest
``ae6f58f42b43e4a7508c9644a0473cdb``, threshold ``0.1495482638``. The digest
is reported in ``ModelInfo.source`` when the bundle comes from W&B so it can
be compared with that record; pass ``expected_digest=`` to hard-fail on a
digest change instead.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import joblib

from src.ml.inference import (
    EXPECTED_MODEL_KIND,
    EXPECTED_THRESHOLD,
    ModelBundleError,
    validate_bundle,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_LOCAL_PATH = ROOT / "artifacts" / "step2" / "production_model.joblib"
DEFAULT_DOWNLOAD_ROOT = ROOT / "artifacts" / "step2" / "wandb_cache"
ARTIFACT_COLLECTION = "paris2024-athlete-medal-model"
ARTIFACT_ALIAS = "production"
EXPECTED_ARTIFACT_DIGEST = "ae6f58f42b43e4a7508c9644a0473cdb"
ENV_LOCAL_PATH = "PARIS2024_MODEL_PATH"


class ModelUnavailableError(RuntimeError):
    """No usable model bundle could be obtained (isolated to Tab 5)."""


@dataclass(frozen=True)
class ModelInfo:
    bundle: dict
    source: str
    model_kind: str = field(init=False)
    threshold: float = field(init=False)
    feature_columns: tuple = field(init=False)

    def __post_init__(self):
        object.__setattr__(self, "model_kind", str(self.bundle.get("model_kind", "unknown")))
        object.__setattr__(self, "threshold", float(self.bundle["threshold"]))
        object.__setattr__(self, "feature_columns", tuple(self.bundle["feature_columns"]))


def _load_and_validate(path: Path, source: str, *, expected_threshold,
                       expected_model_kind) -> ModelInfo:
    try:
        bundle = joblib.load(path)
    except Exception as exc:  # corrupt file / version mismatch / not a bundle
        raise ModelUnavailableError(
            f"Could not load model bundle at {path} ({type(exc).__name__}: {exc}). "
            "Check the file is the Step 2 joblib bundle saved with the pinned "
            "scikit-learn version in requirements.txt.") from exc
    try:
        validate_bundle(bundle, expected_threshold=expected_threshold,
                        expected_model_kind=expected_model_kind)
    except ModelBundleError as exc:
        raise ModelUnavailableError(f"Model bundle at {path} failed validation: {exc}") from exc
    return ModelInfo(bundle=bundle, source=source)


def _download_from_wandb(download_root: Path, *, expected_threshold,
                         expected_model_kind, expected_digest) -> ModelInfo:
    import wandb  # lazy: Tabs 1-4 must start without W&B auth/network

    entity = os.getenv("WANDB_ENTITY", "imad1404-esi")
    project = os.getenv("WANDB_PROJECT", "paris2024-ml")
    ref = f"{entity}/{project}/{ARTIFACT_COLLECTION}:{ARTIFACT_ALIAS}"
    try:
        artifact = wandb.Api(timeout=30).artifact(ref)
        digest = getattr(artifact, "digest", None)
        if expected_digest is not None and digest != expected_digest:
            raise ModelUnavailableError(
                f"W&B artifact {ref} digest mismatch: got {digest}, "
                f"expected {expected_digest}. Refusing to load a different artifact.")
        downloaded = Path(artifact.download(root=str(download_root)))
    except ModelUnavailableError:
        raise
    except Exception as exc:
        raise ModelUnavailableError(
            f"Could not download W&B artifact {ref} ({type(exc).__name__}: {exc}). "
            "Configure valid W&B credentials for this private project yourself "
            "(wandb login, or WANDB_API_KEY in your host's secret manager), "
            "or place a local bundle at artifacts/step2/production_model.joblib.") from exc
    candidates = sorted(downloaded.rglob("*.joblib")) if downloaded.is_dir() else [downloaded]
    preferred = [p for p in candidates if p.name == "production_model.joblib"]
    chosen = preferred[0] if preferred else (candidates[0] if len(candidates) == 1 else None)
    if chosen is None:
        names = ", ".join(p.name for p in candidates) or "(none)"
        raise ModelUnavailableError(
            f"W&B artifact {ref} did not contain exactly one usable .joblib bundle; found: {names}.")
    source = f"W&B artifact {ref}" + (f" (digest {digest})" if digest else "")
    return _load_and_validate(chosen, source, expected_threshold=expected_threshold,
                              expected_model_kind=expected_model_kind)


def load_model(
    local_path: Optional[Path | str] = None,
    *,
    use_wandb: bool = True,
    expected_threshold: Optional[float] = EXPECTED_THRESHOLD,
    expected_model_kind: Optional[str] = EXPECTED_MODEL_KIND,
    expected_digest: Optional[str] = None,
    download_root: Optional[Path | str] = None,
    default_local_path: Optional[Path] = None,
) -> ModelInfo:
    """Load and validate the production bundle (local first, then W&B alias).

    Raises ModelUnavailableError with a user-facing explanation when no
    usable bundle exists. Callers (Tab 5) catch it and show an
    unavailable state; Tabs 1-4 are never affected.
    """
    env_path = os.getenv(ENV_LOCAL_PATH)
    explicit = local_path is not None or bool(env_path)
    candidate = Path(local_path or env_path or default_local_path or DEFAULT_LOCAL_PATH)
    if candidate.is_file():
        return _load_and_validate(
            candidate, f"local bundle: {candidate}",
            expected_threshold=expected_threshold,
            expected_model_kind=expected_model_kind)
    if explicit:
        raise ModelUnavailableError(
            f"Configured model bundle not found: {candidate}. "
            "Train it with `python -m src.ml.train` or fix PARIS2024_MODEL_PATH.")
    if use_wandb:
        return _download_from_wandb(
            Path(download_root) if download_root else DEFAULT_DOWNLOAD_ROOT,
            expected_threshold=expected_threshold,
            expected_model_kind=expected_model_kind,
            expected_digest=expected_digest)
    raise ModelUnavailableError(
        f"No model bundle available: {candidate} does not exist and W&B "
        "download is disabled/not configured. Train locally with "
        "`python -m src.ml.train`, or configure W&B credentials for "
        "imad1404-esi/paris2024-ml (never commit the API key).")


_CACHED: Optional[ModelInfo] = None


def get_cached_model(**kwargs) -> ModelInfo:
    """Return the process-cached model, loading it on first success only."""
    global _CACHED
    if _CACHED is None:
        _CACHED = load_model(**kwargs)
    return _CACHED


def clear_cache() -> None:
    """Drop the cached bundle (used by tests and after reconfiguring)."""
    global _CACHED
    _CACHED = None
