from app.database.catalog_search import search_products


products = search_products(
    query="nike",
    limit=20
)

print("\nNike products:\n")

for product in products:
    print("=" * 70)
    print("Name:", product["name"])
    print("Brand:", product["brand"])
    print("Category:", product["category"])
    print("Subcategory:", product["subcategory"])
    print("AI Text:", product["ai_text"])