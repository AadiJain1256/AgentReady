from app.agent.requirements_parser import parse_requirements
from app.agent.product_discovery import discover_products
from app.retrieval.selector import select_products
from app.commerce.cart import Cart
from app.retrieval.selector import select_products


def shop(user_request: str, limit: int = 10):
    """
    Execute the product discovery and cart portion
    of the AI Commerce Agent.

    Flow:
        Natural language
        -> Requirements
        -> Retrieval
        -> Validation
        -> Ranking
        -> Cart
    """

    # 1. Understand customer requirements
    requirements = parse_requirements(user_request)

    # 2. Retrieve candidate products
    products = discover_products(
        requirements,
        limit=limit,
    )

    # 3. Validate and rank products
    selection = select_products(
        products,
        requirements,
    )

    ranked_products = selection["ranked_products"]

    # 4. Create cart
    cart = Cart()

    # 5. Add the best valid product
    if ranked_products:
        selected_product = ranked_products[0]["product"]

        cart.add_product(
            selected_product
        )

    return {
        "request": user_request,
        "requirements": requirements,
        "retrieved_products": products,
        "ranked_products": ranked_products,
        "validation_results": selection["validation_results"],
        "cart": cart,
    }
def retest_product(self, product, request):
    """
    Revalidate the repaired product using the existing
    production selection/validation logic.
    """

    agent_result = shop(request, limit=1)

    requirements = agent_result["requirements"]

    selection = select_products(
        [product],
        requirements,
    )

    validation_results = selection["validation_results"]

    return any(
        item.get("validation", {}).get("valid") is True
        for item in validation_results
    )