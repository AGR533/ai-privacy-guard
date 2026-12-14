import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import engine  # noqa: E402
import gateway  # noqa: E402
from vault import Vault  # noqa: E402


def test_safe_prompt_is_allowed():
    assert engine.check("Give me five ideas for a team offsite.")["decision"] == "ALLOW"


def test_business_terms_and_vague_time_words_are_allowed():
    assert engine.check("Summarise our Q3 product roadmap.")["decision"] == "ALLOW"
    assert engine.check("Draft an agenda for our weekly engineering meeting.")["decision"] == "ALLOW"


def test_personal_data_never_reaches_the_ai():
    r = engine.check("Send a reminder to jonas.weber@example.com and call +49 151 23456789.")
    assert r["decision"] == "TOKENIZE"
    out = r["text_sent_to_ai"]
    assert "jonas.weber@example.com" not in out and "23456789" not in out
    assert "<EMAIL_ADDRESS_" in out


def test_card_number_is_blocked():
    r = engine.check("Refund the customer to card 4111 1111 1111 1111 today.")
    assert r["decision"] == "BLOCK"
    assert r["text_sent_to_ai"] is None


def test_same_value_gets_same_token_and_is_restored():
    v = Vault(b"test-key")
    t1, t2 = v.tokenize("PERSON", "Maria Schmidt"), v.tokenize("PERSON", "Maria Schmidt")
    assert t1 == t2
    assert v.restore(f"Dear {t1}, thanks") == "Dear Maria Schmidt, thanks"


def test_token_depends_on_secret_key():
    assert Vault(b"key-a").tokenize("PERSON", "Maria") != Vault(b"key-b").tokenize("PERSON", "Maria")


def test_round_trip_restores_answer_for_employee():
    r = gateway.ask_ai("Write a follow-up email to Maria Schmidt at maria@example.com.")
    assert "Maria Schmidt" not in r["text_sent_to_ai"]
    assert "maria@example.com" not in r["ai_raw_answer"]
    assert "Maria Schmidt" in r["answer_for_employee"]
