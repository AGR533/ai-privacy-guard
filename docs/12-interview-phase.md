# AI Privacy Guard: Interview phase

**Purpose:** The plan to reach 10 interviews: who, when, the 15-minute script, note template and how to choose Track A or B.

**Last updated:** 14 Dec 2026 · Owner: Agrima Sharma

The goal is 10 problem interviews by Jan 18, 2027, enough to choose Track A or Track B and move to Stage 2. 4 are done; 6 to go.

## Goal and exit criteria

The phase ends when all four are true:

1. 10 interviews done, with written notes for each.
2. At least 4 of them are possible buyers (CTO, CISO, Head of Security, data protection officer), not only experts.
3. One track scores clearly higher on pain (see Scoring).
4. At least 2 people say they would try a free pilot.

## Who to interview

A good mix covers both tracks and both sides: people who feel the pain and people who pay.

| Type | How many | Why | Track |
| --- | --- | --- | --- |
| Buyers: CTO, CISO, Head of Security | 4 | They decide and own the budget | Both |
| Practitioners: pentesters, AppSec engineers | 2 | They find logic flaws by hand today | A |
| Privacy: data protection officers, compliance | 2 | They own AI and data rules | B |
| Healthcare IT | 1 | Highest breach cost; patient data | B |
| Experts and advisors | 1 | Feedback and intros | Both |

## Interview tracker

| # | Person | Role and company | Type | Status | Date |
| --- | --- | --- | --- | --- | --- |
| 1 | Methun Ranjth Kumar | AppSec professional, cybersecurity company | Practitioner | Done | 1–2 Dec 2026 |
| 2 | Sai | CEO, AR/VR/XR company, India | Buyer | Done | Early Dec 2026 |
| 3 | Yash Bajoria | Cybersecurity, Recare (healthcare) | Practitioner / healthcare | Done | Dec 2026 |
| 4 | Prof. Pasir Ahmed | Cybersecurity professor | Expert | Done | Dec 2026 |
| 5 | Robin Gojowy | Head of Risk, finmid | Buyer | Messaged | Follow up 17 Dec |
| 6 | Sebastian Simmel | Data Science Lead, finmid | Practitioner | Messaged | Follow up 17 Dec |
| 7 | Henry Müssemann | CTO, mika | Buyer | To contact |  |
| 8 | Paul Ohlhaut | CTO, Agent F | Buyer | To contact |  |
| 9 | A Finperks founder (Seifert, Bönsch or Veller) | Founder, Finperks | Buyer | To contact |  |
| 10 | An Integral founder (Zörner or Baykal) | Founder, Integral | Buyer | To contact |  |
| 11 | Data protection officer (intro via Prof. Ahmed) | DPO, to be found | Privacy | To contact |  |
| 12 | Healthcare IT contact (intro via Yash) | To be found | Healthcare | To contact |  |

There are 12 names for 6 open slots, because some people will not reply. Extra sources: OWASP Berlin meetups, the Reddit research post, and intros from Methun, Yash and Prof. Ahmed.

## Schedule

| Week | Focus | Target |
| --- | --- | --- |
| 15–21 Dec | Send messages to rows 7–10; follow up finmid on 17 Dec; meet Prof. Ahmed; ask Yash and Prof. Ahmed for 2 intros each | 10 messages sent |
| 22 Dec – 4 Jan | Holidays: few replies expected. Write up notes for interviews 1–4; post on Reddit | Notes done |
| 5–11 Jan | Book and run interviews | Interviews 5–8 |
| 12–18 Jan | Last interviews, score everything, choose the track | Interviews 9–10, decision |

## The 15-minute interview script

Talk about their past and present, not your idea. Ask what they did, not what they would do. Pitch only in the last 2 minutes.

**1. Opening (1 min)**

- "Thanks for the time. I'm researching how companies handle application security and AI data risks. I'm not selling anything. Is it OK if I take notes?"

**2. Their context (3 min)**

- What do you work on, and what does your team build?
- How big is the team, and who handles security?

**3. How they work today (4 min)**

- Walk me through the last time you tested your app for security problems. When was it, and who did it?
- How do you check that payments, roles, refunds or approvals can't be abused?
- Do employees use AI tools like ChatGPT with company or customer data? How do you know?

**4. Pain (4 min)**

- What was the last security issue that surprised you? How was it found?
- What part of security testing takes the most time or money?
- What tools do you pay for today? What do they miss?
- Who decides on security spending, and from which budget?

**5. Test the two ideas (2 min)**

- Track A: "If a tool read your specs and automatically tested whether your business rules can be broken, how useful would that be, from 1 to 5?"
- Track B: "If a tool stopped sensitive data from being sent to AI tools, how useful would that be, from 1 to 5?"
- "Would you try a free pilot on a test environment?"

**6. Close (1 min)**

- "Who else should I talk to about this?" Always ask for 1–2 names.
- "Can I follow up when I have a demo?"

## Note template

Fill in within an hour of each interview.

```markdown
Interview #: 
Date: 
Person, role, company: 
Team size / industry: 

How they test security today:
Last real problem (their words):
Tools they pay for:
AI tool use with company data:
Who owns the budget:

Track A usefulness (1-5):
Track B usefulness (1-5):
Would try a pilot (yes / no / maybe):
Intros offered:
Best quote:
```

## Scoring and decision

Score every interview the same way, then compare the tracks.

| Score | Question | Scale |
| --- | --- | --- |
| Pain | How much does this problem hurt them? | 1–5 |
| Frequency | How often does it come up? | 1–5 |
| Workaround | Do they already spend time or money on it? | Yes / No |
| Budget | Is there a clear budget owner? | Yes / No |
| Pilot | Would they try a free pilot? | Yes / No |

**Decision rule:** choose the track where more interviewees score pain at 4 or above and at least 2 say yes to a pilot. If neither track reaches that, keep interviewing and narrow the problem before building.

## Outreach message

LinkedIn connection notes are limited to about 300 characters.

> Hi \[Name\], I'm Agrima, an AI and data student in Berlin researching how \[fintech / health-tech\] teams find business-logic and AI data risks that scanners miss. Could I ask you 3 questions in a 15-minute call? Not selling anything, just learning. Thank you!

**Follow-up after 5 days with no reply:**

> Hi \[Name\], a quick follow-up. I'd value 15 minutes of your view on how \[company\] tests for logic flaws and AI data risks. Happy to work around your schedule.
