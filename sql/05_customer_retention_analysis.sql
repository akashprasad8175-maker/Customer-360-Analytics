
WITH customer_orders AS (
    SELECT
        customer_id_clean,
        COUNT(DISTINCT invoice_no) AS total_orders
    FROM retail_transactions
    WHERE customer_id_clean IS NOT NULL
    GROUP BY customer_id_clean
)
SELECT
    CASE
        WHEN total_orders = 1 THEN 'One-time Customer'
        ELSE 'Repeat Customer'
    END AS customer_type,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS customer_percentage
FROM customer_orders
GROUP BY customer_type
ORDER BY total_customers DESC;
