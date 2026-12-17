"""Daily run: CEO assigns missions, analytics prints the truth.
Schedule with cron / GitHub Actions / any free host."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agents.ceo import CEOAgent
from core import analytics
if __name__ == "__main__":
    ceo = CEOAgent(); ceo.assign_missions()
    print(ceo.daily_report()); print(analytics.report())
