# TradeLab web panel: frontend specification

This document is the brief for building TradeLab's web panel (the `dashboard` service). It's written so an agent can build the whole frontend **without Docker, the broker or the bot running**, working from sample data first.

**Status: built and in use** in `src/tradelab/dashboard/` (the `dashboard` service on http://localhost:7777). **The real panel is what we use**: `DASHBOARD_FIXTURES=0` (the default) shows live data. The status bar and the Trader and Research pages are live now; Overview, Strategies, Trades, Agent, Health and Review show "No data yet" until the analyzer (Phase 2) fills `AnalyzerSource` in `api.py`. `DASHBOARD_FIXTURES=1` shows the design's sample data everywhere, only for working on the look.

**The real panel is the source of truth for the design.** New pages (like Trader and Research) reuse its tokens, cards and components (`static/tokens.css`, `static/panel.css`, `templates/_macros.html`). The original approved mock-up, [`docs/design/panel-reference.html`](design/panel-reference.html), is kept only as the record of that design; the separate mock-up copy and its `panel-preview` container were removed.

---

## 1. Goal

A calm, minimal, dark panel where the owner sees at a glance whether TradeLab is running, how the strategies are doing, and what the AI agent decided. It is **read-mostly**: the only actions are the Review buttons (Keep / Pin / Prune). All heavy work (cleaning, statistics) is done by the analyzer; the panel only displays its results.

## 2. Tech stack (decided)

| Part | Choice | Why |
|---|---|---|
| Server | **FastAPI** (Python 3.13) in `src/tradelab/dashboard/` | Same language as the bot; tiny |
| Pages | **Jinja2 templates**, server-rendered | No build step, no Node toolchain |
| Interactivity | **HTMX** (from cdnjs, pinned version) for partial refresh; small vanilla JS for charts and the status popover | Minimal JS, easy for agents to maintain |
| Charts | **Hand-written SVG in vanilla JS**, as in the reference (`equity()`, `daily()`, `spark()`, `ciBar()`, heatmap) | Already validated for colour and accessibility; no chart library |
| Fonts | Geist + Geist Mono (Google Fonts), with system fallbacks | As in the reference |
| Data | JSON API from the same FastAPI app (§6), fed by the analyzer's cleaned tables; **fixtures** until the analyzer exists | The frontend can be built now |

No React, no bundler, no CSS framework.

## 3. Visual design

### 3.1 Principles

- **Dark only**, minimal, lots of spacing, easy on the eyes.
- **One accent colour**: a soft, warm coral (`--accent`), used sparingly for the active nav item, the equity line, champion markers, primary actions and links. Everything else is warm greys.
- Semantic colours (`--gain`, `--loss`, `--warn`) appear **only inside charts and small state markers**, never as the colour of text. Numbers always carry a `+` / `−` sign, so meaning never depends on colour alone.
- No gradients, no heavy shadows (the only shadow is on popovers and tooltips), 1 px borders, 10 px radius on cards.
- Tabular numbers everywhere digits line up (`font-variant-numeric: tabular-nums`, Geist Mono).

### 3.2 Tokens (copy exactly)

```css
:root{
  color-scheme: dark;
  --bg:#141214; --surface:#1C191C; --surface-2:#231F22; --border:#2B2629; --grid:#272225;
  --text:#E6DFDC; --text-2:#BDB3AF; --muted:#948A87; --faint:#6B6260;
  --accent:#D9826F; --accent-dim:rgba(217,130,111,.13); --accent-line:rgba(217,130,111,.40);
  --gain:#33A690; --loss:#9C7BC9; --warn:#C9A45C; --cell-0:#2E292C;
  --sans:"Geist",ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"Geist Mono",ui-monospace,"SFMono-Regular",Consolas,monospace;
  --r:10px;
}
```

`--gain` / `--loss` were checked with a colour-vision validator against `--surface` (they pass lightness, chroma, colour-blind separation and contrast checks). Don't change them without re-validating. The coral accent is deliberately never placed next to `--loss` in the same chart.

### 3.3 Type scale

| Use | Size / weight |
|---|---|
| Page title | 20 px / 600 |
| Hero figure (account equity) | 44 px / 600, one per page |
| Tile value | 24 px / 600 |
| Body / table | 13–14 px / 400 |
| Labels, hints, axis text | 11–12 px, `--muted`; uppercase labels get 0.06 em letter-spacing |

## 4. Layout

```
┌───────────────────────────────────────────────────────────────────────────────┐
│ [logo] TradeLab ICM │  Overview  Strategies  Trades  Trader  Research  Agent  Health  Review(3) │  zzz  ( ● Running  DEMO ) │
├───────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│   full-width page content (max 1480 px), cards in a responsive grid           │
│                                                                               │
└───────────────────────────────────────────────────────────────────────────────┘
```

- **Top bar** (sticky, 60 px): three columns.
  - **Left:** the logo, a rounded square with a rising line and dot in the accent colour, plus "TradeLab" and a small tag with the main broker's name (`BROKER` from `.env`, e.g. "ICMARKETS").
  - **Middle:** navigation. The active item gets `--accent-dim` fill and a 2 px accent underline. Review shows a count badge of open items.
  - **Right:** the **meditation button** and the status indicator.
    - **Meditation** (zzz icon): one click pauses research and every other heavy Lab job for 2 hours (`override: {state: off, until, why: meditate}` in `control/research.yaml`, committed like any research change); the Trader keeps trading. While it runs, the icon turns into a sunrise and a rolling H:MM:SS countdown fades in on its left; clicking it again wakes the Lab up early (the override is cleared, research follows the schedule). The research worker resumes on its own when the time is up. The button keeps a fixed width, so the bar never shifts.
    - **Status pill:** a pulsing dot, the state and a DEMO/LIVE chip, nothing else. It is exactly as wide as its longest content ("Degraded", "DEMO") and never changes size; the state is centred in it. States: `Running` (gain dot), `Degraded` (warn dot, e.g. a bridge reconnecting), `Stopped` (faint dot). Clicking it opens a popover: the title "System" with **OK** (the Trader's heartbeat is at most 180 s old) or **ERROR**, then the component rows (Trader, broker + latency, rows not collected, lab-sync, research, analyzer). The settings bundle the Trader runs is shown on the Trader page, not here.
- **Motion:** swaps you cause (switching pages, a button's result) cross-fade with a view transition; the timed polls swap quietly so nothing flickers. The popover fades and drops in, the trade drawer slides in and out, buttons press in slightly, numbers in the countdown roll like an odometer. Everything respects `prefers-reduced-motion`.
- **Below 760 px:** the navigation moves to a second row and scrolls sideways within itself (the page itself never scrolls sideways); the "sample data" tag hides and the idle meditation button shrinks to its icon.
- Pages switch without a full reload (HTMX swap, with the URL updated to `/#page`).

## 5. Pages

Match the reference for each page. Everything not listed as an action is read-only.

### Overview

1. **Tiles row:** hero "Account equity" (money, change since start in $ and R), "Today" (R, trades closed), "Last 5 days" (R, % of equity), "Expectancy, all trades" (R per trade, trade count, win rate), "Open risk" (% and $, open positions).
2. **Account equity chart** (2/3 width): cumulative R line in the accent colour with a 9% area fill, faint grid, labelled endpoint, and a crosshair tooltip (date, day R, cumulative R, equity $). Range control: 30D / 60D / All.
3. **"Last night" card** (1/3 width): the agent's latest deep-review bullets, then an Evolution list (the last 7 days of promotions, new challengers, dropped symbols or timeframes).
4. **Leaderboard table:** variant (with `GEN` or `ADJ · gold` scope badge), status (champion ■ / challenger □), trades, win %, expectancy with a ▲/▼ marker, 90% CI bar (interval coloured gain if fully above 0, loss if fully below, muted otherwise; point in the text colour), PF, max DD in R, last 30 trades E, 30-trade sparkline (muted line, accent endpoint), **timeframe chips** (each TF with its E; best one outlined in accent), flag chip (`RETIRE?`, `W-DECAY` …).
5. **Daily result** (column chart, last 30 trading days, gain/loss colours, ≤ 24 px bars, 4 px rounded data end, tooltip) and **Symbol fit heatmap** (strategy × symbol; diverging loss ← `--cell-0` → gain, clamped at ±0.4R; ★ FAV, ✕ AVOID; empty cells dashed; tooltip with E, trades, verdict).
6. **Flags** (only what needs attention, with a warn stripe) and **Open positions** (variant, symbol, side, opened, open R).

### Strategies

A card grid, one card per family: name, `GENERAL` / `ADJUSTED` badge, description (for adjusted: "For gold (XAUUSD), based on london_breakout@v1"), version lineage chips (champion filled with accent-dim, challenger outlined, retired struck through), a **timeframe row** (each TF with its average E), symbol chips (★ favourite = gain outline, ✕ avoid = loss outline), and a "versions n/10" meter.

### Trades

A table of recent closed trades: closed time (UTC), variant, symbol, **timeframe**, side, result R, exit reason chip, bars held. Filters in one row above the table: variant, symbol, timeframe, side, exit reason, date range. Clicking a row opens a detail drawer with a small price chart around the entry and exit, SL/TP lines and the recorded context values.

### Trader

The deployable trading bot as the Lab sees it (data: `data/lab/traders.json`, written every minute by `lab-sync`; this page works in fixture mode too). One card per Trader (primary, and backup when `TRADER_BACKUP_URL` is set): big **TRADING / STANDBY / OFFLINE** with a dot, the node name, the reason and the heartbeat age, then broker + latency, account and equity, open positions and pending orders, whether new trades are allowed (and why not), the applied / pending settings bundle, rows not yet collected, disk use and flags, the last and next collection, and the strategy engine state. Buttons: **Check now**, **Collect trades**, **Send settings**. An **Alerts** card (offline, back online, `DISK_HIGH`, refused settings) and, with a backup Trader, **Take over (PC trades)** / **Hand back** (with a confirm dialog, because they move trading between machines). Without `TRADER_URL` the page explains how to set it up.

### Research

The Lab's background work (TODO.md Task 6). Data: `control/research.yaml`, `data/research/status.json` from the research worker, and the backfill state; this page works in fixture mode too.

| Part | Content |
|---|---|
| Status card | Big **ON / PAUSED** with a coral dot when on, the reason ("default on", "paused by hand until Tue 22:00", "window Mon–Fri 09:00–16:00"), the next change, and the current job with a progress meter, or why it's idle. Warns when the worker hasn't reported for 2 minutes. Polls every 10 s |
| Quick actions | **Pause** 1 h / 3 h / 8 h / until hh:mm, **Resume now** (until the next scheduled change) or for 1 h / 4 h, **Follow schedule** (clears the override), and the default toggle "outside windows: on / off" |
| This week | 7 rows × 24 h strips: research-on time shaded, one-offs in the accent colour, a "now" line. The manual override isn't drawn |
| Recurring windows | Table (id, days, start, end, on/off, delete) and an add form (day chips Mon–Sun, start, end, state) |
| One-off windows | Today / Tomorrow + start + end, or another date; a list with delete. "Today 16:00–22:00" takes two clicks |
| Backfill | One row per strategy version, columns 1M / 1Y / 5Y: done cells show R and trades, others "done/cells state". **Run next** moves a version to the front of the queue |

Every change rewrites `control/research.yaml` and **commits only that file** (`research: … (owner, web panel)`); invalid times show an inline error and change nothing.

### Agent

The latest deep-review note (from `research/journal/<date>.md`), **"Reviews today"** (every 4-hour review: time, quick/deep chip, one-line outcome), and **Experiments** (open or done chip, id, question or verdict). Later: open ideas from `IDEAS.md` awaiting the owner's decision.

### Health

Tiles (uptime, offline gaps, reconnects, orders ok/rejected, last publish), an **Offline gaps** table (start, duration, positions affected, how they were handled) and an **Errors** table grouped by code (count, last seen, example).

### Review

Items needing the owner's decision, each with a one-line reason and **Keep / Pin / Prune** buttons (the recommended one is outlined in accent). Clicking one posts the decision (§6), marks the button as chosen, shows "Prune queued. It will be committed to control/portfolio.yaml." and lowers the nav badge. There are no confirm dialogs: the action is reversible through git, and the agent sees it on its next review.

## 6. Data contract (JSON API)

All endpoints are served by the dashboard app under `/api`, are read-only unless marked, and return UTC ISO timestamps and R values rounded to 2 decimals. **Until the analyzer exists, each endpoint returns a fixture** from `src/tradelab/dashboard/fixtures/<name>.json` (turned on by `DASHBOARD_FIXTURES=1`). Build the fixtures from the reference's sample data.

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
| `POST /api/review/{id}` *(action)* | body `{decision: "keep"\|"pin"\|"prune"}` → `{queued: true, message}`. Writes the decision to `control/portfolio.yaml` and commits it (the same path the AI agent uses) |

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
| `GET /api/research/backfill` | `{rows: [{row, family, version, periods: {1M\|1Y\|5Y: {cells, done, state, states, r, trades}}}], totals, cells, engine, next, priority}` |
| `POST /api/research/backfill/priority` *(action)* | body `{row: "family@vN"}` or `{strategy, version}` |

Research writes commit only `control/research.yaml`; invalid input returns 422. Cross-site `POST`, `PUT` and `DELETE` requests are refused.

**Fields added while building** (the tests in `tests/dashboard/test_api_shapes.py` pin the full shapes):

- `overview`: `mode`, `risk_per_trade` (for the page subtitle)
- `leaderboard` / `families`: `adjusted_for` is `{group, name, symbols}` (e.g. `{au, gold, [XAUUSD]}`) or `null`; `status` is `champion` / `challenger` / `retired`
- `agent`: `last_night: {at, bullets}` (the Overview card) and `note.path`
- `health`: `window_days`, `reconnects_manual`; `gaps[]` is `{start, duration_s, positions, handled}`, `last_publish` is `{at, commit}`
- `trades/{id}`: `bars` is the candle list here, so the held count moves to `bars_held`; `digits` gives the price precision
- `review`: `target: {family, version}` (version `null` = the whole family), which the writer uses. Decisions: `pin` / `prune` add the version to that list in `control/portfolio.yaml` (and remove it from the other), `keep` removes it from both; for a whole family `prune` sets `enabled: false`. The commit contains only that file.
- **In fixture mode, Review decisions are kept in memory only** and never touch `control/portfolio.yaml`, so sample-data clicks can't steer the real bot.

**Refresh:** status every 10 s (HTMX `hx-trigger="every 10s"`); overview, positions and flags every 60 s; everything else on page open. If the API is unreachable, the status pill shows `Stopped`, and the last data stays visible, dimmed, with "last updated hh:mm".

## 7. Access (no login on localhost)

- `DASHBOARD_AUTH=none` (default): no login. This is safe because the port is bound to `127.0.0.1`.
- `DASHBOARD_AUTH=login` (for a server): a **proper login page** in the same design, never a browser pop-up or bare input fields:
  - a centred card on `--bg` with the logo, a "Sign in to TradeLab" title, username and password fields with labels, a "Remember me" option and a primary accent button
  - clear inline errors ("Wrong username or password")
  - rate-limited attempts, a secure HttpOnly SameSite session cookie, and a logout item in the status popover
  - the password stored hashed (argon2 or bcrypt), set once with `tradelab dashboard set-password`
- Safety net: the app refuses to start with `DASHBOARD_AUTH=none` when bound to anything other than localhost.

## 8. File layout

```
src/tradelab/dashboard/
├── app.py            FastAPI app: pages, /api routes, auth switch, fixture mode
├── api.py            reads the analyzer's cleaned tables (or fixtures) → JSON
├── lab_pages.py      the Trader and Research pages + their API (live Lab state)
├── fixtures/         *.json sample data (from the reference) for DASHBOARD_FIXTURES=1
├── templates/        base.html (top bar), one partial per page, login.html
├── static/
│   ├── tokens.css    §3.2 tokens + base styles (from the reference)
│   ├── panel.css     components (from the reference)
│   └── charts.js     equity, daily, spark, ciBar, heatmap (from the reference)
tests/dashboard/      API shape tests against the fixtures, the real status, auth switch, review POST, Trader and Research pages
```

## 9. Quality bar (definition of done)

- **It looks like the reference:** same tokens, spacing, components and charts. Compare side by side.
- Works at 1480 px, 1024 px and 400 px wide, with no sideways page scroll.
- Charts: one y-axis only, labels never overlap, tooltips on every mark, text in text colours (never series colours), and `prefers-reduced-motion` respected.
- Keyboard: visible focus ring (2 px accent), and all actions reachable with the keyboard.
- Every API endpoint has a test that checks the fixture shape, so the analyzer can later fill the same shape.
- Runs with `uvicorn tradelab.dashboard.app:app --port 7777` (fixtures on) **and** as the `dashboard` service in Docker.
- No login on localhost. Login page mode is tested.

## 10. How to start (for the agent building it)

1. Open `docs/design/panel-reference.html` in a browser and read its CSS and JS. Most of the work is splitting it into `tokens.css`, `panel.css`, `charts.js` and templates.
2. Write the fixtures (§6 shapes) from the reference's sample data.
3. Build the FastAPI app with fixture mode, then the pages one by one, starting with the Overview.
4. Add the tests (§9).
5. Keep the approved look. If something seems worth changing, propose it in `IDEAS.md` instead of changing it.
