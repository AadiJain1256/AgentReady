def build_audit_record(
    request,
    journey_result,
    repair_result,
):
    diagnosis = repair_result.get("diagnosis")
    fix_result = repair_result.get("fix")
    retest = repair_result.get("retest")

    return {
        "request": request,

        "test": {
            "status": journey_result.final_status,
            "steps": [
                {
                    "stage": step.name,
                    "status": step.status,
                    "details": step.details,
                }
                for step in journey_result.steps
            ],
        },

        "diagnosis": (
            {
                "stage": diagnosis.stage,
                "failure_type": diagnosis.failure_type,
                "root_cause": diagnosis.root_cause,
                "fixable": diagnosis.fixable,
                "recommended_action": diagnosis.recommended_action,
            }
            if diagnosis
            else None
        ),

        "fix": (
            {
                "applied": fix_result.applied,
                "field": fix_result.field,
                "old_value": fix_result.old_value,
                "new_value": fix_result.new_value,
                "reason": fix_result.reason,
            }
            if fix_result
            else None
        ),

        "retest": retest,

        "final_status": repair_result["final_status"],
    }