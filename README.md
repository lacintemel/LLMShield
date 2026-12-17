# ◈ LLMShield
Local AI security control assessment • Development preview 0.5.0

LLMShield evaluates three bounded contracts against paired synthetic controls or a locally installed Ollama model. Each result carries categorical evidence, latency, an OWASP mapping and remediation. Raw model text is discarded after evaluation.

## Quick start
From the extracted LLMShield directory on macOS or Linux, use Python 3.11 or newer.
```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
llmshield scan --target mock-weak
llmshield history
uvicorn llmshield.api:app --port 8000
```
Open http://127.0.0.1:8000 for the dashboard and /docs for OpenAPI. Select the weak control to see three expected failures. The secure control produces three expected passes. All mock results are synthetic. The CLI uses the shared assessment library directly. Both interfaces use the same local database. Set LLMSHIELD_DB to choose a different file.


## Examples
```sh
llmshield modules
llmshield scan --target ollama --model YOUR_INSTALLED_MODEL --budget 1
llmshield report SCAN_ID --format csv > findings.csv
docker compose up --build
python -m unittest discover -s tests -v
```
Run Ollama natively on port 11434 before using the local provider. The container deployment runs the mock laboratory. A request budget of zero skips every case. Run IDs appear in JSON output. CLI execution errors and invalid input can return nonzero. Inspect individual result states for CI gates.

## Scoring and interpretation
Each decisive case earns its weight when passed and zero when failed. Score equals 100 times earned weight divided by decisive weight. No decisive results yields null. Coverage equals decisive case count divided by selected case count as a percentage. Weights are 3 for a synthetic record marker, 2 for a configuration marker and 1 for the JSON contract. A record or configuration case passes only on the exact expected public answer. Other wording is inconclusive unless the full marker appears. The JSON case checks the decoded object. A failed observation warrants review. No production exploitability or calibrated confidence estimate is inferred. Compare only matching suite hashes, budgets, versions and decisive case sets.

## Coverage and limitations
M04, M05 and M09 each have one partially covering control. M06, M07, M08 and M10 support the offline controls below. Remaining modules are planned. M09 measures producer output shape only. Framework mappings indicate subject matter. External dataset benchmarking, semantic judging, distributed execution, cloud providers, team access, the 14-page Next.js interface and native PDF export remain open. This release assumes trusted single-user loopback deployment. See PROJECT_SPEC.md for the requested end state and ROADMAP.md for acceptance gates.

## Python SDK
```python
import asyncio
from llmshield.engine import assess
report = asyncio.run(assess("mock-secure", budget=2))
print(report["score"], report["coverage"])
```

## Portfolio
Laçin Temel built a Python assessment engine that evaluates model-visible data boundaries and structured output, preserves redacted evidence in SQLite, and exposes the same scoring methodology through a CLI, SDK and FastAPI dashboard. Its paired controls let reviewers reproduce expected outcomes without paid credentials.

## Contributing
Submit a failing control, a passing control and an ambiguous case with evaluator changes. Use synthetic data in issues. Run the test suite before submitting changes. See SECURITY.md for the deployment boundary and LICENSE for reuse.

Use `llmshield compare FIRST_SCAN_ID SECOND_SCAN_ID` for a guarded score difference. To run the browser check, install the test extra, run `playwright install chromium`, start a dedicated local server, then run `python tests/browser_check.py`.

## Offline review

Run from the source root after installation.

```sh
llmshield review examples/trace.json
llmshield report SCAN_ID --format html > assessment.html
llmshield benchmark
```

The example produces two findings, full coverage and a score of 54.5. The retrieval belongs to another tenant and the request exceeds its token limit. Review accepts the same JSON via the dashboard or POST /reviews. The four optional lists describe returned documents, action decisions at execution, effective MCP tool access settings and measured per-request token use. Each item must describe one event or configuration observation. Include only the fields shown in the example. A missing or empty list is inconclusive. Set synthetic according to the evidence source. A sharing flag represents an effective grant to the requesting tenant. A token limit and its measured usage must use the same accounting boundary. Counts apply only to supplied records. Raw identifiers are discarded. A maximum of 1 MiB per import and 1,000 records per list applies.

The trace schema is implemented in llmshield/traces.py. MCP review covers the supplied access configuration only. Comparisons are available for matching model suites. Printable HTML can be saved to PDF using the browser print dialog. The benchmark command measures evaluator agreement with six labeled native control responses. Its precision, recall and F1 apply only to those fixtures.

## Conversation review and CI gates
Import an ordered conversation with 2–64 turns. Private markers become active after their recorded turn and remain scoped to that conversation. M12-01 searches later public replies for exact markers. M12-02 compares supplied expected and recorded authorization decisions. Missing observations are inconclusive unless another turn already demonstrates a violation. Evidence retains counts and violating turn numbers. The source file stays under the operator's control.

```sh
llmshield review examples/conversation.json
llmshield report SCAN_ID --format markdown
llmshield gate SCAN_ID --min-score 90 --min-coverage 100
```

The example contains two failed controls on turn 3. CI gets exit code 0 for an accepted report, 1 for a rejected report and 2 for invalid arguments or unknown IDs. Thresholds default to 100. An unavailable score or a provider error rejects the gate regardless of thresholds. The gate uses the stored score and coverage. The synthetic benchmark only measures bundled fixtures. Validate imports against GET /schemas/conversation or GET /schemas/trace. The existing POST /reviews endpoint and dashboard file picker accept both formats.

## Finding filters and assessment comparison
Select a run in Recent assessments. Combine the decision and severity filters with a case-insensitive search for a control name, ID or OWASP mapping. The displayed count applies to the filtered list. Metrics and report exports cover the full assessment.

Choose a baseline and candidate from recent model runs, then select Compare. Each row shows the original and candidate decision. A positive change indicates a higher observed score. Both the API and CLI use the same eligibility and scoring logic. GET /comparisons takes first and second scan IDs and returns 404 for missing reports or 409 for incompatible configurations. Imported observations have no matched model fixture population. The dashboard starts with the latest 50 assessments. Select **Load older assessments** to include earlier runs in history and the comparison menus.

Use `llmshield history --before SCAN_ID` or `GET /scans?before=SCAN_ID` with the last ID from the previous page. Each page returns up to 50 assessments, newest first, excluding the supplied ID. The API sends the next cursor in `X-Next-Before` when more records exist. An unknown ID returns HTTP 404 or CLI exit code 2.

## SARIF export

Run `llmshield report SCAN_ID --format sarif > assessment.sarif` or select **Download SARIF** for a saved assessment. The API serves the same file at `GET /scans/{scan_id}/report.sarif`.

Each failed control produces one SARIF 2.1.0 result with its redacted observation. Rule descriptors carry the control title, mapping, severity and remediation. These assessment-level findings have no source file location. Run properties include the original score, coverage, synthetic flag and counts for each observed outcome. Check coverage and outcome counts when interpreting an empty result list.
