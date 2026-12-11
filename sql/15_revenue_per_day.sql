SELECT 
    DATE(order_date) AS date,
    SUM(amount) AS total_revenue
FROM orders
WHERE order_date >= '2026-01-01' AND order_date < '2027-01-01'
GROUP BY DATE(order_date)
ORDER BY date;