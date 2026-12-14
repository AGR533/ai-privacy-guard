"""Measure how often the gateway makes the right decision on labelled synthetic prompts.

Labels: ALLOW (safe), PROTECT (must be tokenized or redacted), BLOCK (must not leave).
Run from the repo root:  python eval/evaluate.py
Add prompts as new .jsonl files in eval/prompts/ (goal: 100+). One file per person or topic avoids merge conflicts.
"""
import json
from collections import Counter
from pathlib import Path

from privacy_guard import engine

GROUP = {"ALLOW": "ALLOW", "TOKENIZE": "PROTECT", "REDACT": "PROTECT", "BLOCK": "BLOCK"}
# Every .jsonl file in eval/prompts/ is used, so each person can add their own file without conflicts.
rows = [json.loads(l)
        for f in sorted((Path(__file__).parent / "prompts").glob("*.jsonl"))
        for l in f.read_text().splitlines() if l.strip()]
policy = engine.load_policy()

correct, confusion, misses = 0, Counter(), []
for r in rows:
    got = GROUP[engine.check(r["prompt"], policy)["decision"]]
    confusion[(r["expected"], got)] += 1
    if got == r["expected"]:
        correct += 1
    else:
        misses.append((r["expected"], got, r["prompt"]))

print(f"Accuracy: {correct}/{len(rows)} = {correct / len(rows):.0%}\n")
labels = ["ALLOW", "PROTECT", "BLOCK"]
print("expected \\ got  " + "  ".join(f"{l:>7}" for l in labels))
for e in labels:
    print(f"{e:>14}  " + "  ".join(f"{confusion[(e, g)]:>7}" for g in labels))

safe = sum(1 for r in rows if r["expected"] == "ALLOW")
risky = len(rows) - safe
false_alarms = sum(confusion[("ALLOW", g)] for g in ("PROTECT", "BLOCK"))
leaks = sum(confusion[(e, "ALLOW")] for e in ("PROTECT", "BLOCK"))
print(f"\nFalse alarms: {false_alarms}/{safe}   Leaks: {leaks}/{risky}")
if misses:
    print("\nWrong decisions:")
    for e, g, p in misses:
        print(f"  expected {e}, got {g}: {p}")
