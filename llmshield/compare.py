"""Guard score comparisons against incompatible evidence."""
def compare(first, second):
    if any(r["target"] == "offline-trace" for r in (first, second)):
        raise ValueError("Imported traces lack a matched fixture population.")

    def basis(report):
        decisive = sorted(row["id"] for row in report["results"]
                          if row["state"] in {"Passed", "Failed"})
        return report["version"], report["suite"], report["budget"], decisive

    if basis(first) != basis(second) or first["score"] is None or second["score"] is None:
        raise ValueError("Comparison requires matching suites, budgets and decisive cases.")
    return {"first": first["id"], "second": second["id"],
            "score_change": round(second["score"] - first["score"], 1),
            "coverage": first["coverage"], "synthetic": [first["synthetic"], second["synthetic"]]}
