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
