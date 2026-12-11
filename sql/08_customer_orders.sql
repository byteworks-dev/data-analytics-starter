SELECT
    customers.name,
    customers.city,
    orders.order_id,
    orders.amount
FROM customers
INNER JOIN orders 
ON customers.customer_id = orders.customer_id;