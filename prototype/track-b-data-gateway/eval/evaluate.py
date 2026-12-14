"""Measure how often the gateway makes the right decision on labelled synthetic prompts.

Run from the track-b-data-gateway folder:  python eval/evaluate.py
Add more rows to eval/prompts.jsonl to make the test stronger (goal: 100+).
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import engine  # noqa: E402

rows = [json.loads(l) for l in Path(__file__).with_name("prompts.jsonl").read_text().splitlines() if l.strip()]
policy = engine.load_policy()

correct, confusion, misses = 0, Counter(), []
for r in rows:
    got = engine.check(r["prompt"], policy)["decision"]
    confusion[(r["expected"], got)] += 1
    if got == r["expected"]:
        correct += 1
    else:
        misses.append((r["expected"], got, r["prompt"]))

print(f"Accuracy: {correct}/{len(rows)} = {correct / len(rows):.0%}\n")
labels = ["ALLOW", "REDACT", "BLOCK"]
print("expected \\ got  " + "  ".join(f"{l:>6}" for l in labels))
for e in labels:
    print(f"{e:>14}  " + "  ".join(f"{confusion[(e, g)]:>6}" for g in labels))

# False alarm = safe prompt that was redacted or blocked.
# Leak = sensitive prompt that was allowed through.
safe = [r for r in rows if r["expected"] == "ALLOW"]
risky = [r for r in rows if r["expected"] != "ALLOW"]
false_alarms = sum(confusion[("ALLOW", g)] for g in ("REDACT", "BLOCK"))
leaks = sum(confusion[(e, "ALLOW")] for e in ("REDACT", "BLOCK"))
print(f"\nFalse alarms: {false_alarms}/{len(safe)}   Leaks: {leaks}/{len(risky)}")

if misses:
    print("\nWrong decisions:")
    for e, g, p in misses:
        print(f"  expected {e}, got {g}: {p}")
