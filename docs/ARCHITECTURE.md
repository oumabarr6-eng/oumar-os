# Architecture — Oumar OS

```
                 ┌─────────────┐
   Oumar ───────▶│  CEO Agent  │  assigns missions by impact
                 └──────┬──────┘
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
   17 specialist agents (registry.py — one line to add one)
        │               │                │
   core/brain      core/memory      core/events (bus)
   Gemini/Groq/    XP + lessons     mission_done stream
   Claude/mock     JSON in repo     analytics listens
        │
   core/task_queue (priority) · core/scheduler (daily plan)
   core/security · core/plugins · core/config · core/logger
        │
   cli.py · main.py · api/ (FastAPI or stdlib server) · index.html
```

## Design laws
1. **Zero dependencies by default** — pure Python 3.10+ stdlib.
2. **Mock brain first** — the empire boots anywhere, free, instantly.
3. **Memory lives in the repo** — commit `memory/` and agents remember forever.
4. **One registry** — CLI, API, CEO and dashboard read the same roster.
5. **Events, not coupling** — agents publish, listeners react.
6. **Security in code** — secret scanning, key hashing, redaction.
