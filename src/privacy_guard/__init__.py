"""AI Privacy Guard: protects sensitive data before it reaches external AI tools."""
from privacy_guard.engine import check, load_policy
from privacy_guard.gateway import ask_ai
from privacy_guard.vault import Vault

__all__ = ["check", "load_policy", "ask_ai", "Vault"]
__version__ = "0.2.0"
