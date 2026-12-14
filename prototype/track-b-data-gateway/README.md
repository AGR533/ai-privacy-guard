# Track B: AI data protection gateway

Checks a prompt before it goes to an external AI tool. It finds sensitive data with Microsoft Presidio, applies the company policy in `policy.json`, and decides:

- **ALLOW**: nothing sensitive
- **REDACT**: sensitive values replaced with `[REDACTED]`
- **BLOCK**: the prompt must not leave the company (card numbers, IBANs)

Every decision goes to an audit log that stores no prompt text.

Synthetic data only.

## Setup (once)

```bash
pip install -r ../../requirements.txt
python -m spacy download en_core_web_lg
```

## Run

```bash
streamlit run dashboard.py     # demo dashboard, opens in the browser
uvicorn api:app --reload       # API at http://localhost:8000/docs
python eval/evaluate.py        # accuracy on the labelled prompts
pytest -q tests                # unit tests
```

## Files

| File | What it does |
| --- | --- |
| `engine.py` | Detects sensitive data, applies policy, returns the decision |
| `policy.json` | Company rules: action per data type, confidence cut-offs, allowed business terms |
| `audit.py` | Logs each decision with a fingerprint, never the text |
| `api.py` | FastAPI endpoints `/check`, `/audit`, `/health` |
| `dashboard.py` | Streamlit demo |
| `eval/prompts.jsonl` | Labelled synthetic prompts (expected decision) |
| `eval/evaluate.py` | Accuracy, false alarms and leaks |
| `tests/test_engine.py` | Unit tests |

## Results (14 Dec 2026)

21 prompts: 90% correct, **0 leaks**, 2 false alarms out of 8 safe prompts.

Fixed so far:
- "Q3" was read as a place: business terms now go in `allow_list`.
- German phone numbers slipped through (score 0.4): phone numbers now have their own cut-off in `min_scores`.

Open: vague time words ("weekly", "a week") are redacted as dates. See `docs/13-prototype-build-plan.md`.
