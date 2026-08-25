from app.database.catalog_db import get_connection


def search_products(
    query=None,
    max_price=None,
    min_rating=None,
    limit=20,
):
    """
    Retrieve relevant products from PostgreSQL.

    Parameters:
        query: Natural-language product keywords.
        max_price: Maximum selling price.
        min_rating: Minimum product rating.
        limit: Maximum number of results.

    Returns:
        List of product dictionaries.
    """

    conn = get_connection()

    try:
        conditions = []
        params = []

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

        if max_price is not None:
            conditions.append("selling_price <= %s")
            params.append(max_price)

        if min_rating is not None:
            conditions.append("rating >= %s")
            params.append(min_rating)

        where_clause = ""

        if conditions:
            where_clause = "WHERE " + " AND ".join(conditions)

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
                ORDER BY rating DESC NULLS LAST,
                         selling_price ASC
            """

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

            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()

        return [dict(zip(columns, row)) for row in rows]

    finally:
        conn.close()