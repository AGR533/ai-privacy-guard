# AI Privacy Guard: Prototype build plan and deadlines

**Purpose:** What the Track B prototype does today, who builds what, and the deadline for each milestone.

**Last updated:** 14 Dec 2026 · Team: Agrima Sharma, Izzy

The Track B gateway prototype runs today. It reaches 90% correct decisions on 21 synthetic prompts, with 0 leaks of sensitive data. The next deadline is **Fri 18 Dec 2026**: both team members run it locally and the code is on GitHub.

Assumption: about 10 hours a week each next to studies, with a lighter holiday period (22 Dec – 4 Jan). Interviews still decide the final track on 18 Jan 2027.

## What works today (14 Dec 2026)

| Part | File | Status |
| --- | --- | --- |
| Detection + policy engine | `engine.py`, `policy.json` | Working |
| Audit log (no prompt text stored) | `audit.py` | Working |
| HTTP API: `/check`, `/audit`, `/health` | `api.py` | Working |
| Demo dashboard | `dashboard.py` | Working |
| Accuracy test (21 prompts) | `eval/evaluate.py` | 90% correct, 0 leaks, 2 false alarms |
| Unit tests | `tests/test_engine.py` | 5 of 5 pass |

**Known issues**

- Vague time words such as "weekly" or "a week" are treated as dates and redacted (2 false alarms).
- English only; German prompts are not tested yet.
- Phone numbers score low in Presidio, so they have their own lower cut-off in `policy.json`.

## Milestones and deadlines

| # | Deadline | Milestone | Done when | Owner |
| --- | --- | --- | --- | --- |
| M1 | Fri 18 Dec 2026 | Team setup | Repo on GitHub (private), Izzy added; both run the dashboard and tests locally | Agrima |
| M2 | Fri 8 Jan 2027 | Accuracy v1 | 100 labelled prompts incl. 20 German; 0 leaks; false alarms at most 10% | Izzy: test prompts · Agrima: fixes |
| M3 | Fri 15 Jan 2027 | Demo ready | 2-minute demo video; demo shown in interviews 7–10 | Agrima |
| — | Sun 18 Jan 2027 | Track decision | 10 interviews scored; Track A or B chosen | Agrima + Izzy |
| M4 | Fri 29 Jan 2027 | Real AI connection | If B: safe prompts forwarded to one AI provider, German model added. If A: 5 logic bugs found by hand on crAPI | Both |
| M5 | Fri 12 Feb 2027 | Pilot ready | One-page pilot offer, pitch deck for SIBB, first pilot conversation booked | Agrima: pitch · Izzy: demo polish |

## Task split

| Task | Owner | Deadline |
| --- | --- | --- |
| Push repo to GitHub, add Izzy as collaborator | Agrima | 15 Dec |
| Run dashboard, API and tests on own laptop | Agrima, Izzy | 18 Dec |
| Show the dashboard to Prof. Ahmed and ask which track is stronger | Agrima | 18 Dec |
| Write 80 more labelled test prompts (20 in German) | Izzy | 8 Jan |
| Fix the "weekly / a week" false alarms | Agrima | 8 Jan |
| Add a German language model and test German prompts | Izzy | 8 Jan |
| Record the 2-minute demo video | Agrima | 15 Jan |
| Use the demo in interviews 7–10 | Agrima | 15 Jan |

## Rules

- Synthetic data only. No real customer, patient or company data in prompts, tests or screenshots.
- Never commit API keys; use a `.env` file.
- Every change runs `python eval/evaluate.py` and `pytest`: leaks must stay at 0.
- Commits are authored by team members only.
