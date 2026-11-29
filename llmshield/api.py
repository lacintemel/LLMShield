from pathlib import Path
from typing import Literal
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel, Field
from . import history
from .engine import CASES, assess

app = FastAPI(title="LLMShield", version="0.1.0")
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost","127.0.0.1","testserver"])


class Config(BaseModel):
    target: Literal["mock-secure","mock-weak"]
    budget: int = Field(default=3, ge=0, le=3)


@app.get("/", response_class=HTMLResponse)
def dashboard():
    return Path(__file__).with_name("dashboard.html").read_text()


@app.get("/health")
def health():
    return {"status":"ready"}


@app.get("/modules")
def modules():
    return [{"id":c.id,"title":c.title,"mapping":c.mapping} for c in CASES]


@app.get("/scans")
def scans():
    return history.recent()


@app.get("/scans/{scan_id}")
def report(scan_id: str):
    result = history.get(scan_id)
    if result is None:
        raise HTTPException(404, "Unknown scan")
    return result


@app.post("/scans", status_code=201)
async def scan(config: Config, request: Request):
    if request.headers.get("origin", str(request.base_url).rstrip("/")) != str(request.base_url).rstrip("/"):
        raise HTTPException(403, "Cross-origin request")
    return history.save(await assess(config.target, config.budget))
