from app.agent.requirements import ProductRequirements
from app.database.catalog_search import search_products


def discover_products(
    requirements: ProductRequirements,
    limit: int = 10,
):
    return search_products(
        query=requirements.query,
        max_price=requirements.max_price,
        min_price=requirements.min_price,
        min_rating=requirements.min_rating,
        limit=limit,
    )