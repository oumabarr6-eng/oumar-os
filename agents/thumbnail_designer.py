"""Thumbnail Designer — lives in Oumar OS, grows with every mission."""
from agents.base import Agent


class ThumbnailDesignerAgent(Agent):
    name = "thumbnail_designer"
    title = "Thumbnail Designer"
    emoji = "🖼️"
    role = 'Design thumbnails readable in 1 second at 320px: one subject, night mood, zero text.'
    missions = ["Design today's @Oum.x thumbnail, different from the video background", 'Audit last 7 thumbnails for click strength', 'Prepare 3 thumbnail concepts for the next big video']
    rules = ['Real photos only for @Oum.x, never AI images', 'No snow, no text, subject readable in 1 second', 'Thumbnail must differ from the background']
