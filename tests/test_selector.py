from app.retrieval.selector import select_products
from app.agent.requirements import ProductRequirements


def test_select_products():

    products = [
        {
            "name": "Nike Running Shoe",
            "brand": "Nike",
            "category": "Shoes",
            "selling_price": 1600,
            "rating": 4.8,
        },
        {
            "name": "Expensive Nike Shoe",
            "brand": "Nike",
            "category": "Shoes",
            "selling_price": 2500,
            "rating": 4.9,
        },
        {
            "name": "Adidas Running Shoe",
            "brand": "Adidas",
            "category": "Shoes",
            "selling_price": 1200,
            "rating": 4.9,
        },
    ]

    requirements = ProductRequirements(
        max_price=2000,
        brand="Nike",
        category="Shoes",
    )

    result = select_products(
        products,
        requirements
    )

    ranked_products = result["ranked_products"]

    validation_results = result["validation_results"]

    # All retrieved products were checked
    assert len(validation_results) == 3

    # Only valid products reach ranking
    assert len(ranked_products) == 2

    # Nike should rank first because of brand preference
    assert (
        ranked_products[0]["product"]["name"]
        == "Nike Running Shoe"
    )

    # Expensive product must be invalid
    expensive_result = validation_results[1]

    assert expensive_result["validation"]["valid"] is False

    # Print results
    print("\nRanked Products:")

    for item in ranked_products:
        print(
            item["product"]["name"],
            "| Score:",
            round(item["score"], 2)
        )

    print("\nValidation Results:")

    for item in validation_results:
        print(
            item["product"]["name"],
            "| Valid:",
            item["validation"]["valid"],
            "| Failures:",
            item["validation"]["failures"]
        )


if __name__ == "__main__":
    test_select_products()