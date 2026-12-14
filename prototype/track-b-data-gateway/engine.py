"""Core of the AI data protection gateway: detect sensitive data, apply policy, decide.

Decisions:
    ALLOW  - nothing sensitive, prompt can go to the AI service as it is
    REDACT - sensitive values are replaced with placeholders first
    BLOCK  - the prompt must not leave the company
"""
import json
from pathlib import Path

from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig

POLICY_FILE = Path(__file__).with_name("policy.json")
ORDER = {"ALLOW": 0, "REDACT": 1, "BLOCK": 2}

_analyzer = AnalyzerEngine()
_anonymizer = AnonymizerEngine()


def load_policy(path: Path = POLICY_FILE) -> dict:
    return json.loads(path.read_text())


def check(prompt: str, policy: dict | None = None) -> dict:
    policy = policy or load_policy()
    min_scores = policy.get("min_scores", {})
    lowest = min([policy["score_threshold"], *min_scores.values()])
    findings = [
        f for f in _analyzer.analyze(
            text=prompt, language="en", score_threshold=lowest, allow_list=policy["allow_list"])
        # Each data type can have its own confidence cut-off (e.g. phone numbers score low).
        if f.score >= min_scores.get(f.entity_type, policy["score_threshold"])
    ]

    decision, reasons = "ALLOW", []
    for f in findings:
        action = policy["rules"].get(f.entity_type, policy["default_action"])
        if action != "ALLOW":
            reasons.append(f"{f.entity_type} -> {action}")
        if ORDER[action] > ORDER[decision]:
            decision = action

    text_out = prompt
    if decision == "REDACT":
        to_hide = [f for f in findings
                   if policy["rules"].get(f.entity_type, policy["default_action"]) != "ALLOW"]
        text_out = _anonymizer.anonymize(
            text=prompt,
            analyzer_results=to_hide,
            operators={"DEFAULT": OperatorConfig("replace", {"new_value": "[REDACTED]"})},
        ).text

    return {
        "decision": decision,
        "found": sorted({f.entity_type for f in findings}),
        "reasons": sorted(set(reasons)),
        "text_sent_to_ai": None if decision == "BLOCK" else text_out,
    }
