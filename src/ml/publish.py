from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import joblib
import wandb


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bundle", type=Path,
                        default=Path("artifacts/step2/production_model.joblib"))
    parser.add_argument("--collection", default="paris2024-athlete-medal")
    parser.add_argument("--alias", default="production", choices=["candidate", "production"])
    parser.add_argument(
        "--project-alias", action="store_true",
        help="assign the alias in the W&B project instead of linking to Registry",
    )
    args = parser.parse_args()
    if not args.bundle.is_file():
        raise FileNotFoundError(args.bundle)
    bundle = joblib.load(args.bundle)
    project = os.getenv("WANDB_PROJECT", "paris2024-ml")
    entity = os.getenv("WANDB_ENTITY") or None
    metadata = {
        "model_kind": bundle["model_kind"],
        "feature_columns": bundle["feature_columns"],
        "target": bundle["target"],
        "metrics": bundle["metrics"],
        "seed": bundle["seed"],
        "python": sys.version.split()[0],
        "scikit_learn": __import__("sklearn").__version__,
    }
    if args.project_alias:
        metadata["registry_fallback"] = "W&B Registry requires Enterprise plan"
    else:
        metadata["bundle_sha_note"] = "Use artifact digest shown by W&B as the authoritative checksum."
    job_type = "project-model-publish" if args.project_alias else "registry-publish"
    with wandb.init(entity=entity, project=project, job_type=job_type) as run:
        artifact = wandb.Artifact(
            "paris2024-athlete-medal-model", type="model", metadata=metadata
        )
        artifact.add_file(str(args.bundle))
        if args.project_alias:
            logged = run.log_artifact(artifact, aliases=[args.alias])
            logged.wait()
            print(f"Published project artifact {logged.name}:{args.alias}")
            return

        logged = run.log_artifact(artifact)
        run.link_artifact(
            logged,
            target_path=f"wandb-registry-model/{args.collection}",
            aliases=[args.alias],
        )
        print(f"Linked {args.bundle} to {args.collection}:{args.alias}")


if __name__ == "__main__":
    main()
