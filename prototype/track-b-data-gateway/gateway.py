"""
Track B starter: AI data protection gateway (synthetic data only).

Checks a prompt for sensitive data, applies a simple company policy,
and returns ALLOW, REDACT or BLOCK before anything would go to an AI service.

Setup:
    pip install presidio-analyzer presidio-anonymizer
    python -m spacy download en_core_web_lg
Run:
    python gateway.py
"""
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

# Company policy: what to do when each kind of data appears.
POLICY = {
    "CREDIT_CARD": "BLOCK",
    "IBAN_CODE": "BLOCK",
    "PERSON": "REDACT",
    "EMAIL_ADDRESS": "REDACT",
    "PHONE_NUMBER": "REDACT",
    "LOCATION": "REDACT",
    "DATE_TIME": "REDACT",
}
ORDER = {"ALLOW": 0, "REDACT": 1, "BLOCK": 2}


def check(prompt: str) -> dict:
    findings = analyzer.analyze(text=prompt, language="en", score_threshold=0.6)  # higher = fewer false alarms
    decision = "ALLOW"
    for f in findings:
        action = POLICY.get(f.entity_type, "ALLOW")
        if ORDER[action] > ORDER[decision]:
            decision = action

    safe_text = prompt
    if decision == "REDACT":
        safe_text = anonymizer.anonymize(
            text=prompt,
            analyzer_results=findings,
            operators={"DEFAULT": OperatorConfig("replace", {"new_value": "[REDACTED]"})},
        ).text

    return {
        "decision": decision,
        "found": sorted({f.entity_type for f in findings}),
        "text_sent_to_ai": None if decision == "BLOCK" else safe_text,
    }


if __name__ == "__main__":
    samples = [  # synthetic examples only
        "Summarise our Q3 product roadmap in three bullet points.",
        "Patient Maria Schmidt, born 3 May 1980, email maria@example.com, has high blood pressure.",
        "Refund the customer to card 4111 1111 1111 1111 today.",
    ]
    for s in samples:
        print(s)
        print(" ->", check(s), "\n")
