from app.database.catalog_db import get_connection


def search_products(
    query=None,
    brand=None,
    category=None,
    max_price=None,
    min_price=None,
    min_rating=None,
    limit=20,
):
    """
    Retrieve relevant products from PostgreSQL.

    Structured requirements such as brand, category,
    price, and rating are applied as deterministic SQL filters.

    The free-text query is handled using PostgreSQL full-text search.
    """

    conn = get_connection()

    try:
        conditions = []
        params = []

        # --------------------------------
        # Full-text search
        # --------------------------------
        if query:
            conditions.append(
                """
                to_tsvector(
                    'english',
                    coalesce(ai_text, '')
                ) @@ plainto_tsquery('english', %s)
                """
            )
            params.append(query)

        # --------------------------------
        # Brand filter
        # --------------------------------
        if brand:
            conditions.append(
                "LOWER(COALESCE(brand, '')) = LOWER(%s)"
            )
            params.append(brand)

        # --------------------------------
        # Category filter
        # --------------------------------
        if category:
            conditions.append(
                "LOWER(COALESCE(category, '')) = LOWER(%s)"
            )
            params.append(category)

        # --------------------------------
        # Maximum price
        # --------------------------------
        if max_price is not None:
            conditions.append(
                "selling_price <= %s"
            )
            params.append(max_price)

        # --------------------------------
        # Minimum price
        # --------------------------------
        if min_price is not None:
            conditions.append(
                "selling_price >= %s"
            )
            params.append(min_price)

        # --------------------------------
        # Minimum rating
        # --------------------------------
        if min_rating is not None:
            conditions.append(
                "rating >= %s"
            )
            params.append(min_rating)

        # --------------------------------
        # WHERE clause
        # --------------------------------
        where_clause = ""

        if conditions:
            where_clause = (
                "WHERE " + " AND ".join(conditions)
            )

        # --------------------------------
        # Ordering
        # --------------------------------
        if query:
            order_clause = """
                ORDER BY ts_rank(
                    to_tsvector(
                        'english',
                        coalesce(ai_text, '')
                    ),
                    plainto_tsquery('english', %s)
                ) DESC,
                rating DESC NULLS LAST,
                selling_price ASC
            """

            params.append(query)

        else:
            order_clause = """
                ORDER BY
                    rating DESC NULLS LAST,
                    selling_price ASC
            """

        # --------------------------------
        # SQL
        # --------------------------------
        sql = f"""
            SELECT
                source_uniq_id,
                name,
                description,
                category,
                subcategory,
                category_path,
                brand,
                retail_price,
                selling_price,
                rating,
                image_url,
                product_url,
                specifications,
                ai_text
            FROM products
            {where_clause}
            {order_clause}
            LIMIT %s
        """

        params.append(limit)

        with conn.cursor() as cursor:
            cursor.execute(sql, params)

            columns = [
                desc[0]
                for desc in cursor.description
            ]

            rows = cursor.fetchall()

        return [
            dict(zip(columns, row))
            for row in rows
        ]

    finally:
        conn.close()