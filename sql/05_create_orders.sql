CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    order_date TEXT,
    FOREIGN KEY (customer_id)
     REFERENCES customers(customer_id)
);