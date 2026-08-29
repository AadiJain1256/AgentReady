from app.database.catalog_search import search_products


products = search_products(
    query="nike",
    limit=10
)

print("Nike results:", len(products))

for product in products:
    print(
        product["name"],
        "| Brand:",
        product["brand"],
        "| Category:",
        product["category"],
        "| Price:",
        product["selling_price"],
        "| Rating:",
        product["rating"],
    )