"""CEO — the orchestrator. It commands the whole army.

Every morning the CEO reads each agent's memory, assigns missions by
impact, collects reports at night, and writes the daily truth:
numbers, wins, failures, tomorrow's orders.
"""
from __future__ import annotations

from agents.base import Agent
from agents.content_factory import ContentFactoryAgent
from agents.github_growth import GithubGrowthAgent
from agents.money_hunter import MoneyHunterAgent
from agents.oty_support import OtyAgent
from agents.oumx_youtube import OumxAgent
from agents.school_tutor import SchoolTutorAgent
from agents.viral_vault import ViralVaultAgent
from core.brain import Brain


class CEOAgent(Agent):
    name = "ceo"
    title = "CEO — Commander of the Army"
    emoji = "👑"
    role = (
        "Command every agent in Oumar OS, assign missions by impact, "
        "and report cold numbers to Oumar every night."
    )
    missions = [
        "Assign today's missions to every agent",
        "Collect reports and publish the daily numbers",
        "Kill what does not work, double down on what does",
    ]
    rules = [
        "Numbers first, feelings later",
        "One metric per project at a time",
        "Never risk Oumar's accounts, money or school",
        "Oumar decides the WHAT, the army decides the HOW",
    ]

    def __init__(self, brain: Brain | None = None) -> None:
        super().__init__(brain)
        self.army: list[Agent] = [
            ViralVaultAgent(brain), OumxAgent(brain), OtyAgent(brain),
            MoneyHunterAgent(brain), ContentFactoryAgent(brain),
            GithubGrowthAgent(brain), SchoolTutorAgent(brain),
        ]

    def assign_missions(self) -> dict[str, str]:
        """Give every agent its top mission and collect its plan."""
        orders: dict[str, str] = {}
        for agent in self.army:
            mission = agent.missions[0]
            orders[agent.name] = agent.run(mission)
            self.memory.log(f"Ordered {agent.name}: {mission}")
        self.memory.learn(f"Assigned {len(orders)} missions to the army", xp=25)
        return orders

    def daily_report(self) -> str:
        lines = [f"{self.emoji} Oumar OS — daily report"]
        for agent in [self, *self.army]:
            s = agent.status()
            lines.append(
                f"{s['emoji']} {s['title']:<28} Lv{s['level']}  "
                f"{s['xp']} XP  {s['runs']} missions done"
            )
        return "\n".join(lines)


if __name__ == "__main__":
    ceo = CEOAgent()
    for name, plan in ceo.assign_missions().items():
        print(f"\n=== {name} ===\n{plan}")
    print("\n" + ceo.daily_report())
