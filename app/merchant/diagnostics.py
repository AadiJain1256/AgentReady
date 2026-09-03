from dataclasses import dataclass


@dataclass
class Diagnosis:
    stage: str
    failure_type: str
    root_cause: str
    fixable: bool
    recommended_action: str


def diagnose_journey(journey_result):
    """
    Diagnose the first failed stage in a merchant journey.

    Returns:
        Diagnosis object if a failure is detected.
        None if the journey passed.
    """

    for step in journey_result.steps:

        if step.status != "FAIL":
            continue

        # -------------------------------------------------
        # Requirement Parsing Failure
        # -------------------------------------------------

        if step.name == "Requirement Parsing":
            return Diagnosis(
                stage=step.name,
                failure_type="REQUIREMENT_PARSING_FAILURE",
                root_cause=step.details,
                fixable=False,
                recommended_action=(
                    "Provide a clearer product request with "
                    "specific requirements."
                ),
            )

        # -------------------------------------------------
        # Product Retrieval Failure
        # -------------------------------------------------

        if step.name == "Product Retrieval":
            return Diagnosis(
                stage=step.name,
                failure_type="RETRIEVAL_FAILURE",
                root_cause=step.details,
                fixable=False,
                recommended_action=(
                    "Relax the product requirements or add "
                    "matching products to the catalog."
                ),
            )

        # -------------------------------------------------
        # Constraint Validation Failure
        # -------------------------------------------------

        if step.name == "Constraint Validation":

            product = journey_result.failed_product

            # Known deterministic merchant defect:
            # selling price missing but retail price exists.
            if (
                product is not None
                and product.get("selling_price") is None
                and product.get("retail_price") is not None
            ):
                return Diagnosis(
                    stage=step.name,
                    failure_type="CONSTRAINT_VALIDATION_FAILURE",
                    root_cause=(
                        "Selling price is missing while "
                        "retail price is available."
                    ),
                    fixable=True,
                    recommended_action=(
                        "Restore the selling price from the "
                        "available retail price."
                    ),
                )

            return Diagnosis(
                stage=step.name,
                failure_type="CONSTRAINT_VALIDATION_FAILURE",
                root_cause=(
                    "Retrieved products do not satisfy all "
                    "customer requirements."
                ),
                fixable=False,
                recommended_action=(
                    "Relax the requirements or add products "
                    "that satisfy the requested constraints."
                ),
            )

        # -------------------------------------------------
        # Ranking Failure
        # -------------------------------------------------

        if step.name == "Ranking":
            return Diagnosis(
                stage=step.name,
                failure_type="RANKING_FAILURE",
                root_cause=step.details,
                fixable=False,
                recommended_action=(
                    "Ensure valid products contain the fields "
                    "required for ranking."
                ),
            )

        # -------------------------------------------------
        # Cart Failure
        # -------------------------------------------------

        if step.name == "Cart":
            return Diagnosis(
                stage=step.name,
                failure_type="CART_FAILURE",
                root_cause=step.details,
                fixable=False,
                recommended_action=(
                    "Ensure the selected product can be "
                    "successfully added to the cart."
                ),
            )

        # -------------------------------------------------
        # Unexpected Journey Failure
        # -------------------------------------------------

        if step.name == "Journey Execution":
            return Diagnosis(
                stage=step.name,
                failure_type="JOURNEY_EXECUTION_FAILURE",
                root_cause=step.details,
                fixable=False,
                recommended_action=(
                    "Inspect the underlying journey execution "
                    "error before retrying."
                ),
            )

        # -------------------------------------------------
        # Unknown Failure
        # -------------------------------------------------

        return Diagnosis(
            stage=step.name,
            failure_type="UNKNOWN_FAILURE",
            root_cause=step.details,
            fixable=False,
            recommended_action=(
                "Inspect the failed journey stage and "
                "correct the underlying issue."
            )
        )
    return None