
import pandas as pd
import numpy as np

# Load original dataset
file_path = "data/raw/Online Retail.xlsx"
df = pd.read_excel(file_path)

print("\n========== DAY 2: EXPLORATORY DATA ANALYSIS ==========")

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 2. Basic information
print("\n2. DATASET INFORMATION")
print(df.info())

# 3. Missing values
print("\n3. MISSING VALUES")
print(df.isnull().sum())

# 4. Duplicate records
print("\n4. DUPLICATE RECORDS")
print("Total Duplicates:", df.duplicated().sum())

# 5. Unique customers and products
print("\n5. UNIQUE VALUES")
print("Unique Customers:", df["CustomerID"].nunique())
print("Unique Products:", df["StockCode"].nunique())
print("Unique Countries:", df["Country"].nunique())
print("Unique Invoices:", df["InvoiceNo"].nunique())

# 6. Cancelled invoices
print("\n6. CANCELLED INVOICES")
cancelled = df[
    df["InvoiceNo"].astype(str).str.startswith("C")
]
print("Cancelled Invoice Rows:", len(cancelled))

# 7. Negative quantities
print("\n7. NEGATIVE QUANTITIES")
print("Negative Quantity Rows:", (df["Quantity"] < 0).sum())

# 8. Non-positive prices
print("\n8. NON-POSITIVE PRICES")
print("Zero or Negative Price Rows:", (df["UnitPrice"] <= 0).sum())

# 9. Date range
print("\n9. TRANSACTION DATE RANGE")
print("First Date:", df["InvoiceDate"].min())
print("Last Date:", df["InvoiceDate"].max())

# 10. Revenue overview
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

valid_sales = df[
    (~df["InvoiceNo"].astype(str).str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

print("\n10. INITIAL REVENUE ANALYSIS")
print("Total Revenue:", round(valid_sales["Revenue"].sum(), 2))
print("Total Sales Rows:", len(valid_sales))

print("\n========== EDA COMPLETED SUCCESSFULLY ==========")
