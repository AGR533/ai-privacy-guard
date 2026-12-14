"""Core of the AI data protection gateway: detect sensitive data, apply policy, decide.

Actions per data type (set in policy.json), strongest wins for the whole prompt:
    ALLOW    - not sensitive, leave as it is
    TOKENIZE - swap for a keyed token; the real value is restored in the AI's answer
    REDACT   - replace with [REDACTED]; never restored
    BLOCK    - the prompt must not leave the company
"""
import json
import os
import re
from pathlib import Path

from presidio_analyzer import AnalyzerEngine

from privacy_guard.vault import Vault

ROOT = Path(__file__).resolve().parents[2]
POLICY_FILE = Path(os.environ.get("PRIVACY_GUARD_POLICY", ROOT / "config" / "policy.json"))
ORDER = {"ALLOW": 0, "TOKENIZE": 1, "REDACT": 2, "BLOCK": 3}
HAS_DIGIT = re.compile(r"\d")

_analyzer = AnalyzerEngine()


def load_policy(path: Path = POLICY_FILE) -> dict:
    return json.loads(path.read_text())


def _detect(prompt: str, policy: dict) -> list:
    min_scores = policy.get("min_scores", {})
    lowest = min([policy["score_threshold"], *min_scores.values()])
    raw = _analyzer.analyze(text=prompt, language="en", score_threshold=lowest,
                            allow_list=policy["allow_list"])
    kept = []
    for f in raw:
        if f.score < min_scores.get(f.entity_type, policy["score_threshold"]):
            continue
        # Vague time words ("weekly", "a week") are not personal data; real dates have digits.
        if f.entity_type in policy.get("require_digit", []) and not HAS_DIGIT.search(prompt[f.start:f.end]):
            continue
        kept.append(f)
    # Drop overlapping findings: keep the longest, then the most confident.
    kept.sort(key=lambda f: (f.start, -(f.end - f.start), -f.score))
    result, last_end = [], -1
    for f in kept:
        if f.start >= last_end:
            result.append(f)
            last_end = f.end
    return result


def check(prompt: str, policy: dict | None = None) -> dict:
    policy = policy or load_policy()
    findings = _detect(prompt, policy)
    vault = Vault()

    decision, reasons = "ALLOW", set()
    for f in findings:
        action = policy["rules"].get(f.entity_type, policy["default_action"])
        if action != "ALLOW":
            reasons.add(f"{f.entity_type} -> {action}")
        if ORDER[action] > ORDER[decision]:
            decision = action

    if decision == "BLOCK":
        outgoing = None
    else:
        outgoing = prompt
        for f in sorted(findings, key=lambda f: f.start, reverse=True):
            action = policy["rules"].get(f.entity_type, policy["default_action"])
            value = prompt[f.start:f.end]
            if action == "TOKENIZE":
                outgoing = outgoing[:f.start] + vault.tokenize(f.entity_type, value) + outgoing[f.end:]
            elif action == "REDACT":
                outgoing = outgoing[:f.start] + "[REDACTED]" + outgoing[f.end:]

    return {
        "decision": decision,
        "found": sorted({f.entity_type for f in findings}),
        "reasons": sorted(reasons),
        "text_sent_to_ai": outgoing,
        "vault": vault,
    }
