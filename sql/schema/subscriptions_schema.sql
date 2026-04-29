CREATE TABLE IF NOT EXISTS subscriptions (
    subscription_id INT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    start_date DATE,
    end_date DATE,
    status TEXT
);
