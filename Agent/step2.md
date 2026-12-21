# STEP 2 — Athlete Medal Classification + W&B

> **Audience:** a coding agent implementing Step 2 in this repository.
> **Scope:** add a reproducible ML package and W&B tracking to the completed Step 1 project. Do not build Tab 5 or deploy the app; those belong to Step 3.
> **Dataset snapshot:** the CSVs currently in `data/`, profiled on 2026-12-21.
> **User decisions:** M1–M6 were confirmed on 2026-12-21; see `docs/ml_data_notes.md` for the recorded choices and execution status.

---

## 0. Rules for the agent

1. Read this file, `Agent/PLAN.md`, and `Agent/step1.md` before editing.
2. Work through phases A–F in order. Each phase ends with a checkpoint.
3. Never guess. If shapes, columns, label counts, or join coverage differ from section 7, stop and show the user the output.
4. Ask every question in section 3 before coding. Each has a default. Wait for answers where requested; otherwise use the documented default and record it in `docs/ml_data_notes.md`.
5. Do not alter the Step 1 public interfaces `get_data()` or `filter_data()`.
6. Do not use names, medal type, result, ranking, event outcome, or any post-event value as model input.
7. Do not describe this as a model for future Olympic performance. The data contains only Paris 2024 participants and outcomes, so this is a retrospective, educational classifier for this dataset.
8. No secrets in source control. W&B API keys belong in the shell environment or a local ignored file.
9. After all checkpoints pass, do the research in section 16 and report results and limitations to the user. Wait before starting Step 3.

---

## 1. Goal and definition of done

Build an athlete-level binary classifier that estimates whether an athlete is marked as a medallist in this Paris 2024 snapshot. Track baseline and advanced model runs, sweep the advanced model, log versioned data/model artifacts, and link the selected model to W&B Registry or the user-approved project alias.

### Exact problem definition

| Item | Definition |
|---|---|
| Unit | One row per row in Step 1’s cleaned `athletes` table (one row per unique athlete code). |
| Target | `won_medal = 1` if the athlete code has at least one `medallists.csv` row whose `is_medallist` value is true; otherwise 0. |
| Positive class | “Listed as a medallist in the Paris 2024 snapshot.” This is not an individual’s future medal chance. |
| Inputs | `age`, `height`, `gender`, primary `sport`, and IOC `country_code` (NOC). |
| Excluded input | `weight`: 10,792 of 11,113 entries are zero and another 5 are null. It is too incomplete. |
| Excluded input | `athlete_code`, names, `function`, medal fields, event results, team outcome, and any post-event field. |
| Split | First fold from `StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)`, grouped by `country_code + primary sport`. Keep each NOC/sport group wholly in one split to reduce team-outcome leakage. |
| Baseline | Logistic regression with class weights and a preprocessing pipeline. |
| Advanced | Random forest, with class weighting selected by a grouped-fold sweep inside the training partition. |
| Primary metric | Average precision (area under the precision-recall curve), compared with the test-set positive prevalence as the no-skill reference. |
| Other metrics | ROC-AUC, Brier score, and precision/recall/F1 at a training-only threshold selected from grouped out-of-fold predictions; also report fixed 0.5 results. |
| Explainability | Test-set permutation importance on the five raw input columns. Report it as association with this dataset’s predictions, not causal impact. |
| W&B | Log parameters, train-only grouped CV scores, holdout metrics, ROC points, confusion matrix, dataset artifact, model artifact, and a registry version with a `production` alias after review. |

### Definition-of-done table

| Deliverable | Done when |
|---|---|
| Data profile and guard | `scripts/profile_ml_data.py` documents the local schema; `scripts/check_ml_data.py` passes with 11,113 athlete rows and 2,013 positive labels. |
| Training table | `build_training_table()` yields one unique row per athlete, only the five declared predictors plus ID/target/split group, and the expected target count. |
| Evaluation | Baseline and tuned random forest use the same grouped holdout. Model selection and threshold choice use training-partition grouped validation only; the holdout was viewed in earlier diagnostics, so current results are descriptive. |
| Explainability | The selected pipeline has a CSV of permutation importance for the five raw inputs. |
| W&B tracking | Authenticated runs contain config, CV and holdout metrics, ROC curve data, confusion matrix, dataset artifact, and model artifact. |
| Sweep | A bounded W&B sweep runs eight trials by default, optimizes grouped CV average precision on training data only, and writes the best RF config. |
| Model handoff | Selected model is linked to a W&B Registry collection under alias `production`; if Registry is unavailable on the organization plan, use the project-level alias only after the user accepts that deviation and record its scope. |
| Tests | `python -m pytest -q tests/test_ml_data.py tests/test_ml_model.py` passes. |
| Handoff | Model bundle, exact features, label semantics, selected model, W&B artifact URI, and environment versions are recorded for Step 3. |

---

## 2. Important correction from the Step 1 handoff

The Step 1 handoff says to label an athlete positive if their code appears anywhere in `medallists.csv` and describes about 2,054 positive athletes. Profiling this local snapshot shows that rule is wrong:

- `medallists.csv` has 2,315 rows: 2,268 with `is_medallist = True` and 47 with `is_medallist = False`.
- There are 2,013 distinct athlete codes among true rows.
- The 47 false rows contain 41 codes that do not occur in any true row. Six codes occur in both true and false rows.
- Any-code membership would label 2,054 athletes positive, incorrectly adding those 41 false-only codes.
- Use the explicit `is_medallist` flag. Collapse true rows to unique athlete codes. Do not use plain membership across all medallists rows.

This difference is material. It changes the positive count from 2,054 to 2,013 and the positive rate from about 18.5% to **18.11%**. Record this discrepancy in `docs/ml_data_notes.md`. No Step 1 interface change is needed because `get_data()["medallists"]` already includes `is_medallist`.

---

## 3. 🙋 Questions for the user — ask before coding

The user confirmed the defaults below on 2026-12-21. They are recorded in `docs/ml_data_notes.md`; no further clarification is needed for these decisions.

| ID | 🙋 ASK USER | Default |
|---|---|---|
| M1 | Is the retrospective “marked as a medallist in the Paris 2024 snapshot” classification acceptable, with the limitation that it does not predict future Olympics? | Yes. |
| M2 | Should all 11,113 athlete rows, including 189 alternate athletes, be in the training set? | Yes, match the Step 1 athlete population; record the choice. |
| M3 | Which W&B entity and project should runs use? Is the project private or public? | Use the authenticated account’s entity, set it explicitly as `WANDB_ENTITY`, and use a private project named `paris2024-ml`. |
| M4 | May the final selected model be linked under the mutable Registry alias `production`? If the collection already has a production version, should this new model replace that pointer? | Create a new collection named `paris2024-athlete-medal` and set `production` there. Stop and ask before moving an existing alias. |
| M5 | Is an eight-trial Random Forest sweep acceptable? | Yes; keep it to 8 runs and 5 grouped folds per run. |
| M6 | Is Python 3.12 or newer available for the ML environment? | Use the active interpreter if it is 3.12+; otherwise install Python 3.12 and recreate the environment. |

Do not ask for an API key in chat. Ask the user to set `WANDB_API_KEY` locally using W&B’s login flow or a secret manager.

---

## 4. Environment and install

### Versions checked on 2026-12-21

| Package | Version to pin | Role | Verification |
|---|---:|---|---|
| Python | 3.14.10 in this workspace; require 3.12+ | Runtime | The workspace reports 3.14.10. scikit-learn 1.10.0 requires Python 3.12+. |
| pandas | 3.1.2 | Step 1 data layer and training table | Already recorded in the Step 1 lock file; PyPI’s current release page shows 3.1.2. |
| NumPy | 2.5.5 | Numerical arrays | Installed and recorded in the regenerated workspace lock. |
| scikit-learn | 1.10.0 | Models, grouped split, metrics, permutation importance | Current stable PyPI version; supports Python 3.12+. |
| wandb | 0.32.0 | Runs, sweeps, artifacts, registry | Current PyPI release on 2026-12-21. |
| joblib | 1.6.0 | Bundle serialization | Current PyPI release. |
| pytest | 9.2.0 | Tests | Current PyPI release; development only. |
| Existing Step 1 packages | Keep versions from `requirements.lock.txt` | Gradio app and data loader | Do not upgrade unrelated libraries in this step. |

**Execution status (2026-12-21):** the workspace `.venv` uses Python 3.14.10, pandas 3.1.2, NumPy 2.5.5, scikit-learn 1.10.0, W&B 0.32.0, joblib 1.6.0, and pytest 9.2.0. The exact package environment is recorded in `requirements.lock.txt`. The data guards, earlier 83-test suite, eight-trial W&B sweep, updated offline training, and updated tracked comparison completed. The full suite was not rerun after training-only threshold selection was added. W&B Registry creation is unavailable on the organization's current plan; the user accepted the verified project-level `production` alias. The refreshed model is v1 and its threshold is selected from grouped out-of-fold predictions on the training partition. The holdout was examined in earlier diagnostics, so current holdout metrics are descriptive. See `docs/ml_data_notes.md` for run links, metrics, and research recommendations.

### Setup commands

Run from the project root. If Python 3.14 is unavailable on the implementer’s computer, use Python 3.12; do not use Python 3.11 with scikit-learn 1.10.0.

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install "scikit-learn==1.10.0" "wandb==0.32.0" "joblib==1.6.0" "pytest==9.2.0"
pip freeze > requirements.lock.txt
```

Add these runtime dependencies to `requirements.txt`:

```text
scikit-learn==1.10.0
wandb==0.32.0
joblib==1.6.0
numpy==2.5.5
```

Keep `pytest==9.2.0` in the development lock/environment. Pin the exact resulting dependency set in `requirements.lock.txt` after installation. If a compatible wheel or dependency is unavailable, stop and report the package and Python version; do not silently downgrade.

### W&B authentication

The code uses `WANDB_ENTITY` and `WANDB_PROJECT` if set. W&B’s standard account lookup is used if entity is omitted.

```bash
wandb login
export WANDB_PROJECT=paris2024-ml
# Set WANDB_ENTITY to the team or username shown by the W&B account.
# Never put the API key in a committed file.
```

---

## 5. Project structure

Create these Step 2 files. Keep Step 1 files and interfaces intact.

```text
paris2024-olympics/
├── Agent/
│   ├── PLAN.md
│   ├── prompt.md
│   ├── step1.md
│   └── step2.md
├── data/                           # existing Kaggle snapshot
├── docs/
│   ├── data_notes.md               # existing Step 1 findings
│   └── ml_data_notes.md            # Step 2 profiling + assumptions
├── scripts/
│   ├── check_data.py               # existing Step 1 guard
│   ├── profile_data.py             # existing Step 1 profiler
│   ├── check_ml_data.py            # new Step 2 schema/label guard
│   └── profile_ml_data.py          # new Step 2 profiler
├── src/
│   ├── data/                       # existing Step 1 API; do not rename
│   └── ml/
│       ├── __init__.py             # empty
│       ├── dataset.py              # exact row/label construction
│       ├── modeling.py             # pipelines, grouped split, metrics
│       ├── train.py                # compare models and log W&B runs
│       ├── sweep.py                # bounded RF sweep
│       └── publish.py              # link selected bundle to Registry
├── tests/
│   ├── test_data_and_filters.py    # existing Step 1 tests
│   ├── test_figures_smoke.py       # existing Step 1 tests
│   ├── test_ml_data.py             # new data and label invariants
│   └── test_ml_model.py            # new pipeline/split/metric smoke tests
├── artifacts/                      # generated locally; gitignored
├── app.py                          # unchanged in Step 2
├── requirements.txt
└── requirements.lock.txt
```

Add these lines to `.gitignore`:

```gitignore
artifacts/
wandb/
.env
```

Do not commit an API key, private local W&B run directory, or generated model bundle. Keep `docs/ml_data_notes.md` and aggregate evaluation figures/tables; do not put athlete names or per-athlete predictions in a public W&B table.

---

## 6. Phase A — discover and guard the real data

### A1. Commands

```bash
python scripts/check_data.py
python scripts/profile_ml_data.py
python scripts/check_ml_data.py
```

The original Step 1 guard should pass first. The new profile prints the model-relevant fields and label diagnostics. Save its concise output and decisions in `docs/ml_data_notes.md`.

### A2. Per-file exploration checklist

For each listed source file, verify shape, columns, row meaning, key uniqueness, nulls, zero-as-missing values, and join coverage. For every `data/results/*.csv` file, record its shape and column names; schemas differ by sport, so do not concatenate them or use results as predictors.

1. `athletes.csv`: `code` uniqueness; `function` counts; height/weight zeros; age source; `disciplines` list parsing; countries and sports.
2. `medallists.csv`: true/false counts for `is_medallist`; unique true codes; false-only codes; join coverage to `athletes.code`; check duplicates per code.
3. `medals.csv`: medal rows and types; confirm not to use its mixed athlete/team `code` as the training label.
4. `events.csv` and `teams.csv`: dimensions, event/sport and team-roster fields; record why neither supplies a safe athlete-level predictor.
5. `nocs.csv`, `medals_total.csv`: NOC keys and country aggregate discrepancy; neither is joined into model features.
6. `coaches.csv`, `schedules.csv`, `schedules_preliminary.csv`, `venues.csv`, `technical_officials.csv`, `torch_route.csv`: profile and mark out of scope.
7. All 45 result files: list shapes/columns; confirm no result field is used as an input.
8. Confirm there are no null athlete codes and no medallist code absent from athletes.
9. Confirm Step 1’s cleaned `age` is calculated at 2024-07-26. It is not age at runtime.
10. Confirm weight is excluded and height zeros have already become missing values in `get_data()["athletes"]`.

### A3. `scripts/profile_ml_data.py`

```python
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data.load_data import get_data
from src.ml.dataset import build_training_table

DATA = ROOT / "data"


def main() -> None:
    for name in ("athletes.csv", "medallists.csv", "medals.csv", "events.csv",
                 "teams.csv", "nocs.csv", "medals_total.csv"):
        frame = pd.read_csv(DATA / name, low_memory=False)
        print(f"{name}: shape={frame.shape}; columns={frame.columns.tolist()}")
        for col in ("code", "code_athlete", "is_medallist", "height", "weight",
                    "function", "country_code", "discipline", "medal_type"):
            if col in frame:
                print(f"  {col}: nulls={int(frame[col].isna().sum())}, "
                      f"unique={int(frame[col].nunique(dropna=False))}")

    athletes = get_data()["athletes"]
    medallists = get_data()["medallists"]
    truth = medallists["is_medallist"].astype("string").str.casefold().eq("true")
    true_codes = set(pd.to_numeric(
        medallists.loc[truth, "code_athlete"], errors="raise"
    ).astype("int64"))
    false_codes = set(pd.to_numeric(
        medallists.loc[~truth, "code_athlete"], errors="raise"
    ).astype("int64"))
    table = build_training_table()

    print("RESULT CSV inventory:")
    for path in sorted((DATA / "results").glob("*.csv")):
        result = pd.read_csv(path, low_memory=False)
        print(f"  {path.name}: shape={result.shape}; columns={result.columns.tolist()}")
    print("ML summary:")
    print(f"  athletes={len(athletes)}; unique codes={athletes['code'].nunique()}")
    print(f"  medallist rows={len(medallists)}; true rows={int(truth.sum())}; "
          f"false rows={int((~truth).sum())}")
    print(f"  true unique codes={len(true_codes)}; false-only codes="
          f"{len(false_codes - true_codes)}")
    print(f"  model rows={len(table)}; positives={int(table['won_medal'].sum())}; "
          f"prevalence={table['won_medal'].mean():.6f}")
    print(f"  unique NOCs={table['country_code'].nunique()}; "
          f"primary sports={table['sport'].nunique()}")
    print(f"  height missing={int(table['height'].isna().sum())}; "
          f"weight excluded; age missing={int(table['age'].isna().sum())}")


if __name__ == "__main__":
    main()
```

### A4. `scripts/check_ml_data.py`

```python
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data.load_data import get_data
from src.ml.dataset import build_training_table

EXPECTED = {
    "athletes.csv": (11113, 36),
    "medallists.csv": (2315, 21),
    "medals.csv": (1044, 13),
    "events.csv": (329, 5),
    "teams.csv": (1698, 16),
    "nocs.csv": (224, 5),
}


def main() -> None:
    errors = []
    for name, shape in EXPECTED.items():
        path = ROOT / "data" / name
        if not path.is_file():
            errors.append(f"missing {path}")
            continue
        frame = pd.read_csv(path, low_memory=False)
        if frame.shape != shape:
            errors.append(f"{name}: expected shape {shape}, got {frame.shape}")

    data = get_data()
    athletes = data["athletes"]
    medallists = data["medallists"]
    if athletes["code"].isna().any() or not athletes["code"].is_unique:
        errors.append("athletes.code must be non-null and unique")
    if not set(medallists["code_athlete"]).issubset(set(athletes["code"])):
        errors.append("medallists.code_athlete contains codes absent from athletes.code")

    truth = medallists["is_medallist"].astype("string").str.casefold().eq("true")
    true_codes = set(pd.to_numeric(
        medallists.loc[truth, "code_athlete"], errors="raise"
    ).astype("int64"))
    false_codes = set(pd.to_numeric(
        medallists.loc[~truth, "code_athlete"], errors="raise"
    ).astype("int64"))
    if int(truth.sum()) != 2268:
        errors.append(f"expected 2268 true rows, got {int(truth.sum())}")
    if len(true_codes) != 2013:
        errors.append(f"expected 2013 unique positive codes, got {len(true_codes)}")
    if len(false_codes - true_codes) != 41:
        errors.append(f"expected 41 false-only codes, got {len(false_codes - true_codes)}")

    table = build_training_table(data=data)
    if len(table) != 11113 or not table["athlete_code"].is_unique:
        errors.append("training table must have 11113 unique athlete rows")
    if int(table["won_medal"].sum()) != 2013:
        errors.append(f"expected 2013 positives, got {int(table['won_medal'].sum())}")
    if "weight" in table.columns:
        errors.append("weight must not appear in the training table")

    if errors:
        print("ML data guard failed:")
        for error in errors:
            print(f" - {error}")
        raise SystemExit(1)
    print("ML data guard passed: 11113 rows, 2013 positives, 41 false-only codes.")


if __name__ == "__main__":
    main()
```

### A5. ✅ CHECKPOINT A

- `scripts/check_data.py` passes.
- The profiler shows the shapes and counts in section 7.
- `is_medallist` has 2,268 true rows, 47 false rows, and 2,013 distinct true athlete codes.
- If any check differs, stop. Do not train until the user confirms whether the dataset changed.

---

## 7. Data dictionary — verified local snapshot

### 7.1 Files that matter to the model

| File | Rows × columns | One row means | Key / join | Nulls and zeros relevant here |
|---|---:|---|---|---|
| `athletes.csv` | 11,113 × 36 | one athlete | `code` unique; joins to `medallists.code_athlete` | `height`: 6,032 zeros + 3 nulls; `weight`: 10,792 zeros + 5 nulls; `birth_date` no blanks in snapshot. |
| `medallists.csv` | 2,315 × 21 | one athlete medal/event entry, including non-medallist team reserve entries | `code_athlete` joins athletes, not unique; `is_medallist` is the target source | 2,268 true rows, 47 false rows; 2,013 unique true codes; false-only codes = 41. |
| `medals.csv` | 1,044 × 13 | one medal awarded; team medal counted once | `code` may be athlete or team code; not a safe athlete-label join | One `medal_code` null. Use only as a cross-check, never to label athlete rows. |
| `events.csv` | 329 × 5 | one medal event | no athlete key; `sport` / `tag` describe event | No nulls in Step 1 profile. Not a model feature source. |
| `teams.csv` | 1,698 × 16 | one team entry | `code` unique; list-valued athlete references | Team roster/outcome structure can leak results. Do not use as features. |
| `nocs.csv` | 224 × 5 | one current or historic NOC | `code` unique; maps NOC labels | 206 athlete NOCs plus 18 historic. Model uses the athlete’s IOC country code directly. |

### 7.2 Other CSVs present

| File | Rows × columns | Meaning / key / reason excluded |
|---|---:|---|
| `medals_total.csv` | 92 × 7 | one country aggregate, `country_code` unique; aggregate outcome leakage and one bronze mismatch versus `medals.csv`. |
| `coaches.csv` | 974 × 12 | one coach; not linked as a clean pre-event athlete feature. |
| `schedules.csv` | 3,895 × 16 | one scheduled session; no athlete label join. |
| `schedules_preliminary.csv` | 2,298 × 18 | preliminary schedule record; not an athlete predictor. |
| `venues.csv` | 35 × 6 | one venue, `venue` unique; no coordinates and no athlete feature. |
| `technical_officials.csv` | 1,021 × 11 | one official; not an athlete predictor. |
| `torch_route.csv` | 73 × 7 | one torch-route stop; not an athlete predictor. |

The `data/results/` directory has 45 per-sport CSVs. Each row is a result/entry row, each schema differs, and none is read by the model. The local profile reported these exact shapes:

| File | Rows × cols | File | Rows × cols | File | Rows × cols |
|---|---:|---|---:|---|---:|
| `3x3 Basketball.csv` | 136 × 19 | `Archery.csv` | 515 × 22 | `Artistic Gymnastics.csv` | 247 × 21 |
| `Artistic Swimming.csv` | 93 × 21 | `Athletics.csv` | 3,339 × 23 | `Badminton.csv` | 404 × 19 |
| `Basketball.csv` | 104 × 19 | `Beach Volleyball.csv` | 216 × 20 | `Boxing.csv` | 470 × 18 |
| `Breaking.csv` | 130 × 20 | `Canoe Slalom.csv` | 613 × 23 | `Canoe Sprint.csv` | 642 × 23 |
| `Cycling BMX Freestyle.csv` | 42 × 20 | `Cycling BMX Racing.csv` | 272 × 23 | `Cycling Mountain Bike.csv` | 72 × 22 |
| `Cycling Road.csv` | 251 × 21 | `Cycling Track.csv` | 788 × 23 | `Diving.csv` | 260 × 21 |
| `Equestrian.csv` | 564 × 22 | `Fencing.csv` | 568 × 19 | `Football.csv` | 116 × 19 |
| `Golf.csv` | 599 × 20 | `Handball.csv` | 152 × 19 | `Hockey.csv` | 152 × 19 |
| `Judo.csv` | 884 × 19 | `Marathon Swimming.csv` | 55 × 22 | `Modern Pentathlon.csv` | 540 × 22 |
| `Rhythmic Gymnastics.csv` | 198 × 20 | `Rowing.csv` | 629 × 22 | `Rugby Sevens.csv` | 136 × 19 |
| `Sailing.csv` | 2,879 × 20 | `Shooting.csv` | 781 × 22 | `Skateboarding.csv` | 120 × 20 |
| `Sport Climbing.csv` | 216 × 23 | `Surfing.csv` | 144 × 21 | `Swimming.csv` | 1,654 × 21 |
| `Table Tennis.csv` | 364 × 18 | `Taekwondo.csv` | 316 × 20 | `Tennis.csv` | 416 × 19 |
| `Trampoline Gymnastics.csv` | 52 × 21 | `Triathlon.csv` | 125 × 22 | `Volleyball.csv` | 104 × 19 |
| `Water Polo.csv` | 148 × 19 | `Weightlifting.csv` | 122 × 21 | `Wrestling.csv` | 688 × 18 |

### 7.3 Predictor dictionary

| Predictor | Source | Type and transform | Data caveat |
|---|---|---|---|
| `age` | Step 1 cleaned athletes | numeric; impute median inside the training pipeline | Age is at 2024-07-26. Do not recalculate against today. |
| `height` | Step 1 cleaned athletes | numeric; zero already converted to missing; impute median and preserve a missingness indicator | About 54% missing. Keep this caveat in model notes. |
| `gender` | Step 1 cleaned athletes | categorical one-hot | Values are Male/Female; do not merge with medal/schedule gender codes M/W/X/O. |
| `sport` | Step 1 primary discipline, first item in `sports` | categorical one-hot | 32 athletes have more than one discipline. This project retains Step 1’s first-discipline rule and reports it. |
| `country_code` | Step 1 cleaned athletes | categorical one-hot; treat as NOC, not ISO-3 | There are 206 athlete NOCs. Unknown categories are ignored by the fitted encoder. |
| `athlete_code` | Step 1 `code` | ID only; keep for uniqueness and grouping; never feed to model | Stable dataset ID, not a predictive signal. |
| `group_id` | constructed as NOC + primary sport | split group only; never feed to model | Holds athletes in one country/sport group together. |

---

## 8. Known traps confirmed by profiling

| Symptom | Cause | Fix |
|---|---|---|
| Positive count is 2,054 instead of 2,013 | Code membership in any medallists row treats 41 false-only team-reserve entries as medallists | Filter `is_medallist == True` first, then take unique `code_athlete` values. |
| Many positive records repeat | Team/event medal entries repeat per athlete and event | Build one binary label per unique athlete code; never train on raw medallists rows. |
| Country medal code does not join to athlete | `medals.csv` uses team IDs for team events | Use athlete codes from `medallists.csv` only for the athlete target. |
| Height/weight medians look like zero | Source uses zero as unknown | Step 1 already converts zero to missing. Keep imputation inside the sklearn pipeline. |
| Height dominates or weight appears meaningful | Height is missing for over half; weight is missing for about 97% | Add height missingness indicator; exclude weight entirely. |
| Test score is too optimistic for team sports | Members of one NOC/sport team were randomly split across train and test | Use grouped split by NOC + primary sport. |
| Preprocessing leaks test distribution | Imputer or encoder was fit before splitting | Put all preprocessing inside the sklearn Pipeline. |
| A test NOC causes an encoder error | NOC categories in a held-out group may be unseen | Use `OneHotEncoder(handle_unknown="ignore")`. |
| Multi-sport athlete’s target appears surprising | Step 1 assigns the first listed discipline as primary sport, while medallists can list another discipline | Keep one row per athlete and disclose the primary-sport convention; do not silently explode rows. |
| “Confidence” sounds like a calibrated probability | `predict_proba` outputs a model score; class weighting can hurt calibration | Log Brier score and calibration evidence. In Step 3 label the value “estimated medal score” unless calibration is separately tested. |
| Performance is marketed as prediction of LA 2028 | The dataset is a single completed Games snapshot | State the retrospective scope in UI/report; future performance is out of scope. |
| Dataset/weight import breaks after dependency upgrade | Current pandas/sklearn versions changed requirements | Pin and record the exact full lock; run the project tests after installing. |
| W&B job fails without an API key | Cloud calls require user authentication | Run unit tests offline first; set up W&B only for the authenticated tracking checkpoint. |
| Registry alias unexpectedly points at another model | `production` is a mutable alias on a collection | Use a new collection by default; ask before moving an existing alias. |
| Registry download fails in Step 3 | Wrong registry path or project artifact path confused with registry collection path | Record the exact entity/collection URI returned by W&B; use `wandb-registry-model/<collection>:production`. |
| Joblib file will not load under a different environment | Pickled sklearn estimators depend on compatible package versions | Save Python/sklearn versions in metadata; use the same pinned environment in Step 3. |
| Logistic regression emits deprecation warnings | scikit-learn 1.10 deprecated `C` and `liblinear` | Use `alpha` and `lbfgs`, as in the code below. |
| RandomForest sweep takes too long | Too many trees, folds, or agents | Keep 8 trials, 5 grouped folds, one RF worker per fold; do not parallelize agents by default. |

---

## 9. Phase B — build the training table

### 9.1 `src/ml/__init__.py`

This is an empty file.

### 9.2 `src/ml/dataset.py`

```python
from __future__ import annotations

import pandas as pd

from src.data.load_data import get_data

ID_COLUMN = "athlete_code"
TARGET_COLUMN = "won_medal"
GROUP_COLUMN = "group_id"
FEATURE_COLUMNS = ["age", "height", "gender", "sport", "country_code"]
NUMERIC_COLUMNS = ["age", "height"]
CATEGORICAL_COLUMNS = ["gender", "sport", "country_code"]


def build_training_table(data: dict | None = None, include_alternates: bool = True) -> pd.DataFrame:
    """Return one row per athlete and a label based only on true medallist records."""
    data = get_data() if data is None else data
    athletes = data["athletes"].copy()
    medallists = data["medallists"].copy()
    required_athlete = {"code", *FEATURE_COLUMNS, "function"}
    required_medallist = {"code_athlete", "is_medallist"}
    if not required_athlete.issubset(athletes.columns):
        raise ValueError(f"athletes missing columns: {sorted(required_athlete - set(athletes.columns))}")
    if not required_medallist.issubset(medallists.columns):
        raise ValueError(f"medallists missing columns: {sorted(required_medallist - set(medallists.columns))}")

    flag = medallists["is_medallist"].astype("string").str.casefold().eq("true")
    true_codes = set(
        pd.to_numeric(medallists.loc[flag, "code_athlete"], errors="raise")
        .dropna().astype("int64")
    )
    athlete_codes = set(pd.to_numeric(athletes["code"], errors="raise").astype("int64"))
    missing = true_codes - athlete_codes
    if missing:
        raise ValueError(f"true medallist codes absent from athletes: {sorted(missing)[:10]}")

    table = athletes[["code", *FEATURE_COLUMNS, "function"]].copy()
    table = table.rename(columns={"code": ID_COLUMN})
    table[ID_COLUMN] = pd.to_numeric(table[ID_COLUMN], errors="raise").astype("int64")
    table["age"] = pd.to_numeric(table["age"], errors="coerce").astype("float64")
    table["height"] = pd.to_numeric(table["height"], errors="coerce")
    table["height"] = table["height"].mask(table["height"].eq(0))
    table["gender"] = table["gender"].astype("string").fillna("Unknown").str.strip()
    table["sport"] = table["sport"].astype("string").fillna("Unknown").str.strip()
    table["country_code"] = table["country_code"].astype("string").fillna("Unknown").str.strip()
    table[TARGET_COLUMN] = table[ID_COLUMN].isin(true_codes).astype("int8")
    table[GROUP_COLUMN] = table["country_code"] + "::" + table["sport"]

    if not include_alternates:
        table = table.loc[table["function"].eq("Athlete")].copy()
    table = table.drop(columns="function").reset_index(drop=True)
    if table[ID_COLUMN].isna().any() or not table[ID_COLUMN].is_unique:
        raise ValueError("training table must have one non-null row per athlete code")
    if table[TARGET_COLUMN].nunique() != 2:
        raise ValueError("training target must contain both classes")
    return table[[ID_COLUMN, *FEATURE_COLUMNS, GROUP_COLUMN, TARGET_COLUMN]]
```

### 9.3 ✅ CHECKPOINT B

Run `python scripts/check_ml_data.py`. It must report 11,113 rows, 2,013 positives, and 41 false-only codes. Inspect at least five false-only athletes and verify they remain negative. Do not change the label to match the approximate 2,054 count in the Step 1 handoff.

---

## 10. Phase C — pipelines, grouped split, metrics, and explanation

### 10.1 `src/ml/modeling.py`

```python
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
```

### 10.2 Validation and threshold

- Use the exact same grouped train/test indices for both model families.
- Hyperparameter selection uses only grouped cross-validation within the training partition.
- Evaluate both final models on the same fixed grouped holdout, and record any earlier inspection of the holdout.
- Report the average precision baseline equal to test prevalence. Do not claim the model is useful merely because ROC-AUC exceeds 0.5.
- Select the F1 operating threshold from grouped out-of-fold probabilities on the training partition only. Report that threshold and also report fixed 0.5 metrics for comparison. Never select the threshold from the holdout.
- `predict_proba` is an uncalibrated model estimate unless calibration tests show otherwise. Include Brier score and a reliability plot/table in the W&B run. Avoid calling the value a calibrated chance.

### 10.3 Permutation importance

In `train.py` compute permutation importance on the fixed holdout after the chosen model is fit. Use raw input rows. The holdout has already been inspected during diagnostics, so treat importance as descriptive:

```python
from sklearn.inspection import permutation_importance

result = permutation_importance(
    model,
    x_test[FEATURE_COLUMNS],
    y_test,
    scoring="average_precision",
    n_repeats=5,
    random_state=42,
    n_jobs=1,
)
importance = (
    pd.DataFrame({
        "feature": FEATURE_COLUMNS,
        "importance_mean": result.importances_mean,
        "importance_std": result.importances_std,
    })
    .sort_values("importance_mean", ascending=False)
)
importance.to_csv(output_dir / "permutation_importance.csv", index=False)
```

Explain that importance is measured by the drop in holdout average precision after permuting a field. Correlated NOC/sport features can share importance; values are not causal.

### 10.4 ✅ CHECKPOINT C

Run both models on the fixed grouped split. Confirm train/test groups do not intersect, metrics are finite, both classes are in both folds, and every reported predictor is in `FEATURE_COLUMNS`. Write exact output metrics into `docs/ml_data_notes.md` only after running the real code.

---

## 11. Phase D — W&B experiment, sweep, artifacts, and registry

### 11.1 `src/ml/train.py`

```python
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
```

### 11.2 `src/ml/sweep.py`

```python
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
```

### 11.3 `src/ml/publish.py`

```python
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
```

Run commands:

```bash
python -m src.ml.train
python -m src.ml.sweep
python -m src.ml.train --rf-config artifacts/step2/best_rf_config.json --wandb
# Publish a project-level artifact alias when Registry is unavailable:
python -m src.ml.publish --project-alias --alias production
# When organization Registry access is enabled, link it to the Registry instead:
python -m src.ml.publish --alias production
```

For a fully tracked comparison, run the initial comparison with `--wandb` after setting credentials. The sweep logs its own CV runs. Do not use the test fold to pick a sweep config. Before publishing, check that `summary.json` selects by CV score and that the model artifact has the metadata and files above. Project-level alias publishing does not require Registry access. Registry linking requires an available W&B organization Registry.

### 11.4 W&B expected organization

| W&B item | Name / content |
|---|---|
| Project | `paris2024-ml` unless user specifies another |
| Comparison runs | job type `model-comparison`; one run per model |
| Sweep runs | job type `sweep`; 8 runs by default |
| Dataset artifact | `paris2024-athlete-medal-dataset`; feature/target table with athlete ID, no names |
| Model artifacts | `athlete-medal-logistic-<run-id>` and `athlete-medal-random_forest-<run-id>` |
| Registry collection | `paris2024-athlete-medal` in the Model Registry |
| Selected alias | `production` after the user’s M4 decision |
| Data logged | config, CV AP mean/std, holdout metrics, ROC and PR curves, confusion matrix, permutation importance, artifacts |

### 11.5 ✅ CHECKPOINT D

1. Run data/model tests with W&B disabled and no key.
2. Authenticate with the user’s W&B account.
3. Run one tracked baseline comparison before the sweep. Confirm the run URL and dataset/model artifacts.
4. Run the eight-trial sweep. Confirm it writes `artifacts/step2/best_rf_config.json`.
5. Run final comparison using the selected sweep config. Confirm the selected model is chosen by train-only grouped CV AP.
6. If organization Registry access is available, link the selected bundle and confirm the collection path and alias. If the W&B plan blocks Registry creation, ask whether a project-level artifact alias is acceptable; record the user's choice and use `--project-alias` when accepted.
7. Do not claim a project-level alias is an organization Registry link.

---

## 12. Phase E — tests

### 12.1 `tests/test_ml_data.py`

```python
import pandas as pd

from src.data.load_data import get_data
from src.ml.dataset import FEATURE_COLUMNS, build_training_table


def test_real_training_table_regression_counts():
    table = build_training_table()
    assert len(table) == 11113
    assert table["athlete_code"].is_unique
    assert int(table["won_medal"].sum()) == 2013
    assert int((table["won_medal"] == 0).sum()) == 9100
    assert round(float(table["won_medal"].mean()), 6) == 0.181139
    assert table["country_code"].nunique() == 206
    assert table["sport"].nunique() == 45


def test_label_uses_true_flag_not_any_medallist_code():
    data = get_data()
    medallists = data["medallists"]
    flag = medallists["is_medallist"].astype("string").str.casefold().eq("true")
    true_codes = set(pd.to_numeric(
        medallists.loc[flag, "code_athlete"], errors="raise"
    ).astype("int64"))
    false_codes = set(pd.to_numeric(
        medallists.loc[~flag, "code_athlete"], errors="raise"
    ).astype("int64"))
    false_only = false_codes - true_codes
    table = build_training_table(data=data).set_index("athlete_code")
    assert len(false_only) == 41
    assert int(table.loc[list(false_only), "won_medal"].sum()) == 0


def test_model_inputs_exclude_leaky_or_sparse_columns():
    table = build_training_table()
    assert FEATURE_COLUMNS == ["age", "height", "gender", "sport", "country_code"]
    assert "weight" not in table
    assert "medal_type" not in table
    assert "is_medallist" not in table
    assert "athlete_code" not in FEATURE_COLUMNS
    assert "group_id" not in FEATURE_COLUMNS


def test_alternate_option_is_explicit():
    all_rows = build_training_table(include_alternates=True)
    active_only = build_training_table(include_alternates=False)
    assert len(all_rows) == 11113
    assert len(active_only) == 10924
```

### 12.2 `tests/test_ml_model.py`

```python
import numpy as np
import pandas as pd

from src.ml.dataset import FEATURE_COLUMNS
from src.ml.modeling import evaluate, grouped_holdout_indices, make_model


def test_real_grouped_holdout_has_no_group_overlap():
    from src.ml.dataset import build_training_table

    table = build_training_table()
    train_idx, test_idx = grouped_holdout_indices(table)
    train_groups = set(table.iloc[train_idx]["group_id"])
    test_groups = set(table.iloc[test_idx]["group_id"])
    assert train_groups.isdisjoint(test_groups)
    assert set(table.iloc[train_idx]["won_medal"]) == {0, 1}
    assert set(table.iloc[test_idx]["won_medal"]) == {0, 1}
    assert 0.15 <= len(test_idx) / len(table) <= 0.25


def test_logistic_pipeline_fits_missing_and_unseen_values():
    x = pd.DataFrame({
        "age": [20, 24, 28, 32, 19, 35, 22, 30],
        "height": [170, np.nan, 180, 165, 190, np.nan, 174, 181],
        "gender": ["Female", "Male"] * 4,
        "sport": ["Judo", "Judo", "Swimming", "Swimming"] * 2,
        "country_code": ["FRA", "USA", "FRA", "USA"] * 2,
    })[FEATURE_COLUMNS]
    y = np.array([0, 0, 1, 0, 0, 1, 0, 1])
    model = make_model("logistic")
    model.fit(x.iloc[:6], y[:6])
    probabilities = model.predict_proba(
        pd.concat([x.iloc[6:], pd.DataFrame([{
            "age": 26, "height": np.nan, "gender": "Female", "sport": "New Sport",
            "country_code": "NEW",
        }])], ignore_index=True)[FEATURE_COLUMNS]
    )
    assert probabilities.shape == (3, 2)
    assert np.isfinite(probabilities).all()
    assert np.allclose(probabilities.sum(axis=1), 1.0)


def test_metrics_are_finite():
    x = pd.DataFrame({
        "age": [20, 24, 28, 32, 19, 35, 22, 30],
        "height": [170, np.nan, 180, 165, 190, np.nan, 174, 181],
        "gender": ["Female", "Male"] * 4,
        "sport": ["Judo", "Judo", "Swimming", "Swimming"] * 2,
        "country_code": ["FRA", "USA", "FRA", "USA"] * 2,
    })[FEATURE_COLUMNS]
    y = np.array([0, 0, 1, 0, 0, 1, 0, 1])
    model = make_model("logistic").fit(x, y)
    metrics = evaluate(model, x, y)
    for key in ("average_precision", "roc_auc", "precision_at_0_5",
                "recall_at_0_5", "f1_at_0_5", "brier_score"):
        assert np.isfinite(metrics[key])
    assert len(metrics["confusion_matrix"]) == 2
```

### 12.3 Expected data regression values

These values are verified from this local CSV snapshot and are safe to assert exactly:

| Check | Expected |
|---|---:|
| Athlete rows / unique codes | 11,113 / 11,113 |
| Athlete NOCs | 206 |
| Primary sports | 45 |
| Medallists rows | 2,315 |
| True / false medallist rows | 2,268 / 47 |
| Unique true athlete codes / positives | 2,013 |
| False-only athlete codes | 41 |
| Negative rows with alternates included | 9,100 |
| Positive prevalence | 0.181139 (rounded to 6 decimals) |
| Athlete-only rows when alternates excluded | 10,924 |
| Height zero/missing in raw CSV | 6,032 zero / 3 blank |
| Weight zero/missing in raw CSV | 10,792 zero / 5 blank |

Do not hard-code metric scores into tests. The evaluation scores are recorded from the pinned implementation in `docs/ml_data_notes.md`; regenerate them when the dataset, split, or package versions change.

Run:

```bash
python scripts/check_ml_data.py
python -m pytest -q tests/test_ml_data.py tests/test_ml_model.py
python -m src.ml.train
```

### 12.4 ✅ CHECKPOINT E

- The data guard and seven tests pass.
- Model outputs contain finite metrics and a 2×2 confusion matrix.
- The saved model bundle can be loaded in the same pinned environment.
- Record actual grouped holdout metrics, train-only CV values, selected estimator, and top five permutation importance values in `docs/ml_data_notes.md`.
- If a test fails, fix the cause and rerun all Step 1 and Step 2 tests. Do not lower a regression assertion to hide a data mismatch.

---

## 13. Phase F — manual QA and handoff notes

### Manual QA checklist

| Check | Expected result |
|---|---|
| `python scripts/check_data.py` | Step 1 data guard passes. |
| `python scripts/check_ml_data.py` | 11,113 rows, 2,013 positives, 41 false-only codes. |
| Label inspection | A code represented only by `is_medallist=False` is negative. |
| Feature list | Exactly age, height, gender, primary sport, NOC. No weight, name, ID, medal, or outcome field. |
| Split | Train and test have both classes and disjoint NOC/sport group IDs. |
| Preprocessing | Imputer and encoder fit within each model pipeline/fold. |
| Model outputs | Finite AP, ROC-AUC, precision, recall, F1, Brier; 2×2 confusion matrix. |
| Selection | Winner is chosen by grouped CV AP inside training data, never by test AP. |
| Explainability | CSV contains five raw feature rows, mean/std permutation importance, sorted descending. |
| W&B | Runs show metrics, ROC/PR curve panels, confusion matrix, dataset artifact, model artifact. |
| Sweep | 8 completed runs, best config exported, sweep optimizes CV AP. |
| Registry | Selected model is linked at the approved collection path with `production` alias. |
| Secret check | No API key in Git diff, tracked files, docs, notebooks, or command history copied into docs. |
| Step 1 preservation | `python -m pytest -q` still passes; app imports and runs as before. |

### Handoff contract to Step 3

Step 3 may import/load the bundle without changing the Step 1 data APIs:

```python
import joblib
import pandas as pd

bundle = joblib.load("production_model.joblib")
model = bundle["pipeline"]
features = pd.DataFrame([{
    "age": 26,
    "height": 178,
    "gender": "Male",
    "sport": "Judo",
    "country_code": "FRA",
}])[bundle["feature_columns"]]
score = float(model.predict_proba(features)[0, 1])
```

Step 3 must know:

- Target means `is_medallist == True` in the 2024 snapshot, collapsed by athlete code. It does not mean “future Olympic medalist”.
- The exact inputs are numeric age/height and categorical gender/sport/country_code. Weight is excluded.
- Height is imputed by the fitted pipeline; send missing height as `NaN` to use its learned median and missingness indicator.
- The return value is an uncalibrated estimate unless Step 3 performs separate calibration. Do not display it as a calibrated chance by default.
- Model bundle keys are `pipeline`, `feature_columns`, `target`, `threshold`, `metrics`, `seed`, `model_kind`.
- Python and scikit-learn versions must match the Step 2 lock used to serialize the bundle.
- Registry URI format is `<entity>/wandb-registry-model/paris2024-athlete-medal:production` unless the user chose another collection.
- Do not retrain or alter the label in Step 3. Add the prediction UI and inference monitoring separately.

---

## 14. Troubleshooting

| Error / symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: sklearn` | ML dependency not installed in active venv | Activate `.venv` and install the pinned `scikit-learn`. |
| scikit-learn refuses Python 3.11 | Version 1.10 requires Python 3.12+ | Create a Python 3.12+ venv and reinstall Step 1 + Step 2 requirements. |
| `ImportError` or ABI error for NumPy | Mixed package lock or partial install | Recreate venv; install from `requirements.txt` and pin lock in one pass. |
| `2013 positives` guard fails | Dataset revision changed or label parsing differs | Print `is_medallist` values and stop; do not switch to code membership. |
| Missing `is_medallist` column | Different/older dataset snapshot | Stop and ask user; do not infer the label from medal_type. |
| Imputer says all values missing | Wrong field or data layer did not clean types | Inspect `age`/`height` before model fit; rerun Step 1 schema guard. |
| OneHotEncoder rejects category at prediction | Encoder fitted outside the pipeline or wrong field name | Keep preprocessing in bundle pipeline and use `handle_unknown="ignore"`. |
| CV cannot stratify groups | One class or too few groups in a split | Verify groups and labels. Stop and report; do not fall back to random split silently. |
| Test metrics are unusually high | Outcome fields or team rows leaked into inputs/split | Audit the exact five columns, deduplicate athletes, and check NOC/sport group disjointness. |
| Logistic regression convergence warning | Numeric scale/preprocessing is missing or max_iter too small | Confirm the scaler is in the numeric pipeline; keep max_iter=2000 and report any warning. |
| Average precision below prevalence | Model does not beat no-skill ranking on this split | Report honestly. Do not tune against the holdout or change split after seeing score. |
| Brier score is high | Probability scores are miscalibrated | Record this; Step 3 should call it a model score or separately fit/evaluate calibration on training folds. |
| W&B prompts for login or returns 401 | Missing/invalid API key or wrong entity | Run `wandb login` and verify entity; never write the key into code. |
| W&B sweep has no best run | Agent did not finish or returned no CV metric | Inspect run logs and retry only after fixing the issue; do not fabricate a config. |
| Registry path 404 | Collection or entity path is wrong | Copy the exact registry path from W&B UI and retry after confirming permissions. |
| Existing production alias moved unexpectedly | Publishing to a collection with an existing alias | Stop; tell the user. Use the approved new collection or wait for explicit confirmation. |
| Model artifact load error in Step 3 | Different package versions or incomplete artifact | Compare Python/sklearn metadata; download the whole artifact and use pinned lock. |
| `wandb.Plotly`/plot API behavior differs | Current SDK API changed | Use current W&B docs and update curve logging; retain raw ROC/PR points as tables/artifacts. |

---

## 15. References and ideas from the project examples

These repositories are idea sources only. Do not copy code; credit inspirations in the README when used.

| Reference | What is useful for Step 2 |
|---|---|
| [Inesaini/olympics-dashboard](https://github.com/Inesaini/olympics-dashboard) | Same course assignment and global filter framing; it is a Streamlit dashboard, not an ML evaluation template. |
| [laponjade/Paris_2024_Olympic_Games_Dashboard_Challenge_V1](https://github.com/laponjade/Paris_2024_Olympic_Games_Dashboard_Challenge_V1) | Detailed athlete/sport analysis ideas; verify all features are available before the event before modeling. |
| [yasser392/Paris-2024-Olympic-Games-Dashboard](https://github.com/yasser392/Paris-2024-Olympic-Games-Dashboard) | Data cleaning and consistent age reference date; no future Games target. |
| [mishra-krishna/Olympics-2024-analysis](https://github.com/mishra-krishna/Olympics-2024-analysis) | Packaging and deployment patterns; the repo is a Streamlit dashboard and does not establish ML validity. |
| [chris-ellis-personal/2024-Paris-Olympics-Dashboard](https://github.com/chris-ellis-personal/2024-Paris-Olympics-Dashboard) | Athlete-code joins and cached photo lookup; use codes rather than names in any data join. |
| [Iman-Lebnagria/MedalMind](https://github.com/Iman-Lebnagria/MedalMind) | Gradio + W&B assignment layout. Existing Step 1 research described it as a mostly empty skeleton; do not assume it proves a model methodology. This repository could not be opened in this research pass. |
| [kartikpradyumna92/paris2024-olympics-analysis](https://github.com/kartikpradyumna92/paris2024-olympics-analysis) | EDA/statistical storytelling prompts. Do not treat exploratory relationships as causal or predictive evidence. |
| [Paris 2024 Kaggle dataset](https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games/data) | Canonical dataset listing. Kaggle returned no readable page text in this pass; the committed local CSV snapshot and Step 1 profiler were used for the schema counts above. |

### Current documentation checked on 2026-12-21

- [scikit-learn 1.10.0 on PyPI](https://pypi.org/project/scikit-learn/): current stable release and Python 3.12+ requirement.
- [W&B 0.32.0 on PyPI](https://pypi.org/project/wandb/0.32.0/): current release checked for this plan.
- [W&B Artifacts overview](https://docs.wandb.ai/models/artifacts): dataset and model files can be versioned as run inputs/outputs.
- [W&B Registry link-version guide](https://docs.wandb.ai/models/registry/link_version): Python SDK uses `run.link_artifact` and a `wandb-registry-<registry>/<collection>` target path.
- [W&B Sweeps overview](https://docs.wandb.ai/models/sweeps/): define configuration, initialize sweep, run agents; supports Bayesian, grid, and random searches.
- [StratifiedGroupKFold reference](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html): use groups to keep NOC/sport combinations out of both sides of a fold.
- [Average precision reference](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html): use precision-recall summary for imbalanced binary labels.
- [Permutation importance reference](https://scikit-learn.org/stable/modules/permutation_importance.html): model-agnostic importance based on score change under feature permutation.

The Kaggle page had no readable lines, and several GitHub URLs returned access errors during this pass. The local Step 1 notes, local CSVs, and the sources above are the evidence used here. Keep this limitation in the plan; do not claim those inaccessible pages were newly inspected.

---

## 16. Research and recommendations

Research was completed on 2026-12-21 and recorded in `docs/ml_data_notes.md`. No model
or target changes were made.

- Keep this classifier retrospective. Published Olympic forecasts that claim future
  performance use earlier Games and an out-of-sample future Games; examples include
  [Bernard and Busse's country medal-total forecasts](https://faculty.tuck.dartmouth.edu/images/uploads/faculty/andrew-bernard/olymp60restat_finaljournalversion.pdf)
  and a [multi-Games machine-learning forecast](https://www.sciencedirect.com/science/article/abs/pii/S0040162521007459).
  Their country-total target does not validate this athlete-level task.
- Keep NOC/sport grouping to reduce dependent team members across training and
  validation. `StratifiedGroupKFold` maintains non-overlapping groups while attempting
  to preserve class shares ([scikit-learn reference](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html)); it does not validate future Games.
- Report model-selection uncertainty: updated RF grouped CV AP is 0.2898 and descriptive
  holdout AP is 0.2493, while logistic regression holdout AP is 0.2706. The holdout was
  already inspected during diagnostics. Use repeated or nested group-aware validation and
  a fresh test set before a later deployment decision.
- Continue labeling scores as uncalibrated. If calibration is added, fit it from
  group-aware out-of-fold training predictions and evaluate it on separate holdout data
  ([scikit-learn calibration guide](https://scikit-learn.org/stable/modules/calibration.html)).

---

## Final instruction

Step 2 is complete under the user-approved project-alias fallback. Keep the data-label correction, exact CV/holdout metrics, selected model, top permutation-importance fields, W&B project/sweep/publish links, package versions, and test status in `docs/ml_data_notes.md`. **Wait for the user before starting Step 3.**
