# TradeLab: platform tasks (brokers, light image, research mode)

Status: **decided, ready to build.** Date: 2026-09-28. The AI side (reviews, subagents, partner protocol) is in [AI_Brain.md](AI_Brain.md).

## Decisions made

| Topic | Decision |
|---|---|
| Brokers | Many brokers, **one adapter per broker**. Main: **IC Markets (cTrader Open API)**. Backup: **Pepperstone (cTrader Open API)** |
| MT5 | **Dropped.** No Windows emulation (Wine), no 2 GB image, no gRPC bridge |
| Machines | Two node modes. **Light** (VPS): trades and publishes results only. **Research** (PC): also runs the heavy research work |
| Research mode | Switched on and off by a **schedule** (recurring windows or "today 16:00–22:00") or by hand, from the **web panel** and from the **command line** |

## Before building (your to-do, about 20 minutes)

1. **Open the IC Markets demo on cTrader**: hedging account, USD, balance as high as the form allows (aim for 1,000,000).
2. **Open the Pepperstone demo on cTrader**, the same way (the backup).
3. **Register one Open API app** at [openapi.ctrader.com](https://openapi.ctrader.com) with your cTrader ID. You get a *Client ID* and *Client Secret*. Approval is usually quick.
4. In the app's **Playground**, authorize with the `trading` scope. Copy the *access token* and *refresh token*.
5. Paste the values into `.env` (the variables are listed in Task 2). The account ID is found by `tradelab broker accounts icmarkets` once Task 1 exists.

---

## Task 1 · Multi-broker layer (one adapter per broker)

**Goal.** L1 talks to any broker through one interface. A new broker means one adapter file, one profile file and one `.env` block, and nothing above L1 changes.

**Build:**

```
src/tradelab/broker/
├── base.py            ✅ started: Broker interface + Account, SymbolInfo, Bar, Quote, Position,
│                         PendingOrder, Deal, OrderRequest, OrderResult (async, lots, logical symbols, UTC)
├── profiles.py        loads config/brokers/<name>.yaml + that broker's .env block
├── registry.py        open_broker(name=None) → BROKER from .env; BROKER_BACKUP on request
├── ctrader/           shared cTrader Open API code (both brokers use it)
│   ├── messages.py    payload type numbers and enums (checked against spotware/openapi-proto-messages)
│   ├── client.py      JSON over WebSocket (wss://demo|live.ctraderapi.com:5036): request/response by
│   │                  clientMsgId, heartbeat every 10 s (payloadType 51), events, auto-reconnect, rate limits
│   ├── auth.py        app auth → account auth; token refresh; rotated tokens saved to data/brokers/<name>/tokens.json
│   └── adapter.py     the Broker implementation (unit conversions below)
└── adapters/
    ├── icmarkets.py   IC Markets = cTrader adapter + IC defaults
    └── pepperstone.py Pepperstone = cTrader adapter + Pepperstone defaults
```

**cTrader facts to respect:**

| Fact | Value |
|---|---|
| Rate limits | 50 requests/s, and 5/s for history |
| Volume | In **cents of units** (0.01 lot EURUSD = 1,000 units = `100000`) |
| Spot prices, trendbar prices, relative SL/TP | In **1/100000** |
| Trendbars | Given as `low` + deltas; time in `utcTimestampInMinutes` |
| Market orders | Take only **relative** SL/TP, rounded to the symbol's digits |
| Money fields | Integers with `moneyDigits` |
| Access token | Lasts about 30 days |
| Refresh token | **Rotates**: refreshing invalidates the old one, so the new one must be saved (not only in `.env`) |
| Account ID | `ctidTraderAccountId` is not the login number |
| Demo accounts | Expire after 90 days without activity |

**Broker profiles:**
- `config/brokers/icmarkets.yaml` gets `adapter: icmarkets`, `platform: ctrader`, `env_prefix: ICMARKETS_CTRADER`, cTrader symbol names and `account_mode: hedging`.
- New `config/brokers/pepperstone.yaml` (names such as `NAS100`, `GER40` to verify).
- `metaquotes.yaml` is deleted.

**Commands:**

```
tradelab broker list                      # profiles, which are configured, which is main / backup
tradelab broker accounts icmarkets        # accounts behind the token (id, login, demo/live)
tradelab broker login icmarkets           # OAuth helper: prints the link, saves the tokens
tradelab broker check [icmarkets]         # connect, account, one quote, latency
tradelab broker symbols icmarkets         # every profile symbol exists at the broker? fixes names
tradelab broker use pepperstone           # switch main broker (writes BROKER=… in .env, after asking)
```

**Tests:**
- `tests/unit/test_ctrader_adapter.py` runs against a **fake cTrader server** (local WebSocket, JSON). It covers auth, token refresh, symbols, bar decoding, market order with relative SL/TP, modify, close, pending order and error codes, with no internet needed.
- `tests/live/` is rewritten for the broker interface, so the same checks run on any broker: `pytest tests/live -m live --broker pepperstone`. The safety rules stay: demo only, a teardown closes test positions, and the order tests run only when selected on purpose.

**Done when:** `tradelab broker check` works for both brokers, and the live read-only and order tests pass on the IC Markets demo.

---

## Task 2 · `.env` variables per broker

Add to `.env.example` and to your `.env`. The old `MT5_*` lines are removed from `.env.example`; in your `.env` they get commented out, not deleted.

```
# Main broker = name of config/brokers/<name>.yaml; backup is used by `tradelab broker use` / tests
BROKER=icmarkets
BROKER_BACKUP=pepperstone

# ---------- IC Markets (cTrader Open API) ----------
# PASTE: from openapi.ctrader.com > your app (the same app can serve both brokers)
ICMARKETS_CTRADER_CLIENT_ID=
ICMARKETS_CTRADER_CLIENT_SECRET=
# PASTE: from the app's Playground (scope: trading)
ICMARKETS_CTRADER_ACCESS_TOKEN=
ICMARKETS_CTRADER_REFRESH_TOKEN=
# PASTE: ctidTraderAccountId (run: tradelab broker accounts icmarkets)
ICMARKETS_CTRADER_ACCOUNT_ID=
# demo | live
ICMARKETS_CTRADER_ENV=demo

# ---------- Pepperstone (cTrader Open API) - backup ----------
PEPPERSTONE_CTRADER_CLIENT_ID=
PEPPERSTONE_CTRADER_CLIENT_SECRET=
PEPPERSTONE_CTRADER_ACCESS_TOKEN=
PEPPERSTONE_CTRADER_REFRESH_TOKEN=
PEPPERSTONE_CTRADER_ACCOUNT_ID=
PEPPERSTONE_CTRADER_ENV=demo

# ---------- Machine role ----------
# research = PC: trading + heavy research inside the research schedule (control/research.yaml)
# light    = VPS: trading + reports only; research never runs here
TRADELAB_NODE=research
```

The unit test `test_env_example_has_every_compose_variable` is extended: every broker profile's `env_prefix` block must exist in `.env.example`.

---

## Task 3 · Drop MT5, make the images light

**Delete:**
- `docker/mt5/` (Wine image, bridge, entrypoint)
- the `mt5` service and the `mt5_config` volume in `docker-compose.yml`
- `tests/live/mt5const.py`
- `scripts/new-account.ps1`
- `config/brokers/metaquotes.yaml`
- the `MT5_*` variables
- `mt5linux` in `docker/tests.Dockerfile` (the tester becomes `python:3.13-slim` + `pip install -e .[test]`)

**Remove from Docker:** stop and remove `tradelab-mt5` (running now), the `tradelab-mt5:slim` image (2 GB) and the `tradelab_mt5_config` volume, then prune TradeLab's build cache only.

**New dependency:** `websockets` (pure Python, small). Nothing else.

**Target:** `tradelab:latest` about 250 MB, the tester about 300 MB, Postgres 16-alpine about 250 MB. That is **under 1 GB in total**, instead of about 3.4 GB. RAM for the bot + database is about 300–400 MB.

**Docs:**
- README: runtime table, structure, demo-account section, decisions log
- DOCKER.md: MT5 commands out, broker and research commands in
- tests/README.md
- FRONTEND.md: the logo tag "MT5" becomes the broker name, and the status component "MT5" becomes "Broker"
- STRATEGY_FORMAT.md and REPORTS.md: the two MT5 mentions each
- `pyproject.toml`: its description

---

## Task 4 · Light node and research node

| | Light node (VPS) | Research node (PC) |
|---|---|---|
| `.env` | `TRADELAB_NODE=light` | `TRADELAB_NODE=research` |
| Always runs | bot (trading), db, dashboard, nightly *light* analysis (journal cleaning, reports, BRIEF), git sync | the same |
| Research work (backtests, walk-forward, evolution runs, pattern mining, research jobs) | **never** | **only while research mode is ON** (Task 5) |
| Research panel | shows "Light node: research runs on the research node" | full controls |

- **The analyzer is split.** The light part runs everywhere; the heavy part becomes the `research` service with the command `tradelab research worker`. On a light node that service idles, which costs about 30 MB of RAM and no extra disk, because it uses the same image.
- **VPS priority** (so the websites win). The bot gets `cpu_shares: 512`, and research/background work gets `cpu_shares: 128`, `oom_score_adj: 800` and memory limits; the websites keep the default of 1024. Heavy jobs run under `nice -n 19`.
- **Both nodes can run at once** (VPS trading, PC researching). Git carries the results up and the decisions down. Only one node may trade a given account; the `bot` refuses to start if another node's heartbeat for the same account is fresh.

---

## Task 5 · Research mode schedule

**Settings file: `control/research.yaml`** (bot behaviour, so it lives in git and not in `.env`). It is written by the panel, by the CLI, by you or by the AI agent.

```yaml
# Research mode: when heavy research may run on research nodes (TRADELAB_NODE=research).
timezone: Europe/Warsaw
default: off                  # off = only inside windows | on = always, unless paused
windows:                      # recurring
  - {id: w1, days: [mon, tue, wed, thu, fri], start: "16:00", end: "22:00"}
  - {id: w2, days: [sat, sun], start: "09:00", end: "23:00"}
once:                         # one-off windows; expired ones are removed automatically
  - {id: o1, date: 2026-09-29, start: "16:00", end: "22:00"}
override: null                # manual: {state: on|off, until: "2026-09-29T22:00"}; null = follow the schedule
```

**Rules:**
- Priority is **manual override > one-off window > recurring window > default**.
- A window ending before it starts (e.g. 22:00–02:00) runs past midnight. `24:00` is allowed.
- An override without `until` lasts until the next scheduled change.
- Times are local (`timezone`) and stored as UTC internally, so daylight-saving changes are handled.

**Worker behaviour:**
- It checks the state every 30 s.
- When research turns OFF, the running job **checkpoints and pauses**, finishing within 60 s, and it resumes at the next ON. Jobs must be resumable, which is a rule for every research job.
- The worker writes `data/research/status.json` (state, reason, since, next change, current job, progress) for the panel and the BRIEF.

**Tests:** `tests/unit/test_research_schedule.py`, a pure function `state(config, now)`. It covers windows, days, past-midnight windows, one-offs, overrides with and without `until`, the DST switch, and removal of expired one-offs.

---

## Task 6 · Research panel in the web panel

A new **Research** item in the top navigation. It follows the same dark design (tokens, cards, coral accent) as the other pages.

| Part | Content |
|---|---|
| Status card | Big **ON / OFF / LIGHT NODE** with a coral dot when on. The reason ("window Mon–Fri 16:00–22:00", "manual until 22:00"), the next change ("stops at 22:00"), and the current job with progress |
| Quick actions | **Start now** (for 1 h / 2 h / 4 h / until hh:mm), **Stop now** (until the next window / until hh:mm), **Follow schedule** (clears the manual override) |
| Week view | 7 rows × 24 h strip with the recurring windows shaded, one-offs in the accent colour, and a "now" line |
| Recurring windows | A table (days, start, end, delete) and an add form (day chips Mon–Sun, start, end) |
| One-off windows | Today / tomorrow / date picker + start + end; a list with delete. "Today 16:00–22:00" takes two clicks |
| Default | A toggle: "outside windows: off / on" |

**JSON API** (also documented in FRONTEND.md):

| Endpoint | Does |
|---|---|
| `GET /api/research` | Config, state and status |
| `POST /api/research/override` | `{state, until?}` |
| `DELETE /api/research/override` | Clear the manual override |
| `POST /api/research/windows` | Add a window: `{days, start, end}` or `{date, start, end}` |
| `DELETE /api/research/windows/{id}` | Remove a window |
| `PUT /api/research/default` | `{default}` |

- Every write updates `control/research.yaml` and **commits only that file**, the same way the Review buttons commit `portfolio.yaml`.
- The page polls the status every 10 s.
- **Tests:** API shapes, page render, each write changes the file and commits it, invalid times are refused, and a light node shows the read-only notice.

---

## Task 7 · Research from the command line

For SSH on the VPS or when the panel isn't open. These are the same functions the panel uses.

```
tradelab research status                                  # ON/OFF, why, next change, current job
tradelab research on  [--for 2h | --until 22:00]          # start now
tradelab research off [--for 3h | --until 16:00]          # pause
tradelab research auto                                    # follow the schedule again
tradelab research add --days mon-fri --start 16 --end 22  # recurring window
tradelab research add --date today --start 16 --end 22    # "today from 16 to 22"
tradelab research list
tradelab research remove w1
tradelab research worker                                  # the container's loop (docker compose runs it)
```

With Docker: `docker compose exec bot tradelab research on --until 22:00`. DOCKER.md gets these under `# Title` headings.

---

## Build order for tomorrow

| # | Task | Rough size |
|---|---|---|
| 1 | Your to-do above (demo accounts, Open API app, tokens) | 20 min, you |
| 2 | Task 1: broker layer + cTrader adapter + fake-server tests | biggest part |
| 3 | Task 2: `.env` blocks, then `tradelab broker accounts` / `check` on both demos | small |
| 4 | Task 1: live tests on the IC Markets demo | small, once credentials exist |
| 5 | Task 3: delete MT5, rebuild, remove the old image, volume and cache | small |
| 6 | Tasks 5 + 7: schedule logic + CLI + worker | medium |
| 7 | Task 6: Research panel | medium |
| 8 | Task 4: node modes + VPS priority settings; docs | small |

Steps 2, 6 and 7 don't need your credentials, so they can be built first if the accounts aren't ready.
