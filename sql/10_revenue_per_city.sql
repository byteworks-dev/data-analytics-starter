SELECT
    customers.city,
    SUM(orders.amount) AS total_revenue
FROM customers
INNER JOIN orders ON customers.customer_id = orders.customer_id
GROUP BY customers.city
ORDER BY total_revenue DESC;