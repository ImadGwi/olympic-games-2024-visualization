# scripts/profile_data.py
"""Generic profiler: python scripts/profile_data.py  -> prints a data profile for every CSV in ./data and writes docs/data_profile.txt"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
OUT = Path(__file__).resolve().parents[1] / "docs"; OUT.mkdir(exist_ok=True)
lines = []
for p in sorted(DATA.glob("*.csv")):
    df = pd.read_csv(p, low_memory=False)
    lines += ["=" * 90, f"{p.name}  shape={df.shape}  duplicated_rows={df.duplicated().sum()}"]
    prof = pd.DataFrame({"dtype": df.dtypes.astype(str), "nulls": df.isna().sum(), "zeros": (df.select_dtypes("number") == 0).sum(),
                         "nunique": df.nunique(), "example": df.iloc[0].astype(str).str[:50]})
    lines.append(prof.to_string())
    for c in df.columns:                                   # show the values of every small categorical column
        if df[c].nunique() <= 8:
            lines.append(f"  values[{c}] = {df[c].value_counts(dropna=False).to_dict()}")
text = "\n".join(lines)
print(text)
(OUT / "data_profile.txt").write_text(text, encoding="utf-8")
