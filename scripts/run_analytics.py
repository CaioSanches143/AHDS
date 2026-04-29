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

ANALYTIC_DIR = "./sql/analytic"


# ===== EXECUTE QUERY =====
def run_query(cursor, file_path):
    """Execute a SQL file and print the results."""
    with open(file_path, "r", encoding="utf-8") as f:
        query = f.read()

    print(f"\n📊 Running: {os.path.basename(file_path)}\n")

    try:
        cursor.execute(query)

        # Fetch results if it's a SELECT
        if cursor.description:
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()

            # Print header
            print(" | ".join(columns))
            print("-" * 50)

            # Print rows
            for row in rows:
                print(" | ".join(str(col) for col in row))

            print(f"\n✅ {len(rows)} rows returned")

        else:
            print("⚠️ Query executed but returned no results")

    except Exception as e:
        print(f"❌ Error executing {file_path}: {e}")


# ===== MAIN =====
def main():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    try:
        files = sorted(os.listdir(ANALYTIC_DIR))

        for file_name in files:
            if file_name.endswith(".sql"):
                file_path = os.path.join(ANALYTIC_DIR, file_name)
                run_query(cursor, file_path)

    finally:
        cursor.close()
        conn.close()
        print("\n🔌 Connection closed")


if __name__ == "__main__":
    main()