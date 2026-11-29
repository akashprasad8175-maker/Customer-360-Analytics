# Customer 360 Analytics — Retail Sales & Customer Insights

## Project Overview

Customer 360 Analytics is an end-to-end Data Analytics project using retail transaction data to analyze sales performance, product trends, customer purchasing behavior and customer segmentation.

The project transforms raw retail transactions into actionable business insights using Python, SQL, PostgreSQL and Power BI.

## Business Objectives

- Analyze overall sales and revenue performance.
- Identify top-performing countries and products.
- Understand customer purchase behavior.
- Analyze repeat and one-time customers.
- Segment customers using RFM analysis.
- Identify business opportunities through data-driven recommendations.

## Tools & Technologies

- Python — data cleaning, data quality validation and exploratory analysis.
- Pandas and NumPy — data processing and analysis.
- Matplotlib and Seaborn — exploratory data visualization.
- PostgreSQL — data storage, SQL analysis and analytical views.
- Power BI — interactive dashboard development.
- Excel — data review and supporting analysis.
- GitHub — project documentation and portfolio.

## Dataset

The project uses the Online Retail transaction dataset.

The dataset contains retail transactions including:

- Invoice number
- Product code
- Product description
- Quantity
- Invoice date
- Unit price
- Customer ID
- Country

## Project Workflow

### 1. Data Exploration
- Reviewed the original dataset.
- Examined missing values, duplicates and transaction patterns.
- Conducted exploratory data analysis.

### 2. Data Cleaning
- Removed exact duplicate records.
- Identified cancelled transactions.
- Separated return transactions.
- Identified invalid pricing records.
- Standardized customer IDs.
- Validated the cleaned dataset.

### 3. SQL Analysis
Performed SQL analysis for:

- Monthly sales performance.
- Country-level revenue performance.
- Product sales performance.
- Top customer analysis.
- Customer purchasing behavior.
- Customer purchase frequency.
- RFM customer segmentation.

### 4. Customer Segmentation

Customers were analyzed using Recency, Frequency and Monetary (RFM) metrics.

The project includes the following customer segments:

- Champions
- Loyal Customers
- Potential Loyalists
- Regular Customers
- At Risk
- Hibernating

### 5. Power BI Dashboard

The project includes four analytical dashboard pages:

- Executive Overview
- Customer Insights
- Product Performance
- Sales & Revenue Analysis

A separate Business Insights & Recommendations page summarizes major findings and business actions.

## Key Findings

- Total cleaned sales revenue: approximately £10.64 million.
- Total orders: 19,960.
- Identified customers: 4,338.
- Total units sold: 5,572,420.
- Average order value: approximately £533.17.
- United Kingdom revenue: approximately £9.00 million.
- Repeat customers: 2,845 (65.58%).
- One-time customers: 1,493 (34.42%).
- Champions segment: 966 customers, generating approximately £5.80 million in identified-customer revenue.
- November 2011 was the highest-revenue month.

## Business Recommendations

- Diversify revenue across international markets.
- Encourage one-time customers to make repeat purchases.
- Prioritize retention strategies for high-value Champions customers.
- Develop targeted re-engagement campaigns for At Risk customers.
- Prepare inventory and marketing strategies ahead of peak sales periods.

## Data Quality & Limitations

- Customer IDs are missing for a substantial portion of transactions.
- Customer segmentation excludes customers without identified Customer IDs.
- December 2011 contains partial-month data.
- RFM segment labels are based on project-specific rules.
- Unusual bulk transactions should be investigated before making operational decisions.

## Project Structure

```text
Customer-360-Analytics/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── python/
├── sql/
├── powerbi/
├── excel/
├── reports/
├── screenshots/
└── README.md
```

## Conclusion

This project demonstrates an end-to-end analytics workflow involving data preparation, exploratory analysis, SQL querying, customer segmentation, dashboard development and business recommendations.

The objective is to support business decisions through data-driven analysis and communicate insights in a structured, visual and actionable manner.