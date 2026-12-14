# Track B: AI data protection gateway

Finds sensitive data in a prompt, applies a company policy, and decides ALLOW, REDACT or BLOCK before the prompt reaches an AI service. Uses Microsoft Presidio and synthetic data only.

```bash
pip install presidio-analyzer presidio-anonymizer
python -m spacy download en_core_web_lg
python gateway.py
```

Edit `POLICY` in `gateway.py` to change what is blocked or redacted.

## Next steps

1. Add a FastAPI endpoint `/check` that returns the decision.
2. Log each decision (without the sensitive text) for an audit trail.
3. Add a Streamlit page that shows decisions and counts.
4. Measure detection accuracy and false positives on a set of synthetic prompts.

## Known false positive (first test, 14 Dec 2026)

"Summarise our Q3 product roadmap" is redacted because Presidio reads "Q3" as a location. This is exactly the false-positive problem to measure and fix: try a higher `score_threshold`, a German model, or an allow-list for business terms.
