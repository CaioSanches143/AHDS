SELECT
    DATE_TRUNC('month', start_date) AS month,
    COUNT(*) * AVG(p.price) AS mrr
FROM subscriptions s
JOIN products p ON s.product_id = p.product_id
WHERE s.status = 'active'
GROUP BY 1;