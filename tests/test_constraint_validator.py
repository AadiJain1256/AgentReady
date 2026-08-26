from app.agent.requirements_parser import parse_requirements
from app.agent.product_discovery import discover_products
from app.agent.constraint_validator import validate_products

request="I want a black leather shoe under ₹2000 with a rating of 4"

requirements=parse_requirements(request)

products=discover_products(
    requirements,limit=10
)
print(f"Retrieved {len(products)} candidates\n")

valid_count=0

for product in products:

    print(
    "DEBUG:",
    product["selling_price"],
    type(product["selling_price"]),
    requirements.max_price,
    type(requirements.max_price),
    )
    result=validate_products(product,requirements)
    print(
        f"{product['name']} |"
        f"₹{product['selling_price']} |"
        f"Rating : {product['rating']} |"
        f"Valid : {result['valid']} "
    )
    if result["failures"]:
        print(" Failures:", result["failures"])

    if result["valid"]:
        valid_count+=1

print(f"\nValid products: {valid_count}")

