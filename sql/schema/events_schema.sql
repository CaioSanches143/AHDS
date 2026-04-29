CREATE TABLE IF NOT EXISTS events (
    event_id INT PRIMARY KEY,
    customer_id INT,
    event_type TEXT,
    event_timestamp TIMESTAMP
);