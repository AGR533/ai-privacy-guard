# AI Privacy Guard

Protects sensitive company data before it reaches external AI tools. Names, emails and phone numbers are swapped for keyed tokens before a prompt leaves the company, and the real values are restored in the AI's answer. Card numbers and bank details are blocked.

Early-stage startup by Agrima Sharma and Izzy, Berlin. **Stage 1 of 4:** problem discovery, 4 of 10 interviews done (Dec 2026).

```
employee prompt -> detect + tokenize -> AI sees <PERSON_ebfa7af3> -> answer -> tokens restored -> employee
```

## Repository layout

```
ai-privacy-guard/
├── src/privacy_guard/     The gateway package: engine, token vault, AI client, round trip, audit log
├── apps/                  Streamlit demo (dashboard.py) and FastAPI service (api.py)
├── config/                policy.json: company rules per data type
├── eval/                  Accuracy script; labelled prompts in eval/prompts/ (one file per person)
├── tests/                 Unit tests
├── experiments/           Track A: business-logic tester against OWASP crAPI (paused)
├── docs/                  Startup documentation, grouped by topic (start with docs/README.md)
├── research/              Target company list (Excel) and the IBM breach report 2026
├── interviews/            Interview note template; one file per interview
├── logs/                  Audit log written at runtime (not committed)
```

## Quick start

```bash
make setup        # install the package and the spaCy language model
cp .env.example .env
make demo         # opens the demo in the browser
```

Other commands: `make api` (API at http://localhost:8000/docs), `make eval` (accuracy), `make test` (unit tests).
No `make`? Run the commands listed in the [Makefile](Makefile) directly.

Without `ANTHROPIC_API_KEY` the demo uses a mock AI answer, so it works offline.

## Current results (14 Dec 2026)

21 labelled prompts: 100% correct, 0 leaks, 0 false alarms. 7 of 7 unit tests pass. Details: [docs/technical/gateway.md](docs/technical/gateway.md).

**Next deadline:** Fri 18 Dec 2026, both team members run the demo. Full plan: [docs/plan/13](docs/plan/13-prototype-build-plan.md).

## Documentation

See [docs/README.md](docs/README.md). Key ones:
[01 Overview](docs/startup/01-overview-and-current-status.md) ·
[04 Track B solution](docs/startup/04-solution-track-b-ai-data-protection-gateway.md) ·
[12 Interview phase](docs/validation/12-interview-phase.md) ·
[13 Build plan and deadlines](docs/plan/13-prototype-build-plan.md)

## Working together

Branches, folder ownership and the pull-request workflow are in [CONTRIBUTING.md](CONTRIBUTING.md). Nobody pushes straight to `main`.

## Keep this repository private

It contains interview notes, target contacts and IBM's copyrighted report.

## Rules

- Synthetic data only. Never commit real customer, patient or interview data that identifies people without their consent.
- Never commit API keys or `.env`.
- Every change runs `make eval` and `make test`: leaks must stay at 0.
- Only test apps you own, practice apps (OWASP crAPI, Juice Shop), or apps whose owner gave written permission, on staging, never production.
