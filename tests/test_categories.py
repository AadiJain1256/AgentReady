from app.database.catalog_db import get_connection


conn = get_connection()

try:
    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT
                category,
                COUNT(*) AS product_count
            FROM products
            GROUP BY category
            ORDER BY product_count DESC
        """)

        rows = cursor.fetchall()

        print("\nCatalog Categories:\n")

        for category, count in rows:
            print(
                f"{category} | Products: {count}"
            )

finally:
    conn.close()