# Architecture

How TradeLab is built: the layers, the code map, the journal, who writes where, the runtime, sleep recovery and risk. The two parts (**Trader** and **Lab**) are introduced in the [README](../README.md).

## 1. Layers: each does one job

```
 BRAIN  (iterate here forever)
   L8 AI Executor    reads results, decides, curates (+ research subagent)      CLAUDE.md, AI_TEAM.md
   L7 Control       control files, git sync, CLI, dashboard
   L6 Evolver       variants, walk-forward validation, promote/retire          EVOLUTION.md
   L5 Analyzer      clean → metrics → findings → reports & charts              REPORTS.md
 FOUNDATION  (build once, test hard, freeze)
   L4 Journal       stores decisions, orders, trades, events
   L3 Execution     risk → executor → position manager → reconciler/recovery
   L2 Strategy      .tsf.yaml → indicators, expressions → Signals              STRATEGY_FORMAT.md
   L1 Market        broker connection, symbols, closed bars, broker clock      BROKER.md
   L0 Platform      settings, logging, Docker, healthchecks                    DOCKER.md
 Backtester = L1 replaced by historical bars + L3 with a simulated broker (same strategy code)
```

| Layer | Package | One job | State |
|---|---|---|---|
| L0 Platform | `paths.py`, `envfile.py`, Docker | Secrets from `.env`, behaviour from `control/*.yaml`, healthchecks | partly |
| L1 Market | `broker/`, `market/` | One adapter per broker (cTrader Open API), symbol map, closed bars, the M1 bar cache | ✅ |
| L2 Strategy | `strategy/` | TSF file + bars → Decisions and Signals; management actions under invariants | ✅ core (2026-09-29) |
| L3 Execution | `execution/` | Costs, risk sizing and the safety limits, idempotent orders, position manager, reconciler (deals per position), wake recovery | ✅ on the demo (2026-09-30) |
| L4 Journal | `journal/` (Trader: `node/store.py`) | Append-only record; the schema is a stable contract | ✅ (2026-09-30) |
| L5 Analyzer | `analyzer/` | Clean → metrics → findings → `results/` | ✅ reports + the panel's tables (2026-09-30); segment findings later ([REPORTS.md](REPORTS.md#as-built-2026-09-30)) <!-- NOTE Part 3: status updated for the analyzer --> |
| L6 Evolver | `evolver/` | Variants within the limits of `control/evolution.yaml` | built (T-06): one step at a time in the research worker |
| L7 Control | `cli.py`, `dashboard/`, `gitsync.py`, `research/` | CLI, web panel, GitHub link, research mode and backfill | ✅ |
| L8 AI Executor | `CLAUDE.md` + a routine | The one AI agent; it calls a research subagent to save context and tokens. The Formationer is Python ([AI_TEAM.md](AI_TEAM.md)) | planned |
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
  market/feed.py    the Trader's live bars: M1-H1 from the broker, H4/D1 built on the trading day
  execution/        costs.py (config/costs.yaml) · risk.py (sizing, safety limits) · trading.py (the bar-close loop:
                    manage, enter, reconcile, gaps)
  node/             THE TRADER: api.py · runtime.py · store.py (SQLite journal + tracked positions) · bundle.py · settings.py
  sync/             THE LAB's link: lab.py · client.py · labdb.py (PostgreSQL: raw rows)
  journal/          the Lab's typed tables (schema.py), the import after every pull (store.py), the reader (read.py)
  research/         schedule.py · config.py · worker.py · backfill.py
  gitsync.py        publish what the Lab writes, pull main (GITHUB.md)
  codeversion.py    Lab workers restart on main's new src/; results/LAB.md
  dashboard/        FastAPI + Jinja + HTMX panel (FRONTEND.md, API.md)
config/             brokers/<name>.yaml (logical → broker symbols) · symbol_groups.yaml
control/            bot.yaml · evolution.yaml · portfolio.yaml · research.yaml · agents.yaml
                    symbols.yaml (the symbol policy) · safety.yaml (owner only)
strategies/         <family>/v<N>.tsf.yaml · _inbox/ (never loaded) · README.md (the catalog)
results/            published by the Lab (REPORTS.md)       research/  the Executor's notebook
Z_Communication/   the shared partner mailbox, its own git repo, gitignored (COMMUNICATION.md)
                                                                 docker-compose.yml  the Lab + the Trader (one project)
formations/         formations under test (AI_TEAM.md)      knowledge/      worked / under test / failed rules; compendium.md the Researcher's report
tests/              unit/ · node/ · dashboard/ · live/ (tests/README.md)
```

Planned packages: `backtest/`, `analyzer/` (TODO.md §3, Parts 2 and 3), `evolver/`, `agent/` prompts, `.github/workflows/`.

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

**As built (2026-09-30).** The Trader writes one journal row per fact: `decision` (every armed trigger: `outcome` = `OPENED`, `PAPER`, or the rule that said no, e.g. a filter name, `ONE_POSITION`, `STALE`, `SPREAD`, `MAX_RISK_PER_TRADE`), `order` (request, result code, latency, slippage against the quote; a market order takes a fresh quote first and records `drift`, what the delay since the bar close cost, and `quote_age_s`: audit A-25), `open`, `manage` (stop and target changes, closes with the engine's reason), `trade` (the closed position: R = money result / money at risk at the fill, `price_r`, `exit_reason` `SL`/`TP`/`BE`/`TRAIL`/`TIME`/`FLATTEN`/`SIGNAL`/`MANUAL`, `OFFLINE_` when it closed during a gap), `event`, `equity` and `deal`. The Lab keeps them raw in `trader_journal` and, after every pull, imports them into the typed tables `decisions`, `orders`, `opens`, `trades`, `events`, `equity` (`journal/`; the analyzer reads them with `tradelab.journal.read`). The hash registry `variants` keeps every (version, file sha256) a Trader loaded; a new hash for a version that has traded is an `E_HASH_CHANGED` alert. `trade_fixes` holds corrections to trade rows that an older reconciler wrote wrong (`tradelab trader repair-trades`, I-014: rebuilt from the broker's deals with the reconciler's own `close_figures`); `read.trades` applies them (`fixed: true`) and never edits the journal row. Shadow outcomes (`static_bracket_r`, `no_manage_r`) are columns of `trades`, filled from M1 bars (the backtester's `shadow.py`, Part 2).

Uptime counts: a bar the Trader never evaluated (offline, no data) is a `NOT_EVALUATED` event, never a rejected decision, so statistics are computed against the signals that were possible.

## 4. Who writes where

| Path | Written by | How |
|---|---|---|
| `results/` | the Lab (analyzer, publisher) | `tradelab git publish` (commits only `git.publish_paths`) |
| `strategies/<family>/vN` with `origin: lab` | the Lab (evolver) | the same publish |
| `IDEAS.md` | the Executor (writes), you (decide) | small ideas done and logged; big ones `PROPOSED` → you decide |
| `control/` (except `safety.yaml`), `research/`, `docs/PARTNER.md` | the Executor, you, the panel | direct commits; the Lab validates and sends settings to the Trader within ~5 minutes |
| `control/safety.yaml`, `control/symbols.yaml` | **only you** | the Executor proposes symbol changes in IDEAS.md |
| `strategies/` new families or manual versions | the Executor, you | PR or commit after `tradelab validate` |
| `src/`, `tests/`, Docker, `docs/` | the Executor (small tested fixes in Executor-writable paths; the rest by PR), you | tests must pass |
| `.env` | **only you** | never in git, never printed |

**Config split:** `.env` = technical (secrets, accounts, ports, the real-money lock). `control/*.yaml` = behaviour (risk, strategies, evolution, schedule, git), versioned in git.

## 5. Runtime

| Stack | Service | Job |
|---|---|---|
| Trader (the `trader` service of `docker-compose.yml`) | `trader` (~210 MB, code baked in) | Broker connection, trading (L1–L4), journal in the `trader_data` volume, the API ([API.md](API.md)) |
| Lab (`docker-compose.yml`, on the VPS) | `db` | PostgreSQL 16: every Trader's full history |
| | `lab-sync` | Trader status every minute, collect every 4 h, settings push, the GitHub link |
| | `research` | Research mode and backfill (low CPU priority, [RESEARCH.md](RESEARCH.md)) |
| | `lab-api` | The panel's door to the Lab (Tailscale only, `LAB_TOKEN`; [VPS.md](VPS.md)) |
| | `harvester` | The free research agents (WebHarvester, [FREE_RESEARCH.md](FREE_RESEARCH.md)) |
| PC (`COMPOSE_PROFILES=panel,helper`) | `dashboard` | The web panel on `localhost:7777`, reading the VPS through the `lab-api` |
| | `helper` | The PC helper: lends the PC's cores to the VPS's research ([VPS.md → The PC helps](VPS.md#the-pc-helps-phase-2)) |
| | `analyzer` | `tradelab analyze worker`: BRIEF every 4 h, all of `results/` at 22:15 UTC; the evolver joins later <!-- NOTE Part 3: the service runs now --> |
| | `autoheal` | Restarts unhealthy containers |

**Sleep and hibernation** (a machine running the Trader can stop mid-trade: the VPS restarting, or the PC's emergency Trader asleep):
1. Every position carries a **server-side stop-loss**.
2. `restart: unless-stopped` + autoheal + Docker Desktop autostart.
3. **Wake detection** (built): a wall-clock jump over `system.gap_detect_s`, a lost broker connection, or the time the Trader was down (since its last heartbeat) is a `GAP` event, kept in the Trader's store. Entries then wait (`GAP_RECOVERY`) until a poll has reconciled positions and deals **per position** (trades closed during a gap become `OFFLINE_SL/TP`). The position manager runs `manage()` on every bar since the last one it managed, so an overdue flatten, time exit or trailing stop happens on the first bar after waking. A signal older than `system.stale_signal_bars` is recorded as `STALE`, **never executed**; minutes the loop missed are a `NOT_EVALUATED` event.

**The VPS** (owner, 2026-10-10): the Lab, the Trader and the WebHarvester run 24/7 on a VPS shared with another project, inside the cores, RAM and disk `.env` gives them; the PC becomes a research helper and keeps only a manual emergency Trader ([VPS.md](VPS.md)).

## 6. Risk in research mode

- **Equal-swing sizing** (owner, 2026-10-12; `control/sizing.yaml`, written monthly by `research/sizing.py`, carried in the bundle): while `enabled: true`, a family risks `risk.per_trade × w(family)` (w = target daily swing ÷ the family's 10Y `sd_day`, 0.25–3.0, at most ×1.5 a month, 1 without a 10Y figure), rounded down to the lot step; every safety check, `max_risk_per_trade_pct` included, is unchanged and refuses what is too large. Off, nothing changes. **Who switches it** (owner, 2026-10-15: the demo is the agents'): `mode: auto` (the default) follows the risk book's demo verdict (`research/risk.py`, results/RISK.md, out of sample): equal swing, with the cluster factors when strategies that lose together should share one budget, the risk book's hierarchical-risk-parity weights when `hrp` wins (the Book's allocation, PLAN.md direction 11 part 4; only once the risk book weighs every measured family's trading version, else equal swing), or off when equal R is as good (the file's `scheme:` says which); in auto mode the weights average 1 (risk moves between families, the total does not grow) and the ×1.5 monthly step applies to that scaled weight; a new trading version or a family's first 10Y figure redoes the file at once (T-126). `mode: manual` keeps the file's `enabled` and `scheme`.
- **A share of the risk** (owner, 2026-10-18): `size: 0.25` on a family's control/portfolio.yaml line (the small-sample route, docs/EVIDENCE.md §10) multiplies its risk after the sizing above; only a value in (0, 1] counts, so a typo never sizes up, and the minimum lot stays allowed up to a normal trade's cap (`execution/trading.py` `portfolio_sizes`).
- **The same fixed money risk on every trade** (`control/bot.yaml` → `risk.per_trade: 100`). Every result is in **R**, computed from the actual risk after lot rounding.
- No compounding, no cross-strategy stop-outs. Owner-only `control/safety.yaml` holds only **bug catchers**, set so normal research losses never trip them:
  - 10% total open risk
  - a 20% drawdown kill switch
  - a pause after a 3% daily loss
  - 400 positions
  - an order refused above 0.05% risk (5× the planned $100)
  - 20 lots per order

  Strategies may set their own limits.
- **How it's enforced** (`execution/risk.py`, built 2026-09-30): lots are rounded **down** to the broker's step, so a trade never risks more than planned (a coarse step can mean less: R is always measured against the real risk at the fill); a stop so wide that the minimum lot would risk over 1.5× the plan is refused (`MIN_LOT_TOO_RISKY`). Every new order passes the limits above in this order: kill drawdown (the Trader also goes to standby), daily-loss pause (no new entries for the rest of the UTC day), positions, risk per trade, lots per order, total open risk. The limits read the account's equity fetched at that bar close, never the last poll's, so a loss the broker's stop booked since then already counts (T-26; the partner's TB-1 #3). A live account trades only with `mode: live` **and** `ALLOW_LIVE=true`; otherwise the Trader stands by (`LIVE_LOCKED`). An order whose stops the broker didn't attach gets them sent again, or the position is closed (`STOPS_MISSING_CLOSED`). Stop and limit entries (T-34, I-010) wait at the broker as pending orders with their stops attached (kept in the Trader's store, `pending` in its status) and count as open risk and a position until they fill or are cancelled ([STRATEGY_FORMAT.md §3.8](STRATEGY_FORMAT.md)). A limit at the signal price (`offset_ticks`, `wait_bars`, T-158) is backtested only: the Trader refuses its track until T-160.
- Going live needs `risk.mode: percent`, stricter `safety.yaml`, `mode: live` **and** `ALLOW_LIVE=true` in `.env` (only you).
