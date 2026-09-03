from app.merchant.journey_simulator import (
    JourneySimulator,
    repair_and_retest,
)
from app.merchant.audit import build_audit_record
from app.merchant.readiness import calculate_readiness


simulator = JourneySimulator()

journey = simulator.run(
    "I want shoes under ₹2000 with rating above 4",
    limit=1,
    inject_missing_selling_price=True,
)

repair_result = repair_and_retest(journey)

audit = build_audit_record(
    journey.request,
    journey,
    repair_result,
)

readiness = calculate_readiness(
    [audit]
)

print("TEST:", audit["test"]["status"])
print(
    "DIAGNOSIS:",
    audit["diagnosis"]["failure_type"],
)
print(
    "FIX APPLIED:",
    audit["fix"]["applied"],
)
print(
    "RETEST:",
    audit["retest"]["final_status"],
)
print(
    "FINAL:",
    audit["final_status"],
)
print("READINESS:", readiness)