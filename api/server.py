"""Zero-dependency API server (pure stdlib).

    python -m api.server          # http://127.0.0.1:8420
    curl localhost:8420/agents
    curl -X POST localhost:8420/run/trend_hunter
"""
from __future__ import annotations
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from agents.registry import build_army, roster
from core import analytics
from core.config import settings
from core.scheduler import plan

ARMY = build_army()
ROUTES = {
    "/health": lambda: {"status": "ok", "agents": len(ARMY) + 1, "owner": "Oumar Barry"},
    "/agents": roster,
    "/missions": lambda: [{"time": t, "agent": a, "mission": m} for t, a, m in plan()],
    "/stats": analytics.summary,
}

class Handler(BaseHTTPRequestHandler):
    def _send(self, payload, code=200):
        body = json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path in ROUTES: return self._send(ROUTES[self.path]())
        if self.path.startswith("/agents/"):
            name = self.path.split("/")[-1]
            if name in ARMY: return self._send(ARMY[name].status())
        self._send({"error": "not found", "routes": list(ROUTES)}, 404)
    def do_POST(self):
        if self.path.startswith("/run/"):
            name = self.path.split("/")[-1]
            if name in ARMY:
                return self._send({"agent": name, "result": ARMY[name].run()})
        self._send({"error": "not found"}, 404)
    def log_message(self, *args): pass

def main():
    addr = (settings.api_host, settings.api_port)
    print(f"Oumar OS API on http://{addr[0]}:{addr[1]} — {len(ARMY)+1} agents")
    HTTPServer(addr, Handler).serve_forever()

if __name__ == "__main__":
    main()
