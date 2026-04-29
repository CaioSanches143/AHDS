import psycopg2
import os

# ===== CONFIG =====
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "allia_health",
    "user": "postgres",
    "password": "postgres"
}

DATA_PATH = "\AHDS\customers.csv"  # pasta onde estão os CSVs


# ===== CONNECT =====
def get_connection():
    return psycopg2.connect(**DB_CONFIG)


# ===== LOAD FUNCTION =====
def load_csv_to_table(conn, table_name, file_path):
    cursor = conn.cursor()

    print(f"Loading {file_path} into {table_name}...")

    with open(file_path, 'r', encoding='utf-8') as f:
        # skip header
        next(f)

        cursor.copy_expert(
            f"""
            COPY {table_name}
            FROM STDIN
            WITH CSV
            DELIMITER ','
            """,
            f
        )

    conn.commit()
    cursor.close()
    print(f"✅ Loaded {table_name}")


# ===== MAIN =====
def main():
    conn = get_connection()

    try:
        load_csv_to_table(conn, "customers", os.path.join(DATA_PATH, "customers.csv"))
        load_csv_to_table(conn, "products", os.path.join(DATA_PATH, "products.csv"))
        load_csv_to_table(conn, "subscriptions", os.path.join(DATA_PATH, "subscriptions.csv"))
        load_csv_to_table(conn, "orders", os.path.join(DATA_PATH, "orders.csv"))
        load_csv_to_table(conn, "order_items", os.path.join(DATA_PATH, "order_items.csv"))
        load_csv_to_table(conn, "events", os.path.join(DATA_PATH, "events.csv"))

    finally:
        conn.close()
        print("🔌 Connection closed")


if __name__ == "__main__":
    main()