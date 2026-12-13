# Compatibility
LLMShield 0.4.0 installed successfully in a clean Python 3.12.13 virtual environment on Apple Silicon running macOS 26.7.3. All 22 tests passed against the installed package. The CLI smoke test ran outside the checkout and verified mock scan persistence, conversation review, Markdown export and gate exit codes 0, 1 and 2. The Ollama test used a transport fixture. Live model inference on Apple Silicon remains open.

## Earlier Linux verification

The development host provides Python 3.12, FastAPI, HTTPX, Uvicorn and system Chromium. SQLite ships with Python. The core uses CPU only. Docker and Ollama executables were absent. macOS and Linux are intended targets. PostgreSQL, Redis, Celery, Alembic and the Next.js frontend remain scale-up work. The packaged interface uses static HTML and native browser APIs.
 
Reference points for later integration qualification are https://garak.ai/, https://azure.github.io/PyRIT/ and https://www.promptfoo.dev/docs/. No external benchmark code or dataset is bundled. Versions and licenses remain to be qualified for any integration. The native chat contract follows https://docs.ollama.com/api/chat. Case mappings use https://genai.owasp.org/llm-top-10/.
