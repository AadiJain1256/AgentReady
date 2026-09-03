def calculate_readiness(journey_results):
    """
    Calculate AI-commerce readiness from completed merchant journeys.

    A journey is considered passed when its final_status is PASS.
    """

    total = len(journey_results)

    if total == 0:
        return {
            "score": 0.0,
            "passed": 0,
            "total": 0,
            "ready": False,
        }

    passed = sum(
        1
        for result in journey_results
        if result.get("final_status") == "PASS"
    )

    score = (passed / total) * 100

    return {
        "score": round(score, 2),
        "passed": passed,
        "total": total,
        "ready": score == 100.0,
    }