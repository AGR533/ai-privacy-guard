"""Token vault: swaps sensitive values for keyed tokens and swaps them back.

Why not a plain hash?
- A plain SHA-256 of a phone number or email can be reversed by hashing every
  likely value (a dictionary attack). The token here is an HMAC: it needs the
  company's secret key, which never leaves the company.
- A hash cannot be turned back into the real value. The vault keeps a private
  token -> value table so the AI's answer can be restored for the employee.

The same value always gets the same token (with the same key), so the AI can
still follow the text: "<PERSON_3f9a2c1b> emailed <PERSON_3f9a2c1b> again".
"""
import hashlib
import hmac
import os
import re

SECRET = os.environ.get("PRIVACY_GUARD_SECRET", "dev-only-change-this-secret").encode()
TOKEN_RE = re.compile(r"<[A-Z_]+_[0-9a-f]{8}>")


class Vault:
    def __init__(self, secret: bytes = SECRET):
        self._secret = secret
        self._table: dict[str, str] = {}

    def tokenize(self, entity_type: str, value: str) -> str:
        digest = hmac.new(self._secret, f"{entity_type}:{value}".encode(), hashlib.sha256).hexdigest()[:8]
        token = f"<{entity_type}_{digest}>"
        self._table[token] = value
        return token

    def restore(self, text: str) -> str:
        """Put real values back into text that came back from the AI."""
        return TOKEN_RE.sub(lambda m: self._table.get(m.group(0), m.group(0)), text)

    def tokens(self) -> list[str]:
        return list(self._table)

    def __len__(self) -> int:
        return len(self._table)
