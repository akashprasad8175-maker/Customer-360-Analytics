
import pandas as pd
from pathlib import Path

folder = Path("data/processed")

files = [
    "cleaned_transactions.csv",
    "cancelled_transactions.csv",
    "return_transactions.csv",
    "invalid_price_transactions.csv"
]

print("\n========== CLEANED DATA VALIDATION ==========")

for file in files:
    path = folder / file

    if path.exists():
        df = pd.read_csv(path, low_memory=False, dtype={"InvoiceNo": str})
        print(f"\nFile: {file}")
        print(f"Rows: {len(df):,}")
        print(f"Columns: {len(df.columns)}")
        print(f"File size: {path.stat().st_size / 1024:.2f} KB")
    else:
        print(f"\nMISSING FILE: {file}")

print("\nValidation completed.")
