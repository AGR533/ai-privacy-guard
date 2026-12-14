"""HTTP API for the gateway.

Run from the repo root:  uvicorn apps.api:app --reload
Docs: http://localhost:8000/docs

POST /check  -> decision and the protected text only (nothing sent to an AI)
POST /chat   -> full round trip: protect, send to the AI, restore the answer
GET  /audit  -> audit log (no prompt text, no real values)
"""
from fastapi import FastAPI
from pydantic import BaseModel

from privacy_guard import audit, engine, gateway

app = FastAPI(title="AI Privacy Guard gateway", version="0.2.0")


class Request(BaseModel):
    prompt: str
    user: str = "demo-user"
    destination: str = "external-ai"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/check")
def check(req: Request):
    result = engine.check(req.prompt)
    vault = result.pop("vault")
    audit.record(req.prompt, result, req.user, req.destination, tokens=len(vault))
    return result


@app.post("/chat")
def chat(req: Request):
    return gateway.ask_ai(req.prompt, req.user, req.destination)


@app.get("/audit")
def audit_log():
    return audit.read_all()
