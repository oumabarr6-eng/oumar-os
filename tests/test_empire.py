import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agents.registry import build_army, roster
from core import analytics, security
from core.events import EventBus
from core.task_queue import TaskQueue

def test_army_is_big():
    army = build_army()
    assert len(army) >= 17
    for name in ("trend_hunter","security_guard","automator","negotiator"):
        assert name in army

def test_roster_matches_army():
    assert {r["name"] for r in roster()} == set(build_army())

def test_every_agent_has_missions_and_rules():
    for agent in build_army().values():
        assert agent.missions and agent.rules and agent.role

def test_event_bus():
    bus = EventBus(); seen = []
    bus.subscribe("mission_done", lambda e: seen.append(e.source))
    bus.publish("mission_done", "ceo", mission="test")
    assert seen == ["ceo"] and bus.recent("mission_done")

def test_task_queue_priority_order():
    q = TaskQueue()
    q.push("a", "low", priority=9); q.push("b", "urgent", priority=1)
    assert q.pop().mission == "urgent"

def test_security_redacts_secrets():
    fake = "key is sk-" + "A"*24
    assert security.scan_for_secrets(fake)
    assert "sk-" not in security.redact(fake)
    key = security.new_api_key()
    assert security.key_matches(key, security.hash_key(key))

def test_analytics_summary_shape():
    s = analytics.summary()
    assert s["agents"] >= 8 and "leaderboard" in s and s["total_xp"] >= 0
