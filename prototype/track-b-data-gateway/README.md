# Track B: AI data protection gateway

Sits between employees and external AI tools. Before a prompt leaves the company it finds sensitive data (Microsoft Presidio), applies the company policy in `policy.json`, and swaps personal values for **keyed tokens**. The AI only ever sees tokens. When the answer comes back, the gateway puts the real values back, so the employee gets a normal answer.

```
employee prompt -> detect + tokenize -> AI sees <PERSON_ebfa7af3> -> answer -> tokens restored -> employee
```

Synthetic data only.

## Actions (per data type, in policy.json)

| Action | What happens | Default for |
| --- | --- | --- |
| ALLOW | Left as it is | Everything not listed |
| TOKENIZE | Swapped for a keyed token, restored in the answer | Names, emails, phone numbers, places, IP addresses |
| REDACT | Replaced with `[REDACTED]`, never restored | Dates with numbers (e.g. birth dates) |
| BLOCK | Nothing is sent | Card numbers, IBANs, crypto addresses |

## Why tokens and not a plain hash

- A plain SHA-256 hash of a phone number or email can be reversed by hashing every likely value. Tokens use **HMAC with a secret key** (`PRIVACY_GUARD_SECRET`) that never leaves the company.
- A hash can't be turned back into the real value. The vault keeps a private token-to-value table for the current request only, so the answer can be restored.
- The same value always gets the same token, so the AI can still follow who is who.

## Setup (once)

```bash
pip install -r ../../requirements.txt
python -m spacy download en_core_web_lg
export PRIVACY_GUARD_SECRET="pick-a-long-random-secret"   # optional for the demo
export ANTHROPIC_API_KEY="..."                            # optional: without it a mock AI answers
```

## Run

```bash
streamlit run dashboard.py     # demo: prompt -> what the AI sees -> AI answer -> restored answer
uvicorn api:app --reload       # API at http://localhost:8000/docs  (/check, /chat, /audit)
python eval/evaluate.py        # accuracy on labelled prompts
pytest -q tests                # unit tests
```

## Files

| File | What it does |
| --- | --- |
| `engine.py` | Detects sensitive data, applies policy, builds the protected prompt |
| `vault.py` | Keyed tokens (HMAC) and restoring real values in the answer |
| `ai_client.py` | Sends the protected prompt to Claude, or a mock when no API key is set |
| `gateway.py` | Full round trip: protect, ask the AI, restore |
| `policy.json` | Company rules: action per data type, cut-offs, allowed business terms |
| `audit.py` | Logs each request with counts and a fingerprint, never the text or real values |
| `api.py` | FastAPI endpoints `/check`, `/chat`, `/audit`, `/health` |
| `dashboard.py` | Streamlit demo |
| `eval/` | Labelled synthetic prompts and the accuracy script |
| `tests/` | Unit tests |

## Results (14 Dec 2026)

21 labelled prompts: **100% correct, 0 leaks, 0 false alarms**. 7 of 7 unit tests pass.

Fixed so far:
- "Q3" read as a place: business terms go in `allow_list`.
- German phone numbers slipped through (score 0.4): own cut-off in `min_scores`.
- "weekly" / "a week" redacted as dates: dates now need a digit (`require_digit`).

Next: grow the test set to 100 prompts including German, test with a real AI key, and check that the AI keeps every token unchanged.
