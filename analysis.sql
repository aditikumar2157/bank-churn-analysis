-- One row per customer. Rates use customers in each segment as the denominator.
WITH segments AS (
    SELECT 'Overall' AS dimension, 'All customers' AS segment, exited FROM customers
    UNION ALL SELECT 'Geography', geography, exited FROM customers
    UNION ALL SELECT 'Products', CAST(products AS TEXT), exited FROM customers
    UNION ALL
    SELECT 'Age', CASE WHEN age < 30 THEN '18–29'
                       WHEN age < 45 THEN '30–44'
                       WHEN age < 60 THEN '45–59'
                       ELSE '60+' END, exited
    FROM customers
    UNION ALL
    SELECT 'Balance', CASE WHEN balance < 50000 THEN 'Low'
                           WHEN balance < 100000 THEN 'Medium'
                           ELSE 'High' END, exited
    FROM customers
)
SELECT dimension, segment, COUNT(*) AS customers, SUM(exited) AS exits,
       ROUND(100.0 * SUM(exited) / COUNT(*), 2) AS churn_pct
FROM segments
GROUP BY dimension, segment
ORDER BY dimension, churn_pct DESC, segment;
