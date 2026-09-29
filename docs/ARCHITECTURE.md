# Architecture

How TradeLab is built: the layers, the code map, the journal, who writes where, the runtime, sleep recovery and risk. The two parts (**Trader** and **Lab**) are introduced in the [README](../README.md).

## 1. Layers: each does one job

```
 BRAIN  (iterate here forever)
   L8 AI Manager    reads results, decides, curates (+ research subagent)      CLAUDE.md, AI_TEAM.md
   L7 Control       control files, git sync, CLI, dashboard
   L6 Evolver       variants, walk-forward validation, promote/retire          EVOLUTION.md
   L5 Analyzer      clean → metrics → findings → reports & charts              REPORTS.md
 FOUNDATION  (build once, test hard, freeze)
   L4 Journal       stores decisions, orders, trades, events
   L3 Execution     risk → executor → position manager → reconciler/recovery
   L2 Strategy      .tsf.yaml → indicators, expressions → Signals              STRATEGY_FORMAT.md
   L1 Market        broker connection, symbols, closed bars, broker clock      BROKER_SETUP.md
   L0 Platform      settings, logging, Docker, healthchecks                    DOCKER.md
 Backtester = L1 replaced by historical bars + L3 with a simulated broker (same strategy code)
```

| Layer | Package | One job | State |
|---|---|---|---|
| L0 Platform | `paths.py`, `envfile.py`, Docker | Secrets from `.env`, behaviour from `control/*.yaml`, healthchecks | partly |
| L1 Market | `broker/`, `market/` | One adapter per broker (cTrader Open API), symbol map, closed bars, the M1 bar cache | ✅ |
| L2 Strategy | `strategy/` | TSF file + bars → Decisions and Signals; management actions under invariants | ✅ core (2026-09-29) |
| L3 Execution | `execution/` | Risk sizing and caps, idempotent orders, position manager, reconciler (deals per position), wake recovery | planned (Phase 1) |
| L4 Journal | `journal/` (Trader: `node/store.py`) | Append-only record; the schema is a stable contract | Trader side ✅, schema planned |
| L5 Analyzer | `analyzer/` | Clean → metrics → findings → `results/` | planned (Phase 2) |
| L6 Evolver | `evolver/` | Variants within the limits of `control/evolution.yaml` | planned (Phase 3) |
| L7 Control | `cli.py`, `dashboard/`, `gitsync.py`, `research/` | CLI, web panel, GitHub link, research mode and backfill | ✅ |
| L8 AI Manager | `CLAUDE.md` + a routine | The one AI agent; it calls a research subagent to save context and tokens. The Formationer is Python ([AI_TEAM.md](AI_TEAM.md)) | planned |
| — | `node/` (the Trader), `sync/` (the Lab's link) | The Trader's API and journal; collect / acknowledge / push / takeover | ✅ |

**Rules between layers:**
- Only through small typed interfaces (`Broker`, `BarSeries`, `Signal`, `Action`, `OrderRequest`).
- A layer never reaches two layers down.
- Strategies never place orders; they emit Signals, and L3 executes them. A buggy strategy can't break position management.
- **Where layers run:** the Trader runs L0–L4 (plus its API in `node/`); the Lab runs L4–L8, research, backfill and the link to the Trader (`sync/`).

## 2. Code map (what exists)

```
src/tradelab/
  cli.py            tradelab broker | trader | sync | research | git | validate | dashboard   (COMMANDS.md)
  broker/           base.py (the interface) · profiles.py · registry.py
                    ctrader/ client, auth, adapter, fake_server · adapters/icmarkets.py, pepperstone.py
  market/           bar_cache.py: M1 only, one file per month, every timeframe built from it
  strategy/         spec.py (file, overrides) · expr.py (compiler) · indicators.py (22 built-ins)
                    engine.py (Track: decisions, signals, management) · manage.py (invariants, rounding)
                    mirror.py · synthetic.py · pyblock.py · validate.py (tradelab validate)
  node/             THE TRADER: api.py · runtime.py · store.py (SQLite journal) · bundle.py · settings.py
  sync/             THE LAB's link: lab.py · client.py · labdb.py (PostgreSQL)
  research/         schedule.py · config.py · worker.py · backfill.py
  gitsync.py        publish results/, pull control/ (GITHUB.md)
  dashboard/        FastAPI + Jinja + HTMX panel (FRONTEND.md, API.md)
config/             brokers/<name>.yaml (logical → broker symbols) · symbol_groups.yaml
control/            bot.yaml · evolution.yaml · portfolio.yaml · research.yaml · agents.yaml
                    symbols.yaml (the symbol policy) · safety.yaml (owner only)
strategies/         <family>/v<N>.tsf.yaml · _inbox/ (never loaded) · README.md (the catalog)
results/            published by the Lab (REPORTS.md)       research/  the Manager's notebook
z_inbox/            partner messages (COMMUNICATION.md)     deploy/trader/  the Trader's compose file
formations/         formations under test (AI_TEAM.md)      knowledge/      the market-knowledge compendium
tests/              unit/ · node/ · dashboard/ · live/ (tests/README.md)
```

Planned packages: `execution/`, `journal/`, `backtest/`, `analyzer/`, `evolver/`, `agent/` prompts, `.github/workflows/`.

## 3. The journal

The Trader's SQLite holds rows until the Lab collects them; the Lab's PostgreSQL keeps everything, append-only. It stores every **decision**, including trades not taken, so the Lab can learn from them.

| Table | One row per | Key columns |
|---|---|---|
| `accounts` | broker account used | `broker`, `account_id`, `login`, `started`, `ended`: one **epoch** per account. Equity and the kill switch reset per epoch; R statistics don't |
| `variants` | strategy version | `family`, `version`, `sha256` (locked once traded), `parent`, `status`, `origin` |
| `decisions` | trigger or armed stage | `variant`, `symbol`, `timeframe`, `bar_time`, `side`, `outcome` (`OPENED` or the rule that said no), `stages`, `context` JSON |
| `orders` | order request | `request`, `retcode`, `latency_ms`, `slippage_pts` |
| `trades` | closed position | entry/exit, `risk_money`, `r_multiple`, `mfe_r`, `mae_r`, spread at entry and exit, `exit_reason`, shadow outcomes (`static_bracket_r`, `no_manage_r`), `context` JSON |
| `equity` | 5 minutes | balance, equity, open risk |
| `events` | system event | `GAP`, `RECONNECT`, `ERROR`, `NOT_EVALUATED`, `ACCOUNT_SWITCH`, `PROMOTE`, `RETIRE` … |

Uptime counts: a bar the Trader never evaluated (offline, no data) is a `NOT_EVALUATED` event, never a rejected decision, so statistics are computed against the signals that were possible.

## 4. Who writes where

| Path | Written by | How |
|---|---|---|
| `results/` | the Lab (analyzer, publisher) | `tradelab git publish` (commits only `results/`) |
| `strategies/<family>/vN` with `origin: lab` | the Lab (evolver) | the same publish |
| `IDEAS.md` | the Manager (writes), you (decide) | small ideas done and logged; big ones `PROPOSED` → you decide |
| `control/` (except `safety.yaml`), `research/`, `z_inbox/` | the Manager, you, the panel | direct commits; the Lab validates and sends settings to the Trader within ~5 minutes |
| `control/safety.yaml`, `control/symbols.yaml` | **only you** | the Manager proposes symbol changes in IDEAS.md |
| `strategies/` new families or manual versions | the Manager, you | PR or commit after `tradelab validate` |
| `src/`, `tests/`, Docker, `docs/` | the Manager (small tested fixes in Manager-writable paths; the rest by PR), you | tests must pass |
| `.env` | **only you** | never in git, never printed |

**Config split:** `.env` = technical (secrets, accounts, ports, the real-money lock). `control/*.yaml` = behaviour (risk, strategies, evolution, schedule, git), versioned in git.

## 5. Runtime

| Stack | Service | Job |
|---|---|---|
| Trader (`deploy/trader/compose.yml`) | `trader` (~210 MB, code baked in) | Broker connection, trading (L1–L4), journal in the `trader_data` volume, the API ([API.md](API.md)) |
| Lab (`docker-compose.yml`) | `db` | PostgreSQL 16: every Trader's full history |
| | `lab-sync` | Trader status every minute, collect every 4 h, settings push, the GitHub link |
| | `research` | Research mode and backfill (low CPU priority, [RESEARCH.md](RESEARCH.md)) |
| | `dashboard` | The web panel on `localhost:7777` |
| | `analyzer` | Nightly analysis, evolution, publish (Phase 2, profile `later`) |
| | `autoheal` | Restarts unhealthy containers |

**Sleep and hibernation** (the PC *will* sleep mid-trade):
1. Every position carries a **server-side stop-loss**.
2. `restart: unless-stopped` + autoheal + Docker Desktop autostart.
3. **Wake detection** from wall-clock jumps and heartbeat age. On wake: pause entries → reconnect → take the time from the broker → reconcile positions and deals **per position** (trades closed while asleep become `OFFLINE_SL/TP`) → overdue flatten and trailing → backfill bars → **never execute a stale signal** → resume. The gap is logged.

**Server later:** only the Trader moves to a VPS ([DOCKER.md](DOCKER.md#move-the-trader-to-a-vps)); the PC keeps a standby Trader for takeover.

## 6. Risk in research mode

- **The same fixed money risk on every trade** (`control/bot.yaml` → `risk.per_trade: 100`). Every result is in **R**, computed from the actual risk after lot rounding.
- No compounding, no cross-strategy stop-outs. Owner-only `control/safety.yaml` holds only **bug catchers**, set so normal research losses never trip them:
  - 10% total open risk
  - a 20% drawdown kill switch
  - a pause after a 3% daily loss
  - 400 positions
  - an order refused above 0.05% risk (5× the planned $100)
  - 20 lots per order

  Strategies may set their own limits.
- Going live needs `risk.mode: percent`, stricter `safety.yaml`, `mode: live` **and** `ALLOW_LIVE=true` in `.env` (only you).
