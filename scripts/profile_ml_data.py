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
