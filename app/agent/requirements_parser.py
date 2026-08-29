import re

from app.agent.requirements import ProductRequirements


KNOWN_BRANDS = [
    "nike",
    "adidas",
    "puma",
    "reebok",
    "asics",
    "bata",
    "skechers",
    "campus",
    "sparx",
    "woodland",
]

KNOWN_CATEGORIES = [
    "shoes",
    "shirts",
    "t-shirts",
    "jeans",
    "trousers",
    "watches",
    "bags",
    "sandals",
    "jackets",
    "dresses",
    "sarees",
    "kurta",
    "headphones",
    "laptops",
    "mobiles",
]


def parse_requirements(text: str) -> ProductRequirements:
    text_lower = text.lower().strip()

    max_price = None
    min_price = None
    min_rating = None
    brand = None
    category = None

    # --------------------------------
    # Minimum rating
    # --------------------------------
    rating_match = re.search(
        r"(?:with\s+)?(?:a\s+)?"
        r"(?:rating|rated)"
        r"\s*(?:of|above|over|at least)?"
        r"\s*(\d+(?:\.\d+)?)",
        text_lower,
    )

    if rating_match:
        min_rating = float(
            rating_match.group(1)
        )

    # --------------------------------
    # Maximum price
    # --------------------------------
    max_price_match = re.search(
        r"(?:under|below|less than|upto|up to)"
        r"\s*₹?\s*([\d,]+)",
        text_lower,
    )

    if max_price_match:
        max_price = float(
            max_price_match.group(1).replace(",", "")
        )

    # --------------------------------
    # Minimum price
    # --------------------------------
    min_price_match = re.search(
        r"(?:above|over|more than|starting from)"
        r"\s*₹?\s*([\d,]+)"
        r"\s*(?:rupees?|rs\.?|₹)?"
        r"(?:\s*(?:price|budget|cost))?",
        text_lower,
    )

    # Prevent "rating above 4" from becoming
    # a minimum-price constraint.
    if min_price_match and not rating_match:
        min_price = float(
            min_price_match.group(1).replace(",", "")
        )

    # --------------------------------
    # Brand extraction
    # --------------------------------
    for known_brand in KNOWN_BRANDS:
        if re.search(
            rf"\b{re.escape(known_brand)}\b",
            text_lower,
        ):
            brand = known_brand
            break

    # --------------------------------
    # Category extraction
    # --------------------------------
    for known_category in KNOWN_CATEGORIES:
        if re.search(
            rf"\b{re.escape(known_category)}\b",
            text_lower,
        ):
            category = known_category
            break

    # --------------------------------
    # Build retrieval query
    # --------------------------------
    query = text_lower

    # Remove maximum-price phrase
    if max_price_match:
        query = query.replace(
            max_price_match.group(0),
            "",
        )

    # Remove minimum-price phrase
    if min_price_match and min_price is not None:
        query = query.replace(
            min_price_match.group(0),
            "",
        )

    # Remove rating phrase
    if rating_match:
        query = query.replace(
            rating_match.group(0),
            "",
        )

    # Remove conversational phrases
    query = re.sub(
        r"\b(i want|i need|looking for|"
        r"i am looking for|show me|find me)\b",
        "",
        query,
    )

    # Clean whitespace
    query = re.sub(
        r"\s+",
        " ",
        query,
    ).strip()

    return ProductRequirements(
        query=query,
        max_price=max_price,
        min_price=min_price,
        min_rating=min_rating,
        category=category,
        brand=brand,
    )