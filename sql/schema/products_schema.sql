CREATE TABLE IF NOT EXISTS products (
    product_id INT PRIMARY KEY,
    product_name TEXT,
    price NUMERIC,
    is_subscription BOOLEAN
);
