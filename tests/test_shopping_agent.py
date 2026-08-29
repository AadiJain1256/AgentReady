from app.agent.shopping_agent import shop


def test_shopping_agent():

    result = shop(
        "I want shoes under ₹2000 with rating above 4"
    )

    print("\nCustomer Request:")
    print(result["request"])

    print("\nRequirements:")
    requirements = result["requirements"]

    print("Query:", requirements.query)
    print("Brand:", requirements.brand)
    print("Category:", requirements.category)
    print("Max Price:", requirements.max_price)
    print("Min Rating:", requirements.min_rating)

    print(
        "\nRetrieved:",
        len(result["retrieved_products"])
    )

    print("\nRanked Products:")

    for item in result["ranked_products"]:
        product = item["product"]

        print(
            product["name"],
            "| ₹",
            product["selling_price"],
            "| Rating:",
            product["rating"],
            "| Score:",
            round(item["score"], 2),
        )

    # Assertions
    assert result["requirements"].max_price == 2000
    assert result["requirements"].min_rating == 4

    assert len(result["retrieved_products"]) <= 10

    assert len(result["ranked_products"]) <= len(
        result["retrieved_products"]
    )

    # Cart
    cart = result["cart"]

    print("\nCart:")
    print("Items:", len(cart.items))

    if cart.items:
        print(
            "Product:",
            cart.items[0].product["name"]
        )

        print(
            "Quantity:",
            cart.items[0].quantity
        )

        print(
            "Total:",
            cart.total
        )


if __name__ == "__main__":
    test_shopping_agent()