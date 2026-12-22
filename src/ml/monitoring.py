"""Aggregate-only inference monitoring hooks (Agent/step03.md s.7).

Status decided for Step 3: monitoring is **off by default** and may only run
when the operator explicitly sets ``ENABLE_INFERENCE_MONITORING=true`` (the
host/user configures this; the UI discloses the state). Even when enabled,
only aggregates are ever recorded or uploaded:

- UTC day bucket (never an exact per-query timestamp),
- total / success / failure **counts**,
- predicted-class **counts**,
- mean and max latency in milliseconds (running aggregates, not per-query rows).

By design this module has no parameter that can carry a raw profile, an
athlete identifier, or an individual score: ``AggregateMonitor.record``
accepts only latency, a success flag, and the predicted class. It never
creates a W&B run per click - ``flush_to_wandb`` logs one aggregate summary
per flush, and any W&B failure is swallowed (returns ``False``) so an
outage can never break predictions.

No monitoring dashboard is claimed to exist: panels would still need to be
configured and verified in the private W&B project after an operator
deliberately enables and flushes this hook.
"""
from __future__ import annotations

import math
import os
import threading
from datetime import datetime, timezone
from typing import Mapping, Optional

_TRUE_VALUES = {"1", "true", "yes", "on"}
ENV_FLAG = "ENABLE_INFERENCE_MONITORING"


def monitoring_enabled(environ: Optional[Mapping[str, str]] = None) -> bool:
    """True only when ENABLE_INFERENCE_MONITORING is an explicit true value."""
    env = os.environ if environ is None else environ
    return str(env.get(ENV_FLAG, "")).strip().lower() in _TRUE_VALUES


class AggregateMonitor:
    """Thread-safe in-memory aggregate counters. Holds no per-query data."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._total = 0
        self._successes = 0
        self._failures = 0
        self._predicted_1 = 0
        self._predicted_0 = 0
        self._latency_sum_ms = 0.0
        self._latency_max_ms = 0.0

    def record(self, *, latency_ms: float, success: bool,
               predicted_class: Optional[int] = None) -> None:
        if predicted_class not in (None, 0, 1):
            raise ValueError("predicted_class must be 0, 1, or None (aggregate only).")
        latency = float(latency_ms) if _is_finite(latency_ms) else 0.0
        latency = max(latency, 0.0)
        with self._lock:
            self._total += 1
            if success:
                self._successes += 1
                if predicted_class == 1:
                    self._predicted_1 += 1
                elif predicted_class == 0:
                    self._predicted_0 += 1
            else:
                self._failures += 1
            self._latency_sum_ms += latency
            self._latency_max_ms = max(self._latency_max_ms, latency)

    def summary(self) -> dict:
        """Aggregate summary safe to upload: counts and latency statistics only."""
        with self._lock:
            total = self._total
            return {
                "day_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                "total_classifications": total,
                "successes": self._successes,
                "failures": self._failures,
                "predicted_not_listed_medallist": self._predicted_0,
                "predicted_listed_medallist": self._predicted_1,
                "mean_latency_ms": round(self._latency_sum_ms / total, 3) if total else 0.0,
                "max_latency_ms": round(self._latency_max_ms, 3) if total else 0.0,
            }


def _is_finite(value) -> bool:
    try:
        return math.isfinite(float(value))
    except (TypeError, ValueError):
        return False


_MONITOR: Optional[AggregateMonitor] = None
_MONITOR_LOCK = threading.Lock()


def get_monitor() -> AggregateMonitor:
    global _MONITOR
    with _MONITOR_LOCK:
        if _MONITOR is None:
            _MONITOR = AggregateMonitor()
        return _MONITOR


def reset_for_tests() -> None:
    global _MONITOR
    with _MONITOR_LOCK:
        _MONITOR = None


def flush_to_wandb(monitor: Optional[AggregateMonitor] = None, *,
                   environ: Optional[Mapping[str, str]] = None) -> bool:
    """Log one aggregate summary to W&B if (and only if) monitoring is enabled.

    Returns False - without importing W&B or contacting the network - when
    disabled. Any W&B error also returns False; predictions must never fail
    because monitoring did.
    """
    if not monitoring_enabled(environ):
        return False
    summary = (monitor or get_monitor()).summary()
    try:
        import wandb  # lazy: no W&B dependency at app import/startup

        env = os.environ if environ is None else environ
        with wandb.init(entity=env.get("WANDB_ENTITY") or None,
                        project=env.get("WANDB_PROJECT", "paris2024-ml"),
                        job_type="inference-monitoring",
                        config={"monitoring": "aggregate-only",
                                "fields": sorted(summary)}) as run:
            run.log(summary)
        return True
    except Exception:
        return False
