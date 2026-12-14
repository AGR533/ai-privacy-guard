"""Audit log: records every decision WITHOUT storing the prompt text or real values."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

AUDIT_FILE = Path(__file__).resolve().parents[2] / "logs" / "audit.jsonl"


def record(prompt: str, result: dict, user: str = "demo-user",
           destination: str = "external-ai", tokens: int = 0) -> dict:
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "user": user,
        "destination": destination,
        "decision": result["decision"],
        "found": result["found"],
        "values_tokenized": tokens,
        "prompt_length": len(prompt),
        # A fingerprint lets you spot repeats without keeping the sensitive text.
        "prompt_hash": hashlib.sha256(prompt.encode()).hexdigest()[:16],
    }
    AUDIT_FILE.parent.mkdir(exist_ok=True)
    with AUDIT_FILE.open("a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def read_all() -> list[dict]:
    if not AUDIT_FILE.exists():
        return []
    return [json.loads(line) for line in AUDIT_FILE.read_text().splitlines() if line.strip()]
