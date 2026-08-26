def rank_products(products, requirements):
    """
    Rank products that have already passed deterministic validation.

    Higher score = better match.
    """

    ranked = []

    for product in products:
        score = 0

        # Rating
        rating = float(product["rating"] or 0)
        score += rating * 20

        # Price preference
        max_price = requirements.max_price

        if max_price is not None:
            price = float(product["selling_price"])

            if price <= max_price:
                score += (max_price - price) / max_price * 20

        # Brand preference
        requested_brand = requirements.brand

        if requested_brand:
            if requested_brand.lower() == str(product["brand"]).lower():
                score += 30

        # Category preference
        requested_category = requirements.category

        if requested_category:
            category = str(product["category"]).lower()

            if requested_category.lower() in category:
                score += 30

        ranked.append({
            "product": product,
            "score": score
        })

    ranked.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked