# TradeLab APIs

Two HTTP APIs: the **Trader's** (the Lab talks to it) and the **web panel's** (`/api` on `localhost:7777`). Both are internal: never exposed to the internet without Tailscale or a reverse proxy.

---

## The Trader's API

Served by `tradelab trader serve` (`src/tradelab/node/api.py`) on port `TRADER_PORT` (8787), bound to `TRADER_BIND` (127.0.0.1). **The Trader never calls the Lab; it only answers.**

**Auth.** Every endpoint except `/healthz` needs `Authorization: Bearer $TRADER_TOKEN` (at least 16 characters; the Trader refuses to start without one). A wrong token is `401`.

| Endpoint | Does | Returns |
|---|---|---|
| `GET /healthz` | Liveness, no auth (Docker healthcheck) | `ok` |
| `GET /status` | Everything the Lab's minute check needs | `{node, store_id, heartbeat_age_s, mode: trading\|standby, mode_reason, can_open, engine, broker: {name, connected, error, latency_ms}, account: {id, login, demo, currency, balance, equity}, positions: [{id, symbol, side, lots, label, profit}], orders, bundle: {applied, pending}, journal, disk: {used_pct, free_bytes}, flags}` |
| `GET /export?after=<seq>&limit=<n>` | Journal rows after `seq`, max 10,000 per page | gzip JSON lines. Headers: `X-Store-Id`, `X-Acked-Upto`, `X-Count`, `X-Last-Seq`, `X-More: 1\|0` |
| `POST /ack` | The Lab stored rows up to `upto` | body `{store_id, upto, count, sha256}` (sha256 over the canonical rows). Match → rows acknowledged; they're deleted once older than `TRADER_KEEP_DAYS` (2) and not part of an open position. Wrong `store_id` or checksum → `409`, **nothing deleted** |
| `PUT /bundle` | New trading settings from the Lab | `{accepted, sha256, applies_at}` (the next minute); invalid → `422 {accepted: false, errors}`; same sha256 → `already applied` |
| `GET /bundle` | What's applied and pending | `{applied, pending}` |
| `POST /standby`, `POST /resume` | Stop / start opening trades (open positions stay managed) | body `{reason?}` → `{mode, changed}` |
| `GET /deals?position_id` | A position's deals at the broker, read-only, for `tradelab trader repair-trades` | `[{deal_id, order_id, position_id, logical, side, lots, price, time, closing, profit, commission, swap}, ...]` (time ISO, UTC). Unknown position `[]`, broker down `503` |
| `GET /bars?symbol&tf&start&end` | Closed bars from the broker, for the Lab's backfill | `[[time, open, high, low, close, volume], ...]` (time = bar open, unix seconds). Range ≤ 31 days for M1 (93 for M5 ...). Unknown symbol `404`, broker down `503` |

**Rules the API enforces:**
- Journal rows carry a `seq` and the database's `store_id`; the Lab upserts on `(node, store_id, seq)`, so a repeated pull adds nothing.
- The one-Trader-per-account rule: every order is labelled `tl:<node>:<strategy@version>`. A position labelled by another node puts this Trader in standby with an alert.

**The Lab's side** (`src/tradelab/sync/`): status every minute, pull + ack at 03:30, 07:30 … 23:30 UTC, bundle push on change, takeover / handback. Commands: [COMMANDS.md](COMMANDS.md#the-trader).

---

## The web panel's API

**On the PC the panel reads the VPS** (`LAB_VPS_HOST` set, [VPS.md](VPS.md#the-pcs-panel-reads-the-vps-phase-3)): every endpoint below is answered by the VPS Lab through its token-protected `lab-api` (`POST /v1/source/<method>` and `POST /v1/call/<name>`, `Authorization: Bearer $LAB_TOKEN`, port `LAB_API_PORT`, Tailscale only), and the shapes stay the same. The `lab-api` is the panel's backend, not a public API: it serves only the listed names (`labapi.py` `SOURCE_METHODS`, `dashboard/lab_pages.py` `CALLS`).

All endpoints are served by the dashboard app under `/api`, are read-only unless marked, and return UTC ISO timestamps and R values rounded to 2 decimals. With real data (`DASHBOARD_FIXTURES=0`, the default) they serve the analyzer's tables `data/analyzer/<name>.json` (written by `tradelab analyze`; [REPORTS.md](REPORTS.md#as-built-2026-09-30)) plus the live Lab state; with `DASHBOARD_FIXTURES=1` the design's sample data from `src/tradelab/dashboard/fixtures/<name>.json`.

| Endpoint | Returns (shape) |
|---|---|
| `GET /api/status` | `{state: "running"\|"degraded"\|"stopped", mode: "demo"\|"live", heartbeat_age_s, components: [{name, state, detail}], review_open: n}` |
| `GET /api/overview` | `{equity, start_equity, cum_r, today_r, today_trades, r_5d, e_all, trades_all, win_rate, open_risk_pct, open_risk_usd, open_positions, updated_at}` |
| `GET /api/equity?range=30\|60\|all` | `[{date, day_r, cum_r, equity}]` |
| `GET /api/daily?days=30` | `[{date, r, pnl}]` |
| `GET /api/leaderboard` | `[{variant, family, version, scope, adjusted_for, status, n, win_rate, e, ci_lo, ci_hi, pf, max_dd_r, e30, spark: [cum_r…30], timeframes: [{tf, e, n}], flag}]` |
| `GET /api/fit` | `{symbols: [...], rows: [{family, scope, cells: {SYMBOL: {e, n, verdict, by_tf: {TF: {e, n}}}}}]}` |
| `GET /api/flags` | `[{code, item, detail, severity}]` |
| `GET /api/positions` | `[{variant, symbol, timeframe, side, opened_at, open_r}]` |
| `GET /api/families` | `[{id, scope, adjusted_for, base, description, versions: [{v, status}], timeframes: [{tf, e}], symbols: [{symbol, verdict, e, n}], cap_used, cap_max}]` |
| `GET /api/trades?variant&symbol&tf&side&exit&from&to&limit` | `[{id, closed_at, variant, symbol, timeframe, side, r, exit_reason, bars, context}]` |
| `GET /api/trades/{id}` | `{…trade, bars: [{t,o,h,l,c}], entry, exit, sl, tp}` |
| `GET /api/agent` | `{note: {date, markdown}, reviews: [{time, kind, outcome}], experiments: [{status, id, text}], evolution: [{date, event, detail}]}` |
| `GET /api/health` | `{uptime_pct, gaps: [...], reconnects, orders_ok, orders_rejected, last_publish, errors: [{code, count, last, example}]}` |
| `GET /api/review` | `[{id, title, reason, recommended, decision}]` |
| `POST /api/review/{id}` *(action)* | body `{decision: "keep"\|"pin"\|"prune"}` → `{queued: true, message}`. Writes the decision to `control/portfolio.yaml` and commits it (the same path the Executor uses) |

**Trader and Research endpoints** (live Lab state, also in fixture mode):

| Endpoint | Returns / does |
|---|---|
| `GET /api/trader` | `{active, configured, traders: {primary\|backup: {url, online, last_ok, offline_since, last_error, status: <the Trader's /status>, last_pull, last_push}}, next_pull, alerts: [{time, code, trader, message}]}` |
| `POST /api/trader/{check\|pull\|push\|takeover\|handback}` *(action)* | Runs it through the Lab and returns `{message, …/api/trader}`; 502 when the Trader can't be reached |
| `GET /api/research` | `{config, state: {state, on, source, reason, next_change, next_change_local}, worker, worker_stale, backfill, meditation, today, tomorrow}` |
| `POST /api/research/override` *(action)* | body `{state: "on"\|"off", until?: "HH:MM" or local ISO}`; without `until` it lasts until the next scheduled change |
| `DELETE /api/research/override` *(action)* | Follow the schedule again |
| `POST /api/research/meditate` *(action)* | Meditation: research and heavy work off for 2 h (`meditation: {until, left_s}` in the reply) |
| `DELETE /api/research/meditate` *(action)* | Wake up now (only ends a meditation, never an ordinary pause) |
| `POST /api/research/windows` *(action)* | body `{days, start, end, state?}` (recurring) or `{date, start, end, state?}` (one-off) |
| `DELETE /api/research/windows/{id}` *(action)* | Remove a window |
| `PUT /api/research/default` *(action)* | body `{default: "on"\|"off"}` |
| `GET /api/research/backfill` | `{rows: [{row, family, version, periods: {1Y\|3Y\|5Y\|10Y: {cells, done, state, states, r, trades}}}], periods, totals, cells, engine, next, priority}` |
| `POST /api/research/backfill/priority` *(action)* | body `{row: "family@vN"}` or `{strategy, version}` |

Research writes commit only `control/research.yaml`; invalid input returns 422. Cross-site `POST`, `PUT` and `DELETE` requests are refused.

**Fields added while building** (the tests in `tests/dashboard/test_api_shapes.py` pin the full shapes):

- `overview`: `mode`, `risk_per_trade` (for the page subtitle)
- `leaderboard` / `families`: `adjusted_for` is `{group, name, symbols}` (e.g. `{au, gold, [XAUUSD]}`) or `null`; `status` is `champion` / `challenger` / `retired`
- `agent`: `last_night: {at, bullets}` (the Overview card) and `note.path`
- `health`: `window_days`, `reconnects_manual`; `gaps[]` is `{start, duration_s, positions, handled}`, `last_publish` is `{at, commit}`
- `trades/{id}`: `bars` is the candle list here, so the held count moves to `bars_held`; `digits` gives the price precision
- `review`: `target: {family, version}` (version `null` = the whole family), which the writer uses. Decisions: `pin` / `prune` add the version to that list in `control/portfolio.yaml` (and remove it from the other), `keep` removes it from both; for a whole family `prune` sets `enabled: false`. The commit contains only that file.
- Real data (the analyzer): `trades[]` also has `opened_at`, `entry_price`, `exit_price`, `sl`, `tp` (for the drawer; `tp` may be `null`); `leaderboard`: `ci_lo`/`ci_hi` are `null` with one trading day, `pf` `null` without a loss, `e30` `null` below 30 trades; `families`: every family in `strategies/`, with `e` `null` for a timeframe or symbol it hasn't traded yet; `positions`: the analyzer's open positions narrowed to what the Trader holds now, `open_r` = the position's `profit` in the Trader's `/status` (net unrealised P/L, from the broker's per-position P/L) over its risk money, `null` when either is unknown (the Trader offline or a position the journal doesn't know); `review[].decision` is read from `control/portfolio.yaml` on every request; the status's `Analyzer` component comes from `data/analyzer/run.json` and `worker.json`.
- **In fixture mode, Review decisions are kept in memory only** and never touch `control/portfolio.yaml`, so sample-data clicks can't steer the real bot.

**Refresh:** status every 10 s (HTMX `hx-trigger="every 10s"`); overview, positions and flags every 60 s; everything else on page open. If the API is unreachable, the status pill shows `Stopped`, and the last data stays visible, dimmed, with "last updated hh:mm".

