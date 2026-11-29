# ◈ LLMShield
Local AI security control assessment • Development preview 0.1.0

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
M04, M05 and M09 each have one partially covering control. Other modules are planned. M09 measures producer output shape only. Framework mappings indicate subject matter. External dataset benchmarking, semantic judging, distributed execution, cloud providers, team access, the 14-page Next.js interface and additional report formats remain open. This release assumes trusted single-user loopback deployment. See PROJECT_SPEC.md for the requested end state and ROADMAP.md for acceptance gates.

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
