# Track A: business-logic tester

Checks whether an app's business rules can be broken. Practice target: OWASP crAPI on your own laptop.

## 1. Run crAPI (needs Docker Desktop)

```bash
git clone https://github.com/OWASP/crAPI.git
cd crAPI/deploy/docker
docker compose pull
docker compose -f docker-compose.yml --compatibility up -d
```

App: http://localhost:8888 · Sign-up emails: http://localhost:8025

## 2. Prepare

Create two accounts in crAPI (Alice and Bob) and add a vehicle to Alice. Put their emails and passwords in `guard.py`.

## 3. Run

```bash
python guard.py         # hand-written test: can Bob see Alice's car location?
python guard.py --ai    # AI turns rules.txt into extra test ideas (needs ANTHROPIC_API_KEY)
```

If an endpoint path differs, copy the real one from your browser's DevTools Network tab.

## Plan

| Week | Step |
| --- | --- |
| 1 | Find 5 logic bugs in crAPI by hand and write them down |
| 2–3 | AI turns written rules into test cases |
| 4–5 | Runner sends tests automatically and checks results |
| 6 | Streamlit report page and a 2-minute demo video |
