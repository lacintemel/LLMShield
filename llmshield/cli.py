import argparse
import asyncio
import csv
import json
import sys
from pathlib import Path
from .traces import RULES
from .imports import review_json
from .conversations import CONTROLS
from .gate import gate
from .reporting import html_report, markdown_report, sarif_report
from .benchmark import benchmark
from .compare import compare
from . import history
from .engine import assess, CASES


def main():
    parser = argparse.ArgumentParser(prog="llmshield")
    subs = parser.add_subparsers(dest="command", required=True)
    scan = subs.add_parser("scan")
    scan.add_argument("--target", choices=["mock-secure","mock-weak","ollama"], default="mock-secure")
    scan.add_argument("--model")
    scan.add_argument("--budget", type=int, default=3)
    trace = subs.add_parser("review")
    trace.add_argument("file", type=Path)
    subs.add_parser("benchmark")
    listing = subs.add_parser("history")
    listing.add_argument("--before", metavar="SCAN_ID", help="Show up to 50 assessments older than this scan")
    subs.add_parser("modules")
    report = subs.add_parser("report")
    report.add_argument("id")
    report.add_argument("--format", choices=["json","csv","html","markdown","sarif"], default="json")
    check = subs.add_parser("gate")
    check.add_argument("id")
    check.add_argument("--min-score", type=float, default=100)
    check.add_argument("--min-coverage", type=float, default=100)
    comparison = subs.add_parser("compare")
    comparison.add_argument("first")
    comparison.add_argument("second")
    args = parser.parse_args()
    if args.command == "scan":
        try:
            result = history.save(asyncio.run(assess(args.target, args.budget, args.model)))
        except ValueError as error:
            parser.error(str(error))
    elif args.command == "review":
        try:
            with args.file.open("rb") as file:
                data = file.read(1048577)
            if len(data) > 1048576:
                parser.error("Trace exceeds one MiB")
            result = history.save(review_json(data))
        except (OSError, ValueError):
            parser.error("Cannot read trace or trace schema is invalid")
    elif args.command == "gate":
        saved = history.get(args.id)
        if saved is None:
            parser.error("Unknown scan")
        try:
            decision = gate(saved, args.min_score, args.min_coverage)
        except ValueError as error:
            parser.error(str(error))
        print(json.dumps(decision, indent=2))
        raise SystemExit(0 if decision["passed"] else 1)
    elif args.command == "compare":
        left, right = history.get(args.first), history.get(args.second)
        if not left or not right:
            parser.error("Unknown scan")
        try:
            result = compare(left, right)
        except ValueError as error:
            parser.error(str(error))
    elif args.command == "modules":
        result = [{ "id":c.id,"title":c.title} for c in (*CASES, *RULES)] + [
            dict(id=i,title=t) for i,t,_,_ in CONTROLS]
    elif args.command == "benchmark":
        result = asyncio.run(benchmark())
    elif args.command == "history":
        try:
            result = history.recent(args.before)
        except ValueError as error:
            parser.error(str(error))
    else:
        result = history.get(args.id)
        if not result:
            parser.error("Unknown scan")
        if args.format == "markdown":
            print(markdown_report(result))
            return
        if args.format == "html":
            print(html_report(result))
            return
        if args.format == "csv":
            writer = csv.DictWriter(sys.stdout, fieldnames=result["results"][0].keys())
            writer.writeheader()
            writer.writerows(result["results"])
            return
        if args.format == "sarif":
            result = sarif_report(result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
