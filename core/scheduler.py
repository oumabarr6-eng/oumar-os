"""Tiny scheduler: which agent works when.

Run ``python -m core.scheduler`` to print today's plan, or
``python -m core.scheduler --run`` to execute every due mission once.
For 24/7 operation, point cron / GitHub Actions / a free host at it.
"""
from __future__ import annotations

import sys
from datetime import datetime

SCHEDULE = [
    ("07:54", "oumx_youtube", "Publish the morning ambience video + short #1"),
    ("09:54", "viral_vault", "Pick the 2 strongest clips, schedule Spotlights + stories"),
    ("13:00", "oumx_youtube", "Short #2"),
    ("16:00", "school_tutor", "Homework session: explain, never just answer"),
    ("17:30", "money_hunter", "Scan for legal $0-budget money opportunities"),
    ("17:54", "oumx_youtube", "Start the daily live"),
    ("18:30", "oty_support", "Check Oty health, users, abuse reports"),
    ("19:30", "content_factory", "Produce tomorrow's content batch"),
    ("20:30", "github_growth", "Ship one improvement, answer issues, grow stars"),
    ("08:30", "trend_hunter", "Scan exploding trends, score top 10"),
    ("10:30", "data_analyst", "Numbers: what grew, what died, decision"),
    ("11:15", "community_manager", "Replies and follow-call content"),
    ("12:00", "video_editor", "Edit and export today's strongest clip"),
    ("14:00", "thumbnail_designer", "Thumbnail of the day, readable in 1s"),
    ("15:00", "researcher", "One deep research with sources"),
    ("16:30", "brand_strategist", "Brand audit and premium upgrades"),
    ("18:00", "negotiator", "Sponsor pipeline and pitch drafts"),
    ("19:00", "automator", "Automation audit and backups"),
    ("20:00", "security_guard", "Secrets, sessions and account safety audit"),
    ("21:30", "ceo", "Daily report: numbers, wins, tomorrow's missions"),
]


def plan() -> list[tuple[str, str, str]]:
    return SCHEDULE


def due_now(now: datetime | None = None) -> list[tuple[str, str, str]]:
    now = now or datetime.now()
    current = now.strftime("%H:%M")
    return [row for row in SCHEDULE if row[0] <= current]


if __name__ == "__main__":
    rows = due_now() if "--run" in sys.argv else plan()
    for time, agent, mission in rows:
        print(f"{time}  {agent:<16} {mission}")
