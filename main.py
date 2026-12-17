"""Oumar OS entry point.

    python main.py            # CEO assigns missions to the whole army
    python main.py report     # levels, XP, missions done
    python main.py plan       # today's schedule
    python main.py stats      # analytics leaderboard
    python cli.py --help      # full command line
"""
import sys
from agents.ceo import CEOAgent
from core import analytics
from core.scheduler import plan

def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    ceo = CEOAgent()
    if cmd == "report":
        print(ceo.daily_report())
    elif cmd == "stats":
        print(analytics.report())
    elif cmd == "plan":
        for time, agent, mission in sorted(plan()):
            print(f"{time}  {agent:<20} {mission}")
    else:
        for name, result in ceo.assign_missions().items():
            print(f"\n=== {name} ===\n{result}")
        print("\n" + ceo.daily_report())

if __name__ == "__main__":
    main()
