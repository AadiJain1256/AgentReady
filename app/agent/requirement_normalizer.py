from app.agent.requirements import ProductRequirements


CATEGORY_ALIASES = {
    "shoes": "Footwear",
    "shoe": "Footwear",
    "footwear": "Footwear",
    "tshirt": "T-Shirts",
    "t-shirts": "T-Shirts",
    "shirt": "Shirts",
    "shirts": "Shirts",
    "jeans": "Jeans",
    "watch": "Watches",
    "watches": "Watches",
    "bag": "Bags, Wallets & Belts",
    "bags": "Bags, Wallets & Belts",
    "sandals": "Footwear",
}


def normalize_requirements(
    requirements: ProductRequirements,
) -> ProductRequirements:
    """
    Convert user-facing requirement values into
    canonical catalog values.
    """

    category = requirements.category

    if category:
        category = CATEGORY_ALIASES.get(
            category.lower(),
            category,
        )

    return ProductRequirements(
        query=requirements.query,
        max_price=requirements.max_price,
        min_price=requirements.min_price,
        min_rating=requirements.min_rating,
        category=category,
        brand=requirements.brand,
    )