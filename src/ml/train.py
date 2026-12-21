from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.metrics import precision_recall_curve, roc_curve

from src.ml.dataset import FEATURE_COLUMNS, build_training_table
from src.ml.modeling import (
    evaluate,
    best_f1_threshold,
    grouped_cv_average_precision,
    grouped_holdout_indices,
    grouped_oof_probabilities,
    make_model,
)

ROOT = Path(__file__).resolve().parents[2]


def _log_run(kind, params, metrics, y_test, model_path, data_path, importances):
    import wandb

    with wandb.init(
        entity=os.getenv("WANDB_ENTITY") or None,
        project=os.getenv("WANDB_PROJECT", "paris2024-ml"),
        job_type="model-comparison",
        config={"model": kind, "seed": 42, **params},
    ) as run:
        public_metrics = {k: v for k, v in metrics.items()
                          if k not in {"confusion_matrix", "confusion_matrix_at_0_5",
                                       "probabilities", "predictions"}}
        run.log(public_metrics)

        fpr, tpr, _ = roc_curve(y_test, metrics["probabilities"])
        roc_table = wandb.Table(data=list(zip(fpr.tolist(), tpr.tolist())),
                                columns=["false_positive_rate", "true_positive_rate"])
        run.log({"roc_curve": wandb.plot.line(
            roc_table, "false_positive_rate", "true_positive_rate", title="ROC curve"
        )})
        run.log({"confusion_matrix": wandb.plot.confusion_matrix(
            y_true=y_test.tolist(), preds=metrics["predictions"].tolist(),
            class_names=["No medal", "Medallist"],
        )})
        pr_precision, pr_recall, _ = precision_recall_curve(y_test, metrics["probabilities"])
        pr_table = wandb.Table(data=list(zip(pr_recall.tolist(), pr_precision.tolist())),
                               columns=["recall", "precision"])
        run.log({"precision_recall_curve": wandb.plot.line(
            pr_table, "recall", "precision", title="Precision-recall curve"
        )})
        run.log({"permutation_importance": wandb.Table(data=importances.values.tolist(),
                                                       columns=importances.columns.tolist())})

        data_artifact = wandb.Artifact(
            "paris2024-athlete-medal-dataset", type="dataset",
            metadata={"rows": int(pd.read_csv(data_path).shape[0]),
                      "target": "is_medallist == True, collapsed to athlete code",
                      "features": FEATURE_COLUMNS},
        )
        data_artifact.add_file(str(data_path))
        run.log_artifact(data_artifact)

        model_artifact = wandb.Artifact(
            f"athlete-medal-{kind}-{run.id}", type="model",
            metadata={"metrics": public_metrics, "features": FEATURE_COLUMNS,
                      "python": sys.version.split()[0]},
        )
        model_artifact.add_file(str(model_path))
        run.log_artifact(model_artifact)
        print(f"W&B run: {run.url}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wandb", action="store_true", help="log runs and artifacts to W&B")
    parser.add_argument("--rf-config", type=Path, default=None,
                        help="JSON file with the best RF sweep parameters")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "artifacts" / "step2")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    table = build_training_table()
    data_path = args.output_dir / "training_dataset.csv"
    table.to_csv(data_path, index=False)
    train_idx, test_idx = grouped_holdout_indices(table)
    train = table.iloc[train_idx].reset_index(drop=True)
    test = table.iloc[test_idx].reset_index(drop=True)
    x_train, y_train = train[FEATURE_COLUMNS], train["won_medal"].to_numpy()
    x_test, y_test = test[FEATURE_COLUMNS], test["won_medal"].to_numpy()
    groups_train = train["group_id"].to_numpy()

    rf_params = {}
    if args.rf_config is not None:
        rf_params = json.loads(args.rf_config.read_text(encoding="utf-8"))
    candidates = [("logistic", {}), ("random_forest", rf_params)]
    results = []
    for kind, params in candidates:
        cv_scores = grouped_cv_average_precision(
            kind, x_train, y_train, groups_train, params=params, n_splits=5
        )
        oof_probabilities = grouped_oof_probabilities(
            kind, x_train, y_train, groups_train, params=params, n_splits=5
        )
        threshold, cv_f1 = best_f1_threshold(y_train, oof_probabilities)
        model = make_model(kind, params)
        model.fit(x_train[FEATURE_COLUMNS], y_train)
        metrics = evaluate(model, x_test, y_test, threshold=threshold)
        metrics["cv_ap_mean"] = float(np.mean(cv_scores))
        metrics["cv_ap_std"] = float(np.std(cv_scores))
        metrics["cv_f1_at_threshold"] = cv_f1

        imp_result = permutation_importance(
            model, x_test[FEATURE_COLUMNS], y_test,
            scoring="average_precision", n_repeats=5, random_state=42, n_jobs=1,
        )
        importances = pd.DataFrame({
            "feature": FEATURE_COLUMNS,
            "importance_mean": imp_result.importances_mean,
            "importance_std": imp_result.importances_std,
        }).sort_values("importance_mean", ascending=False)
        model_path = args.output_dir / f"{kind}.joblib"
        bundle = {
            "pipeline": model,
            "feature_columns": FEATURE_COLUMNS,
            "target": "is_medallist == True, unique athlete code",
            "threshold": threshold,
            "metrics": {k: v for k, v in metrics.items()
                        if k not in {"confusion_matrix", "probabilities", "predictions"}},
            "seed": 42,
            "model_kind": kind,
        }
        joblib.dump(bundle, model_path)
        importances.to_csv(args.output_dir / f"{kind}_importance.csv", index=False)
        results.append((kind, params, model, metrics, model_path, importances))
        print(json.dumps({"model": kind, "params": params,
                          **{k: v for k, v in metrics.items()
                             if k not in {"confusion_matrix", "confusion_matrix_at_0_5",
                                          "probabilities", "predictions"}},
                          "confusion_matrix": metrics["confusion_matrix"],
                          "confusion_matrix_at_0_5": metrics["confusion_matrix_at_0_5"]},
                         indent=2))
        if args.wandb:
            _log_run(kind, params, metrics, y_test, model_path, data_path, importances)

    # Select by training-only grouped CV AP; the test fold does not choose the model.
    selected = max(results, key=lambda item: item[3]["cv_ap_mean"])
    kind, _, model, metrics, model_path, importances = selected
    bundle = joblib.load(model_path)
    best_path = args.output_dir / "production_model.joblib"
    joblib.dump(bundle, best_path)
    summary = {
        "selected_model": kind,
        "selected_by": "mean grouped CV average precision on training partition",
        "test_metrics": {k: v for k, v in metrics.items()
                         if k not in {"confusion_matrix", "confusion_matrix_at_0_5",
                                      "probabilities", "predictions"}},
        "confusion_matrix": metrics["confusion_matrix"],
        "confusion_matrix_at_0_5": metrics["confusion_matrix_at_0_5"],
        "bundle": str(best_path),
    }
    (args.output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    print(f"Selected {kind}; bundle written to {best_path}")


if __name__ == "__main__":
    main()
