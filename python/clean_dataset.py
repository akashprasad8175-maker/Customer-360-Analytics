
import pandas as pd
import os

print("\n========== DAY 3: DATA CLEANING ==========")

# 1. Load original dataset
df = pd.read_excel("data/raw/Online Retail.xlsx")

original_rows = len(df)

print("\nOriginal rows:", original_rows)

# 2. Remove exact duplicate records
df = df.drop_duplicates(
    subset=[
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "CustomerID",
        "Country"
    ],
    keep="first"
).copy()

print("Rows after duplicate removal:", len(df))
print("Duplicate rows removed:", original_rows - len(df))

# 3. Identify cancelled invoices
is_cancelled = (
    df["InvoiceNo"].astype(str).str.startswith("C")
)

cancelled = df[is_cancelled].copy()

# 4. Identify non-cancelled returns
returns = df[
    (~is_cancelled) & (df["Quantity"] < 0)
].copy()

# 5. Identify non-cancelled invalid prices
invalid_prices = df[
    (~is_cancelled) & (df["UnitPrice"] <= 0)
].copy()

# 6. Create completed sales dataset
sales = df[
    (~is_cancelled) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# 7. Calculate revenue
sales["Revenue"] = (
    sales["Quantity"] * sales["UnitPrice"]
)

# 8. Create processed folder
os.makedirs("data/processed", exist_ok=True)

# 9. Save separate datasets
sales.to_csv(
    "data/processed/cleaned_transactions.csv",
    index=False
)

cancelled.to_csv(
    "data/processed/cancelled_transactions.csv",
    index=False
)

returns.to_csv(
    "data/processed/return_transactions.csv",
    index=False
)

invalid_prices.to_csv(
    "data/processed/invalid_price_transactions.csv",
    index=False
)

# 10. Final validation
print("\n========== CLEANING SUMMARY ==========")

print("Original rows:", original_rows)
print("Cleaned unique rows:", len(df))
print("Duplicate rows removed:", original_rows - len(df))

print("\nCompleted sales rows:", len(sales))
print("Cancelled transaction rows:", len(cancelled))
print("Return transaction rows:", len(returns))
print("Invalid price rows:", len(invalid_prices))

print("\nMissing CustomerID in sales:", 
      sales["CustomerID"].isnull().sum())

print("\nTotal cleaned sales revenue:",
      round(sales["Revenue"].sum(), 2))

print("\nRemaining duplicate rows:",
      sales.duplicated(subset=[
          "InvoiceNo",
          "StockCode",
          "Description",
          "Quantity",
          "InvoiceDate",
          "UnitPrice",
          "CustomerID",
          "Country"
      ]).sum())

print("\nAll cleaned files saved successfully!")
