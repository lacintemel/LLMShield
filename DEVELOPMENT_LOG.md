# Development log
Started from an empty project tree. Selected an installable local-first package and single-process API to deliver the mock-to-report workflow before adding distributed workers.

Nine unittest methods passed on Linux with Python 3.12.14. Tests cover paired controls, empty and ambiguous responses, budgets, API origin validation, history, evidence redaction, the Ollama transport contract and provider errors, CLI CSV export and comparison eligibility. Uvicorn started. The Playwright run stopped before page load because the system Chromium launcher points to a missing binary. Real Ollama inference, Docker, macOS and browser rendering remain unverified. No coverage percentage was measured.

0.2.0 — Fourteen automated tests passed on Linux. Cases include strict trace validation, input size and origin checks, evidence minimization, reversed controls and HTML escaping. Chromium, Docker, live Ollama and macOS checks remain outstanding.
0.3.0 — Linux verification passed 19 automated tests. The built wheel was installed in a fresh virtual environment using host dependencies. The CLI smoke check exercised review, Markdown export and gate exit codes 0, 1 and 2. No live model, browser, container or macOS execution was verified in this milestone.

0.4.0 — 22 Linux tests passed. CLI and API produced identical comparison JSON for two persisted controls. The installed wheel served all dashboard assets. Node validated JavaScript syntax. The local environment lacked a Playwright browser executable, and the separate browser session could not reach this service. The expanded Chromium workflow is configured for CI and remains unverified here.

0.5.0 — All 24 unit and API tests passed on macOS. Four exports passed SARIF 2.1.0 schema validation, covering a failed model assessment, an exhausted budget, a trace and a conversation. Chromium verified that downloading a filtered assessment includes all three findings.
