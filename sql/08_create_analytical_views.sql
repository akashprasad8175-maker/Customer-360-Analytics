CREATE OR REPLACE VIEW customer_purchase_behavior AS
SELECT
    customer_id_clean AS customer_id,
    COUNT(DISTINCT invoice_no) AS total_orders,
    SUM(quantity) AS total_units_purchased,
    ROUND(SUM(revenue), 2) AS total_spent,
    ROUND(
        SUM(revenue) /
        NULLIF(COUNT(DISTINCT invoice_no), 0),
        2
    ) AS average_order_value,

    CASE
        WHEN COUNT(DISTINCT invoice_no) = 1
            THEN 'One-time Customer'
        ELSE 'Repeat Customer'
    END AS purchase_type

FROM retail_transactions
WHERE customer_id_clean IS NOT NULL
GROUP BY customer_id_clean;

