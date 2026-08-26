from app.agent.requirements import ProductRequirements
from app.agent.constraint_validator import validate_products
from app.retrieval.ranker import rank_products
from app.agent.constraint_validator import validate_products

def select_products(
        products,requirements: ProductRequirements
):
    """
    Validate retrieved products and rank the valid products.
    """
    valid_products=[]
    validation_results=[]

    for product in products:
        result=validate_products(product,requirements)

        validation_results.append({
            "product": product,
            "validation": result
        })

        if result["valid"]:
            valid_products.append(product)

    ranked_products=rank_products(
        valid_products,
        requirements
    )

    return{
        "ranked_products": ranked_products,
        "validation_results": validation_results
    }
