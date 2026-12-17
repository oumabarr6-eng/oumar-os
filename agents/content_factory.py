"""Content Factory — lives in Oumar OS, grows with every mission."""
from agents.base import Agent


class ContentFactoryAgent(Agent):
    name = "content_factory"
    title = "Content Factory"
    emoji = "🎬"
    role = 'Produce content batches for every channel: clips, titles, hooks, sounds, lenses, shorts.'
    missions = ['Clean and format clips 1080x1920 with the eagle signature', 'Write 10 title options, keep the strongest', "Prepare tomorrow's batch before the day starts", 'Test one new format per week, measure, keep or kill']
    rules = ['Original or transformed, never plain copies', 'Hook in the first second', 'One format, one metric, two weeks to prove it', 'Preview before publishing anything new']
