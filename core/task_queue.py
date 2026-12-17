"""Priority task queue: missions ranked by impact, executed in order."""
from __future__ import annotations
import heapq, itertools, time
from dataclasses import dataclass, field

@dataclass(order=True)
class Task:
    priority: int                      # lower = sooner
    seq: int = field(compare=True)
    agent: str = field(default="", compare=False)
    mission: str = field(default="", compare=False)
    created: float = field(default_factory=time.time, compare=False)
    status: str = field(default="queued", compare=False)
    result: str = field(default="", compare=False)

class TaskQueue:
    """Impact-first queue. Priority 1 = money/account critical, 9 = nice."""
    def __init__(self) -> None:
        self._heap: list[Task] = []
        self._seq = itertools.count()
        self.done: list[Task] = []
    def push(self, agent: str, mission: str, priority: int = 5) -> Task:
        task = Task(priority, next(self._seq), agent, mission)
        heapq.heappush(self._heap, task); return task
    def pop(self) -> Task | None:
        return heapq.heappop(self._heap) if self._heap else None
    def __len__(self) -> int: return len(self._heap)
    def pending(self) -> list[Task]: return sorted(self._heap)
    def run_all(self, army: dict) -> list[Task]:
        while self._heap:
            task = self.pop(); task.status = "running"
            agent = army.get(task.agent)
            task.result = agent.run(task.mission) if agent else f"unknown agent {task.agent}"
            task.status = "done"; self.done.append(task)
        return self.done
