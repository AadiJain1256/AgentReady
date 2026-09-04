import os

import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import Json, execute_values

load_dotenv()


def get_connection():
    """
    Create and return a connection to the AgentReady PostgreSQL database.
    """

    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        sslmode=os.getenv("POSTGRES_SSLMODE", "prefer"),
    )


def create_products_table():
    """
    Create the products table if it does not already exist.
    """

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    source_uniq_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    category TEXT,
                    subcategory TEXT,
                    category_path TEXT,
                    brand TEXT,
                    retail_price NUMERIC(10, 2),
                    selling_price NUMERIC(10, 2),
                    rating NUMERIC(3, 2),
                    image_url TEXT,
                    product_url TEXT,
                    specifications JSONB,
                    ai_text TEXT
                )
            """)

        connection.commit()

    finally:
        connection.close()

def insert_product(product):
    """
    Insert one normalized product into the PostgreSQL products table.
    """

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO products (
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
                )
                VALUES (
                    %s, %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s, %s, %s
                )
                ON CONFLICT (source_uniq_id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    description = EXCLUDED.description,
                    category = EXCLUDED.category,
                    subcategory = EXCLUDED.subcategory,
                    category_path = EXCLUDED.category_path,
                    brand = EXCLUDED.brand,
                    retail_price = EXCLUDED.retail_price,
                    selling_price = EXCLUDED.selling_price,
                    rating = EXCLUDED.rating,
                    image_url = EXCLUDED.image_url,
                    product_url = EXCLUDED.product_url,
                    specifications = EXCLUDED.specifications,
                    ai_text = EXCLUDED.ai_text
            """, (
                product["source_uniq_id"],
                product["name"],
                product["description"],
                product["category"],
                product["subcategory"],
                product["category_path"],
                product["brand"],
                product["retail_price"],
                product["selling_price"],
                product["rating"],
                product["image_url"],
                product["product_url"],
                Json(product["specifications"]),
                product["ai_text"]
            ))

        connection.commit()

    finally:
        connection.close()
        

def insert_products(products):
    """
    Insert multiple normalized products into PostgreSQL
    using a single database connection.
    """

    connection = get_connection()

    try:
        values = []

        for product in products:
            values.append((
                product["source_uniq_id"],
                product["name"],
                product["description"],
                product["category"],
                product["subcategory"],
                product["category_path"],
                product["brand"],
                product["retail_price"],
                product["selling_price"],
                product["rating"],
                product["image_url"],
                product["product_url"],
                Json(product["specifications"]),
                product["ai_text"]
            ))

        with connection.cursor() as cursor:
            execute_values(
                cursor,
                """
                INSERT INTO products (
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
                )
                VALUES %s
                ON CONFLICT (source_uniq_id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    description = EXCLUDED.description,
                    category = EXCLUDED.category,
                    subcategory = EXCLUDED.subcategory,
                    category_path = EXCLUDED.category_path,
                    brand = EXCLUDED.brand,
                    retail_price = EXCLUDED.retail_price,
                    selling_price = EXCLUDED.selling_price,
                    rating = EXCLUDED.rating,
                    image_url = EXCLUDED.image_url,
                    product_url = EXCLUDED.product_url,
                    specifications = EXCLUDED.specifications,
                    ai_text = EXCLUDED.ai_text
                """,
                values
            )

        connection.commit()

    finally:
        connection.close()
            