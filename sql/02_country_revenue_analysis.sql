
SELECT
    country,
    ROUND(SUM(revenue), 2) AS total_revenue,
    COUNT(DISTINCT invoice_no) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM retail_transactions
GROUP BY country
ORDER BY total_revenue DESC
LIMIT 10;
