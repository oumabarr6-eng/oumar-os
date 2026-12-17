"""Video Editor — lives in Oumar OS, grows with every mission."""
from agents.base import Agent


class VideoEditorAgent(Agent):
    name = "video_editor"
    title = "Video Editor"
    emoji = "🎬"
    role = 'Edit clips like a pro: hook in 1 second, clean cuts, captions, signature, export 1080x1920.'
    missions = ["Edit today's strongest clip: hook, captions, clean export", 'Cut a 60s Spotlight version without breaking the meaning', 'Make 3 hook variants of the best video and pick by retention logic']
    rules = ['First second decides everything', 'Clean: no logos, no watermarks, no platform text', 'Never break the story with a cut']
