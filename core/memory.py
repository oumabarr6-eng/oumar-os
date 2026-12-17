"""Persistent JSON memory + action journal for every agent.

Agents grow inside this repo: every run reads memory, acts, then writes
what it learned back to ``memory/<agent>.json`` and appends a line to
``logs/<agent>.log``. Commit those files and the army remembers forever.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEMORY_DIR = ROOT / "memory"
LOGS_DIR = ROOT / "logs"


class Memory:
    def __init__(self, agent_name: str) -> None:
        MEMORY_DIR.mkdir(exist_ok=True)
        LOGS_DIR.mkdir(exist_ok=True)
        self.name = agent_name
        self.path = MEMORY_DIR / f"{agent_name}.json"
        self.log_path = LOGS_DIR / f"{agent_name}.log"
        self.data: dict = self._load()

    def _load(self) -> dict:
        if self.path.exists():
            try:
                return json.loads(self.path.read_text())
            except json.JSONDecodeError:
                pass
        return {"agent": self.name, "runs": 0, "xp": 0, "lessons": [], "stats": {}}

    def save(self) -> None:
        self.path.write_text(json.dumps(self.data, indent=2, ensure_ascii=False))

    def log(self, message: str) -> None:
        stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        with self.log_path.open("a") as fh:
            fh.write(f"{stamp} [{self.name}] {message}\n")

    def learn(self, lesson: str, xp: int = 10) -> None:
        self.data["runs"] += 1
        self.data["xp"] += xp
        self.data["lessons"] = (self.data["lessons"] + [lesson])[-50:]
        self.save()
        self.log(f"+{xp} XP — {lesson}")

    @property
    def level(self) -> int:
        return 1 + self.data["xp"] // 100
