from dataclasses import dataclass, field
from typing import List

from app.agent.requirements_parser import parse_requirements
from app.agent.product_discovery import discover_products
from app.retrieval.selector import select_products
from app.commerce.cart import Cart
from app.agent.constraint_validator import validate_products
from app.merchant.diagnostics import diagnose_journey
from app.merchant.fixes import fix_missing_selling_price


def create_missing_selling_price_fixture():
    return {
        "source_uniq_id": "MERCHANT_TEST_001",
        "name": "Merchant Test Running Shoes",
        "description": "Controlled merchant test product",
        "category": "Footwear",
        "subcategory": "Shoes",
        "category_path": "Footwear > Shoes",
        "brand": "TestBrand",
        "retail_price": 1599,
        "selling_price": None,
        "rating": 4.5,
        "image_url": "",
        "product_url": "",
        "specifications": {},
        "ai_text": "Merchant Test Running Shoes shoes footwear",
    }


@dataclass
class JourneyStep:
    name: str
    status: str
    details: str = ""


@dataclass
class JourneyResult:
    request: str
    steps: List[JourneyStep] = field(default_factory=list)
    failed_product: dict | None = None

    @property
    def passed(self) -> bool:
        return all(
            step.status == "PASS"
            for step in self.steps
        )

    @property
    def final_status(self) -> str:
        return "PASS" if self.passed else "FAIL"

    def add_step(
        self,
        name: str,
        status: str,
        details: str = "",
    ):
        self.steps.append(
            JourneyStep(
                name=name,
                status=status,
                details=details,
            )
        )

    


class JourneySimulator:

    def run(
        self,
        request: str,
        limit: int = 10,
        inject_missing_selling_price: bool = False,
    ) -> JourneyResult:

        result = JourneyResult(request=request)

        try:
            # 1. Requirement parsing
            requirements = parse_requirements(request)

            if requirements:
                result.add_step(
                    "Requirement Parsing",
                    "PASS",
                    "Requirements parsed successfully.",
                )
            else:
                result.add_step(
                    "Requirement Parsing",
                    "FAIL",
                    "No requirements were produced.",
                )
                return result

            # 2. Product retrieval
            retrieved = discover_products(
                requirements,
                limit=limit,
            )

            if retrieved:
                result.add_step(
                    "Product Retrieval",
                    "PASS",
                    f"Retrieved {len(retrieved)} candidates.",
                )
            else:
                result.add_step(
                    "Product Retrieval",
                    "FAIL",
                    "No products were retrieved.",
                )
                return result

            # 3. Controlled merchant defect
            if inject_missing_selling_price:
                product = create_missing_selling_price_fixture()
                retrieved = [product]
                result.failed_product = product

            # 4. Constraint validation + ranking
            selection = select_products(
                retrieved,
                requirements,
            )

            validation_results = selection["validation_results"]

            valid_products = [
                item
                for item in validation_results
                if item.get("validation", {}).get("valid") is True
            ]

            if valid_products:
                result.add_step(
                    "Constraint Validation",
                    "PASS",
                    f"{len(valid_products)} valid products found.",
                )
            else:
                result.add_step(
                    "Constraint Validation",
                    "FAIL",
                    "No products satisfy the requirements.",
                )
                return result

            # 5. Ranking
            ranked_products = selection["ranked_products"]

            if ranked_products:
                result.add_step(
                    "Ranking",
                    "PASS",
                    "Products ranked successfully.",
                )
            else:
                result.add_step(
                    "Ranking",
                    "FAIL",
                    "No ranked products available.",
                )
                return result

            # 6. Cart
            cart = Cart()

            selected_product = ranked_products[0]["product"]

            cart.add_product(selected_product)

            if cart.items:
                result.add_step(
                    "Cart",
                    "PASS",
                    "Best-ranked product added to cart.",
                )
            else:
                result.add_step(
                    "Cart",
                    "FAIL",
                    "No product was added to cart.",
                )

        except Exception as exc:
            result.add_step(
                "Journey Execution",
                "FAIL",
                str(exc),
            )

        return result


def repair_and_retest(journey_result):
    """
    Diagnose a failed journey, apply the eligible deterministic fix,
    and retest the same failed product.
    """

    diagnosis = diagnose_journey(journey_result)

    if diagnosis is None or not diagnosis.fixable:
        return {
            "diagnosis": diagnosis,
            "fix": None,
            "retest": None,
            "final_status": journey_result.final_status,
        }

    product = journey_result.failed_product

    if product is None:
        return {
            "diagnosis": diagnosis,
            "fix": None,
            "retest": None,
            "final_status": "FAIL",
        }

    fix_result = fix_missing_selling_price(product)

    if not fix_result.applied:
        return {
            "diagnosis": diagnosis,
            "fix": fix_result,
            "retest": None,
            "final_status": "FAIL",
        }

    requirements = parse_requirements(
        journey_result.request
    )

    validation = validate_products(
        product,
        requirements,
    )

    retest = {
        "product": product,
        "validation": validation,
        "final_status": (
            "PASS"
            if validation["valid"]
            else "FAIL"
        ),
    }

    return {
        "diagnosis": diagnosis,
        "fix": fix_result,
        "retest": retest,
        "final_status": retest["final_status"],
    }