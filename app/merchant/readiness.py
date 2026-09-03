def calculate_readiness(journey_results):
    total = len(journey_results)
    passed = sum(
        1 for journey in journey_results
        if journey["final_status"] == "PASS"
    )

    score = round((passed / total) * 100, 2) if total else 0.0

    return {
        "score": score,
        "passed": passed,
        "total": total,
        "ready": score == 100.0,
    }


def build_readiness_report(journey_results):
    readiness = calculate_readiness(journey_results)

    return {
        "readiness": readiness,
        "journeys": [
            {
                "request": journey["request"],
                "test_status": journey["test"]["status"],
                "final_status": journey["final_status"],
            }
            for journey in journey_results
        ],
    }