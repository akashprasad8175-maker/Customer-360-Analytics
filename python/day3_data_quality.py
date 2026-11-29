
import pandas as pd

# Load original dataset
df = pd.read_excel("data/raw/Online Retail.xlsx")

print("\n========== DAY 3: DATA QUALITY INVESTIGATION ==========")

# Create investigation flags
df["Is_Cancelled"] = (
    df["InvoiceNo"].astype(str).str.startswith("C")
)

df["Is_Return"] = df["Quantity"] < 0
df["Is_Invalid_Price"] = df["UnitPrice"] <= 0

# 1. Duplicate analysis
print("\n1. DUPLICATE ANALYSIS")

print("Exact duplicate rows:",
      df.duplicated().sum())

print("All rows involved in duplicates:",
      df.duplicated(keep=False).sum())

print("\nSample duplicate records:")
print(
    df[df.duplicated(keep=False)]
    .sort_values(["InvoiceNo", "StockCode"])
    .head(10)
)

# 2. Missing values
print("\n2. MISSING VALUE ANALYSIS")

print("Missing CustomerID:",
      df["CustomerID"].isnull().sum())

print("Missing Description:",
      df["Description"].isnull().sum())

# 3. Cancelled invoices
print("\n3. CANCELLATION ANALYSIS")

print("Cancelled rows:",
      df["Is_Cancelled"].sum())

# 4. Returns
print("\n4. RETURN ANALYSIS")

print("Negative quantity rows:",
      df["Is_Return"].sum())

# 5. Invalid prices
print("\n5. PRICE ANALYSIS")

print("Zero or negative price rows:",
      df["Is_Invalid_Price"].sum())

# 6. Overlapping data quality issues
print("\n6. OVERLAPPING ISSUES")

print("Cancelled AND negative quantity:",
      (df["Is_Cancelled"] & df["Is_Return"]).sum())

print("Negative quantity without cancellation:",
      ((~df["Is_Cancelled"]) & df["Is_Return"]).sum())

print("Missing CustomerID in completed invoices:",
      ((~df["Is_Cancelled"]) &
       df["CustomerID"].isnull()).sum())

print("Invalid prices in completed invoices:",
      ((~df["Is_Cancelled"]) &
       df["Is_Invalid_Price"]).sum())

print("\n========== INVESTIGATION COMPLETED ==========")



print("\n========== DUPLICATE INVESTIGATION ==========")

# Extract exact duplicate records
duplicates = df[
    df.duplicated(keep=False)
].copy()

# Display complete duplicate records
print("\nFirst 20 duplicate records:")

print(
    duplicates.sort_values(
        ["InvoiceNo", "StockCode", "InvoiceDate"]
    ).head(20).to_string(index=False)
)

# Count duplicate groups
duplicate_groups = (
    df.groupby(list(df.columns[:8]), dropna=False)
    .size()
    .reset_index(name="Occurrences")
)

duplicate_groups = duplicate_groups[
    duplicate_groups["Occurrences"] > 1
]

print("\nDuplicate groups:", len(duplicate_groups))

print("\nTop 10 repeated transaction groups:")

print(
    duplicate_groups.sort_values(
        "Occurrences", ascending=False
    ).head(10).to_string(index=False)
)

print("\n========== DUPLICATE INVESTIGATION COMPLETED ==========")
