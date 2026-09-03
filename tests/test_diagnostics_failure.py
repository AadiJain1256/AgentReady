from app.merchant.journey_simulator import JourneyResult
from app.merchant.diagnostics import diagnose_journey


def main():
    journey = JourneyResult(
        request="I want shoes under ₹2000 with rating above 4"
    )

    journey.add_step(
        "Requirement Parsing",
        "PASS",
        "Requirements parsed successfully.",
    )

    journey.add_step(
        "Product Retrieval",
        "PASS",
        "Retrieved 10 candidates.",
    )

    journey.add_step(
        "Constraint Validation",
        "FAIL",
        "No products satisfy the requirements.",
    )

    diagnosis = diagnose_journey(journey)

    print("Failure Stage:", diagnosis.stage)
    print("Failure Type:", diagnosis.failure_type)
    print("Root Cause:", diagnosis.root_cause)
    print("Fixable:", diagnosis.fixable)
    print("Recommended Action:", diagnosis.recommended_action)

    assert diagnosis is not None
    assert diagnosis.stage == "Constraint Validation"
    assert diagnosis.failure_type == "CONSTRAINT_VALIDATION_FAILURE"
    assert diagnosis.fixable is False

    print("\nFailure correctly diagnosed.")


if __name__ == "__main__":
    main()