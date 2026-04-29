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

SCHEMA_DIR = ".sql/schema"


# ===== EXECUTE SQL FILE =====
def execute_sql_file(cursor, file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        sql = f.read()

    try:
        cursor.execute(sql)
        print(f"✅ Executed: {os.path.basename(file_path)}")
    except psycopg2.errors.DuplicateTable:
        print(f"⚠️ Table already exists (ignored): {os.path.basename(file_path)}")
    except Exception as e:
        print(f"❌ Error in {os.path.basename(file_path)}:\n{e}")


# ===== MAIN =====
def main():
    conn = psycopg2.connect(**DB_CONFIG)
    conn.autocommit = True
    cursor = conn.cursor()

    # Ordem importante por dependência (FKs)
    execution_order = [
        "customers_schema.sql",
        "products_schema.sql",
        "orders_schema.sql",
        "order_item.sql",
        "subscriptions_schema.sql",
        "events_schema.sql"
    ]

    print("🚀 Running schema scripts...\n")

    for file_name in execution_order:
        file_path = os.path.join(SCHEMA_DIR, file_name)

        if os.path.exists(file_path):
            execute_sql_file(cursor, file_path)
        else:
            print(f"⚠️ File not found: {file_name}")

    cursor.close()
    conn.close()
    print("\n🔌 Done.")


if __name__ == "__main__":
    main()