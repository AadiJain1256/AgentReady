from app.database.catalog_search import search_products

products=search_products(
    query="black leather shoe",
    max_price=2000,
    min_rating=4.0,
    limit=10,
)

print(f"Found {len(products)} products\n")

for product in products:
    print(
        f"{product['name']} | "
        f"₹{product['selling_price']} | "
        f"Rating: {product['rating']} | "
        f"ID: {product['source_uniq_id']} | "
    )