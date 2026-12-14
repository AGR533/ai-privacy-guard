# AI Privacy Guard

AI security for companies that build and use AI. Early-stage startup project by Agrima Sharma and Izzy (Berlin).

**Stage:** 1 of 4, problem discovery. 4 of 10 interviews done (Dec 2026).

Two product ideas are being tested. Customer interviews decide which one becomes the product.

| Track | Idea | Folder |
| --- | --- | --- |
| A | Business-logic tester: AI reads an app's rules and checks whether they can be broken (payments, roles, coupons, approvals) | `prototype/track-a-logic-tester` |
| B | AI data protection gateway: finds and redacts sensitive data before it is sent to AI tools | `prototype/track-b-data-gateway` |

## Repository layout

```
docs/            Startup documentation, one topic per file (start with 01)
interviews/      Interview note template; one file per interview
prototype/       Starter code for both tracks
research/        Target company list (Excel) and the IBM Cost of a Data Breach Report 2026
```

## Documentation

1. [Overview and current status](docs/01-overview-and-current-status.md)
2. [The problem](docs/02-the-problem.md)
3. [Solution: Track A](docs/03-solution-track-a-business-logic-tester.md)
4. [Solution: Track B](docs/04-solution-track-b-ai-data-protection-gateway.md)
5. [Prototypes and build plan](docs/05-prototypes-and-build-plan.md)
6. [Target customers and market evidence](docs/06-target-customers-and-market-evidence.md)
7. [Interviews and validation](docs/07-interviews-and-validation.md)
8. [Customer outreach](docs/08-customer-outreach.md)
9. [Funding and company setup](docs/09-funding-and-company-setup.md)
10. [Risks and next steps](docs/10-risks-and-next-steps.md)
11. [IBM breach report 2026 summary](docs/11-ibm-breach-report-2026-summary.md)
12. [Interview phase](docs/12-interview-phase.md)
13. [Prototype build plan and deadlines](docs/13-prototype-build-plan.md)
14. [Reddit feedback plan](docs/14-reddit-feedback.md)

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Track A needs OWASP crAPI running locally: see `prototype/track-a-logic-tester/README.md`.
Track B runs on its own with synthetic text (dashboard, API, accuracy test): see `prototype/track-b-data-gateway/README.md`.

**Next deadline:** Fri 18 Dec 2026, repo on GitHub and both team members running the Track B demo. Full plan: [docs/13](docs/13-prototype-build-plan.md).

## Keep this repository private

It contains interview notes, target contacts and IBM's copyrighted report.

## Testing rules

- Only test apps you own, deliberately vulnerable practice apps (OWASP crAPI, Juice Shop), or apps whose owner gave written permission, on staging, never production.
- Use synthetic data only. Never commit real customer, patient or interview data that identifies people without their consent.
- Never commit API keys. Put them in `.env` (ignored by git).
