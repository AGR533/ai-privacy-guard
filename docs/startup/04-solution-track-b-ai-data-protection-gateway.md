# AI Privacy Guard: Solution - Track B AI data protection gateway

**Purpose:** The second product idea: stopping sensitive data from leaking into AI tools.

**Last updated:** 14 Dec 2026 · Owner: Agrima Sharma

Track B is an AI-powered privacy and governance layer that sits between company data and AI tools. It finds sensitive information, checks it against company rules and then allows, blocks, redacts or asks a human before anything reaches an external AI service. It is at idea validation and MVP planning, as a B2B SaaS for Germany first, then the EU.

|  | Track A: business-logic tester | Track B: AI data protection gateway |
| --- | --- | --- |
| Protects against | Workflow flaws in a company's own apps | Sensitive data leaking into AI tools and integrations |
| Buyer | CTOs, AppSec, QA | Security, privacy and compliance teams, DPOs |
| First industries | Fintech, Berlin startups | Healthcare, finance, tech, SMEs |
| Core tech | LLM + API test runner | PII detection (Presidio) + policy engine + gateway |
| Main competitors | Scanners, manual pentests | Microsoft Purview, Nightfall AI, Lakera, OneTrust |

The interviews decide which track becomes the product.

## The problem

Companies adopt generative AI, automation and cloud tools faster than they can control the data flowing into them. The hard part is not spotting sensitive data but judging its context: who sends it, why, with what permission, and to where.

- Employees upload confidential documents to external AI tools by accident
- Personal data (PII) ends up in AI prompts
- Health data moves to unauthorised systems
- Cloud integrations process data without safeguards
- AI agents reach data beyond their permissions
- Companies cannot see how sensitive data moves between apps

## Proposed solution

An intelligent control layer that checks each data-sharing action before it leaves for a supported AI service or app. High-risk actions go to a human for approval.

| Capability | What it does |
| --- | --- |
| Sensitive data detection | Finds names, contact details, financial and medical data, employee data, customer IDs, passwords and API keys |
| Classification | Labels data as public, internal, confidential or highly sensitive |
| AI guardrails | Company rules, e.g. patient data never goes to unapproved AI; customer IDs are masked; risky transfers need approval; AI agents stay within their permissions |
| Redaction | Swaps sensitive values for placeholders before sending; restores them only when authorised |
| Transfer monitoring | Watches data flows between apps, AI services, cloud, APIs and document systems |
| Dashboard | Shows detections, violations, blocked actions, transfers, risk types and audit history |

**Redaction example**

- Before: "Patient Maria, age 45, has a blood pressure reading of 150/95."
- After: "Patient \[IDENTIFIER\], age \[REDACTED\], has a blood pressure reading of \[REDACTED\]."

## Target customers

| Industry | Data to protect |
| --- | --- |
| Healthcare | Patient information |
| Financial services | Financial and customer records |
| Recruitment | CVs and employee records |
| Marketing agencies | Client databases |
| Technology companies | Source code and business information |
| SMEs | Safe use of generative AI in general |

## Regulation

- **GDPR:** Art. 5 (principles), 6 (lawful processing), 9 (special categories such as health data), 25 (privacy by design), 28 (processors), 32 (security of processing), 35 (impact assessments)
- **BDSG:** German supplement to GDPR
- **EU AI Act:** obligations depend on the system's role, purpose and risk class

The product must itself be compliant, and must never claim that installing it makes a customer GDPR-compliant.

## Competitors to research

Microsoft Purview, Nightfall AI, Lakera and OneTrust. For each, check:

1. Which AI apps it protects
2. Whether it inspects prompts and responses
3. Whether it redacts automatically
4. Whether companies can set their own policies
5. Whether it supports healthcare workflows
6. How it is deployed and where it stores customer data

**Differentiation hypothesis:** a vendor-independent, context-aware policy layer for companies that use several AI providers and cloud integrations. Not yet validated.

## MVP: AI sensitive data protection gateway

1. An employee types a request into a supported AI interface.
2. The gateway inspects it.
3. The detection engine finds sensitive data.
4. The policy engine checks the data and its destination.
5. The gateway allows, blocks, redacts or asks for human approval.
6. An audit event is recorded.

The MVP uses synthetic data only, never real patient records. Logs keep as little sensitive content as possible.

| Technology | Purpose |
| --- | --- |
| Python | Main language |
| Microsoft Presidio | PII detection |
| FastAPI | Backend API |
| Streamlit | Prototype interface |
| PostgreSQL | Metadata and audit records |
| LLM | Context-aware classification |
| Docker | Deployment and isolation |

**Architecture:** user interface → detection engine → policy engine → enforcement gateway → audit module.

## Business model

B2B SaaS with monthly subscriptions, annual enterprise licences, usage-based pricing, custom deployments and integration add-ons. Prices below are hypotheses to test in interviews.

| Segment | Monthly price |
| --- | --- |
| Small businesses | €99 |
| Growing companies | €499 |
| Enterprise | Custom quote |

## Roadmap

1. **Research and validation:** customer problems, interviews with healthcare IT and cybersecurity people, competitors, GDPR, first segment
2. **Prototype:** document and prompt scanner, detection, basic policy engine, dashboard, synthetic data
3. **MVP:** controlled AI gateway, one AI provider, redaction, access control, audit reports
4. **Pilot:** one small business; measure detection accuracy, false positives and negatives; security testing
5. **Commercialisation:** integrations, pricing, onboarding, German grants and incubators, EU expansion

## Risks

| Risk | Mitigation |
| --- | --- |
| Wrong sensitive-data detection | Testing and human review |
| False sense of security | Independent security assessments |
| Data exposed through the platform itself | Encryption and strict access control |
| Strong competition | Focus on one validated niche |
| Regulatory complexity | Specialist legal and privacy review |
| High enterprise sales cost | Start with a focused pilot market |

## Success metrics

- Detection precision and recall
- False-positive and false-negative rates
- Policy violations detected
- Share of unsafe requests blocked
- Processing time per request
- Active business customers and retention
- Fewer risky data-sharing incidents

## Open founder questions

1. Which exact problem will customers pay to solve?
2. Which products already solve it?
3. What is the specific gap in the market?
4. Which AI apps should version 1 protect?
5. How can it inspect data without storing it?
6. What security architecture does it need?
7. Can a small prototype show measurable value?

**Hypothesis:** companies need an independent, intelligent layer that finds sensitive data, understands company policy and controls what is shared with AI systems. Validate it through competitor research, interviews and a working MVP.
