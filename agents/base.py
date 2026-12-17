"""Base class every Oumar OS agent inherits from.

An agent is a worker with a role, missions, hard rules, a brain and a
memory. It grows: every completed mission earns XP and a lesson that is
written back into the repo.
"""
from __future__ import annotations

from core.brain import Brain
from core.memory import Memory


class Agent:
    name: str = "agent"
    title: str = "Agent"
    emoji: str = "🤖"
    role: str = "Do useful work."
    missions: list[str] = []
    rules: list[str] = []

    def __init__(self, brain: Brain | None = None) -> None:
        self.brain = brain or Brain()
        self.memory = Memory(self.name)

    @property
    def system_prompt(self) -> str:
        rules = "\n".join(f"- {r}" for r in self.rules)
        lessons = "\n".join(f"- {l}" for l in self.memory.data["lessons"][-5:])
        return (
            f"You are {self.title}, one agent inside Oumar OS, the AI army of "
            f"Oumar Barry (15, New York, USA). Role: {self.role}\n"
            f"Hard rules:\n{rules}\n"
            f"Lessons you learned:\n{lessons or '- none yet, earn some'}\n"
            "Answer with a concrete plan and cold numbers. Short. Direct."
        )

    def run(self, mission: str | None = None) -> str:
        mission = mission or (self.missions[0] if self.missions else "Report status")
        result = self.brain.think(self.system_prompt, f"Mission: {mission}")
        self.memory.learn(f"Mission done: {mission}")
        return result

    def status(self) -> dict:
        return {
            "name": self.name,
            "title": self.title,
            "emoji": self.emoji,
            "level": self.memory.level,
            "xp": self.memory.data["xp"],
            "runs": self.memory.data["runs"],
            "missions": self.missions,
        }
