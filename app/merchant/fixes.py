from dataclasses import dataclass
@dataclass
class FixResult:
    applied: bool
    field: str=""
    old_value: object=None
    new_value: object=None
    reason: str=""

def fix_missing_selling_price(product):
    """
    Safely repair a missing selling price whe a valid
    retail price is available

    this fix is deliberately deterministic:
    it does nt guess a price
    """

    selling_price=product.get("selling_price")
    retail_price=product.get("retail_price")

    if selling_price is not None:
        return FixResult(
            applied=False,
            reason="Selling price is already present."
        )

    if retail_price is None:
        return FixResult(
            applied=False,
            reason=("Cannot repair selling price because"
            "retail price is also missing."
        ),
        )
    product["selling_price"]=retail_price

    return FixResult(
        applied=True,
        field="selling_price",
        old_value=None,
        new_value=retail_price,
        reason=(
            "selling price restored from available retail price."
        ),
    )


    