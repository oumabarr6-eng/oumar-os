"""Oumar OS command line — run the whole empire from your terminal.

    python cli.py army                 list every agent
    python cli.py run trend_hunter     run one agent's top mission
    python cli.py run-all              CEO assigns missions to everyone
    python cli.py report               daily report with levels and XP
    python cli.py stats                analytics leaderboard
    python cli.py plan                 today's schedule
    python cli.py queue                demo priority queue execution
    python cli.py serve                start the zero-dependency API
    python cli.py doctor               health check of the empire
"""
from __future__ import annotations
import argparse, sys
from agents.ceo import CEOAgent
from agents.registry import build_army
from core import analytics
from core.config import describe, settings
from core.scheduler import plan
from core.task_queue import TaskQueue

def cmd_army(_):
    army = build_army()
    print(f"👑 CEO + {len(army)} agents — Oumar OS army")
    for a in army.values():
        s = a.status()
        print(f"{s['emoji']} {s['name']:<20} {s['title']:<28} Lv{s['level']} {s['xp']} XP")

def cmd_run(args):
    army = build_army()
    if args.agent not in army:
        print("Unknown agent. Try:", ", ".join(sorted(army))); return 1
    print(army[args.agent].run(args.mission))

def cmd_run_all(_):
    ceo = CEOAgent()
    for name, result in ceo.assign_missions().items():
        print(f"\n=== {name} ===\n{result}")
    print("\n" + ceo.daily_report())

def cmd_report(_): print(CEOAgent().daily_report())
def cmd_stats(_): print(analytics.report())
def cmd_plan(_):
    for time, agent, mission in sorted(plan()):
        print(f"{time}  {agent:<20} {mission}")

def cmd_queue(_):
    army = build_army(); q = TaskQueue()
    q.push("money_hunter", "Find one legal $0 money path", priority=1)
    q.push("trend_hunter", "Top 3 trends right now", priority=2)
    q.push("brand_strategist", "Premium brand audit", priority=5)
    for task in q.run_all(army):
        print(f"[P{task.priority}] {task.agent}: {task.status}")

def cmd_serve(_):
    from api.server import main; main()

def cmd_doctor(_):
    army = build_army()
    print(describe())
    print(f"agents={len(army)+1} provider={settings.provider} "
          f"schedule_slots={len(plan())} stats={analytics.summary()['total_xp']} XP")
    print("doctor: OK — empire is alive")

def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="oumar-os", description="Oumar OS — AI army CLI")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("army").set_defaults(fn=cmd_army)
    r = sub.add_parser("run"); r.add_argument("agent"); r.add_argument("mission", nargs="?")
    r.set_defaults(fn=cmd_run)
    for name, fn in [("run-all",cmd_run_all),("report",cmd_report),("stats",cmd_stats),
                     ("plan",cmd_plan),("queue",cmd_queue),("serve",cmd_serve),
                     ("doctor",cmd_doctor)]:
        sub.add_parser(name).set_defaults(fn=fn)
    args = p.parse_args(argv)
    return args.fn(args) or 0

if __name__ == "__main__":
    sys.exit(main())
