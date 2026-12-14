import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import engine  # noqa: E402


def test_safe_prompt_is_allowed():
    assert engine.check("Give me five ideas for a team offsite.")["decision"] == "ALLOW"


def test_business_terms_are_not_redacted():
    assert engine.check("Summarise our Q3 product roadmap.")["decision"] == "ALLOW"


def test_personal_data_is_redacted():
    r = engine.check("Send a reminder to jonas.weber@example.com about the invoice.")
    assert r["decision"] == "REDACT"
    assert "jonas.weber@example.com" not in r["text_sent_to_ai"]


def test_card_number_is_blocked():
    r = engine.check("Refund the customer to card 4111 1111 1111 1111 today.")
    assert r["decision"] == "BLOCK"
    assert r["text_sent_to_ai"] is None


def test_german_phone_number_is_redacted():
    r = engine.check("Please ring the supplier back on +49 151 23456789.")
    assert "23456789" not in r["text_sent_to_ai"]
