# Technical notes: AI data protection gateway

Sits between employees and external AI tools. Before a prompt leaves the company it finds sensitive data (Microsoft Presidio), applies the company policy in `config/policy.json`, and swaps personal values for **keyed tokens**. The AI only ever sees tokens. When the answer comes back, the gateway puts the real values back, so the employee gets a normal answer.

```
employee prompt -> detect + tokenize -> AI sees <PERSON_ebfa7af3> -> answer -> tokens restored -> employee
```

Synthetic data only.

## Actions (per data type, in config/policy.json)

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

From the repo root:

```bash
make setup                  # or: pip install -r requirements.txt && python -m spacy download en_core_web_lg
cp .env.example .env        # then set PRIVACY_GUARD_SECRET and, optionally, ANTHROPIC_API_KEY
```

## Run

From the repo root:

```bash
make demo    # streamlit run apps/dashboard.py  - prompt -> what the AI sees -> AI answer -> restored
make api     # uvicorn apps.api:app --reload    - http://localhost:8000/docs (/check, /chat, /audit)
make eval    # python eval/evaluate.py          - accuracy on labelled prompts
make test    # pytest -q                        - unit tests
```

Without an `.env` loader, export the variables in the terminal first (`export ANTHROPIC_API_KEY=...`).

## Files

| File | What it does |
| --- | --- |
| `src/privacy_guard/engine.py` | Detects sensitive data, applies policy, builds the protected prompt |
| `src/privacy_guard/vault.py` | Keyed tokens (HMAC) and restoring real values in the answer |
| `src/privacy_guard/ai_client.py` | Sends the protected prompt to Claude, or a mock when no API key is set |
| `src/privacy_guard/gateway.py` | Full round trip: protect, ask the AI, restore |
| `src/privacy_guard/audit.py` | Logs each request to `logs/audit.jsonl` with counts and a fingerprint, never the text or real values |
| `config/policy.json` | Company rules: action per data type, cut-offs, allowed business terms |
| `apps/api.py` | FastAPI endpoints `/check`, `/chat`, `/audit`, `/health` |
| `apps/dashboard.py` | Streamlit demo |
| `eval/` | Labelled synthetic prompts and the accuracy script |
| `tests/` | Unit tests |

## Results (14 Dec 2026)

21 labelled prompts: **100% correct, 0 leaks, 0 false alarms**. 7 of 7 unit tests pass.

Fixed so far:
- "Q3" read as a place: business terms go in `allow_list`.
- German phone numbers slipped through (score 0.4): own cut-off in `min_scores`.
- "weekly" / "a week" redacted as dates: dates now need a digit (`require_digit`).

Next: grow the test set to 100 prompts including German, test with a real AI key, and check that the AI keeps every token unchanged.
