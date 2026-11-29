# 📊 Customer 360 Analytics

### End-to-End Data Analytics Project | Python • SQL • Power BI • Excel

An end-to-end Customer 360 Analytics project designed to analyze retail transactions, understand customer purchasing behavior, evaluate product performance, and generate actionable business insights.

---

## 🚀 Project Overview

This project uses the Online Retail dataset to build a comprehensive view of customer and sales performance.

The analysis covers data cleaning, exploratory data analysis, SQL-based business analysis, customer segmentation using RFM methodology, and interactive Power BI dashboards.

**Business Goal:** Help businesses understand their customers, identify valuable customer segments, monitor sales performance, and make data-driven decisions.

## 🎯 Business Objectives

- Analyze overall sales and revenue performance.
- Identify top-performing countries and products.
- Understand customer purchasing frequency and retention.
- Segment customers using Recency, Frequency, and Monetary (RFM) analysis.
- Identify high-value and at-risk customers.
- Build interactive dashboards for business decision-making.

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning, EDA and data validation |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Exploratory visualizations |
| PostgreSQL | Business analysis and SQL queries |
| Power BI | Interactive dashboards and reporting |
| Excel | Spreadsheet-based analysis |
| Git & GitHub | Version control and project portfolio |

## 📂 Project Workflow

1. **Data Understanding:** Examined the Online Retail dataset and its transaction fields.
2. **Data Cleaning:** Removed duplicate records and separated cancelled, returned and invalid-price transactions.
3. **Data Quality Audit:** Validated missing values, duplicates and invalid records.
4. **Exploratory Data Analysis:** Investigated revenue, customer behavior and product trends using Python.
5. **SQL Analysis:** Created analytical queries and views for sales, customer and product performance.
6. **Customer Segmentation:** Applied RFM-based customer segmentation.
7. **Power BI Dashboards:** Developed five dashboard pages to communicate business performance and insights.

## 📈 Power BI Dashboard Pages

The Power BI report contains five analytical pages:

1. **Executive Overview** – Overall business performance and key KPIs.
2. **Customer Insights** – Customer segmentation, purchase frequency and top customers.
3. **Product Performance** – Product revenue, sales volume and product trends.
4. **Sales & Revenue Analysis** – Monthly revenue, order volume, average order value and country performance.
5. **Business Insights & Recommendations** – Key findings and suggested business actions.

## 🖼️ Dashboard Previews

## 🖼️ Dashboard Previews

### 1. Executive Overview
![Executive Overview](screenshots/executive_overview.png.png)

### 2. Customer Insights
![Customer Insights](screenshots/Customer_Insight.png)

### 3. Product Performance
![Product Performance](screenshots/Product_Performance.png)

### 4. Sales & Revenue Analysis
![Sales & Revenue Analysis](screenshots/Sales%20%26%20Revenue%20Analysis.png)

### 5. Business Insights & Recommendations
![Business Insights](screenshots/Business%20Insights%20%26%20Recommendations.png)


## 🔍 Key Business Findings

- **Total cleaned revenue:** £10.64 million.
- **Total transactions/orders:** Approximately 19,960 orders.
- **Identified customers:** 4,338.
- **Repeat customers:** 65.58% of identified customers.
- **United Kingdom:** Generated approximately 84.6% of total cleaned revenue.
- **Top sales month:** November 2011, with approximately £1.50 million revenue.
- **Champions segment:** 966 customers, contributing approximately 65.3% of identified-customer revenue.

## 💡 Business Recommendations

- Strengthen customer retention through loyalty programs and personalized offers.
- Develop targeted reactivation campaigns for at-risk customers.
- Maintain strong relationships with high-value customers.
- Investigate dependence on the UK market and explore international growth opportunities.
- Monitor monthly sales trends to improve inventory and campaign planning.

## 🧠 Customer Segmentation

RFM analysis was used to classify identified customers into six segments:

- Champions
- Loyal
- Potential Loyalists
- Regular
- At Risk
- Hibernating

These segments help businesses prioritize retention, engagement and customer development strategies.

## 📁 Project Structure

```text
Customer-360-Analytics/
│
├── power bi/
│   └── Customer_360_Analytics.pbix
│
├── python/
│   ├── check_dataset.py
│   ├── clean_dataset.py
│   ├── data_quality_audit.py
│   ├── eda_analysis.py
│   └── eda_visualizations.py
│
├── sql/
│   ├── 01_monthly_revenue_analysis.sql
│   ├── 02_country_revenue_analysis.sql
│   ├── 03_product_revenue_analysis.sql
│   ├── 04_refined_product_analysis.sql
│   ├── 05_customer_retention_analysis.sql
│   ├── 06_customer_purchase_frequency.sql
│   ├── 07_rfm_customer_segmentation.sql
│   └── 08_create_analytical_views.sql
│
├── reports/
│   └── data_quality_report.md
│
├── screenshots/
│
├── README.md
└── .gitignore
```

## 📊 Dataset

**Dataset:** Online Retail

**Source:** UCI Machine Learning Repository

The dataset contains retail transaction records with invoice numbers, product information, quantities, invoice dates, prices, customer IDs and countries.

The original and processed transaction files are excluded from this public GitHub repository. Refer to the original dataset source to obtain the data.

## ⚠️ Data Quality & Limitations

- Some transactions have missing customer IDs.
- Cancelled orders and return transactions were separated during cleaning.
- Invalid-price records were excluded from the cleaned sales dataset.
- Unusually large transactions were identified for further investigation.
- RFM segmentation is rule-based and depends on the selected scoring approach.

## 👨‍💻 Author

**Akash Prasad**

Aspiring Data Analyst | Python | SQL | Power BI | Excel | Data Analytics

---

⭐ If you find this project useful, feel free to explore the repository and its SQL scripts, Python workflows and Power BI dashboard.
