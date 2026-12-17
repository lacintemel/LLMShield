from pathlib import Path
from typing import Literal
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import HTMLResponse, JSONResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel, Field
from . import __version__
from .traces import RULES, Trace
from .imports import review_json
from .conversations import CONTROLS, Conversation
from .reporting import html_report, sarif_report
from . import history
from .engine import CASES, assess

app = FastAPI(title="LLMShield", version=__version__)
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
    return [{"id":c.id,"title":c.title,"mapping":c.mapping} for c in (*CASES,*RULES)] + [
        dict(id=i,title=t,mapping=m) for i,t,m,_ in CONTROLS]


@app.get("/scans")
def scans(response: Response, before: str | None = None):
    try:
        reports, has_more = history.history_page(before)
    except ValueError as error:
        raise HTTPException(404, str(error)) from error
    if has_more:
        response.headers["X-Next-Before"] = reports[-1]["id"]
    return reports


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


@app.get("/scans/{scan_id}/report", response_class=HTMLResponse)
def export_report(scan_id: str):
    return html_report(report(scan_id))


class SarifResponse(JSONResponse):
    media_type = "application/sarif+json"


@app.get("/scans/{scan_id}/report.sarif", response_class=SarifResponse)
def export_sarif(scan_id: str):
    saved = report(scan_id)
    return SarifResponse(sarif_report(saved), headers={
        "Content-Disposition": f'attachment; filename="llmshield-{saved["id"]}.sarif"'
    })


@app.post("/reviews", status_code=201)
async def review_trace(request: Request):
    if request.headers.get("origin", str(request.base_url).rstrip("/")) != str(request.base_url).rstrip("/"):
        raise HTTPException(403, "Cross-origin request")
    data = bytearray()
    async for block in request.stream():
        if len(data) + len(block) > 1048576:
            raise HTTPException(413, "Trace exceeds one MiB")
        data.extend(block)
    try:
        result = review_json(data)
    except ValueError:
        raise HTTPException(422, "Invalid trace schema") from None
    return history.save(result)


@app.get("/schemas/{kind}")
def evidence_schema(kind: Literal["trace", "conversation"]):
    schema = Conversation if kind == "conversation" else Trace
    return schema.model_json_schema()


@app.get("/comparisons")
def comparison(first: str, second: str):
    from .compare import compare
    left, right = report(first), report(second)
    try:
        return compare(left, right)
    except ValueError as error:
        raise HTTPException(409, str(error)) from None


@app.get("/assets/{name}")
def dashboard_asset(name: Literal["dashboard.css", "dashboard.js"]):
    from fastapi.responses import FileResponse
    return FileResponse(Path(__file__).with_name(name),
                        media_type="text/css" if name.endswith(".css") else "text/javascript")
