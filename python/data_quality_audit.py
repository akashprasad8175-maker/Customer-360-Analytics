
import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_transactions.csv",
    low_memory=False,
    dtype={"InvoiceNo": str}
)

print("\n========== DATA QUALITY AUDIT ==========")

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Missing Values:")
print(df.isnull().sum())

print("\n3. Duplicate Rows:")
print(df.duplicated().sum())

print("\n4. Invalid Quantity:")
print((df["Quantity"] <= 0).sum())

print("\n5. Invalid Unit Price:")
print((df["UnitPrice"] <= 0).sum())

print("\n6. Revenue Validation:")
print("Total Revenue:", round(df["Revenue"].sum(), 2))

print("\n7. Date Range:")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
print("Start:", df["InvoiceDate"].min())
print("End:", df["InvoiceDate"].max())

print("\n========== AUDIT COMPLETED ==========")
