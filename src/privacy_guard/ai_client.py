"""Sends the already-protected prompt to an AI model.

With ANTHROPIC_API_KEY set, it calls Claude. Without a key it uses a mock
answer, so the demo works offline and costs nothing.
"""
import os

from privacy_guard.vault import TOKEN_RE

MODEL = os.environ.get("PRIVACY_GUARD_MODEL", "claude-sonnet-5-5")


def send(safe_prompt: str) -> str:
    if os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic
        client = anthropic.Anthropic()
        msg = client.messages.create(
            model=MODEL,
            max_tokens=600,
            system="Some values in the user's text are placeholders like <PERSON_ab12cd34>. "
                   "Keep every placeholder exactly as written in your answer.",
            messages=[{"role": "user", "content": safe_prompt}],
        )
        return msg.content[0].text
    return _mock(safe_prompt)


def _mock(safe_prompt: str) -> str:
    tokens = TOKEN_RE.findall(safe_prompt)
    person = next((t for t in tokens if t.startswith("<PERSON_")), "there")
    email = next((t for t in tokens if t.startswith("<EMAIL_ADDRESS_")), None)
    lines = [f"[Mock AI answer: set ANTHROPIC_API_KEY to use a real model]", "", f"Dear {person},", "",
             "Thank you for your time. Here is the follow-up you asked for."]
    if email:
        lines.append(f"I will also send a copy to {email}.")
    lines += ["", "Best regards"]
    return "\n".join(lines)
