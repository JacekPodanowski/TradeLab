# TradeLab: an automated trading research bot for MT5

> **A self-running research platform for intraday trading on MetaTrader 5.
> The bot does the boring work (trading, recording, cleaning and analysing the data).
> An AI agent in this repository acts as the analyst: every 4 hours it reads a compact brief of the results and decides the next steps.
> You look at charts and conclusions, and think about the next strategies.**

Status: **design phase**, demo account only. Live trading is blocked unless explicitly enabled.

> ### 🤖 To the AI agent working here
>
> **This repository is your research sandbox.** TradeLab exists so that you can do trading research. The bot collects and cleans the data, and you analyse it, decide, and experiment.
>
> **You are welcome, and expected, to improve the platform itself** whenever that makes your work better: faster reviews, fewer wasted tokens, clearer data, sharper analysis, less repetitive manual work. If you keep doing something by hand, automate it. If data you need is missing, add it. If a report wastes your time, fix it.
>
> **Every improvement goes through [`IDEAS.md`](IDEAS.md):** small ones you just do and log there, and big ones you propose there and wait for the owner's decision. The rules are in [§6, Improvement ideas](#improvement-ideas-ideasmd). The only limits are the guardrails in §6: `.env`, `control/safety.yaml`, live trading, and foundation code without an approved PR.

---

## 1. Goal and vision

**Goal:** find, improve and keep the intraday strategies that make the most money, with as little manual work as possible.

**What this is:** a **research bot**, not just a trading bot. Its job is to produce trustworthy data about strategies:

1. **Fully automatic.** It runs 24/7 in Docker, trades many strategies in parallel on an MT5 demo account, recovers from PC sleep, crashes and reconnects, and needs nobody to babysit it.
2. **Records everything.** It stores every decision (including trades it chose *not* to take), every order and trade, and the market context at the time.
3. **Cleans and analyses by itself.** The raw journal flows into an **analyzer layer**. It cleans the data, computes the statistics, finds patterns, and writes short, grouped reports and charts. Nobody does analysis by hand.
4. **Develops itself.** An **evolver** makes careful, rule-bound improvements (v1 → v2 → v3 …). An **AI agent** (Claude, working in this private repo) reviews the results every 4 hours and acts like a human analyst: it keeps the winners, prunes the losers, starts experiments and proposes new strategies and code improvements.
5. **An agent research sandbox.** The agent isn't just a user of the platform. It improves the platform, automating its own repetitive work and sharpening its own analysis through [`IDEAS.md`](IDEAS.md).
6. **A platform for the AI and for you.** The repo is the shared workspace. The bot publishes results into it, and the agent (and you) answer with decisions, new strategies and research jobs. Every step is a git commit, so it's visible and reversible.
7. **Server-ready.** Everything is in Docker, so it can move from this PC to a VPS or server without changes.

**Design principle:** *build the foundation once, test it hard, then leave it alone.*
Connection, orders, position management, recording and recovery must **just work**. After that, all effort goes into **the brain**: analysis, evolution, strategy research and the AI agent.

---

## 2. The research loop

```
        ┌──────────────────────────── runs 24/7 in Docker ────────────────────────────┐
        │                                                                             │
 MT5 ◄──┤  TRADER  ── every decision, order, trade ──►  JOURNAL (PostgreSQL)          │
 demo   │    ▲                                              │                        │
        │    │ strategies + control                         ▼                        │
        │    │                                        ANALYZER  (clean → metrics →    │
        │    │                                          findings → reports/charts)    │
        │    │                                              │                        │
        │    │                                              ▼                        │
        │    └──────────────── new versions ─────────── EVOLVER (bounded auto-tuning, │
        │                                               promote / retire, backtests) │
        │                                                     │                      │
        └────────────────────────── git push results/ ────────┼──────────────────────┘
                                                              ▼
                              ┌──────────────── private GitHub repo ───────────────┐
                              │ results/   ← published by the bot (BRIEF every 4h) │
                              │ control/   ← decisions by the AI agent / you       │
                              │ strategies/← new strategies & versions             │
                              │ research/  ← agent's notes, experiment log         │
                              └──────▲───────────────────────────┬─────────────────┘
                                     │ commits / PRs             │ reads every 4h
                              ┌──────┴───────────────────────────▼─────────────────┐
                              │ AI AGENT (Claude): the analyst                     │
                              │ 4h review → decisions → experiments → PRs           │
                              └──────▲─────────────────────────────────────────────┘
                                     │ asks, reviews, approves
                                    YOU  (dashboard, charts, GitHub on phone or PC)
```

**One day in the life:**

| When (UTC) | Who | What |
|---|---|---|
| all day | Trader | Trades every strategy variant on each of its symbols and timeframes on demo, and journals everything |
| every 4h at :45 (03:45 … 23:45) | Analyzer | Writes `results/BRIEF.md` (≤ 60 lines: what changed, what's near a threshold, `NEEDS_ACTION`) and pushes it |
| every 4h at :00 (00:00 … 20:00) | AI agent | **Quick review**: reads only the BRIEF. Nothing to do → one journal line and stop. Otherwise it follows the pointers and acts |
| 22:15 | Analyzer | Nightly: cleans the day's data, computes metrics and findings, builds all of `results/` and the charts |
| 22:30 | Evolver | Runs any due mutations, backtests, promotions and retirements (within strict limits) |
| 22:45 | Publisher | Commits and pushes `results/` (plus any new versions) to the repo |
| 00:00 | AI agent | **Deep review**: SUMMARY, REVIEW, HEALTH, experiments → portfolio decisions, research jobs, PRs, the daily note |
| within 5 min | Bot | Pulls `main`, validates, and applies the agent's decisions. Research jobs run the next night |
| any time | You | Look at the dashboard, read the agent's daily note, give commands by commenting `@claude` on GitHub, merge PRs |

---

## 3. Layers: each does one job

```
 ┌─────────────────────────────────────────────────────────────────────────────┐
 │  BRAIN  (iterate here forever)                                              │
 │   L8 AI Agent      reads results, decides, researches, writes PRs           │
 │   L7 Control       control files, git sync, CLI, dashboard                  │
 │   L6 Evolver       variants, walk-forward validation, promote/retire        │
 │   L5 Analyzer      clean → metrics → findings → reports & charts            │
 ├─────────────────────────────────────────────────────────────────────────────┤
 │  FOUNDATION  (build once, test hard, freeze)                                │
 │   L4 Journal       stores decisions, orders, trades, events                 │
 │   L3 Trader        risk → executor → position manager → reconciler/recovery │
 │   L2 Strategy      load .tsf.yaml, indicators, expressions, python → Signal │
 │   L1 Market        MT5 connection, symbols, closed bars, broker clock       │
 │   L0 Platform      settings, logging, Docker, healthchecks                  │
 └─────────────────────────────────────────────────────────────────────────────┘
      Backtester = L1 replaced by historical data + L3 with a simulated broker
      (the same strategy and trader code runs live, in backtests and in tests)
```

| Layer | Package | One job | Talks to | Stability |
|---|---|---|---|---|
| L0 Platform | `core/` | Secrets from `.env` + behaviour from `control/*.yaml`, logging, clock, heartbeat, healthchecks | everyone | foundation |
| L1 Market | `market/` | MT5 connection (reconnects), symbol map, **closed-bar feed**, broker time | Broker API | foundation |
| L2 Strategy | `strategy/` | Turn a strategy file plus bars into **Signals** (open long/short, close) | L1 | foundation (the format grows slowly) |
| L3a Risk | `trader/risk.py` | Signal → sized order, or a rejection with a reason code. Caps and the kill switch | L2, L4 | foundation |
| L3b Executor | `trader/executor.py` | Send orders idempotently, handle retcodes, measure slippage | Broker | foundation |
| L3c Position manager | `trader/positions.py` | SL/TP, break-even, trailing, time exits, flatten | Broker | foundation |
| L3d Reconciler | `trader/reconcile.py` | Broker = truth. Sync after restart or sleep; the recovery procedure | Broker, L4 | foundation |
| L4 Journal | `journal/` | Append-only record of everything; the schema is a stable contract | DB | foundation |
| L5 Analyzer | `analyzer/` | **Clean** (dedupe, fix gaps, flag outliers) → **metrics** → **findings** → **reports and charts** | L4 → `results/` | brain |
| L6 Evolver | `evolver/` | Create and validate variants, promote and retire (rules in [docs/EVOLUTION.md](docs/EVOLUTION.md)) | L5, backtester | brain |
| L7 Control | `control/`, `dashboard/`, `cli.py` | Apply `control/*.yaml` from git, run research jobs, publish results, web UI | everyone | brain |
| L8 AI agent | `agent/` + GitHub Actions | The analyst ([§6](#6-the-ai-agent-the-analyst)) | repo only | brain |

**Rules between layers:**

- Only through small typed interfaces (`Broker`, `BarFeed`, `Signal`, `OrderRequest`, `TradeRecord`).
- A layer never reaches two layers down.
- Strategies never place orders. They only emit Signals, and L3 decides and executes them. That's why a buggy strategy can't break position management.
- The `Broker` interface has three implementations: `Mt5Broker` (live/demo), `SimBroker` (backtests) and `FakeBroker` (tests).

---

## 4. Project structure

```
tradelab/                         (private GitHub repo)
│
├── README.md                             ← this file: vision, layers, plan
├── CLAUDE.md                             ← entry point for AI agents working in the repo
├── IDEAS.md                              ← the agent's ideas for improving TradeLab (open on top, history below)
├── .env.example                          ← TECHNICAL only: accounts, passwords, ports, git token
│                                           (the real .env is never committed)
├── DOCKER.md                             ← copy-paste Docker commands (start, logs, backup …)
├── docker-compose.yml                    ← mt5, bot, analyzer, dashboard, db, autoheal
├── Dockerfile                            ← one image for bot / analyzer / dashboard
├── pyproject.toml
│
├── docs/
│   ├── STRATEGY_FORMAT.md                ← TSF spec: the shareable strategy file format
│   ├── EVOLUTION.md                      ← how versions are created, promoted, retired
│   ├── REPORTS.md                        ← the results/ layout, codes, legend
│   ├── FRONTEND.md                       ← web panel spec (design, pages, JSON API) for the agent building it
│   └── design/panel-reference.html       ← the APPROVED panel design (visual source of truth)
│
├── strategies/                           ← one folder per strategy family
│   ├── _inbox/                           ← received from others; NOT loaded until reviewed
│   ├── london_breakout/                  ← [GENERAL] many symbols, learns its favourites
│   │   ├── v1.tsf.yaml                   ← original (human), never modified by the bot
│   │   ├── v2.tsf.yaml                   ← created by the evolver, explains its changes
│   │   └── CHANGELOG.md
│   ├── london_breakout_au/               ← [ADJUSTED: gold] same idea tuned for XAUUSD
│   │   └── v1.tsf.yaml
│   └── … 10 general families (§8)
│
├── control/                              ← ALL BOT SETTINGS: how the AI agent and you steer it
│   ├── bot.yaml                          ← mode, risk sizing, enabled strategies, schedule, system
│   ├── evolution.yaml                    ← evolver limits, finding/validation/promotion thresholds
│   ├── portfolio.yaml                    ← enable/pause families, pin/prune variants
│   ├── safety.yaml                       ← OWNER ONLY: kill drawdown, max open risk (agent can't edit)
│   └── jobs/                             ← research requests: backtest, sweep, compare …
│       └── 2026-10-05-orb-rr-sweep.yaml
│
├── results/                              ← PUBLISHED BY THE BOT (analyzer output)
│   ├── BRIEF.md                          ← every 4h: compact brief for the agent (≤ 60 lines)
│   ├── SUMMARY.md                        ← nightly: leaderboard, flags, evolution, account
│   ├── REVIEW.md                         ← only items needing a decision
│   ├── HEALTH.md                         ← uptime, sleep gaps, errors (grouped)
│   ├── families/<family>.md              ← lineage, variant comparison, segments, MFE/MAE
│   ├── charts/*.png                      ← equity curves in R, heatmaps (for you and the agent)
│   ├── jobs/<job-id>.md                  ← answers to control/jobs
│   ├── data/*.csv                        ← cleaned datasets (trades, variants, findings)
│   └── history/2026-W40/                 ← weekly frozen copies
│
├── research/                             ← THE AGENT'S (AND YOUR) NOTEBOOK
│   ├── journal/2026-10-05.md             ← daily note: what it saw, what it did, why
│   ├── ideas.md                          ← strategy idea backlog
│   └── experiments.md                    ← experiment log: hypothesis → job → result → verdict
│
├── agent/
│   ├── PLAYBOOK.md                       ← the daily routine and allowed actions
│   └── prompts/daily_review.md           ← the prompt the scheduled agent runs
│
├── .github/workflows/
│   ├── tests.yml                         ← runs all tests on every push / PR
│   ├── agent-review.yml                  ← scheduled AI agent: every 4h (quick) + 00:00 (deep)
│   └── agent-chat.yml                    ← "@claude …" in issues/PRs = remote control
│
├── config/
│   ├── brokers/icmarkets.yaml            ← logical → broker symbol names
│   └── symbol_groups.yaml                ← tags for adjusted strategies: au, fx, usidx, crypto …
│
├── src/tradelab/
│   ├── cli.py                            ← tradelab run | analyze | evolve | publish | dashboard | validate | backtest | job
│   ├── core/          settings.py  logging.py  clock.py  heartbeat.py            (L0)
│   ├── market/        broker_api.py (interface)  mt5_broker.py  symbols.py
│   │                  bars.py  history.py                                        (L1)
│   ├── strategy/      loader.py  schema.py  expr.py  indicators/  pyhooks.py
│   │                  runtime.py  → emits Signal                                 (L2)
│   ├── trader/        risk.py  executor.py  positions.py  reconcile.py
│   │                  recovery.py  runner.py                                     (L3)
│   ├── journal/       models.py  repo.py  migrations/                            (L4)
│   ├── backtest/      sim_broker.py  engine.py  walkforward.py
│   ├── analyzer/      clean.py  metrics.py  segments.py  findings.py
│   │                  charts.py  reports.py                                      (L5)
│   ├── evolver/       mutate.py  validate.py  promote.py                         (L6)
│   ├── control/       apply.py  jobs.py  gitsync.py                              (L7)
│   └── dashboard/     app.py  templates/  static/                                (L7)
│                      prototype/panel.html  ← clickable design prototype (sample data)
│
├── tests/
│   ├── unit/          test_expr.py  test_indicators.py  test_sessions_dst.py
│   │                  test_risk_sizing.py  test_schema.py
│   ├── trader/        test_positions.py  test_executor.py  test_reconcile.py
│   │                  test_recovery_sleep.py                (all with FakeBroker)
│   ├── golden/        fixed bar data → exact expected trades for each example strategy
│   ├── analyzer/      test_clean.py  test_metrics.py  (known datasets → known numbers)
│   ├── strategies/    every strategies/**/*.tsf.yaml validates and backtests
│   └── live/          smoke tests against the real MT5 demo (manual, `-m live`)
│
└── scripts/windows/   install-autostart.ps1  on-resume.ps1
```

**Who writes where (so the bot, the agent and you never collide):**

| Path | Written by | How |
|---|---|---|
| `results/` | bot (analyzer + publisher) | daily commit `bot: results 2026-10-05` |
| `strategies/<family>/vN` with `origin: lab` | bot (evolver) | same daily commit |
| `IDEAS.md` | AI agent (writes), you (decide) | agent adds ideas; you set `APPROVED` / `REJECTED` on big ones |
| `control/` (except `safety.yaml`), `research/` | AI agent, you | direct commits, validated and applied by the bot within about 5 minutes |
| `control/safety.yaml` | **only you** | CODEOWNERS + a CI guard that fails any agent change to it |
| `strategies/` new families or manual versions | AI agent, you | PR, or a direct commit after review |
| `src/`, `tests/`, `docker*`, `docs/` | AI agent (PR only), you | PR. **Tests must pass. You merge.** |
| `.env` (accounts, passwords, ports, `ALLOW_LIVE`) | **only you** | never in git |

**Config split:** `.env` = *technical* (secrets, accounts, ports, the real-money lock). `control/*.yaml` = *behaviour* (risk, strategies, evolution, schedule), versioned in git so every settings change is visible and reversible.

---

## 5. How results flow (no manual analysis)

**The journal** (PostgreSQL, append-only) stores every **decision**, including trades the bot chose *not* to take. That's what makes "learning from mistakes" possible:

| Table | One row per | Key columns |
|---|---|---|
| `accounts` | MT5 login used | `login`, `server`, `started`, `ended`, `reason`: one **epoch** per account. Equity, drawdown and the kill switch reset per epoch; R statistics don't |
| `variants` | strategy version | `family`, `version`, `sha256`, `parent`, `status`, `magic`, `origin` |
| `decisions` | trigger that fired | `variant`, `symbol`, `timeframe`, `bar_time`, `side`, `outcome` (`OPENED` or a skip code), `context` JSON |
| `orders` | order request | `request`, `retcode`, `latency_ms`, `slippage_pts` |
| `trades` | closed position | `account`, `variant`, `symbol`, `timeframe`, entry/exit, `risk_money`, `r_multiple`, `mfe_r`, `mae_r`, `exit_reason`, `context` JSON |
| `equity` | 5 minutes | `account`, balance, equity, open risk |
| `events` | system event | `GAP`, `RECONNECT`, `ERROR`, `ACCOUNT_SWITCH`, `PROMOTE`, `RETIRE` … |

```
journal (raw) ──► CLEAN ──────────► METRICS ─────────► FINDINGS ─────────► REPORT + CHARTS
                  - dedupe          - per variant:     - segments          - SUMMARY.md (≤120 lines)
                  - drop test/      N, WR, E(R), PF,     (hour, symbol,    - REVIEW.md (decisions only)
                    manual trades   DD, CI, E30,         regime, filters)  - families/*.md
                  - mark offline    cost in R          - MFE/MAE issues    - charts/*.png
                    closes          - per family,      - significance      - data/*.csv
                  - fix R when      symbol, day          + multiple-test
                    lot rounding                         correction
                    changed risk
                  - flag outliers
```

Report rules: tables instead of prose, only exceptions listed, errors grouped with counts, fixed columns so days can be compared, one legend, and a size budget. Details are in [docs/REPORTS.md](docs/REPORTS.md). **An AI agent can understand the whole state from `SUMMARY.md` alone**, and it opens deeper files only when needed.

### Web panel (for you): `http://localhost:7777`

The same cleaned data the agent reads, shown as charts. **Minimal, dark, easy on the eyes.** The full build spec is [docs/FRONTEND.md](docs/FRONTEND.md); the approved design is [docs/design/panel-reference.html](docs/design/panel-reference.html).

| Page | Shows |
|---|---|
| **Overview** | Account equity curve, today's and this week's R, a leaderboard of active variants (sparkline per row), open positions, flags |
| **Families** | Lineage tree v1 → vN (champion, challengers, retired), R equity curves per variant, segment heatmaps (hour × symbol) |
| **Trades** | Filterable trade list; click a trade to see a price chart around the entry/exit with SL/TP |
| **Agent** | The AI agent's latest daily note, its decisions (from git history), open research jobs and experiments |
| **Health** | Uptime, sleep gaps, reconnects, grouped errors |
| **Review** | Items needing a decision, with Prune / Pin / Keep buttons (these write to `control/portfolio.yaml` via git, exactly like the agent does) |

**Visual style**

- Dark only. Warm near-black background, low-contrast surfaces, no pure white text, no pure black.
- **One accent colour: a soft, warm coral** (reddish-pink with a touch of orange), deliberately muted so it never glares. It is used sparingly, for the selected item, the main equity line, active states and links.
- Everything else is warm greys. Gains and losses use a soft teal and a soft violet, only inside charts. The pair was checked with a colour-blindness validator, so gains and losses stay distinguishable and the coral stays the only warm colour. Numbers always carry a + or − sign as well.
- Lots of spacing, one font family (Geist, with Geist Mono for numbers), tabular numbers, no gradients or shadows, and subtle 1 px borders.

| Token | Value | Use |
|---|---|---|
| `--bg` | `#141214` | page background |
| `--surface` | `#1C191C` | cards, tables |
| `--border` | `#2B2629` | 1 px dividers |
| `--text` | `#E6DFDC` | main text (warm off-white) |
| `--muted` | `#948A87` | labels, axes, secondary text |
| `--accent` | `#D9826F` | **the one accent**: soft warm coral |
| `--accent-dim` | `#D9826F33` | accent backgrounds, hover, selection |
| `--gain` | `#33A690` | gains in charts (soft teal) |
| `--loss` | `#9C7BC9` | losses in charts (soft violet; clearly different from the coral accent) |

Tech: FastAPI + HTMX (server-rendered, no build step) + a lightweight chart library. It reads only the analyzer's cleaned tables, never the raw journal.

**Access.** On this PC the panel has **no login** (`DASHBOARD_AUTH=none`): its port is bound to `127.0.0.1`, so only this computer can open it. When TradeLab moves to a server, set `DASHBOARD_AUTH=login` to get a **proper login page** in the same dark style, with the TradeLab logo, username and password, "remember me", a secure session cookie, rate-limited attempts and a logout button. It is never a plain browser password pop-up. As a safety net, the panel refuses to start with `DASHBOARD_AUTH=none` if it is published on anything other than localhost.

---

## 6. The AI agent (the analyst)

Claude runs **inside this private repo** through GitHub Actions ([`claude-code-action`](https://github.com/anthropics/claude-code-action)). It needs only an `ANTHROPIC_API_KEY` repository secret. A scheduled [Claude Code cloud routine](https://docs.claude.com/en/docs/claude-code) is an alternative.

**Triggers:**

- **Every 4 hours** (00:00, 04:00 … 20:00 UTC), 15 minutes after the bot publishes `results/BRIEF.md`. The 00:00 run is the **deep review**; the other five are **quick reviews**.
- **"@claude …" in any issue or PR comment** is remote control from anywhere, including your phone. For example: *"@claude why did index_orb lose this week?"*, *"@claude design a strategy for the NY lunch reversal"*, *"@claude pause all crypto"*.

**Quick review** (5× a day, built to be cheap). It reads **only** `results/BRIEF.md`, which is at most 60 lines ([docs/REPORTS.md](docs/REPORTS.md#briefmd-every-4-hours-for-the-ai-agent)):

1. `NEEDS_ACTION no` → append one line to `research/journal/<date>.md` (e.g. `16:00 ok +2.4R 9tr`) and **stop**. No other file is opened.
2. `NEEDS_ACTION yes` → open **only** the files the `WHY` lines point to, act on them (the same actions as the deep review), and log what was done in a few lines.

**Deep review** (once a day, 00:00 UTC, after the nightly analysis):

1. Read `results/SUMMARY.md`, `REVIEW.md` and `HEALTH.md`, plus `research/experiments.md` for open experiments.
2. **Health first.** If the bot has problems (gaps, errors, rejected orders), open an issue and stop.
3. **Portfolio decisions** in `control/portfolio.yaml`: pin strong variants, prune weak ones, pause families with no edge, free slots for the evolver.
4. **Research.** Read the answers to yesterday's jobs and update `experiments.md` with a verdict. Queue new jobs in `control/jobs/` (backtests, parameter sweeps, variant comparisons).
5. **Develop.** When the evidence supports it, open a PR with a new strategy family or version, or an analyzer/evolver improvement. Tests must pass.
6. Write the day's summary in `research/journal/<date>.md` (max 30 lines): what was seen, what was decided and why, and what to watch tomorrow.
7. **Improve the platform.** Check `IDEAS.md` for your decisions and start the approved ones. Add new ideas for anything the agent keeps doing by hand (see below).

**Token efficiency** is built into the data, not left to the agent's discipline:

- The analyzer does all the counting, statistics and threshold checks. The agent never computes from raw trades; it reads conclusions.
- `NEEDS_ACTION` and its `WHY` pointers are computed, so most quick reviews end after reading one small file.
- Every report has a fixed layout, a size budget (enforced by tests), rounded numbers and codes instead of sentences. The legend lives once in `agent/PLAYBOOK.md` (≤ 150 lines), not in every report.
- CSV data files are opened only for a specific question, never by default.

### Improvement ideas: `IDEAS.md`

The agent is also responsible for making **its own work easier and its analysis better**. Whenever it notices something worth improving, it writes it in **`IDEAS.md`** at the repo root. This covers:

- a task it keeps doing **by hand** that the analyzer or evolver could do automatically (e.g. "I compare M5 vs M15 per symbol every day; add a timeframe verdict to the BRIEF")
- data it keeps **missing or digging for** (a report column, a finding type, a chart)
- wasted tokens (a report section nobody reads, a pointer that should exist)
- bugs, oddities in the data, new strategy ideas, new research job types, and anything else that would improve TradeLab

**Small vs big:**

| | **Small**: do it now, then log it | **Big**: propose, then wait for your decision |
|---|---|---|
| Examples | A new field in the BRIEF, a report tweak, a playbook rule, a new research job template, a helper script, a docs fix | New features or services, changes to foundation layers (`market/`, `trader/`, `journal/`), anything that changes trading behaviour or risk, new dependencies, schema changes, anything with running cost |
| Limit | About one hour of work, only in agent-writable paths or brain-layer code, all tests pass, easy to revert | Everything that isn't small |
| Status | `DONE` right away (with the commit or PR link) | `PROPOSED` → you set `APPROVED` or `REJECTED` (edit the file, or comment `@claude approve I-007`) → the agent builds it → `DONE` |

**Layout: new on top, history below.** The top section lists **open items** (big ideas waiting for you, newest first). The bottom section is the **history**, where every finished, rejected or small-done item is kept as one line, newest first. An item moves from the top to the history when it's decided or done. Each open item uses a fixed short format (id, date, size, status, problem, proposal, benefit, effort, risk) so you can decide in seconds. See the template in [`IDEAS.md`](IDEAS.md).

**Guardrails:**

- Big `IDEAS.md` items are never started before you mark them `APPROVED`.

- The agent can't touch `.env`, `control/safety.yaml` or live trading.
- The agent can't change foundation code (`market/`, `trader/`, `journal/`) except by a PR that you merge.
- Every action is a commit, so `git revert` undoes anything.
- The bot validates every `control/` and strategy change before applying it. If validation fails, it keeps the previous state and reports `E-CONTROL` in `HEALTH.md`.
- The agent and the evolver share the 10-variants-per-family cap.

**Research jobs** (`control/jobs/*.yaml`) let the agent use the bot as a lab instrument:

```yaml
job: sweep                      # backtest | sweep | walkforward | compare | replay
target: index_orb@v2
params: {rr: [2, 3, 5, 10], range_minutes: [5, 15]}
period: {from: 2025-01-01, to: 2026-09-30}
question: "Is 10R still best on NAS100 after costs in 2026?"
```

The answer appears the next night in `results/jobs/<id>.md`, with a compact table and a chart.

---

## 7. Strategy files

A strategy is **one `*.tsf.yaml` file**: readable YAML with keywords such as `open`, `close`, `trigger`, `filters`, `risk` and `evolution`. It can also have an **optional `python:` block** for custom indicators, conditions, or a full `on_bar` hook when YAML isn't enough.

- **Portable.** It uses logical symbols (mapped per broker), named timezones, and risk in R or %. No lots and no account data.
- **Code is allowed.** Strategies are shared between **trusted people** and **reviewed before use**. Files received from others go into `strategies/_inbox/`, which the bot doesn't load. Moving a file into `strategies/<family>/` through a reviewed commit or PR is the approval. The agent can pre-review incoming files on the PR.
- **Safe by construction.** Strategy code only emits Signals. Orders, stops and position management always go through the foundation layers, and a stop-loss is required.
- **Many timeframes at once.** `market.timeframes: [M5, M15, M30]` runs every symbol × timeframe as its own **track** in parallel, with its own positions and statistics. The results show which timeframe works best per strategy and symbol. Time limits are durations (`"3h"`), so they mean the same on every timeframe, and the evolver can drop losing timeframes ([STRATEGY_FORMAT §3.2](docs/STRATEGY_FORMAT.md)).
- **General or adjusted.** Every file declares its scope, and the first line of its description says it plainly:
  - `[GENERAL] Works on: EURUSD, GBPUSD, XAUUSD.` tries the idea on many symbols and learns its **favourites** (the symbol fit table: `FAV` / `AVOID` / `OPEN`).
  - `[ADJUSTED: gold (XAUUSD)] Based on london_breakout@v1.` is a copy tuned for **one symbol or one group** (`strategies/london_breakout_au/`). It has its own versions and its own track record.
  - The evolver can drop symbols a general strategy is bad at, and create an adjusted strategy when a symbol clearly wants different settings. The adjusted one then takes over that symbol once it proves better ([EVOLUTION.md §4a](docs/EVOLUTION.md)). Groups and tags (`au`, `fx`, `usidx`, `crypto` …) are in `config/symbol_groups.yaml`.
- **Immutable versions.** Once a version has traded, its file hash is locked. Changes become a new version, so results always match the exact rules that produced them.

Full spec: **[docs/STRATEGY_FORMAT.md](docs/STRATEGY_FORMAT.md)**. Evolution rules: **[docs/EVOLUTION.md](docs/EVOLUTION.md)**.

---

## 8. The first 10 strategies

These are starting hypotheses with a mix of edges, all intraday or short-term. The lab and the agent will find out which ones actually work after costs.

| # | Family | Edge | Markets | Timeframes (tested in parallel) | Flat EOD | Basis |
|---|---|---|---|---|---|---|
| 1 | `london_breakout` | Breakout of the Asian range at the London open | EURUSD, GBPUSD, XAUUSD | M5, M15 | yes | Classic FX session breakout |
| 2 | `index_orb` | 5-min opening range at the NY open, first candle's direction, 10R or close | NAS100, US30 | M5 | yes | Zarattini, Barbon & Aziz (2023) |
| 3 | `intraday_momentum` | First half hour predicts the last half hour | NAS100, US30 | M5, M15, M30 | yes | Gao, Han, Li & Zhou (2018), JFE |
| 4 | `vwap_reversion` | Fade ±2σ moves away from VWAP when ADX is low (ranging market) | NAS100, US30, XAUUSD | M5, M15 | yes | Intraday VWAP mean reversion |
| 5 | `rsi2_reversion` | RSI(2) pullbacks in the direction of the H1 trend | EURUSD, GBPUSD, USDJPY, AUDUSD | M15, M30, H1 | yes (before rollover) | Connors & Alvarez |
| 6 | `ema_pullback` | Pullback to EMA20 inside an EMA stack, with ADX filter | XAUUSD, NAS100, BTCUSD, EURUSD | M15, M30, H1 | no (max 16 h) | Trend continuation |
| 7 | `donchian_trend` | 20-bar breakout with a chandelier ATR trailing stop | BTCUSD, ETHUSD, XAUUSD | M30, H1 | no (max 48 h) | Turtle-style, shortened to intraday |
| 8 | `squeeze_breakout` | Bollinger bands inside Keltner channels, then expansion | XAUUSD, GBPUSD, NAS100, BTCUSD | M15, M30, H1 | yes | Volatility-compression breakout |
| 9 | `pdh_pdl_sweep` | Sweep of the previous day's high/low, then close back inside: reversal | EURUSD, GBPUSD, XAUUSD, US30 | M5, M15 | yes | Liquidity-sweep / false breakout |
| 10 | `supertrend_adx` | Supertrend flip plus ADX, with the supertrend line as trailing stop | BTCUSD, ETHUSD, NAS100, XAUUSD | M15, M30, H1 | no (max 48 h) | Volatility-stop trend following |

All 10 are **general** strategies. There is also one hand-made **adjusted** example: `london_breakout_au` (gold), which trades XAUUSD head-to-head against the general `london_breakout`. All of them run in parallel from day one. Counting every symbol × timeframe, v1 alone is **84 tracks**, and with up to 3 active variants per family the demo compares a few hundred tracks at the same time.

---

## 9. Runtime: Docker, sleep and hibernation, server

| Service | Image | Job |
|---|---|---|
| `mt5` | ours, slim (`docker/mt5`, ~2 GB) | Headless MT5 under Wine 10.0 (64-bit only) + invisible display + gRPC bridge (8001; also `localhost:18001` for tests). Logs in from `.env`, installs/updates MT5 into its volume, restarts terminal and bridge if they die. No web desktop (screenshot command in DOCKER.md) |
| `bot` | ours | L1–L4 live trading, plus applying `control/` from git |
| `analyzer` | ours | L5–L7 nightly: clean, analyse, evolve, research jobs, publish to git |
| `dashboard` | ours | Dark-mode web panel on **`localhost:7777`** ([§5](#web-panel-for-you-httplocalhost7777)): equity curves, leaderboard, lineage, trades, agent notes, health, review |
| `db` | `postgres:16-alpine` | Journal |
| `autoheal` | `willfarrell/autoheal` | Restarts containers whose healthcheck fails |

**Sleep and hibernation-proof** (the PC *will* sleep mid-trade):

1. Every position carries a **server-side stop-loss**, so risk stays capped while the PC sleeps.
2. `restart: unless-stopped` + autoheal + Docker Desktop autostart at login.
3. **Wake detection** from wall-clock jumps and heartbeat age. On wake: pause entries → reconnect → take the time from the broker (WSL2 clocks [drift after sleep](https://github.com/docker/for-win/issues/10347)) → reconcile positions and deals (trades closed while asleep are saved as `OFFLINE_SL/TP`) → enforce overdue flatten, trailing and expiry → backfill bars → **never execute a stale signal** → resume. The gap is logged to `HEALTH.md`.
4. Missed nightly analysis runs once on wake.

**Server later:** the same `docker compose up -d` works on any Linux VPS. The only changes are to keep `.env` there and point `git` at the same repo. The agent and the repo don't care where the bot runs.

---

## 10. Risk in research mode

The demo phase aims at **clean, comparable data**:

- **The same fixed money risk on every trade** (`control/bot.yaml` → `risk.per_trade: 100`, i.e. 0.01% of a $1,000,000 demo). Every result is stored and compared in **R** (multiples of risk). R is computed from the *actual* risk after lot rounding.
- There is no compounding and there are no daily stop-outs across strategies, so the statistics stay unbiased. There is only a catastrophic kill switch and an exposure cap, both in the owner-only `control/safety.yaml`.
- Strategies may set their own limits (e.g. a daily loss limit in R).
- Going live later means `risk.mode: percent` with small values, stricter `safety.yaml` values, `mode: live`, **and** `ALLOW_LIVE=true` in `.env`. That last switch is one only you can flip.

---

## 11. Demo account

Open an **MT5 demo with a hedging account type**. Many variants hold positions on the same symbol, and a *netting* account would merge them.

- Suggested: **IC Markets (Raw Spread, MT5)** or **Pepperstone (Razor, MT5)**. Both offer forex, gold, index CFDs and crypto CFDs, with hedging.
- Settings: USD, balance **1,000,000** (or the largest the form allows), leverage 1:100 or higher.
  - A big balance doesn't change the results, because they're measured in R with a fixed $100 risk. What it gives is **margin headroom**: hundreds of tracks can hold positions at once without "not enough money" rejections, which would silently skip trades and bias the research.
- Paste the login, password and server name (e.g. `ICMarketsSC-Demo`) into `.env`.
- Check symbol names in Market Watch and fix `config/brokers/<broker>.yaml` if needed (`US30` vs `DJ30`, `NAS100` vs `USTEC`, suffixes).
- Some brokers expire inactive demo accounts. The bot keeps yours active, but check your broker's policy.

**Fresh account in one command** (out of funds, expired demo, or a clean restart), see [DOCKER.md](DOCKER.md):

| Mode | Command | What happens |
|---|---|---|
| Guided | `scripts\new-account.ps1` | Opens the broker's site. You create the demo (about 1 minute) and paste the login, master password and server |

The script pauses the bot, logs the old account in `data/accounts.log`, update `.env`, recreate the mt5 container, wait for it, run `pytest tests/live -m live`, and resume the bot only if the checks pass. **History is never lost:** a new login starts a new account epoch, and every strategy's R statistics carry on.

MetaQuotes-Demo (verified 2026-09-28) trades forex and metals only: its index CFDs are view-only and it has no crypto, so those strategy tracks are skipped there. For indices and crypto, use a broker demo such as IC Markets. With a $1,000,000 demo and the 30% kill switch, running out of funds should be rare anyway.

---

## 12. Automated tests

The foundation is only "done" when its tests prove it. **Every push and PR runs the full suite in GitHub Actions**, and PRs from the agent can't be merged while it fails.

| Suite | What it proves | How |
|---|---|---|
| `unit/` | Expressions, indicators, sessions/DST, sizing and schema are correct | Indicators are compared to reference values (e.g. TA-Lib/pandas-ta on fixed data); DST switch dates are tested explicitly |
| `trader/` | **The position manager, executor and reconciler just work** | `FakeBroker` scenario scripts: fill, partial fill, requote, rejection, SL/TP hit, break-even, trailing, flatten, weekend, reverse, duplicate-send protection |
| `trader/test_recovery_sleep.py` | Sleep and hibernation are handled | Simulates gaps of 5 min to 3 days with positions open: closed offline, flatten overdue, trailing catch-up, stale signals ignored |
| `golden/` | The strategy runtime is deterministic and unchanged | Fixed bar files → the exact expected list of trades for each of the 10 strategies. Any difference fails the build |
| `analyzer/` | Reports tell the truth | Hand-made datasets with known answers (E, PF, drawdown, CI, segment findings) |
| `unit/` strategy and config files (**exists now**) | Every strategy and config file in the repo is valid | Schema, expression compile, symbol map, a short backtest runs |
| `live/` (**exists now**) | Broker connection, live data, and order handling work on the real demo | `test_connection` (demo, hedging, Algo Trading, latency, broker clock), `test_market_data` (every symbol × timeframe the strategies use), `test_order_lifecycle` (open with SL/TP → modify → close → read result from deal history, hedging, pending orders, rejected stops). `pytest tests/live -m live` / `-m live_trading`. See [tests/README.md](tests/README.md) |

The target is **≥ 90% coverage on foundation packages** (`core`, `market`, `strategy`, `trader`, `journal`).

---

## 13. Implementation plan

**Phase 1: Foundation.** *Build it well once, then freeze it.*

1. Repo, Docker skeleton, settings, logging, CI with tests (L0).
2. `Broker` interface + `FakeBroker` + `Mt5Broker`, symbol map, closed-bar feed, broker clock (L1).
3. Strategy loader, schema, expression compiler, built-in indicators, python hooks → Signals (L2), plus golden tests.
4. Risk, executor, position manager, reconciler and recovery (L3), with the scenario and sleep test suites.
5. Journal schema and migrations (L4).
6. Run all 10 strategies on the demo for a week or more. Fix what the real world reveals. **Then freeze L0–L4**: after this, changes only come through PRs that pass all tests.

**Phase 2: Eyes.** Analyzer and reports (L5): cleaning, metrics, charts, `results/`, dashboard, and git publishing.

**Phase 3: Brain.**

1. Backtester (`SimBroker`) + walk-forward, and research jobs (`control/jobs`).
2. Evolver (L6) with all the limits in [docs/EVOLUTION.md](docs/EVOLUTION.md).
3. AI agent (L8): `CLAUDE.md`, `PLAYBOOK.md`, the daily and chat workflows, the portfolio control loop.

**Phase 4: Growth** (this is where the ongoing effort goes). The agent and you research new strategy families, better findings (regime detection, news filters), portfolio-level selection, and eventually a live-account profile.

---

## 14. Quick start (once Phase 1 exists)

```powershell
# 1. Install Docker Desktop (WSL2) and enable "Start Docker Desktop when you sign in"
# 2. Clone the private repo and fill in .env (every line marked PASTE)
docker compose up -d        # first run builds the ~2 GB MT5 image and installs MT5 (a few minutes)
# 3. docker compose run --rm tester pytest tests/live -m live  → checks the MT5 login, account and data
# 4. http://localhost:7777 → dashboard
# 5. Bot behaviour is in control/*.yaml (risk, strategies, evolution); .env is only secrets and ports
docker compose exec bot tradelab validate strategies/
docker compose logs -f bot
```

| Command | What it does |
|---|---|
| `tradelab validate <path>` | Schema, expressions, symbol map, version hash |
| `tradelab backtest <family@vN> --from --to` | Backtest using the same runtime as live |
| `tradelab job <file>` | Runs a research job now instead of waiting for tonight |
| `tradelab analyze` / `tradelab publish` | Rebuild `results/` / push it to git now |
| `tradelab fork <family@vN> [--as new_family]` | Start a new version or family by hand |
| `tradelab prune` / `tradelab pin <family@vN>` | The same actions as `control/portfolio.yaml` |
| `tradelab resync` | Runs the wake-recovery procedure now |

---

## 15. Decisions log

| Topic | Decision |
|---|---|
| Purpose | Automated **research** platform; the AI agent is the analyst |
| Language / runtime | Python 3.13, Docker Compose; MT5 in Docker via Wine + `mt5linux` |
| Repo | Private GitHub repo = the shared workspace for the bot, the agent and you |
| Markets | Forex majors, XAUUSD, index CFDs, crypto CFDs |
| Strategy format | TSF YAML + optional Python, reviewed before use (`_inbox/` → commit/PR) |
| Evolution | Automatic but bounded (cooldowns, min trades, max 10 variants per family). The agent and you prune |
| End of day | Each strategy decides (`session.flatten`) |
| Risk | Fixed money per trade, results in R, only a catastrophic kill switch |
| Monitoring | Web dashboard (`:7777`) + `results/` + the agent's daily journal. (ports 3000 and 8000 are left free) |
| Config | `.env` = accounts, passwords, ports only. `control/*.yaml` = all bot behaviour (in git) |
| DB | PostgreSQL 16 |
| Tests | Full suite in CI on every push and PR; foundation frozen behind the tests |

## 16. Research sources

- MT5 in Docker: [marlonsc/mt5-docker](https://github.com/marlonsc/mt5-docker), [gmag11/MetaTrader5-Docker](https://github.com/gmag11/MetaTrader5-Docker), [mt5linux](https://github.com/lucas-campagna/mt5linux), [pymt5linux](https://github.com/hpdeandrade/pymt5linux)
- WSL2 clock drift after sleep: [docker/for-win#10347](https://github.com/docker/for-win/issues/10347), [wsl-clock](https://github.com/stuartleeks/wsl-clock)
- Intraday momentum: [Gao et al., *Market Intraday Momentum* (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2440866)
- ORB: [FTO: ORB in Forex](https://forextester.com/blog/opening-range-breakout-trading-strategies/), [ORB on NAS100 research project](https://github.com/Mbaka11/OpeningRangeTradingStrategy)
- Architecture references: [NautilusTrader](https://github.com/nautechsystems/nautilus_trader), [OpenAlgo](https://github.com/marketcalls/openalgo), [best-of-algorithmic-trading](https://github.com/merovinh/best-of-algorithmic-trading)
