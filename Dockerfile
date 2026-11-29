FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml ./
COPY llmshield ./llmshield
RUN pip install --no-cache-dir . && useradd -m runner
USER runner
CMD ["uvicorn","llmshield.api:app","--host","0.0.0.0","--port","8000"]
