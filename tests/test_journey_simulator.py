from app.merchant.journey_simulator import JourneySimulator


def main():
    simulator = JourneySimulator()

    result = simulator.run(
        "I want shoes under ₹2000 with rating above 4"
    )

    print("\nREQUEST:")
    print(result.request)

    print("\nJOURNEY RESULTS:")

    for step in result.steps:
        print(
            f"{step.status:4} | "
            f"{step.name:25} | "
            f"{step.details}"
        )

    print("\nOVERALL:", "PASS" if result.passed else "FAIL")


if __name__ == "__main__":
    main()