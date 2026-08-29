from app.database.catalog_db import get_connection


conn = get_connection()

try:
    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT
                name,
                brand,
                category,
                subcategory,
                selling_price,
                rating
            FROM products
            WHERE LOWER(COALESCE(brand, '')) = 'nike'
               OR LOWER(name) LIKE '%nike%'
            LIMIT 50
        """)

        rows = cursor.fetchall()

        print("\nNike-related products:", len(rows))

        for row in rows:
            print(
                row[0],
                "| Brand:", row[1],
                "| Category:", row[2],
                "| Subcategory:", row[3],
                "| Price:", row[4],
                "| Rating:", row[5],
            )

finally:
    conn.close()