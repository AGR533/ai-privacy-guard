# AI Privacy Guard: Prototypes and build plan

**Purpose:** Every prototype, its status, and the 6-week plan to build the MVP.

**Last updated:** 14 Dec 2026 · Owner: Agrima Sharma

## Prototypes: where each one stands

No working product prototype exists yet. The research, planning and tracking tools are done; the build has not started.

| Prototype or build | What it is | Status | Next step |
| --- | --- | --- | --- |
| AI Privacy Guard MVP | Rule-breaking tester described above | Not started | Start after the crAPI manual tests |
| Manual tests on OWASP crAPI and Juice Shop | Deliberately vulnerable practice apps with real logic bugs, legal to test | Not started | Week 1: find and write down 5 logic bugs by hand |
| AI privacy governance concept | Earlier idea: sensitive-data detection, policy checks, approvals, audit trail (research doc 01) | On hold | Keep or drop after 10 interviews |
| Research pack (docs 00–08) | Concept, problem research, logic-flaw examples, interview guide, outreach templates, pitch plan | Done | Add full text to Notion |
| Tracking tools | Notion "Startup Ideas" hub, interview tracker workbook, 30-target-company sheet | Done | Restore the overwritten counter formulas in the tracker |
| UniTik (Project II, MDH) | Team's Dockerized FastAPI ticketing app being secured against OWASP risks; Agrima is Application Security Engineer | In progress | Possible own test app for the MVP, with team and university permission |
| Landing page and waitlist | Framer or Carrd page + Tally form | Not started | Build once the problem is confirmed |
| Student Housing Figma prototype | One-week Figma sprint for the handover and flatmate-matching site | On hold | Parked until AI Privacy Guard reaches Stage 2 |

### Build plan for the MVP

1. Week 1: run attacks by hand on crAPI and record 5 business-logic bugs.
2. Weeks 2–3: get the AI to turn written rules into test cases.
3. Weeks 4–5: write the runner that sends requests and checks results.
4. Week 6: simple report page and a 2-minute demo video ("the tool found X logic bugs in crAPI automatically").
