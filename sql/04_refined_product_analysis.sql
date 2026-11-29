
SELECT
    description,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue,
    COUNT(DISTINCT invoice_no) AS total_orders
FROM retail_transactions
WHERE description IS NOT NULL
  AND UPPER(TRIM(description)) NOT IN (
      'DOTCOM POSTAGE',
      'POSTAGE',
      'MANUAL'
  )
GROUP BY description
ORDER BY total_revenue DESC
LIMIT 10;
