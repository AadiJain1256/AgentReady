from app.agent.requirements import ProductRequirements


def validate_products(products, requirements: ProductRequirements):
    failures = []

    selling_price = products.get("selling_price")

    if selling_price is None:
        failures.append("Selling price is missing")
    else:
        if (
            requirements.max_price is not None
            and selling_price > requirements.max_price
        ):
            failures.append(
                f"Price ₹{selling_price} exceeds "
                f"maximum ₹{requirements.max_price}"
            )

        if (
            requirements.min_price is not None
            and selling_price < requirements.min_price
        ):
            failures.append(
                f"Price ₹{selling_price} is below "
                f"minimum ₹{requirements.min_price}"
            )

    if requirements.min_rating is not None:
        rating = products.get("rating")

        if rating is None:
            failures.append("Product has no rating")

        elif rating < requirements.min_rating:
            failures.append(
                f"Rating {rating} is below "
                f"minimum {requirements.min_rating}"
            )

    return {
        "valid": len(failures) == 0,
        "failures": failures,
    }