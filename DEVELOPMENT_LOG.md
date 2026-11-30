# Development log
Started from an empty project tree. Selected an installable local-first package and single-process API to deliver the mock-to-report workflow before adding distributed workers.

Nine unittest methods passed on Linux with Python 3.12.14. Tests cover paired controls, empty and ambiguous responses, budgets, API origin validation, history, evidence redaction, the Ollama transport contract and provider errors, CLI CSV export and comparison eligibility. Uvicorn started. The Playwright run stopped before page load because the system Chromium launcher points to a missing binary. Real Ollama inference, Docker, macOS and browser rendering remain unverified. No coverage percentage was measured.

0.2.0 — Fourteen automated tests passed on Linux. Cases include strict trace validation, input size and origin checks, evidence minimization, reversed controls and HTML escaping. Chromium, Docker, live Ollama and macOS checks remain outstanding.
