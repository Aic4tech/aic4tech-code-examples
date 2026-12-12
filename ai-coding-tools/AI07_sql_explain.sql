-- 1) See the plan first (PostgreSQL syntax)
EXPLAIN ANALYZE
SELECT customer_id, COUNT(*) AS orders
FROM orders
WHERE created_at >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY customer_id;
-- 2) Only then consider an index on (created_at, customer_id)
