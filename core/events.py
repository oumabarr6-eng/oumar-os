"""Event bus: agents publish what happened, anyone can subscribe.

Decoupled by design: the CEO, analytics and dashboard all listen to the
same stream without agents knowing about each other.
"""
from __future__ import annotations
from collections import defaultdict, deque
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Callable

@dataclass
class Event:
    kind: str
    source: str
    payload: dict = field(default_factory=dict)
    at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat(timespec="seconds"))

class EventBus:
    def __init__(self, history: int = 500) -> None:
        self._subs: dict[str, list[Callable[[Event], None]]] = defaultdict(list)
        self.history: deque[Event] = deque(maxlen=history)
    def subscribe(self, kind: str, handler: Callable[[Event], None]) -> None:
        self._subs[kind].append(handler)
    def publish(self, kind: str, source: str, **payload) -> Event:
        event = Event(kind, source, payload)
        self.history.append(event)
        for handler in self._subs.get(kind, []) + self._subs.get("*", []):
            try: handler(event)
            except Exception: pass  # a broken listener never stops the army
        return event
    def recent(self, kind: str | None = None, limit: int = 20) -> list[Event]:
        rows = [e for e in self.history if kind is None or e.kind == kind]
        return rows[-limit:]

bus = EventBus()
