from app.database.catalog_db import get_connection

conn = get_connection()

try:
    with conn.cursor() as cursor:
        cursor.execute(
            "DELETE FROM products WHERE source_uniq_id = %s",
            ("TEST-001",)
        )

    conn.commit()
    print("TEST PRODUCT REMOVED")

finally:
    conn.close()