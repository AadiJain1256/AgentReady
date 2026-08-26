from app.agent.requirements_parser import parse_requirements
from app.agent.product_discovery import discover_products

request="I want a black leather shoe under ₹2000 with a rating of 4 "
requirements=parse_requirements(request)

products=discover_products(
    requirements,limit=10,
)
print(f"Found {len(products)} products\n")

for product in products:
    print(
        f"{product['name']} | "
        f"{product['selling_price']} | "
        f"Rating: {product['rating']} | "
        f"ID: {product['source_uniq_id']}"
    )