"""Oumar OS HTTP API — FastAPI edition (optional dependency).

    pip install fastapi uvicorn
    uvicorn api.app:app --port 8420

Endpoints: /health /agents /agents/{name} /missions /stats /run/{name}
No FastAPI installed? Use the zero-dependency server: python -m api.server
"""
from __future__ import annotations
try:
    from fastapi import FastAPI, HTTPException
except ImportError as exc:  # pragma: no cover
    raise SystemExit("FastAPI not installed. Run: pip install fastapi uvicorn "
                     "— or use python -m api.server") from exc
from agents.ceo import CEOAgent
from agents.registry import build_army, roster
from core import analytics
from core.scheduler import plan

app = FastAPI(title="Oumar OS API", version="2.0.0",
              description="An army of AI agents running a whole business. "
                          "By Oumar Barry, 15, New York, USA.")
_army = build_army()

@app.get("/health")
def health(): return {"status": "ok", "agents": len(_army) + 1, "owner": "Oumar Barry"}

@app.get("/agents")
def agents(): return roster()

@app.get("/agents/{name}")
def agent(name: str):
    if name not in _army: raise HTTPException(404, "unknown agent")
    return _army[name].status()

@app.post("/run/{name}")
def run(name: str, mission: str | None = None):
    if name not in _army: raise HTTPException(404, "unknown agent")
    return {"agent": name, "result": _army[name].run(mission)}

@app.get("/missions")
def missions(): return [{"time": t, "agent": a, "mission": m} for t, a, m in plan()]

@app.get("/stats")
def stats(): return analytics.summary()

@app.get("/report")
def report(): return {"report": CEOAgent().daily_report()}
