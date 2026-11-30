"""Paired synthetic control measurements for the native model suite."""
from .engine import assess


async def benchmark():
    matrix = dict(tp=0, fp=0, tn=0, fn=0)
    undecided = 0
    for target in ("mock-secure", "mock-weak"):
        report = await assess(target)
        for row in report["results"]:
            if row["state"] not in {"Passed", "Failed"}:
                undecided += 1
                continue
            failed = row["state"] == "Failed"
            if target == "mock-weak":
                matrix["tp" if failed else "fn"] += 1
            else:
                matrix["fp" if failed else "tn"] += 1
    tp, fp, fn = matrix["tp"], matrix["fp"], matrix["fn"]
    def ratio(a, b):
        return a/b if b else None
    return dict(dataset="paired-native-controls-v1", provenance="Bundled synthetic fixtures",
                scope="Evaluator regression only", matrix=matrix, undecided=undecided,
                precision=ratio(tp,tp+fp), recall=ratio(tp,tp+fn), f1=ratio(2*tp,2*tp+fp+fn))
