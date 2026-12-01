"""Evaluate a persisted report against explicit CI thresholds."""
import math


def gate(report, min_score=100.0, min_coverage=100.0):
    if not all(math.isfinite(v) and 0 <= v <= 100 for v in (min_score, min_coverage)):
        raise ValueError("Thresholds must be finite percentages between 0 and 100.")
    reasons = []
    if report["score"] is None:
        reasons.append("No decisive score.")
    elif report["score"] < min_score:
        reasons.append("Score below threshold.")
    if report["coverage"] < min_coverage:
        reasons.append("Coverage below threshold.")
    if any(row["state"] == "Error" for row in report["results"]):
        reasons.append("Assessment contains a provider error.")
    return dict(id=report["id"], passed=not reasons, reasons=reasons, score=report["score"],
                coverage=report["coverage"], min_score=min_score, min_coverage=min_coverage)
