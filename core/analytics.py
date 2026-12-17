"""Analytics: cold numbers about the army itself.

Reads every agent memory file and turns XP, runs and lessons into the
report a businessman actually reads: who produces, who sleeps, growth.
"""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def load_memories() -> list[dict]:
    rows = []
    for path in sorted((ROOT/"memory").glob("*.json")):
        try: rows.append(json.loads(path.read_text()))
        except json.JSONDecodeError: continue
    return rows

def summary() -> dict:
    rows = load_memories()
    total_xp = sum(r.get("xp",0) for r in rows)
    total_runs = sum(r.get("runs",0) for r in rows)
    ranked = sorted(rows, key=lambda r: r.get("xp",0), reverse=True)
    return {
        "agents": len(rows), "total_xp": total_xp, "total_missions": total_runs,
        "avg_xp_per_agent": round(total_xp/len(rows),1) if rows else 0,
        "top_agent": ranked[0]["agent"] if ranked else None,
        "sleeping_agents": [r["agent"] for r in rows if r.get("runs",0) == 0],
        "leaderboard": [{"agent":r["agent"],"xp":r.get("xp",0),
                         "level":1+r.get("xp",0)//100,"runs":r.get("runs",0)}
                        for r in ranked],
    }

def report() -> str:
    s = summary()
    lines = [f"📊 Oumar OS analytics — {s['agents']} agents, {s['total_xp']} XP, "
             f"{s['total_missions']} missions, top: {s['top_agent']}"]
    for row in s["leaderboard"]:
        bar = "█" * min(30, row["xp"]//10)
        lines.append(f"{row['agent']:<20} Lv{row['level']} {row['xp']:>5} XP {bar}")
    if s["sleeping_agents"]:
        lines.append("Sleeping (0 missions): " + ", ".join(s["sleeping_agents"]))
    return "\n".join(lines)
