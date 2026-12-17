# 👑 Oumar OS

### One repo. An army of AI agents running my whole business.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-gold)
![Budget](https://img.shields.io/badge/Budget-%240-brightgreen)
![Agents](https://img.shields.io/badge/AI%20Agents-8-purple)
![Made in](https://img.shields.io/badge/Made%20in-New%20York-red)

> I am 15. I run a Snapchat account, a YouTube channel, a messaging app,
> a content pipeline and a money hunt — at the same time, while going to
> school. No human team can do that. So I built an army that lives in
> this repo.

**Oumar OS** is the control center of everything I build. Eight AI agents
live here. Each one owns a business, has hard rules it can never break,
a memory that grows after every mission, and a level that goes up as it
works. A CEO agent commands them all, assigns missions every morning and
reports cold numbers every night.

They don't just answer questions. **They work, they remember, they level up.**

---

## ⚡ Run it in 10 seconds

```bash
git clone https://github.com/oumabarr6-eng/oumar-os.git
cd oumar-os
python main.py
```

That's it. No install, no API key, no credit card. Pure Python standard
library, mock brain included. The CEO wakes the army, assigns 7 missions
and prints the daily report.

```bash
python main.py report   # levels, XP, missions done
python main.py plan     # today's schedule, hour by hour
```

Open `index.html` in a browser to see the dashboard: every agent, its
role, its level and its current mission.

## 🧠 Give the army a real brain

The brain is interchangeable. One environment variable, same army:

```bash
cp .env.example .env
# OUMAR_OS_PROVIDER=gemini   (free tier)
# OUMAR_OS_PROVIDER=groq     (free tier)
# OUMAR_OS_PROVIDER=claude
python main.py
```

Keys live only in `.env`, which is git-ignored. **No secret ever enters
this repo.**

---

## 🤖 The army

| Agent | Business it runs | Its obsession |
|---|---|---|
| 👑 **CEO** | The whole empire | Missions by impact, cold numbers nightly |
| 🏀 **Viral Vault Commander** | Snapchat @viralvault_us | 100,000 followers, 2 killer clips a day |
| 🌑 **@Oum.x Director** | YouTube dark ambience | 1-hour video + 3 shorts + live, daily |
| 💬 **Oty Guardian** | Oty messaging app | Users, safety, support, zero private-message reading |
| 💰 **Money Hunter** | Revenue | Legal, $0 budget, passive first, hype never |
| 🎬 **Content Factory** | Every channel | Hooks in 1 second, tomorrow's batch ready today |
| ⭐ **GitHub Growth** | This repo and my others | Demos first, daily ships, stars earned not bought |
| 📚 **School Tutor** | School | Explain until it clicks, never just give answers |

Every agent is a Python class with four things:

1. **A role** — one business, one obsession.
2. **Missions** — concrete jobs, ordered by impact.
3. **Hard rules** — lines it can never cross (never risk an account,
   never read private messages, never fake engagement…).
4. **Memory** — `memory/<agent>.json`, rewritten after every mission
   with XP and lessons learned. Commit it and the agent remembers forever.

## 🏗️ Architecture

```
oumar-os/
├── main.py               # entry point: run / report / plan
├── index.html            # dark premium dashboard (GitHub Pages ready)
├── agents/
│   ├── base.py           # every agent inherits role+missions+rules+memory
│   ├── ceo.py            # orchestrator: assigns missions, daily report
│   ├── viral_vault.py    # Snapchat empire
│   ├── oumx_youtube.py   # YouTube dark ambience
│   ├── oty_support.py    # messaging app guardian
│   ├── money_hunter.py   # legal $0-budget revenue
│   ├── content_factory.py
│   ├── github_growth.py
│   └── school_tutor.py
├── core/
│   ├── brain.py          # Gemini / Groq / Claude / mock, one interface
│   ├── memory.py         # JSON memory + action journal + XP/levels
│   └── scheduler.py      # who works at what hour
├── memory/               # agents grow here (JSON, git-ignored by default)
├── logs/                 # every action, timestamped
└── tests/                # pytest suite, runs in mock mode
```

## 📅 A day inside Oumar OS

| Time | Agent | Mission |
|---|---|---|
| 07:54 | 🌑 @Oum.x | Morning video + short #1 |
| 09:54 | 🏀 Viral Vault | Pick the 2 strongest clips, schedule everything |
| 13:00 | 🌑 @Oum.x | Short #2 |
| 16:00 | 📚 School Tutor | Homework, explained properly |
| 17:30 | 💰 Money Hunter | Scan legal money opportunities |
| 17:54 | 🌑 @Oum.x | Daily live starts |
| 18:30 | 💬 Oty Guardian | App health, users, reports |
| 19:30 | 🎬 Content Factory | Tomorrow's batch |
| 20:30 | ⭐ GitHub Growth | Ship one improvement |
| 21:30 | 👑 CEO | Daily report: numbers, wins, tomorrow's orders |

Point cron, GitHub Actions or any free host at `core/scheduler.py` and
the army works while I sleep, while I'm at school, while I'm living.

## 🌱 How the agents grow

- Every completed mission: **+10 XP** and a written lesson.
- Every 100 XP: **level up**. Levels are public on the dashboard.
- Lessons feed back into the agent's system prompt, so an agent that
  failed yesterday literally thinks differently today.
- New business? Copy an agent file, change the role, missions and
  rules, register it in the CEO. The army grows by one soldier.

## 🗺️ Roadmap

- [x] 8 agents, CEO orchestration, memory, XP, scheduler, dashboard
- [x] Mock brain + Gemini / Groq / Claude providers
- [ ] Live stats connectors (Snapchat, YouTube, Oty) feeding the CEO
- [ ] GitHub Actions running the daily schedule for free
- [ ] Agent-to-agent messages (Content Factory → Viral Vault handoff)
- [ ] Voice report from the CEO every night
- [ ] Public leaderboard: which agent earned the most XP this week
- [ ] One-click deploy buttons (Render / Railway / Fly.io free tiers)


## 🏛️ v2 — The Empire Edition

Oumar OS grew up. **18 agents**, a real core, an API, a CLI, docs,
scripts, examples and a premium dashboard. Still zero dependencies.

### New agents
📈 Trend Hunter · 🎞️ Video Editor · 🖼️ Thumbnail Designer ·
🗣️ Community Manager · 🔢 Data Analyst · 🛡️ Security Guard ·
♟️ Brand Strategist · 🤝 Negotiator · 🔬 Researcher · ⚙️ Automator
— joining CEO, Viral Vault, @Oum.x, Oty, Money Hunter, Content
Factory, GitHub Growth and School Tutor. Full roster: `docs/AGENTS.md`.

### Core modules
| Module | Power |
|---|---|
| `core/brain.py` | Gemini / Groq / Claude / mock, env-only keys |
| `core/memory.py` | XP, levels, lessons persisted in the repo |
| `core/events.py` | Event bus: agents publish, listeners react |
| `core/task_queue.py` | Priority missions, impact first |
| `core/analytics.py` | Leaderboard and cold numbers |
| `core/security.py` | Secret scanning, redaction, API keys |
| `core/plugins.py` | Drop a file in `plugins/`, it joins |
| `core/config.py` | One settings object, safe defaults |
| `core/logger.py` | Structured logs, console + file |
| `core/scheduler.py` | The empire's daily timetable |

### CLI
```bash
python cli.py army            # list the whole army
python cli.py run trend_hunter
python cli.py run-all         # CEO assigns every mission
python cli.py stats           # analytics leaderboard
python cli.py plan            # today's schedule
python cli.py doctor          # health check
```

### API
```bash
python -m api.server          # zero-dependency, localhost:8420
curl localhost:8420/agents
curl localhost:8420/stats
curl -X POST localhost:8420/run/trend_hunter
# or FastAPI edition:
pip install fastapi uvicorn && uvicorn api.app:app --port 8420
```

### Docs & examples
`docs/ARCHITECTURE.md` · `docs/AGENTS.md` · `docs/ROADMAP.md` ·
`docs/BUSINESS.md` · runnable code in `examples/` · automation in
`scripts/` (daily run, memory backup, new-agent generator).

### Create your own agent in 30 seconds
```bash
python scripts/new_agent.py my_agent "My Agent"
# register one line in agents/registry.py — done, it has XP and memory
```

## 🧪 Tests

```bash
python -m pytest -q
```

Mock mode, zero keys, zero network. If it's green, the army boots.

## 🤝 Contributing

Fork it, rename the agents after your own businesses, and run your own
army. Ideas, issues and pull requests are welcome — especially new agent
types and free-tier connectors. Keep the hard rules hard.

## 👤 The builder

**Oumar Barry** — 15 years old, New York, United States.

I build in public: **Oty** (my messaging app), **Viral Vault** (Snapchat),
**@Oum.x** (YouTube dark ambience), **OumAPI** (my own API), and now
**Oumar OS**, the army that runs them all. Goal: build things people use,
learn by shipping, and turn a phone and a laptop into an empire.

## 📜 License

MIT © Oumar Barry. Use it, fork it, grow your own army — keep my name on it.
