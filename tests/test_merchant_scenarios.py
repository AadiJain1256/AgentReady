from app.merchant.journey_simulator import (
    JourneySimulator,
    repair_and_retest,
)
from app.merchant.audit import build_audit_record
from app.merchant.readiness import build_readiness_report


simulator = JourneySimulator()


def run_scenario(name, query, inject_missing_selling_price=False):
    journey = simulator.run(
        query,
        limit=1,
        inject_missing_selling_price=inject_missing_selling_price,
    )

    repair_result = repair_and_retest(journey)

    audit = build_audit_record(
        journey.request,
        journey,
        repair_result,
    )

    print(f"\n{name}")
    print("TEST:", audit["test"]["status"])

    diagnosis = audit["diagnosis"]
    fix = audit["fix"]
    retest = audit["retest"]

    print(
        "DIAGNOSIS:",
        diagnosis["failure_type"] if diagnosis else "NONE",
    )

    print(
        "FIX APPLIED:",
        fix["applied"] if fix else "NONE",
    )

    print(
        "RETEST:",
        retest["final_status"] if retest else "NOT REQUIRED",
    )

    print("FINAL:", audit["final_status"])
    return audit


audits = []

audits.append(
    run_scenario(
        "SCENARIO 1 - VALID JOURNEY",
        "I want shoes under ₹2000 with rating above 4",
    )
)

audits.append(
    run_scenario(
        "SCENARIO 2 - MISSING SELLING PRICE",
        "I want shoes under ₹2000 with rating above 4",
        inject_missing_selling_price=True,
    )
)

audits.append(
    run_scenario(
        "SCENARIO 3 - UNFIXABLE CONSTRAINT FAILURE",
        "I want shoes under ₹10 with rating above 4",
    )
)


report = build_readiness_report(audits)

print("\nREADINESS REPORT :", report)