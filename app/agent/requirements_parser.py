import re

from app.agent.requirements import ProductRequirements


def parse_requirements(text: str) -> ProductRequirements:
    text_lower = text.lower()

    max_price = None
    min_rating = None

    price_match = re.search(
        r"(?:under|below|less than|upto|up to)\s*₹?\s*([\d,]+)",
        text_lower,
    )

    if price_match:
        max_price = float(price_match.group(1).replace(",", ""))

    rating_match = re.search(
        r"(?:rating|rated)\s*(?:of|above|over|at least)?\s*(\d+(?:\.\d+)?)",
        text_lower,
    )

    if rating_match:
        min_rating = float(rating_match.group(1))

    query = text_lower

    query = re.sub(
        r"(?:under|below|less than|upto|up to)\s*₹?\s*[\d,]+",
        "",
        query,
    )

    query = re.sub(
        r"(?:with\s+)?(?:a\s+)?(?:rating|rated)\s*(?:of|above|over|at least)?\s*\d+(?:\.\d+)?",
        "",
        query,
    )

    query = re.sub(
        r"\b(i want|i need|looking for|i am looking for|show me|find me)\b",
        "",
        query,
    )

    query = re.sub(r"\s+", " ", query).strip()

    return ProductRequirements(
        query=query,
        max_price=max_price,
        min_rating=min_rating,
    )