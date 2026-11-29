
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load original dataset
df = pd.read_excel("data/raw/Online Retail.xlsx")

# Prepare valid completed sales
valid_sales = df[
    (~df["InvoiceNo"].astype(str).str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
valid_sales["Revenue"] = (
    valid_sales["Quantity"] * valid_sales["UnitPrice"]
)

# Create output folder
os.makedirs("screenshots", exist_ok=True)

# ----------------------------------
# CHART 1: MONTHLY REVENUE
# ----------------------------------

valid_sales["Month"] = (
    valid_sales["InvoiceDate"].dt.to_period("M").astype(str)
)

monthly_revenue = (
    valid_sales.groupby("Month")["Revenue"].sum()
)

plt.figure(figsize=(12, 6))
monthly_revenue.plot(kind="line", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("screenshots/monthly_revenue.png")
plt.show()

# ----------------------------------
# CHART 2: TOP 10 COUNTRIES
# ----------------------------------

country_revenue = (
    valid_sales.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
country_revenue.plot(kind="bar")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("screenshots/top_countries.png")
plt.show()

# ----------------------------------
# CHART 3: TOP 10 PRODUCTS
# ----------------------------------

product_revenue = (
    valid_sales.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 7))
product_revenue.sort_values().plot(kind="barh")

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("screenshots/top_products.png")
plt.show()

# ----------------------------------
# CHART 4: CUSTOMER PURCHASE DISTRIBUTION
# ----------------------------------

customer_orders = (
    valid_sales.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["InvoiceNo"]
    .nunique()
)

plt.figure(figsize=(12, 6))
customer_orders.plot(kind="hist", bins=30)

plt.title("Customer Purchase Frequency Distribution")
plt.xlabel("Number of Orders")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("screenshots/customer_frequency.png")
plt.show()

print("\nAll four visualizations created successfully!")
print("\nMonthly Revenue:")
print(monthly_revenue)

print("\nTop 10 Countries:")
print(country_revenue)

print("\nTop 10 Products:")
print(product_revenue)
