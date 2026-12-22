# Step 2 ML data and execution notes

Profile and local execution date: 2026-12-21. The CSVs are the repository's Paris 2024
snapshot. The classifier describes medal status within this completed Games snapshot; it
does not estimate performance at a future Olympics.

## Target and dataset findings

- `athletes.csv` has 11,113 rows and 36 columns. Athlete `code` is unique; there are 206
  NOCs and 45 primary sports.
- `medallists.csv` has 2,315 rows: 2,268 with `is_medallist=True` and 47 false rows.
- There are 2,013 distinct athlete codes on true rows. The false rows contain 41 codes
  that occur only on false rows and six codes also present on true rows. All target codes
  join to `athletes.code`.
- `won_medal` is one per-athlete binary label derived only from unique codes on true
  rows. Membership in any `medallists.csv` row would produce 2,054 positives and wrongly
  add 41 false-only codes.
- The population includes all 11,113 athletes, including 189 alternates, as requested.
- Inputs are age at 2024-07-26, cleaned height, gender, Step 1 primary sport, and IOC
  country code. Weight is excluded: 10,792 raw zeros and 5 raw nulls. Height has 6,032
  raw zeros and 3 raw nulls; Step 1 converts zeros to missing.
- Holdout groups are NOC + primary sport, keeping each group on one side of the split.
  This guards against sharing team groups between train and test; it cannot establish
  performance on future Games.

## Confirmed choices

The user confirmed the plan defaults:

| Decision | Applied value |
|---|---|
| M1 task | Retrospective classification of `is_medallist=True` in the Paris 2024 snapshot. |
| M2 population | All 11,113 rows, including alternates. |
| M3 W&B | Project `paris2024-ml`, using entity `imad1404-esi`; private visibility was requested but not independently exposed by the SDK. |
| M4 handoff | User accepted project artifact alias `paris2024-athlete-medal-model:production` instead of an organization Registry collection. |
| M5 sweep | Eight trials, five grouped folds per trial. |
| M6 Python | Workspace Python 3.14.10. |

No API key or entity credential is stored in the repository. Login was verified for
entity `imad1404-esi`; the account's W&B username is `imad1404`. The user-provided
organization slug `imad1404-esi-org` exists.

## Environment and verification

The local `.venv` uses Python 3.14.10 and the exact versions below. The regenerated
`requirements.lock.txt` records the complete `pip freeze` environment.

| Package | Version |
|---|---:|
| Python | 3.14.10 |
| pandas | 3.1.2 |
| NumPy | 2.5.5 |
| scikit-learn | 1.10.0 |
| W&B | 0.32.0 |
| joblib | 1.6.0 |
| pytest | 9.2.0 |

Completed local checks:

- Step 1 `scripts/check_data.py` passed.
- `scripts/check_ml_data.py` passed: 11,113 unique athlete rows, 2,013 positives, and
  41 false-only codes.
- `scripts/profile_ml_data.py` ran and printed the source inventory and model counts.
- The full project suite passed earlier (`83 passed`), before the training-only threshold
  update. The updated offline training and W&B tracked comparison both completed; the
  full suite was not rerun after that change.
- The original eight-trial W&B sweep is
  [`7xfqkuz6`](https://forge.coreweave.com/wandb/imad1404-esi/paris2024-ml/sweeps/7xfqkuz6).
  Its best run was [`25uwv3yh`](https://forge.coreweave.com/wandb/imad1404-esi/paris2024-ml/runs/25uwv3yh).
- Updated tracked comparison uploaded model/dataset artifacts, curve tables, confusion
  matrices, and permutation importance. Logistic run:
  [`ibjlebee`](https://forge.coreweave.com/wandb/imad1404-esi/paris2024-ml/runs/ibjlebee);
  RF run:
  [`oonlhish`](https://forge.coreweave.com/wandb/imad1404-esi/paris2024-ml/runs/oonlhish).
- Registry publishing is unavailable on the organization's current plan. The
  organization `imad1404-esi-org` is valid,
  but its registry list is empty. Creating a restricted standard Model Registry failed
  with the W&B API error “an enterprise plan is required for this feature.” No Registry
  collection or Registry alias was created. As the approved fallback, the selected model
  was uploaded to the project-level artifact collection `paris2024-athlete-medal-model`
  and assigned the `production` alias. The W&B API confirmed that alias resolves to v0.
  The user accepted this project-level alias instead of an organization Registry entry
  and asked to continue without Registry; no Enterprise upgrade is needed for this handoff.
  Step 2 is complete under this accepted scope adjustment; the artifact is not described
  as a Registry version.

## Local model results

Both models share the fixed grouped split. The training partition uses five-fold grouped
out-of-fold probabilities to choose the F1 threshold; the holdout is not used to set the
threshold. The holdout positive prevalence is 0.1810. The holdout was inspected earlier
during model diagnostics, so the updated holdout figures below are descriptive and are
not a fresh blinded estimate. Model selection is based on mean grouped-CV AP in training.

| Model | Grouped CV AP mean ± std | OOF-selected threshold | Holdout AP | ROC-AUC | Precision at selected threshold | Recall at selected threshold | F1 at selected threshold | CV OOF F1 at selected threshold | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Logistic regression | 0.2426 ± 0.0247 | 0.3387 | 0.2706 | 0.6139 | 0.2266 | 0.7072 | 0.3432 | 0.3628 | 0.2111 |
| Random forest | **0.2898 ± 0.0132** | 0.1495 | 0.2493 | 0.5681 | 0.1997 | 0.3648 | 0.2581 | 0.3589 | 0.1451 |

The selected Random Forest configuration is `n_estimators=500`, `max_depth=8`,
`min_samples_leaf=2`, `max_features=0.6`, and no class weighting. Its mean grouped-CV AP
increased from 0.2707 to 0.2898 compared with the earlier weighted configuration; holdout
AP rose from 0.2166 to 0.2493. The holdout AP is still only 1.38 times the prevalence
baseline of 0.1810. A local ExtraTrees comparison scored 0.2906 ± 0.0279 grouped-CV AP,
which is effectively tied with the RF within fold variation; it did not give a meaningful
validated improvement. Blending logistic and forest OOF probabilities also did not beat
the forest alone.

The training-only threshold improves the RF's holdout recall from 0.0273 at 0.5 to
0.3648 at 0.1495, and its F1 from 0.0518 to 0.2581. The reported training OOF F1 is
optimistic because that same OOF set selected the threshold. Precision at the selected threshold
is 0.1997. Logistic regression remains better on this already-inspected holdout for AP,
ROC-AUC, recall and F1; this does not change the predeclared selection based on grouped
CV AP, but it shows that the model comparison is unstable and the selected model is not
strong enough for dependable medal predictions.

At threshold 0.5, the RF confusion matrix is `[[1812, 11], [392, 11]]` and accuracy is
0.8190, exactly the all-negative baseline at this prevalence. At the training-selected
threshold 0.1495, the RF confusion matrix is `[[1234, 589], [256, 147]]`. Accuracy at
that operating point is 0.6204. Accuracy is not a useful headline metric here: it changes
substantially with the threshold and hides the low ranking performance.

| Updated sweep trial | Run ID | CV AP mean ± std |
|---:|---|---:|
| 1 | `gsp20phb` | 0.24184 ± 0.02381 |
| 2 | `ww97i7rm` | 0.28945 ± 0.01254 |
| 3 | `44x0oz3i` | 0.23780 ± 0.02034 |
| 4 | `5qvq6mef` | 0.23984 ± 0.01952 |
| 5 | `fbj6e772` | 0.26990 ± 0.01789 |
| 6 | `nujs2u9e` | 0.25980 ± 0.03104 |
| 7 | `gza03eb5` | 0.26756 ± 0.01735 |
| 8 | `25uwv3yh` | 0.28979 ± 0.01323 |

Updated RF permutation importance (mean change in holdout AP, five repeats):

| Feature | Mean importance | Std. dev. |
|---|---:|---:|
| `country_code` | 0.05936 | 0.00393 |
| `sport` | 0.01761 | 0.00792 |
| `age` | 0.00072 | 0.00355 |
| `gender` | -0.00045 | 0.00202 |
| `height` | -0.00081 | 0.00894 |

The refreshed artifact is
[`paris2024-athlete-medal-model:production`](https://forge.coreweave.com/wandb/imad1404-esi/paris2024-ml/artifacts/model/paris2024-athlete-medal-model/v1)
(v1, digest `ae6f58f42b43e4a7508c9644a0473cdb`). The API confirmed that the project-level
`production` alias resolves to v1. The publish run is
[`je1f0isq`](https://forge.coreweave.com/wandb/imad1404-esi/paris2024-ml/runs/je1f0isq).
The bundle stores threshold `0.1495482638`; predictions intended for an F1-oriented use
should apply that threshold. Probability values remain uncalibrated and should not be
presented as calibrated medal chances.

These are associations with this fitted model, not causal effects. The current snapshot
contains only Paris 2024 participants and outcomes, so these findings do not validate
future-Games predictions.

## Research and recommendations

No model or target changes were made from this research.

- **Keep the current retrospective label and wording.** The current dataset covers one
  completed Games. Olympic forecasting research that makes future-Games claims uses
  data from earlier Games and evaluates a later Games out of sample; examples include
  [Bernard and Busse's country medal-total forecasts](https://faculty.tuck.dartmouth.edu/images/uploads/faculty/andrew-bernard/olymp60restat_finaljournalversion.pdf)
  and a [multi-Games machine-learning forecast of national medal totals](https://www.sciencedirect.com/science/article/abs/pii/S0040162521007459).
  Those studies use a different country-total target, so they do not validate this
  athlete-level classifier.
- **Keep group separation, and do not treat it as temporal validation.**
  `StratifiedGroupKFold` keeps a group out of both train and validation while trying to
  preserve class proportions; it evaluates transfer to unseen groups, not later Olympic
  Games ([scikit-learn reference](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html)).
- **Treat the model comparison as uncertain.** The updated RF has grouped CV AP 0.2898
  and descriptive holdout AP 0.2493; logistic regression's holdout AP is 0.2706. This
  holdout was already inspected during earlier diagnostics. Before a future deployment
  decision, compare candidates with repeated or nested group-aware validation, then use
  a fresh untouched evaluation set.
- **Do not display these scores as calibrated chances.** If probability calibration is
  later needed, fit the calibrator using group-aware out-of-fold training predictions
  and evaluate it on a separate holdout. Scikit-learn cautions that data for fitting the
  classifier and calibrator should be disjoint and recommends calibration curves for
  reliability checks ([calibration guide](https://scikit-learn.org/stable/modules/calibration.html)).

## Commands

Run from the repository root with the pinned environment:

```bash
python scripts/check_data.py
python scripts/check_ml_data.py
python scripts/profile_ml_data.py
python -m pytest -q
python -m src.ml.train
```

After configuring W&B locally, set `WANDB_ENTITY`, authenticate with `wandb login`, and
run the sweep and final tracked training commands from `Agent/step2.md`. The project
fallback is reproducible with `python -m src.ml.publish --project-alias --alias
production`. Run `python -m src.ml.publish --alias production` to link to Registry once
the organization's W&B plan supports Registry creation.

## Step 3 implementation status (2026-12-22)

Implemented locally per `Agent/step03.md` (which overrides the stale Step 3 items in
`Agent/PLAN.md`: no weight input, no "confidence"/"medal likely" wording, no default
raw per-query W&B logging, project alias instead of Registry, no assumed public
deployment). User decisions S1–S5 recorded 2026-12-22: **S1** Hugging Face Spaces
(prepared, not published), **S2** private, **S3** aggregate-only monitoring approved
in principle, **S4** aggregates-only retention, **S5** the user configures any
`WANDB_API_KEY` in their own host/local secret manager — nothing was requested or
stored in the repo.

Phase A findings (verified, not assumed):

- No local bundle existed in this workspace (`artifacts/step2/` absent) and no `.venv`
  was present. A pinned venv was created from `requirements.lock.txt`; Step 3 checks
  ran on Python 3.13.9 with the lock's package versions (Step 2 training used
  Python 3.14.10; use the pinned environment to load the joblib bundle).
- The workspace's pre-existing logged-in W&B account (`yine2801`) was denied access to
  `imad1404-esi/paris2024-ml/paris2024-athlete-medal-model:production`. Later on
  2026-12-22 the user provided that project's owner's API key via a local key file
  outside the repo (read in-process only, never printed or committed, deleted after
  use; S5 still applies to any hosted deployment). With it,
  `src/ml/model_loader.py` authenticated as `imad1404`, downloaded the artifact,
  and verified the Checkpoint A contract exactly: digest
  `ae6f58f42b43e4a7508c9644a0473cdb` (expected v1), features
  `['age', 'height', 'gender', 'sport', 'country_code']`, threshold
  `0.1495482637765001` (recorded as `0.1495482638`), kind `random_forest`, target
  `is_medallist == True, unique athlete code`. It was not retrained or substituted
  (`Agent/step03.md` s.0.2/s.4.5). The validated bundle was copied to the gitignored
  `artifacts/step2/production_model.joblib` and loads locally with no W&B
  credentials; resolution order remains local bundle first
  (`PARIS2024_MODEL_PATH`, else that path), then the W&B project alias, with the
  loaded source/digest shown in Tab 5.
- Training ranges measured from `build_training_table()`: age 11–69 (0 missing),
  height 140–222 with 6,035 missing. UI/service bounds widen these to age 10–75 and
  height 130–230 cm; out-of-range values are rejected, never clipped. Blank
  age/height is passed as NaN to the fitted imputer (never 0); explicit `0` height
  is rejected with that explanation.
- Monitoring (`src/ml/monitoring.py`): off by default
  (`ENABLE_INFERENCE_MONITORING` unset/false). When enabled it records only UTC
  day bucket, total/success/failure counts, predicted-class counts and mean/max
  latency; `record()` has no parameter that can carry a profile or a score, and
  `flush_to_wandb()` logs one aggregate summary (job type
  `inference-monitoring`) and swallows W&B errors. No dashboard was configured or
  verified, and nothing was uploaded during Step 3 implementation.
- Deployment: **live on Render** (2026-12-22) at
  `https://olympic-games-2024-visualization.onrender.com`, Docker branch `deploy`
  on fork `yassta02/olympic-games-2024-visualization`. Hugging Face was tried first
  and abandoned with evidence: the builder ignored `python_version: "3.13"` and
  used Python 3.10 (`numpy==2.5.5` requires ≥3.12), Docker SDK conflicted with the
  ZeroGPU hardware, CPU downgrade required PRO, and free Gradio Spaces became
  subscription-only after the one free space was deleted. The user approved Render
  as the host; W&B env vars are configured in the Render dashboard only (never in
  git), the app binds `$PORT`, and live smoke verified root HTTP 200 plus a Tab 5
  classification from the real pipeline with source
  `paris2024-athlete-medal-model:production (digest ae6f58f4…)`. Free-instance
  sleep-on-idle applies.

Verification: `scripts/check_data.py` and `scripts/check_ml_data.py` pass;
`python -m pytest -q -W error::DeprecationWarning` passes with **134 tests**
(83 pre-existing + 51 new `tests/test_ml_inference.py`; the earlier "full suite not
rerun after threshold update" caveat above is now superseded for this codebase
state). A live smoke test via the Gradio queue API confirmed: app starts with no
W&B credentials, Tab 5 shows a clear unavailable state with no bundle, a
fixture-bundle profile (kept outside the repo, deleted after) is scored through the
real UI path with the stored threshold and uncalibrated-score wording, and an
invalid profile yields a friendly validation message. After the production
artifact was verified above, the same live smoke was rerun against the real local
bundle with no W&B credentials in the app environment: a valid profile was scored
by the saved pipeline with correct source/threshold/wording, a missing-gender
profile produced the friendly validation message, and the full 134-test suite
still passed.
