# 📊 Customer 360 Analytics

**End-to-End Data Analytics Project | Python • SQL • Power BI • Excel**

An end-to-end Customer 360 analytics project that analyzes retail transactions, uncovers customer purchasing behavior, evaluates product performance, and turns the results into actionable business recommendations.

---

## ⚡ Key Insights at a Glance

| Metric | Result |
|---|---|
| Total cleaned revenue | **£10.64 million** |
| Total orders | **~19,960** |
| Identified customers | **4,338** |
| Repeat customers | **65.58%** of identified customers |
| UK share of revenue | **~84.6%** |
| Peak sales month | **November 2011** (~£1.50 million) |
| Champions segment | **966 customers (~22% of identified customers)** generating **~65.3% of identified-customer revenue** |

> **Takeaway:** Revenue is highly concentrated, both geographically (UK) and in a small group of loyal, high-value customers. Protecting that group and reducing UK dependence are the two biggest levers for the business.

---

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Business Objectives](#-business-objectives)
- [Tools & Technologies](#️-tools--technologies)
- [Project Workflow](#-project-workflow)
- [Customer Segmentation (RFM)](#-customer-segmentation-rfm)
- [Power BI Dashboard](#-power-bi-dashboard)
- [Key Business Findings](#-key-business-findings)
- [Business Recommendations](#-business-recommendations)
- [Metric Definitions](#-metric-definitions)
- [How to Run](#-how-to-run)
- [Project Structure](#-project-structure)
- [Dataset](#-dataset)
- [Data Quality & Limitations](#️-data-quality--limitations)
- [Author](#-author)

---

## 🚀 Project Overview

This project uses the **Online Retail** dataset to build a complete view of customer and sales performance. It covers data cleaning, exploratory data analysis (EDA), SQL-based business analysis, RFM customer segmentation, and interactive Power BI dashboards.

**Business goal:** Help a retail business understand its customers, identify valuable segments, monitor sales performance, and make data-driven decisions.

## 🎯 Business Objectives

- Analyze overall sales and revenue performance.
- Identify top-performing countries and products.
- Understand customer purchase frequency and retention.
- Segment customers using Recency, Frequency, and Monetary (RFM) analysis.
- Identify high-value and at-risk customers.
- Build interactive dashboards for business decision-making.

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning, EDA, and data validation |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Exploratory visualizations |
| PostgreSQL | Business analysis, SQL queries, and analytical views |
| Power BI | Interactive dashboards and reporting |
| Excel | Spreadsheet-based analysis |
| Git & GitHub | Version control and project portfolio |

## 📂 Project Workflow

1. **Data Understanding:** Examined the Online Retail dataset and its transaction fields.
2. **Data Cleaning:** Removed duplicate records and separated cancelled, returned, and invalid-price transactions.
3. **Data Quality Audit:** Validated missing values, duplicates, and invalid records (see `reports/data_quality_report.md`).
4. **Exploratory Data Analysis:** Investigated revenue, customer behavior, and product trends in Python.
5. **SQL Analysis:** Built analytical queries and views for sales, customer, and product performance.
6. **Customer Segmentation:** Applied RFM-based segmentation.
7. **Power BI Dashboards:** Built a five-page report to communicate performance and insights.

**Cleaning summary** *(fill in from your cleaning script output)*:

| Step | Rows affected |
|---|---|
| Raw rows | 541,909 |
| Duplicates removed | `[TODO]` |
| Cancelled / returned transactions separated | `[TODO]` |
| Invalid-price records excluded | `[TODO]` |
| **Final cleaned rows** | `[TODO]` |

## 🧠 Customer Segmentation (RFM)

Identified customers were scored on **Recency** (days since last purchase), **Frequency** (number of orders), and **Monetary** value (total spend), then grouped into six segments:

| Segment | Description |
|---|---|
| Champions | Bought recently, buy often, spend the most |
| Loyal | Regular buyers with solid spend |
| Potential Loyalists | Recent customers with growing engagement |
| Regular | Average recency, frequency, and spend |
| At Risk | Previously valuable customers who have gone quiet |
| Hibernating | Low recency, frequency, and spend |

**Scoring method:** `[TODO: e.g. quintile scores 1-5 per metric using NTILE(5); describe how score combinations map to segments]`

Implemented in `sql/07_rfm_customer_segmentation.sql`.

## 📈 Power BI Dashboard

The report contains five pages:

1. **Executive Overview**: overall business performance and key KPIs.
2. **Customer Insights**: segmentation, purchase frequency, and top customers.
3. **Product Performance**: product revenue, sales volume, and trends.
4. **Sales & Revenue Analysis**: monthly revenue, order volume, average order value, and country performance.
5. **Business Insights & Recommendations**: key findings and suggested actions.

### Dashboard Previews

*(Update the file names below to match the images in your `screenshots/` folder.)*

**1. Executive Overview**
![Executive Overview](screenshots/executive_overview.png)

**2. Customer Insights**
![Customer Insights](screenshots/customer_insights.png)

**3. Product Performance**
![Product Performance](screenshots/product_performance.png)

**4. Sales & Revenue Analysis**
![Sales & Revenue Analysis](screenshots/sales_revenue_analysis.png)

**5. Business Insights & Recommendations**
![Business Insights](screenshots/business_insights.png)

## 🔍 Key Business Findings

- **Revenue:** Total cleaned revenue is **£10.64 million** across roughly **19,960 orders**.
- **Retention:** **65.58%** of the 4,338 identified customers are repeat customers.
- **Geographic concentration:** The **United Kingdom** generates about **84.6%** of cleaned revenue.
- **Seasonality:** **November 2011** was the top sales month at about **£1.50 million**.
- **Customer concentration:** The **Champions** segment is about **22%** of identified customers (966 of 4,338) but contributes about **65.3%** of identified-customer revenue.

## 💡 Business Recommendations

| Finding | Recommended action |
|---|---|
| Champions drive ~65% of identified-customer revenue | Protect this group with loyalty rewards, early access, and personalized offers |
| Valuable customers are drifting into At Risk | Run targeted reactivation campaigns before they become Hibernating |
| ~85% of revenue comes from the UK | Investigate the dependence on one market and test international growth opportunities |
| Sales peak sharply in Q4 (November 2011 high) | Use monthly trends to plan inventory and seasonal campaigns ahead of the peak |
| 65.58% repeat rate leaves ~34% one-time buyers | Add post-purchase follow-ups to convert first-time buyers into repeat customers |

## 📐 Metric Definitions

- **Revenue:** `Quantity × UnitPrice` on cleaned sales transactions (cancellations, returns, and invalid-price rows excluded). Currency: GBP (£).
- **Order:** A unique `InvoiceNo` in the cleaned data.
- **Identified customer:** A customer with a non-missing `CustomerID`. Customer-level metrics (retention, RFM) use only these customers.
- **Repeat customer:** `[TODO: confirm, e.g. an identified customer with 2 or more distinct orders]`.
- **Champions revenue share (65.3%):** Share of revenue from **identified customers only**, not of the full £10.64 million.

## ▶️ How to Run

**Prerequisites:** Python 3.9+, PostgreSQL, Power BI Desktop (Windows).

1. **Clone the repository**
   ```bash
   git clone https://github.com/akashprasad8175-maker/Customer-360-Analytics.git
   cd Customer-360-Analytics
   ```
2. **Install Python dependencies**
   ```bash
   pip install pandas numpy matplotlib seaborn openpyxl
   ```
   *(Consider adding a `requirements.txt` with `pip freeze > requirements.txt`.)*
3. **Download the dataset** from the [UCI Online Retail page](https://archive.ics.uci.edu/dataset/352/online+retail) and place it in a local `data/` folder (excluded from the repo).
4. **Run the Python scripts in order**
   ```bash
   python python/check_dataset.py
   python python/clean_dataset.py
   python python/data_quality_audit.py
   python python/eda_analysis.py
   python python/eda_visualizations.py
   ```
5. **Load the cleaned data into PostgreSQL** (`[TODO: table name and a COPY / import command]`), then run the SQL files in `sql/` in numeric order (`01` to `08`).
6. **Open the dashboard:** open `power bi/Customer_360_Analytics.pbix` in Power BI Desktop and refresh the data source to point to your local database or file.

## 📁 Project Structure

```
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

- **Name:** Online Retail
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/352/online+retail)
- **Size:** 541,909 transaction rows (raw)
- **Period:** `[TODO: confirm, e.g. December 2010 to December 2011]`
- **Fields:** invoice number, stock code, product description, quantity, invoice date, unit price, customer ID, country.

The original and processed transaction files are excluded from this public repository. Please download the data from the source above.

## ⚠️ Data Quality & Limitations

- Some transactions have **missing customer IDs**, so customer-level analysis covers identified customers only.
- Cancelled orders and returns were separated during cleaning, not included in revenue.
- Invalid-price records were excluded from the cleaned sales dataset.
- Unusually large transactions were flagged for further investigation and may influence totals.
- RFM segmentation is **rule-based** and depends on the chosen scoring approach; different thresholds would shift segment sizes.
- The data covers a single UK-based retailer over a limited period, so findings may not generalize to other businesses.

## 👨‍💻 Author

**Akash Prasad**
Aspiring Data Analyst | Python | SQL | Power BI | Excel

🔗 LinkedIn: `[TODO: add link]` • 📧 Email: `[TODO: add email]`

⭐ If you find this project useful, feel free to explore the SQL scripts, Python workflows, and Power BI dashboard.
