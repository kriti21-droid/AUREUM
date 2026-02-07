def generate_report(scores):
    total = len(scores)

    if total == 0:
        return {"message": "No answers evaluated."}

    avg = lambda k: round(sum(s[k] for s in scores) / total, 2)

    return {
        "average_scores": {
            "clarity": avg("clarity"),
            "structure": avg("structure"),
            "completeness": avg("completeness"),
            "confidence": avg("confidence")
        },
        "overall_feedback": (
            "Use the STAR method consistently, clearly explain your actions, "
            "highlight outcomes, and speak with confident ownership."
        )
    }
