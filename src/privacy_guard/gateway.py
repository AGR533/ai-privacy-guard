"""The full round trip an employee's request takes through the gateway.

    employee prompt -> check + tokenize -> AI sees tokens only -> answer -> tokens restored -> employee
"""
from privacy_guard import ai_client, audit, engine


def ask_ai(prompt: str, user: str = "demo-user", destination: str = "external-ai") -> dict:
    result = engine.check(prompt)
    vault = result.pop("vault")
    audit.record(prompt, result, user, destination, tokens=len(vault))

    if result["decision"] == "BLOCK":
        return {**result, "ai_raw_answer": None, "answer_for_employee": None}

    raw = ai_client.send(result["text_sent_to_ai"])
    return {**result, "ai_raw_answer": raw, "answer_for_employee": vault.restore(raw)}
