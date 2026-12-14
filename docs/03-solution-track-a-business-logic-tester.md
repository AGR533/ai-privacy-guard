# AI Privacy Guard: Solution - Track A business-logic tester

**Purpose:** How the first product works, its tech stack and what is left out of the MVP.

**Last updated:** 14 Dec 2026 · Owner: Agrima Sharma

## The solution

Two product tracks are still open. **Track A**, described in this section, tests whether an app's business rules can be broken. **Track B** is an AI data protection gateway that stops sensitive data leaking into AI tools (see document 04). Interviews decide which one becomes the product.

The first product (MVP) does one thing: it checks whether an app's business rules can be broken. It works in four steps.

1. **Input:** the client writes their app's rules (for example "only admins can delete users" or "no checkout without payment") and uploads their API description (an OpenAPI/Swagger file).
2. **AI writes the tests:** an LLM turns each rule into attack test cases, such as "skip the payment step", "set the price to €0" or "user A opens user B's order".
3. **Runner sends them:** Python sends those requests to a test or staging copy of the app, using two test accounts.
4. **Report:** which rules broke, how to reproduce each one, and how serious it is.

The tool is positioned as support for security testers, not as an automatic attacker or a replacement for expert review. It only runs on apps the team owns or has written permission to test, on staging, never production.

| Part | Tool |
| --- | --- |
| Backend | Python + FastAPI |
| Sending requests | httpx |
| AI | Claude or OpenAI API |
| Reading API specs | OpenAPI parser (prance or openapi-core) |
| Dashboard | Streamlit, or a simple web page |
| Database | SQLite, later Postgres |
| Packaging | Docker + GitHub (AGR533) |

Not in the MVP: login system, payments, a polished UI, or support for every app type.
