WITH customer_rfm AS (
    SELECT
        customer_id_clean,
        (DATE '2011-12-10' - MAX(invoice_date)::date)
            AS recency,
        COUNT(DISTINCT invoice_no) AS frequency,
        SUM(revenue) AS monetary
    FROM retail_transactions
    WHERE customer_id_clean IS NOT NULL
    GROUP BY customer_id_clean
),
rfm_scores AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
    FROM customer_rfm
)
SELECT
    customer_id_clean,
    recency,
    frequency,
    ROUND(monetary, 2) AS monetary,
    r_score,
    f_score,
    m_score,
    CONCAT(r_score, f_score, m_score) AS rfm_score
FROM rfm_scores
ORDER BY monetary DESC
LIMIT 20;


WITH customer_rfm AS (
    SELECT
        customer_id_clean,
        DATE '2011-12-10' - MAX(invoice_date)::date AS recency,
        COUNT(DISTINCT invoice_no) AS frequency,
        SUM(revenue) AS monetary
    FROM retail_transactions
    WHERE customer_id_clean IS NOT NULL
    GROUP BY customer_id_clean
),
rfm_scores AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
    FROM customer_rfm
),
customer_segments AS (
    SELECT
        *,
        CASE
            WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4
                THEN 'Champions'

            WHEN r_score >= 3 AND f_score >= 4
                THEN 'Loyal Customers'

            WHEN r_score >= 4 AND f_score BETWEEN 2 AND 3
                THEN 'Potential Loyalists'

            WHEN r_score <= 2 AND f_score >= 3
                THEN 'At Risk'

            WHEN r_score = 1 AND f_score <= 2
                THEN 'Hibernating'

            ELSE 'Regular Customers'
        END AS customer_segment
    FROM rfm_scores
)
SELECT
    customer_segment,
    COUNT(*) AS total_customers,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2)
        AS customer_percentage,
    ROUND(SUM(monetary), 2) AS total_revenue
FROM customer_segments
GROUP BY customer_segment
ORDER BY total_customers DESC;