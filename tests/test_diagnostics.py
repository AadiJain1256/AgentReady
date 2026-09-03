from app.merchant.journey_simulator import JourneySimulator
from app.merchant.diagnostics import diagnose_journey

def main():
    simulator=JourneySimulator()

    result=simulator.run(
        "I want shoes under ₹2000 with rating above 4"
    )


    diagnosis=diagnose_journey(result)

    print("Journey:", "Pass" if result.passed else "Fail")
    print("Diagnosis:", diagnosis)

    assert result.passed
    assert diagnosis is None

    print("Successfuly journey correctly produces no diagnosis.")

if __name__=="__main__":
    main()