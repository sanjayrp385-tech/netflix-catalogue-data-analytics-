from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "netflix_demo_500.csv"

df = pd.read_csv(DATA_PATH)
print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")
print("\nColumns:")
print(", ".join(df.columns))
print("\nFirst five demonstration records:")
print(df.head().to_string(index=False))
print("\nType counts in the demo file (not the original Netflix catalogue):")
print(df["type"].value_counts(dropna=False).to_string())
