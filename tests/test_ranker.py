from app.retrieval.ranker import rank_products
from app.agent.requirements import ProductRequirements


def test_rank_products():
    products = [
        {
            "name": "Nike Running Shoe",
            "brand": "Nike",
            "category": "Shoes",
            "selling_price": 1600,
            "rating": 4.8,
        },
        {
            "name": "Adidas Running Shoe",
            "brand": "Adidas",
            "category": "Shoes",
            "selling_price": 1200,
            "rating": 4.9,
        },
        {
            "name": "Puma Running Shoe",
            "brand": "Puma",
            "category": "Shoes",
            "selling_price": 1800,
            "rating": 4.5,
        },
    ]

    requirements = ProductRequirements(
        max_price=2000,
        brand="Nike",
        category="Shoes",
    )

    ranked = rank_products(products, requirements)

    assert len(ranked) == 3

    assert ranked[0]["product"]["name"] == "Nike Running Shoe"

    assert ranked[0]["score"] > ranked[1]["score"]

    for item in ranked:
        print(
            item["product"]["name"],
            "| Score:",
            round(item["score"], 2)
        )


if __name__ == "__main__":
    test_rank_products()