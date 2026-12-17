"""The official roster of the Oumar OS army.

Add an agent file, register it here in one line, and the CEO, CLI, API
and dashboard all see it instantly. This is how the army grows.
"""
from __future__ import annotations
from agents.viral_vault import ViralVaultAgent
from agents.oumx_youtube import OumxAgent
from agents.oty_support import OtyAgent
from agents.money_hunter import MoneyHunterAgent
from agents.content_factory import ContentFactoryAgent
from agents.github_growth import GithubGrowthAgent
from agents.school_tutor import SchoolTutorAgent
from agents.trend_hunter import TrendHunterAgent
from agents.video_editor import VideoEditorAgent
from agents.thumbnail_designer import ThumbnailDesignerAgent
from agents.community_manager import CommunityManagerAgent
from agents.data_analyst import DataAnalystAgent
from agents.security_guard import SecurityGuardAgent
from agents.brand_strategist import BrandStrategistAgent
from agents.negotiator import NegotiatorAgent
from agents.researcher import ResearcherAgent
from agents.automator import AutomatorAgent

AGENT_CLASSES = [ViralVaultAgent, OumxAgent, OtyAgent, MoneyHunterAgent, ContentFactoryAgent, GithubGrowthAgent, SchoolTutorAgent, TrendHunterAgent, VideoEditorAgent, ThumbnailDesignerAgent, CommunityManagerAgent, DataAnalystAgent, SecurityGuardAgent, BrandStrategistAgent, NegotiatorAgent, ResearcherAgent, AutomatorAgent]

def build_army(brain=None) -> dict:
    """Instantiate every agent, keyed by name."""
    return {cls.name: cls(brain) for cls in AGENT_CLASSES}

def roster() -> list[dict]:
    return [{"name": c.name, "title": c.title, "emoji": c.emoji,
             "role": c.role, "missions": c.missions} for c in AGENT_CLASSES]
