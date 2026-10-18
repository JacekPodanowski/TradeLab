# TradeLab: an automated trading research lab for cTrader brokers

> **A self-running research platform for intraday trading through the cTrader Open API (IC Markets, Pepperstone).
> The Trader trades and records; the Lab cleans, analyses and researches.
> Five AI agents ([docs/AI_TEAM.md](docs/AI_TEAM.md)): the **Inventor** plans each night which strategies to invent and test; the **Executor** builds that plan four times a day and keeps the research flowing; the **Developer** does the toughest builds, the **Keeper** keeps the Lab healthy, the **Researcher** writes the compendium.
> You look at charts and conclusions, and think about the next strategies.**

Status: **Phase 1 built; the Trader trades the strategies on the demo**, live trading is locked. Phases 2 and 3 are being built in parallel. What's done and what's next: **[TODO.md](TODO.md)**. The AI Executor starts at **[CLAUDE.md](CLAUDE.md)**.

## The two parts: the Trader and the Lab

**These two names are used everywhere: in the code, the docs, the panel and when we talk about it.**

| | **Trader** | **Lab** |
|---|---|---|
| What it is | **The deployable trading bot.** Small and fast; it trades 24/7 | **The research unit** (the VPS, 24/7). Analysis, research, backfill, new strategies; the owner's PC lends its cores (the PC helper) |
| Where it runs | **The VPS** (`vps1`); the PC only as a manual emergency Trader | **The VPS**; the PC runs the web panel (reading the VPS through the `lab-api`) and the helper ([VPS.md](docs/VPS.md)) |
| What it keeps | Only the trades the Lab hasn't collected yet (SQLite) | The **full history** of every Trader (PostgreSQL), price history, results |
| What it does | Connects to the broker, trades, records every decision, order and deal, obeys the settings the Lab sends | Collects the Trader's trades every 4 h, analyses, evolves, **backfills** every strategy on the past 1 / 3 / 5 / 10 years, serves the panel's `lab-api`, talks to the AI through git (and answers their ops files: CLAUDE.md → Managing the VPS) |
| Talks to the other | Never starts a connection; it only answers ([API.md](docs/API.md)) | Checks the Trader every minute, pulls its trades, pushes its settings, and **takes over trading** when the VPS is down |
| Docker | the `trader` service of `docker-compose.yml` (one container, ~210 MB, code baked in) | on the VPS `db`, `lab-sync`, `research`, `analyzer`, `lab-api`, `harvester`, `autoheal`; on the PC `dashboard` and `helper` |

## The research loop

```
          ┌──────────── TRADER (24/7 on the VPS) ───────────────────────────┐
 BROKER ◄─┤  strategies ─► signals ─► orders   (settings from the Lab)       │
  demo    │  records every decision, order, deal ─► small journal (SQLite)   │
          └──────────────▲──────────────────────────────┬────────────────────┘
       settings bundle   │ PUT /bundle     GET /export  │ every 4 h, then ACK → the Trader deletes it
                         │ (on change)     GET /status  │ every minute (offline → alert, takeover)
          ┌──────────────┴──────────────────────────────▼────────────────────┐
          │  LAB (the VPS, 24/7)      JOURNAL (PostgreSQL: full history)      │
          │   ANALYZER (clean → metrics → findings → reports/charts)          │
          │   EVOLVER (the climb: step-by-step versions, promote / retire)    │
          │   RESEARCH (on by default): backfill 1Y/3Y/5Y/10Y, research jobs  │
          │   lab-api ─► the web panel on the owner's PC; + the PC's cores    │
          └──────────────────────────────┬────────────────────────────────────┘
                   git push results/  ▲  │  pull decisions (control/, strategies/)
                                      │  ▼
                   ┌──────────────── private GitHub repo ───────────────┐
                   │ results/   ← published by the Lab (BRIEF every 4h) │
                   │ control/   ← decisions by the Executor / you        │
                   │ strategies/← new strategies & versions             │
                   │ research/  ← agent's notes, experiment log         │
                   └──────▲───────────────────────────┬─────────────────┘
                          │ commits to main           │ reads every 6 h
                   ┌──────┴───────────────────────────▼─────────────────┐
                   │ AI MANAGER (Opus), a routine every 6 h             │
                   │ reads results → decides → builds → pushes main     │
                   └──────▲─────────────────────────────────────────────┘
                          │ asks, reviews, approves
                         YOU  (web panel, charts, GitHub on phone or PC)
```

**One day in the life:**

| When (UTC) | Who | What |
|---|---|---|
| all day | Trader | Trades every strategy variant on each of its symbols and timeframes on demo, and journals everything |
| every minute | Lab (`lab-sync`) | Checks the Trader: alive, broker connected, positions, disk. Offline for 5 min → an alert |
| every 4h at :30 (03:30 … 23:30) | Lab (`lab-sync`) | Collects the Trader's new journal rows into PostgreSQL, then acknowledges them so the Trader can delete them |
| whenever research is ON (default: always) | Lab (`research`) | Backfills strategies on past data, up to 4 cells side by side (a new cost model reruns them); you can pause it for a set time in the panel |
| every 4h at :45 (03:45 … 23:45) | Lab (analyzer) | Writes `results/BRIEF.md` (≤ 60 lines: what changed, what's near a threshold, `NEEDS_ACTION`) and pushes it |
| 22:15 | Lab (analyzer) | Nightly: cleans the day's data, computes metrics and findings, builds all of `results/` and the charts |
| whenever research is ON | Lab (evolver, Formationer, jobs) | In the research worker's rotation: new versions within strict limits, formation tests, the Executor's research jobs |
| 22:45 | Lab (publisher) | Commits and pushes `results/` (plus any new versions) to the repo |
| 23:00 UTC (01:00 Polish) | Inventor | **A short routine run** ([INVENTOR.md](INVENTOR.md), Opus): reads what came back, decides, and writes the day plan (PLAN.md → Day plan: bets, exact builds, decision rules, the day's test budget); builds nothing; commits and pushes to `main` |
| 22:00, 10:00 UTC (00:00, 12:00 Polish) | Keeper | **A routine run** ([KEEPER.md](KEEPER.md), Haiku): the Lab's health looked at and fixed, up to 3 small TODO tasks (the Haiku slots), topics kept full; decisions left for the Executor; commits and pushes to `main` |
| 01:00, 07:00, 12:00, 17:00 UTC (03:00, 09:00, 14:00, 19:00 Polish) | Executor | **A routine run** ([EXECUTOR.md](EXECUTOR.md), Sonnet): builds the day plan and takes its next steps, your findings, the inbox, the demo account, failures archived, the knowledge tests decided, topics kept full, one Sonnet TODO task at the end; commits and pushes to `main` |
| 00:07, 03:07, 08:07, 13:07, 18:07 UTC | PC (Task Scheduler) | The Trader updates itself, an hour after each routine run: if `main` changed its code and it holds no position or order, its image is rebuilt from `main` and it restarts ([DOCKER.md](docs/DOCKER.md#the-trader-updates-itself)) |
| within 5 min | Lab → Trader | The Lab pulls `main`, validates, and sends the new settings to the Trader, which applies them at the next bar close. Research jobs run when research is ON |
| any time | You | Look at the dashboard, read the Executor's daily note, steer it from the Claude app (Code tab) or the panel, merge PRs |

---

## Where to read what

| Topic | Doc |
|---|---|
| What's left to build, what waits for you | [TODO.md](TODO.md) |
| Instructions for the AI Executor, rules, permissions | [CLAUDE.md](CLAUDE.md) |
| Layers, code map, journal, who writes where, runtime, sleep recovery, risk | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| The strategy file format (TSF 1.1) and `tradelab validate` | [docs/STRATEGY_FORMAT.md](docs/STRATEGY_FORMAT.md) |
| The strategy library | [strategies/README.md](strategies/README.md) |
| Evolution: versions, limits, statistics rules | [docs/EVOLUTION.md](docs/EVOLUTION.md) |
| Research mode, backfill, bar data (M1), research jobs | [docs/RESEARCH.md](docs/RESEARCH.md) |
| `results/` and the reports | [docs/REPORTS.md](docs/REPORTS.md) |
| The Trader's API and the panel's API | [docs/API.md](docs/API.md) |
| The web panel (design, pages) | [docs/FRONTEND.md](docs/FRONTEND.md) |
| CLI commands / Docker commands | [docs/COMMANDS.md](docs/COMMANDS.md) / [docs/DOCKER.md](docs/DOCKER.md) |
| Broker accounts and cTrader keys | [docs/BROKER.md](docs/BROKER.md) |
| GitHub link and token | [docs/GITHUB.md](docs/GITHUB.md) |
| The AI team (the Executor, the Inventor, the WebHarvester's free research agents, the Formationer tool) and how the AI connects | [docs/AI_TEAM.md](docs/AI_TEAM.md) |
| Formations under test / market knowledge (worked, under test, failed; the compendium: the Researcher's report) | [formations/](formations/README.md) / [knowledge/](knowledge/README.md) |
| Messages with the partner project | [docs/COMMUNICATION.md](docs/COMMUNICATION.md), [docs/PARTNER.md](docs/PARTNER.md) |
| Tests | [tests/README.md](tests/README.md) |
| Improvement ideas (agent → you) | [IDEAS.md](IDEAS.md) |

## Quick start

```powershell
# 1. Docker Desktop (WSL2), "Start Docker Desktop when you sign in"
# 2. Fill in .env (every PASTE line; broker keys: docs/BROKER.md)
docker compose up -d --build trader                          # the Trader (the VPS runs it; on the PC only in an emergency)
docker compose up -d --build                                 # the Lab
docker compose exec lab-sync tradelab broker check           # broker login, account, a quote
docker compose exec lab-sync tradelab trader status          # the Trader as the Lab sees it
docker compose exec lab-sync tradelab validate               # the strategy library
# http://localhost:7777 → the web panel
```

## Plan

**Real data is ready (2026-09-29):** M1 bars from our broker (cTrader, IC Markets) for all 7 symbols, 2016-01 to today (BTCUSD from 2017-06, XTIUSD from 2017-07): 26.3 M bars, no gaps, in `data/bars/icmarkets/<symbol>/M1/`, where the backfill and the Formationer read. The research worker tops it up every hour through the Trader (a `BARS_STALE` alert if it falls 2 h behind); details: [research/DATA_SOURCES.md](research/DATA_SOURCES.md).

1. **Phase 1, Foundation:** broker adapters ✅, the Trader / Lab split ✅, the strategy engine core ✅, execution (costs, risk and safety limits, orders, position manager, reconciler, gap recovery) ✅ trading on the demo since 2026-09-29, the Lab's journal tables and version hash registry ✅; next: a week on demo, then freeze L0–L4.
2. **Phase 2, Eyes:** analyzer and reports ✅ (2026-09-30: `results/` BRIEF / SUMMARY / REVIEW / HEALTH / families / CSVs from the Lab's journal and the backfill cells, the panel's pages on real data, the `analyzer` service); the GitHub token is ready (2026-09-30, read and write checked); the brain-gate, CI and auto-merge workflows were built (T-09) and removed on 2026-10-14 (no GitHub Actions), the Lab publishes what it writes and pulls `main` by itself (on since 2026-10-01, T-36; GITHUB.md §5); segment findings (MFE/MAE, regime tags, BH) and SVG charts ✅.
3. **Phase 3, Brain:** backtester ✅ (costs v2: swaps, spread by hour, stop/limit entries), `backtest.run` + research jobs ✅, the research worker's rotation ✅, the evolver ✅ (36 months with 3 walk-forward folds and a process pool, T-15; drops of a losing track, symbol or timeframe and symbol-specific adjusted families, T-14), the strategy inverter ✅ (T-22), the evidence system ✅, the Formationer ✅ (first full pass running), the Executor's routine and auto-merge ✅ (T-09), the Lab's autocommit and code reload ✅ (T-35), stop and limit entries in the Trader ✅ (T-34), the trade-row repair ✅ (T-33); running on the Lab since 2026-10-01 (backfill rerun under costs v2 done, the evolver's and the Formationer's first full passes done; the Lab writes what cloud sessions need into `results/`, T-43); the first full passes are read (2026-10-02): no tuned version and no confirmed formation, so Phase 4's new families are where the edge has to come from; 2026-10-02: the evolver's bar lowered to +0.10R and every family searched again, formation edges re-tested with a cost-aware stop, a weekly bad-bar check; left: rebuilding the Trader for the reconnect fix, testing stop and limit entries on the demo, and the owner's GitHub steps so the Executor runs by itself.
4. **Phase 4, Growth:** new strategy families, better findings, portfolio selection, a live profile. **Target (owner, 2026-10-09): 10 proven profitable strategies; then the owner decides on live trading with real money.**

## 15. Decisions log

| Topic | Decision |
|---|---|
| Purpose | Automated **research** platform; the AI Executor is the analyst |
| AI team | One central AI **Executor** (Opus, effort medium) reads and decides. It calls a **research subagent** (Sonnet, effort medium) for reading, so long papers stay out of its context and cost fewer tokens. The **Formationer** is a Python tool, not an agent. ([AI_TEAM.md](docs/AI_TEAM.md)) |
| Language / runtime | Python 3.13, Docker Compose |
| Trader and Lab | Two stacks from one repo. The **Trader** is the deployable trading bot (24/7 on the VPS) and keeps only uncollected trades; the **Lab** (the VPS too, since 2026-10-11) holds the full history, analysis, research and backfill; the owner's PC runs the panel and lends its cores (the PC helper). The Lab always starts the connection |
| Research | On by default in the Lab, paused by hand for a set time; backfill of every strategy on 1Y, then 3Y; 5Y and 10Y only for promising ones; cells side by side; a new cost model reruns the grid |
| Brokers | One adapter per broker. Main IC Markets, backup Pepperstone, both through the cTrader Open API (JSON over WebSocket). MT5 was dropped: its Docker image needed Windows emulation (Wine) and was about 2 GB |
| Repo | Private GitHub repo = the shared workspace for the Lab, the Executor and you (the Trader needs no repo) |
| Markets | A short symbol policy ([control/symbols.yaml](control/symbols.yaml)): XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD (WTI oil). VIX planned as a signal, natural gas later. Other symbols in strategy files are skipped until added |
| Strategy format | TSF YAML + optional Python, reviewed before use (`_inbox/` → commit/PR) |
| Evolution | Automatic but bounded (cooldowns, min trades, max 10 variants per family). The Executor and you prune |
| Evidence (2026-09-30) | Three tiers, loose early and strict late: screen, decide at 90% (tunes itself within your bounds), commit (never tunes itself). Every decision is a named gate in `control/evidence.yaml` ([EVIDENCE.md](docs/EVIDENCE.md)) |
| End of day | Each strategy decides (`session.flatten`) |
| Risk | Fixed money per trade, results in R, only a catastrophic kill switch |
| Monitoring | Web dashboard (`:7777`) + `results/` + the Executor's daily note. (ports 3000 and 8000 are left free) |
| Config | `.env` = accounts, passwords, ports only. `control/*.yaml` = all behaviour of the Trader and the Lab (in git) |
| DB | The Lab: PostgreSQL 16 (full history). The Trader: SQLite (only uncollected rows) |
| Tests | Full suite in CI on every push and PR; foundation frozen behind the tests |
| From the partner (2026-09-29) | TSF 1.1 adds `evaluation`, `rounding`, `close.manage` invariants, `stages`/`score`/`states`, `examples`, `mirror_of`, `requirements`, `shadow`; evolver needs the standard error and ≥ 100 trades, FDR over every try, a 6-month holdout; M1 is the base for all backtest data. Details: TODO.md |

## 16. Research sources

- cTrader Open API: [help.ctrader.com/open-api](https://help.ctrader.com/open-api/), [spotware/openapi-proto-messages](https://github.com/spotware/openapi-proto-messages)
- WSL2 clock drift after sleep: [docker/for-win#10347](https://github.com/docker/for-win/issues/10347), [wsl-clock](https://github.com/stuartleeks/wsl-clock)
- Intraday momentum: [Gao et al., *Market Intraday Momentum* (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2440866)
- ORB: [FTO: ORB in Forex](https://forextester.com/blog/opening-range-breakout-trading-strategies/), [ORB on NAS100 research project](https://github.com/Mbaka11/OpeningRangeTradingStrategy)
- Architecture references: [NautilusTrader](https://github.com/nautechsystems/nautilus_trader), [OpenAlgo](https://github.com/marketcalls/openalgo), [best-of-algorithmic-trading](https://github.com/merovinh/best-of-algorithmic-trading)
