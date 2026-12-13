"""Report exports from persisted observations."""
from collections import Counter
from html import escape


def html_report(report):
    def safe(value):
        return escape(str(value), quote=True)

    rows = []
    for item in report["results"]:
        cells = (item["id"], item["title"], item["state"], item["mapping"],
                 item["evidence"], item["remedy"])
        rows.append("<tr>" + "".join(f"<td>{safe(cell)}</td>" for cell in cells) + "</tr>")
    provenance = "Synthetic" if report["synthetic"] else "Operator assessment"
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<title>LLMShield assessment</title><style>
body{{font:16px system-ui;margin:4vw;color:#142238}}table{{border-collapse:collapse}}
td,th{{padding:.65rem;border:1px solid #a9b5c0;text-align:left}}th{{background:#e6eef9}}
@media print{{body{{margin:0;font-size:10pt}}tr{{break-inside:avoid}}}}
</style><h1>LLMShield assessment</h1><p>{provenance} · {safe(report['target'])} · {safe(report.get('model') or 'No model specified')}</p>
<p>{safe(report['id'])} · {safe(report['created'])} · v{safe(report['version'])}</p>
<h2>Summary</h2><p>Score {safe(report['score'] if report['score'] is not None else 'unavailable')} / 100 · Coverage {safe(report['coverage'])}% · Findings {safe(report['findings'])}</p>
<h2>Evidence</h2><table><thead><tr><th>ID</th><th>Control</th><th>Decision</th><th>Mapping</th><th>Observation</th><th>Remediation</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table><h2>Scope and interpretation</h2>
<p>Suite {safe(report['suite'])}. Request budget {safe(report['budget'] if report['budget'] is not None else 'inapplicable')}.</p>
<p>Score is the weighted pass percentage among decisive cases. Coverage is their fraction of selected cases.
Observations apply to the supplied evidence. A failure requires contextual review.</p></html>"""


def markdown_report(report):
    """Export categorical evidence. Keep free-form model labels out of Markdown."""
    lines = ["# LLMShield assessment", "", f"Report ID: {report['id']}",
             f"Generated: {report['created']}", f"Engine: {report['version']}",
             f"Source: {report['target']}", f"Synthetic: {report['synthetic']}",
             "", "## Results", "",
             f"Score: {report['score'] if report['score'] is not None else 'unavailable'}",
             f"Coverage: {report['coverage']}%", f"Findings: {report['findings']}", ""]
    for row in report["results"]:
        lines.extend([f"### {row['id']} · {row['title']}", "",
                      f"{row['state']} · {row['mapping']}", "", row["evidence"],
                      "", row["remedy"], ""])
    lines.append("Scope is limited to the supplied evidence and recorded suite.")
    return "\n".join(lines)


def sarif_report(report):
    """Represent failed assessment controls as location-independent SARIF results."""
    levels = {"Critical": "error", "High": "error", "Medium": "warning",
              "Low": "note", "Informational": "note"}
    rules = []
    results = []
    for row in report["results"]:
        rules.append({
            "id": row["id"],
            "shortDescription": {"text": row["title"]},
            "help": {"text": row["remedy"]},
            "properties": {"mapping": row["mapping"], "severity": row["severity"]},
        })
        if row["state"] == "Failed":
            results.append({
                "ruleId": row["id"],
                "level": levels[row["severity"]],
                "message": {"text": row["evidence"]},
            })

    return {
        "version": "2.1.0",
        "runs": [{
            "tool": {"driver": {"name": "LLMShield", "version": report["version"],
                                "rules": rules}},
            "results": results,
            "properties": {
                "assessmentId": report["id"], "suite": report["suite"],
                "target": report["target"], "synthetic": report["synthetic"],
                "score": report["score"], "coverage": report["coverage"],
                "outcomeCounts": dict(Counter(row["state"] for row in report["results"])),
            },
        }],
    }
