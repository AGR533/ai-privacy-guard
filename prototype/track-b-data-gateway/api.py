"""HTTP API for the gateway.

Run:  uvicorn api:app --reload
Try:  curl -X POST localhost:8000/check -H "Content-Type: application/json" \
           -d '{"prompt": "Email maria@example.com about the invoice"}'
Docs: http://localhost:8000/docs
"""
from fastapi import FastAPI
from pydantic import BaseModel

import audit
import engine

app = FastAPI(title="AI Privacy Guard gateway", version="0.1.0")


class CheckRequest(BaseModel):
    prompt: str
    user: str = "demo-user"
    destination: str = "external-ai"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/check")
def check(req: CheckRequest):
    result = engine.check(req.prompt)
    audit.record(req.prompt, result, req.user, req.destination)
    return result


@app.get("/audit")
def audit_log():
    return audit.read_all()
