"""Oumar OS entry point.

Usage:
    python main.py            # CEO assigns missions to the whole army
    python main.py report     # print levels, XP and missions done
    python main.py plan       # print today's schedule
"""
import sys

from agents.ceo import CEOAgent
from core.scheduler import plan


def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    ceo = CEOAgent()
    if cmd == "report":
        print(ceo.daily_report())
    elif cmd == "plan":
        for time, agent, mission in plan():
            print(f"{time}  {agent:<16} {mission}")
    else:
        for name, result in ceo.assign_missions().items():
            print(f"\n=== {name} ===\n{result}")
        print("\n" + ceo.daily_report())


if __name__ == "__main__":
    main()
