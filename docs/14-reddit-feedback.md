# AI Privacy Guard: Reddit feedback plan

**Purpose:** Ready-to-post Reddit questions to collect feedback on both tracks, plus where to post and how to log the answers.

**Last updated:** 14 Dec 2026 · Owner: Agrima Sharma

Reddit answers count as research input, not as interviews: they show patterns and give you people to message. Ask about their experience, not about your product. Most security subreddits remove self-promotion, so no links, no product name and no "sign up" in the post.

## Where to post

| Subreddit | Ask about | Post |
| --- | --- | --- |
| r/AskNetsec | Business-logic flaws | Post 1 |
| r/Pentesting | Business-logic flaws | Post 1 |
| r/QualityAssurance | Business-logic flaws | Post 1 (QA wording below) |
| r/cybersecurity | AI data leaks, shadow AI | Post 2 |
| r/sysadmin | AI data leaks, shadow AI | Post 2 |
| r/gdpr | AI and personal data rules | Post 3 |

Read each subreddit's rules first. Post to one or two a week, not all at once, and reply to every answer.

## Post 1: business-logic flaws (Track A)

**Title:** How do you find business-logic flaws that scanners miss?

> I'm a student in Berlin researching application security for a university and startup project.
>
> Scanners catch a lot, but they don't know the business rules: things like reusing a coupon twice, refunding more than was paid, skipping an approval step, or one user seeing another user's order.
>
> For those of you who test apps:
> 1. How do you find these flaws today? Manual testing, pentests, bug bounty?
> 2. How often does it happen: every release, once a year, before audits?
> 3. What makes it hard: missing specs, time, knowing the user roles?
> 4. Have you tried any tool that helps with this? What did it miss?
>
> Not selling anything, just trying to understand how teams actually work. Thanks!

**For r/QualityAssurance, change question 1 to:** "Do you write test cases for things like coupon reuse, role permissions or skipped approval steps? Who writes them, QA or security?"

## Post 2: AI data leaks and shadow AI (Track B)

**Title:** How does your company stop sensitive data being pasted into AI tools?

> I'm a student in Berlin researching AI security. A 2026 IBM/Ponemon breach report found that 43% of security incidents involved "shadow AI", staff using AI tools the company hasn't approved, up from 20% the year before.
>
> I'd like to know what this looks like in practice:
> 1. Do people at your company paste customer or internal data into ChatGPT, Copilot or similar? How do you find out?
> 2. What do you do about it today: block the sites, policy only, a DLP tool, approved internal AI?
> 3. If you use a tool, what does it miss or get wrong (false alarms)?
> 4. Who owns this problem at your company: security, IT, the data protection officer?
>
> Not selling anything. Any real experiences help a lot.

## Post 3: GDPR and AI prompts (Track B)

**Title:** Checking employee AI prompts for personal data: what are the GDPR issues?

> Student research question. If a company wanted to check what employees type into AI tools, to catch personal data before it leaves the company, what would a data protection officer worry about?
>
> - Is scanning prompts itself a form of employee monitoring (works council / Betriebsrat in Germany)?
> - Would it need a DPIA?
> - What would make such a tool acceptable: no storage of prompt text, only counts, opt-in?
>
> Interested in how DPOs and privacy people see this.

## Logging the answers

Add each useful answer to a table like this one (in ClickUp, or in `research/reddit-feedback-log.md`):

| Date | Subreddit | Username | Role they mention | Key point (their words) | Track | Follow up? |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | A / B | DM for interview? |

**Turn answers into interviews:** when someone gives a detailed reply, send a polite DM: "Thanks, this was really useful. Would you have 15 minutes for a call? I'm trying to understand this properly." A Reddit call counts as one of the 10 interviews; a comment does not.

## Rules

- Be honest that you are a student researching a startup idea if anyone asks.
- Never post real company data, names of people you interviewed, or screenshots from the prototype with real data.
- Quote the IBM figure only as IBM's figure.
