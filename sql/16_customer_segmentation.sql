SELECT
    customers.name AS customer_name,
    customers.city,
    COUNT(orders.order_id) AS order_count,
    COALESCE(SUM(orders.amount), 0) AS total_revenue
FROM customers
LEFT JOIN orders
    ON customers.customer_id = orders.customer_id
GROUP BY
    customers.customer_id,
    customers.name,
    customers.city;