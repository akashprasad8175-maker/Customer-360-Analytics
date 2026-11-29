
WITH customer_orders AS (
    SELECT
        customer_id_clean,
        COUNT(DISTINCT invoice_no) AS total_orders
    FROM retail_transactions
    WHERE customer_id_clean IS NOT NULL
    GROUP BY customer_id_clean
),
frequency_groups AS (
    SELECT
        CASE
            WHEN total_orders = 1 THEN '1 Order'
            WHEN total_orders BETWEEN 2 AND 5 THEN '2-5 Orders'
            WHEN total_orders BETWEEN 6 AND 10 THEN '6-10 Orders'
            WHEN total_orders BETWEEN 11 AND 20 THEN '11-20 Orders'
            ELSE 'Above 20 Orders'
        END AS order_frequency,
        total_orders
    FROM customer_orders
)
SELECT
    order_frequency,
    COUNT(*) AS total_customers
FROM frequency_groups
GROUP BY order_frequency
ORDER BY
    CASE
        WHEN order_frequency = '1 Order' THEN 1
        WHEN order_frequency = '2-5 Orders' THEN 2
        WHEN order_frequency = '6-10 Orders' THEN 3
        WHEN order_frequency = '11-20 Orders' THEN 4
        ELSE 5
    END;
