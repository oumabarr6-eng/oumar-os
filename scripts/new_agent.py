"""Create a new agent file from a template: python scripts/new_agent.py my_agent "My Title" """
import sys; from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = '''"""TITLE — lives in Oumar OS, grows with every mission."""
from agents.base import Agent


class CLS(Agent):
    name = "NAME"
    title = "TITLE"
    emoji = "🤖"
    role = "Describe the job this agent owns."
    missions = ["First mission", "Second mission"]
    rules = ["Never risk Oumar\'s accounts", "Cold numbers first"]
'''
if __name__ == "__main__":
    name = sys.argv[1]; title = sys.argv[2] if len(sys.argv) > 2 else name
    cls = "".join(p.capitalize() for p in name.split("_")) + "Agent"
    path = ROOT/"agents"/f"{name}.py"
    path.write_text(TEMPLATE.replace("NAME",name).replace("TITLE",title).replace("CLS",cls))
    print("created", path, "— now register it in agents/registry.py")
