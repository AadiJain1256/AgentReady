from app.agent.requirements_parser import parse_requirements
from app.agent.product_discovery import discover_products
from app.retrieval.selector import select_products
from app.commerce.cart import Cart


def shop(user_request: str, limit: int = 10):
    """
    Execute the product discovery portion of the AI Commerce Agent.
    """

    requirements = parse_requirements(user_request)

    products = discover_products(
        requirements,
        limit=limit,
    )

    selection = select_products(
        products,
        requirements,
    )

    cart = Cart()

    ranked_products = selection["ranked_products"]

    if ranked_products:
        selected_product = ranked_products[0]["product"]
        cart.add_product(selected_product)

    return {
        "request": user_request,
        "requirements": requirements,
        "retrieved_products": products,
        "ranked_products": ranked_products,
        "validation_results": selection["validation_results"],
        "cart": cart,
    }