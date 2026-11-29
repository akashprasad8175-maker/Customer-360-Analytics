
SELECT
    TO_CHAR(invoice_date, 'YYYY-MM') AS sales_month,
    ROUND(SUM(revenue), 2) AS monthly_revenue,
    COUNT(DISTINCT invoice_no) AS total_orders
FROM retail_transactions
GROUP BY TO_CHAR(invoice_date, 'YYYY-MM')
ORDER BY sales_month;
