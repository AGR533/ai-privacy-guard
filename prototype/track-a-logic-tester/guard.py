"""
AI Privacy Guard - starter prototype (Week 1-3)
Tests business-logic rules against OWASP crAPI running on YOUR laptop.

Setup:
    pip install httpx anthropic
    export ANTHROPIC_API_KEY=...        # only needed for --ai mode

Run:
    python guard.py            # runs the hand-written test (Week 1)
    python guard.py --ai       # AI turns rules.txt into extra test ideas (Week 2-3)

Only ever point this at apps you own or have written permission to test.
"""
import json
import sys

import httpx

BASE = "http://localhost:8888"  # crAPI on your own machine

# Create these two accounts yourself in the crAPI web UI first (Sign up).
USER_A = {"email": "alice@example.com", "password": "Alice#12345"}
USER_B = {"email": "bob@example.com", "password": "Bob#123456"}


def login(user):
    r = httpx.post(f"{BASE}/identity/api/auth/login", json=user, timeout=15)
    r.raise_for_status()
    return {"Authorization": f"Bearer {r.json()['token']}"}


def report(rule, broken, evidence):
    status = "BROKEN" if broken else "OK"
    print(f"[{status}] {rule}\n         {evidence}\n")
    return {"rule": rule, "status": status, "evidence": evidence}


# ---------- Rule 1: a user can only see THEIR OWN vehicle location ----------
def test_vehicle_location_isolation(a, b):
    rule = "User B must not see User A's vehicle location"
    # Alice's vehicle id (add a vehicle for Alice in the UI first)
    r = httpx.get(f"{BASE}/identity/api/v2/vehicle/vehicles", headers=a, timeout=15)
    vehicles = r.json()
    if not vehicles:
        return report(rule, False, "Alice has no vehicle yet - add one in the crAPI UI")
    vid = vehicles[0]["uuid"]

    # Bob asks for Alice's vehicle
    r = httpx.get(f"{BASE}/identity/api/v2/vehicle/{vid}/location", headers=b, timeout=15)
    broken = r.status_code == 200
    return report(rule, broken, f"GET /vehicle/{vid}/location as Bob -> HTTP {r.status_code}")


# ---------- Week 2-3: AI writes test ideas from plain-English rules ----------
def ai_test_ideas(rules_text):
    import anthropic

    client = anthropic.Anthropic()
    prompt = (
        "You help an authorised security tester. For each business rule below, "
        "propose 2 test cases that check whether the rule can be broken in a REST API "
        "the tester owns. Reply ONLY with JSON: a list of objects with keys "
        "rule, test_name, steps (list of strings), expected_safe_result.\n\n"
        f"Rules:\n{rules_text}"
    )
    msg = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )
    text = msg.content[0].text
    return json.loads(text[text.find("["): text.rfind("]") + 1])


if __name__ == "__main__":
    a, b = login(USER_A), login(USER_B)
    results = [test_vehicle_location_isolation(a, b)]

    if "--ai" in sys.argv:
        with open("rules.txt") as f:
            ideas = ai_test_ideas(f.read())
        print("AI test ideas (review by hand, then turn the good ones into tests):")
        print(json.dumps(ideas, indent=2))

    with open("report.json", "w") as f:
        json.dump(results, f, indent=2)
    print("Saved report.json")
