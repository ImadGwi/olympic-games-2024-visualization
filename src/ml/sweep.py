from __future__ import annotations

import json
import os
from pathlib import Path

import wandb

from src.ml.dataset import FEATURE_COLUMNS, build_training_table
from src.ml.modeling import grouped_holdout_indices, grouped_cv_average_precision

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "artifacts" / "step2"
SWEEP_CONFIG = {
    "method": "bayes",
    "metric": {"name": "cv_ap", "goal": "maximize"},
    "parameters": {
        "n_estimators": {"values": [200, 350, 500]},
        "max_depth": {"values": [8, 12, 18]},
        "min_samples_leaf": {"values": [1, 2, 5]},
        "max_features": {"values": ["sqrt", 0.3, 0.6]},
        "class_weight": {"values": ["balanced_subsample", "none"]},
    },
}


def train_one() -> None:
    with wandb.init(
        entity=os.getenv("WANDB_ENTITY") or None,
        project=os.getenv("WANDB_PROJECT", "paris2024-ml"),
        job_type="sweep",
    ) as run:
        table = build_training_table()
        train_idx, _ = grouped_holdout_indices(table)
        train = table.iloc[train_idx].reset_index(drop=True)
        params = {
            "n_estimators": int(run.config.n_estimators),
            "max_depth": int(run.config.max_depth),
            "min_samples_leaf": int(run.config.min_samples_leaf),
            "max_features": run.config.max_features,
            "class_weight": (None if run.config.class_weight == "none"
                             else run.config.class_weight),
        }
        scores = grouped_cv_average_precision(
            "random_forest",
            train[FEATURE_COLUMNS],
            train["won_medal"].to_numpy(),
            train["group_id"].to_numpy(),
            params=params,
            n_splits=5,
        )
        run.log({"cv_ap": float(scores.mean()), "cv_ap_std": float(scores.std())})


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    project = os.getenv("WANDB_PROJECT", "paris2024-ml")
    entity = os.getenv("WANDB_ENTITY") or None
    if entity is None:
        raise RuntimeError("Set WANDB_ENTITY before starting the sweep.")
    sweep_id = wandb.sweep(SWEEP_CONFIG, project=project, entity=entity)
    wandb.agent(sweep_id, function=train_one, count=8, project=project, entity=entity)
    sweep = wandb.Api().sweep(f"{entity}/{project}/{sweep_id}")
    best_run = sweep.best_run()
    if best_run is None:
        raise RuntimeError("W&B did not return a completed best run.")
    keys = ("n_estimators", "max_depth", "min_samples_leaf", "max_features", "class_weight")
    best = {key: best_run.config[key] for key in keys}
    path = OUT / "best_rf_config.json"
    path.write_text(json.dumps(best, indent=2), encoding="utf-8")
    print(f"Best grouped-CV config from {best_run.id}: {path}")


if __name__ == "__main__":
    main()
