"""Central configuration for Oumar OS.

Every setting comes from the environment with a safe default, so the
whole empire boots with zero configuration and zero secrets in git.
"""
from __future__ import annotations
import os
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

@dataclass(frozen=True)
class Settings:
    provider: str = "mock"
    owner: str = "Oumar Barry"
    owner_age: int = 15
    owner_city: str = "New York, USA"
    daily_budget_usd: float = 0.0
    xp_per_mission: int = 10
    xp_per_level: int = 100
    max_lessons: int = 50
    api_host: str = "127.0.0.1"
    api_port: int = 8420
    log_level: str = "INFO"
    timezone: str = "America/New_York"
    businesses: tuple = ("Viral Vault","@Oum.x","Oty","OumAPI","Oumar OS")
    goals: dict = field(default_factory=lambda: {
        "viral_vault_followers": 100_000,
        "oumx_subscribers": 501,
        "oumx_watch_hours": 3_000,
        "monthly_revenue_usd": 2_000,
    })

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            provider=os.getenv("OUMAR_OS_PROVIDER","mock").lower(),
            api_host=os.getenv("OUMAR_OS_HOST","127.0.0.1"),
            api_port=int(os.getenv("OUMAR_OS_PORT","8420")),
            log_level=os.getenv("OUMAR_OS_LOG_LEVEL","INFO").upper(),
            timezone=os.getenv("OUMAR_OS_TZ","America/New_York"),
        )

settings = Settings.from_env()

def describe() -> str:
    s = settings
    return (f"Oumar OS | owner={s.owner} ({s.owner_age}, {s.owner_city}) "
            f"provider={s.provider} budget=${s.daily_budget_usd}/day "
            f"businesses={', '.join(s.businesses)}")
