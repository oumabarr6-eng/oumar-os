"""Security guardrails shared by every agent and the API.

Rules of the empire: no secrets in git, no account risk, no illegal
money, no private messages. These helpers enforce them in code.
"""
from __future__ import annotations
import hashlib, hmac, os, re, secrets

SECRET_PATTERNS = [re.compile(p) for p in (
    r"sk-[A-Za-z0-9]{20,}", r"AIza[A-Za-z0-9_-]{20,}",
    r"ghp_[A-Za-z0-9]{20,}", r"xox[baprs]-[A-Za-z0-9-]{10,}",
)]
FORBIDDEN = ("password","api_key","secret","token","private_key")

def scan_for_secrets(text: str) -> list[str]:
    return [p.pattern for p in SECRET_PATTERNS if p.search(text)]

def redact(text: str) -> str:
    for p in SECRET_PATTERNS: text = p.sub("[REDACTED]", text)
    return text

def new_api_key(prefix: str = "oum") -> str:
    return f"{prefix}_{secrets.token_urlsafe(24)}"

def hash_key(key: str) -> str:
    return hashlib.sha256(key.encode()).hexdigest()

def key_matches(key: str, stored_hash: str) -> bool:
    return hmac.compare_digest(hash_key(key), stored_hash)

def env_key_present(name: str) -> bool:
    return bool(os.getenv(name))
