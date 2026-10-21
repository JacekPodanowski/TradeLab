# TradeLab web panel: frontend specification

This document is the brief for building TradeLab's web panel (the `dashboard` service). It's written so an agent can build the whole frontend **without Docker, the broker or the bot running**, working from sample data first.

**Status: built and in use** in `src/tradelab/dashboard/` (the `dashboard` service on http://localhost:7777). **The real panel is what we use**: `DASHBOARD_FIXTURES=0` (the default) shows live data. Every page shows real data: the status bar and the Trader, Research and Formations pages read the live Lab state; Overview, Strategies, Trades, Health and Review read the analyzer's tables (`data/analyzer/*.json`, rewritten every 4 hours and nightly by the `analyzer` service); Agent reads the Executor's notes in `research/journal/`. Before the analyzer's first run they show their full layout with "—" and "No data". `DASHBOARD_FIXTURES=1` shows the design's sample data everywhere, only for working on the look.

**The real panel is the source of truth for the design.** New pages (like Trader and Research) reuse its tokens, cards and components (`static/tokens.css`, `static/panel.css`, `templates/_macros.html`). The original approved mock-up, [`docs/design/panel-reference.html`](design/panel-reference.html), is kept only as the record of that design; the separate mock-up copy and its `panel-preview` container were removed.

---

## 1. Goal

A calm, minimal, dark panel where the owner sees at a glance whether TradeLab is running, how the strategies are doing, and what the Executor decided. It is **read-mostly**: the only actions are the Review buttons (Keep / Pin / Prune). All heavy work (cleaning, statistics) is done by the analyzer; the panel only displays its results.

## 2. Tech stack (decided)

| Part | Choice | Why |
|---|---|---|
| Server | **FastAPI** (Python 3.13) in `src/tradelab/dashboard/` | Same language as the bot; tiny |
| Pages | **Jinja2 templates**, server-rendered | No build step, no Node toolchain |
| Interactivity | **HTMX** (from cdnjs, pinned version) for partial refresh; small vanilla JS for charts and the status popover | Minimal JS, easy to maintain |
| Charts | **Hand-written SVG in vanilla JS**, as in the reference (`equity()`, `daily()`, `spark()`, `ciBar()`, heatmap) | Already validated for colour and accessibility; no chart library |
| Fonts | Geist + Geist Mono (Google Fonts), with system fallbacks | As in the reference |
| Data | JSON API from the same FastAPI app (§6), fed by the analyzer's tables (`data/analyzer/*.json`: the panel never needs the database); **fixtures** for design work | The panel and the reports always agree |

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
│ [logo] TradeLab ICMARKETS DEMO │  Overview  Strategies  Formations  Trades  Trader  Research  Agent  Health  Review(3) │  zzz  ( ● Running ) │
├───────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│   full-width page content (max 1480 px), cards in a responsive grid           │
│                                                                               │
└───────────────────────────────────────────────────────────────────────────────┘
```

- **Top bar** (sticky, 60 px): three columns.
  - **Left:** the logo, a rounded square with a rising line and dot in the accent colour, plus "TradeLab" and a small tag with the main broker's name (`BROKER` from `.env`) and the account type of the active Trader: "ICMARKETS DEMO" (the whole tag purple) or "ICMARKETS LIVE" (the whole tag green), updated by the 10 s status poll.
  - **Middle:** navigation. The active item gets `--accent-dim` fill and a 2 px accent underline. Review shows a count badge of open items.
  - **Right:** the **meditation button** and the status indicator.
    - **Work line** (`#workChip`, owner 2026-10-11): "VPS 4/4 · PC 6/8 (backed off)": the VPS's own research cores in use, then this PC's helper and its state (asleep, backed off, full, off); refreshed with the status poll (`helper_panel.work_line`).
    - **Meditation** (zzz icon, owner 2026-10-11: **this PC only**): one click puts this PC's research helper to sleep for 2 hours (`data/helper/sleep.json`, `why: meditate`; its tasks save their places and go back to the VPS, its workers exit; [VPS.md → The PC helps](VPS.md#the-pc-helps-phase-2)); the VPS keeps researching and the Trader keeps trading. The button switches the moment it's clicked (the server's commit catches up behind it): the zzz fades out, then a sunrise icon and a rolling H:MM:SS countdown fade in on its left, and the same in reverse on waking; clicking it again wakes the helper early. The helper resumes on its own when the time is up. The button keeps a fixed width, so the bar never shifts.
    - **Status pill:** a pulsing dot and the state, nothing else. It is exactly as wide as its longest content (dot + "Degraded") and never changes size; the dot and state are centred in it. States: `Running` (gain dot), `Degraded` (warn dot, e.g. a bridge reconnecting), `Stopped` (faint dot). Clicking it opens a popover: the title "System" with **OK** (the Trader's heartbeat is at most 180 s old) or **ERROR**, then the component rows (Trader, broker + latency, rows not collected, lab-sync, research, analyzer). The settings bundle the Trader runs is shown on the Trader page, not here.
- **Live pages** (owner, 2026-10-06): the open page refreshes itself every 10 s while the tab is visible, never under a form you are filling in. It sends the hash of what it shows (`X-Live-Hash`); the server answers 204 while the page is unchanged, else the new HTML is merged in place (Idiomorph, `static/app.js`): a changed number counts to its new value and glows, a new row or card eases in, a chart redraws only when its data changed. The Cores card merges its own 2 s answers the same way (`data-morph`). Progress bars glide between the 10% steps a task reports, at the task's expected pace (the scheduler's learned `expect_s`), never past its next step: a compositor-only transform animation, no script per frame.
- **Motion:** swaps you cause (switching pages, a button's result) cross-fade with a view transition; the live refreshes merge in place, so only what changed moves. The popover fades and drops in, the trade drawer slides in and out, buttons press in slightly, numbers in the countdown roll like an odometer. Everything respects `prefers-reduced-motion`.
- **Below 760 px:** the navigation moves to a second row and scrolls sideways within itself (the page itself never scrolls sideways); the "sample data" tag hides and the idle meditation button shrinks to its icon.
- Pages switch without a full reload (HTMX swap, with the URL updated to `/#page`).

## 5. Pages

Match the reference for each page. Everything not listed as an action is read-only.

### Overview

1. **Tiles row:** hero "Account equity" (money, change since start in $ and R), "Today" (R, trades closed), "Last 5 days" (R, % of equity), "Expectancy, all trades" (R per trade, trade count, win rate), "Open risk" (% and $, open positions).
2. **One row (owner, 2026-10-05): the account equity chart and the Agent review, equal widths.** The chart: cumulative R line in the accent colour with a 9% area fill, and under it each day's R as gain/loss bars on their own scale, faint grid, labelled endpoint, and a crosshair tooltip (date, day R, cumulative R, equity $); range control 30D / 60D / All. The Agent review: `research/review.md`, the Executor's short summary of its last run (EXECUTOR.md: a title and a summary of at most 5 sentences, the important things in bold; the panel cuts anything longer to 5; the latest daily note until the first review exists), never taller than the chart (it scrolls inside; CSS `contain: size` lets the chart set the row's height), with a link to the Agent page. Below 760 px wide they stack. There is no separate deep-review or "Reviews today" window.
5. **Leaderboard table** (live variants only: no retired version, no archived family): variant (with `GEN` or `ADJ · gold` scope badge), status (champion ■ / challenger □), trades, win %, expectancy with a ▲/▼ marker, 90% CI bar, clustered by trading day (interval coloured gain if fully above 0, loss if fully below, muted otherwise; point in the text colour; "—" with one trading day), PF, max DD in R, last 30 trades E, 30-trade sparkline (muted line, accent endpoint), **timeframe chips** (each TF with its E; best one outlined in accent), flag chip (`RETIRE?`, `W-DECAY` …).
6. *(The Symbol fit heatmap is gone, owner 2026-10-05: each family's symbols with their verdicts show on the Strategies page.)*
7. **Flags** (only what needs attention, with a warn stripe) and the **Evolution** list (the last 7 days of promotions, new challengers, dropped symbols or timeframes), then **Open positions** (variant, symbol, side, opened, open R).

### Strategies

A card grid, one card per family: name, `GENERAL` / `ADJUSTED` badge, description (for adjusted: "For gold (XAUUSD), based on london_breakout@v1"), version lineage chips (champion filled with accent-dim, challenger outlined, retired struck through), a **timeframe row** (each TF with its average E), symbol chips (★ favourite = gain outline, ✕ avoid = loss outline), and a "versions n/10" meter. Live results and the backtest periods show the **total R** as the main value (owner, 2026-10-11; green above 0, red below), and under it the R a trade (its 90% interval on hover for the backtests) and the trade count on one line. The version table has the same order: R · R/tr · trades. The families are the analyzer's, without the archived ones, plus every family in `strategies/` it hasn't listed yet (owner, 2026-10-06): a strategy added to the code appears on the open page at its next 10-second refresh (§4), with its versions as `candidate` until the analyzer's next run. **The version switch** (owner, 2026-10-07): a filled (orange) version chip trades, a plain one doesn't; the chip with the thick border is the version the row shows (at first the one that trades, else the newest tested); clicking another shows that version's status (trading · not traded: replaced or pruned · backtest only), live and backtest numbers, the numbers counting to the new values and the labels easing in; the choice survives the live refresh; a family with one version has nothing to switch.

**The Book** (top card, PLAN.md direction 11 part 6, 2026-10-21): results/data/book.csv read back by `research/book.py` `card` (`lab_pages.book_card`; never recomputed, so it shows BOOK.md's numbers): the demo and the wide book at equal swing and hrp, each with its swing score, gain (score ÷ its members' mean), placebo pass / fail (beats % on hover), worst drawdown in sd and days (peak → recovery on hover) and its score in the years the trend fell (each year on hover); then the candidates that raise the demo book by `decide.book_marginal`'s z, the demo members it does better without, the 10Y clusters holding a demo member ("One bet"), and under **The members** every version with its score, 10Y R, marginal gain in se (✓ passes the gate, ✓✓ and Benjamini-Hochberg) and who it is one bet with. "No book yet" until the research worker's first daily map. Information only: the Researcher decides.

### Formations

The patterns under test (owner, 2026-10-06), one row each like Strategies, best first (confirmed, then needs more data, then testing and untested, then rejected; within each the largest excess). Data: `formations/*.yaml` (the Formationer writes each verdict into its file) (archived formations are not shown, owner 2026-10-06: they are in `formations/archive/` and knowledge/failed.md); this page works in fixture mode too (`lab_pages.formations_ctx`).

| Column | Shows |
|---|---|
| Formation, Status | the id with its kind, the status chip (confirmed gain, needs more data warn, rejected loss) |
| Market | the first three symbols (+n) and the timeframes |
| Events · Excess · 90% CI · q | the event study: the claim's trade in R against the same trade on random bars at the same hour and volatility (a value marked ATR is from an older study, waiting for its re-test), its interval, and the FDR q |
| After costs | the claim traded through the backtester: R per trade and trades; `screen` when it had no FDR edge |
| Next | what EXECUTOR.md task 1 step 6 does with it: build a strategy · strategy: better exits · strategy test · watch: strategy or archive · more symbols or timeframes · archive · re-test queued · test queued / testing now |

A row opens to the description, the verdict line, the claim warnings, the claim (target, stop, horizon), the target hit rate against random bars, the source, and the after-costs table (with the cost-aware bracket when it ran).

### Trades

A table of recent closed trades: closed time (UTC), variant, symbol, **timeframe**, side, result R, exit reason chip, bars held. Filters in one row above the table: variant, symbol, timeframe, side, exit reason, date range. Clicking a row opens a detail drawer with a small price chart around the entry and exit, SL/TP lines and the recorded context values. The bars come from the Lab's bar cache (`data/bars/`, bid bars); until the cache covers the whole trade the drawer shows the prices without a chart.

### Trader

The deployable trading bot as the Lab sees it (data: `data/lab/traders.json`, written every minute by `lab-sync`; this page works in fixture mode too). One card per Trader (primary, and backup when `TRADER_BACKUP_URL` is set): big **TRADING / STANDBY / OFFLINE** with a dot, the node name, the reason and the heartbeat age, then broker + latency, account and equity, open positions and pending orders, whether new trades are allowed (and why not), the applied / pending settings bundle, rows not yet collected, disk use and flags, the last and next collection, and the strategy engine state. Buttons: **Check now**, **Collect trades**, **Send settings**. An **Alerts** card (offline, back online, `DISK_HIGH`, refused settings) and, with a backup Trader, **Take over (PC trades)** / **Hand back** (with a confirm dialog, because they move trading between machines). Without `TRADER_URL` the page explains how to set it up.

### Research

The Lab's background work (TODO.md Task 6). Data: `control/research.yaml`, `data/research/status.json` from the research worker, and the backfill state; this page works in fixture mode too.

| Part | Content |
|---|---|
| Status card | Big **ON / PAUSED** with a coral dot when on, the reason ("default on", "paused by hand until Tue 22:00", "window Mon–Fri 09:00–16:00"), the next change, and the current job with a progress meter, or why it's idle. Warns when the worker hasn't reported for 2 minutes. Polls every 10 s |
| Quick actions | Two parts (owner, 2026-10-11). **This PC**: **Sleep this PC** 1 / 2 / 4 / 6 / 12 h and **Wake this PC** (the PC helper only: `data/helper/sleep.json`), **Full power** 1 / 3 / 6 / 12 h and the helper's state; never through the lab-api. **VPS**: **Pause VPS research** 1-12 h (with a confirm) and **Resume VPS research** (`control/research.yaml` on the VPS through the lab-api). The head shows the work line. The schedule (windows, the default) stays in `control/research.yaml`, `tradelab research` and the API, not on the page |
| Backfill | One row per strategy version, columns 1Y / 3Y / 5Y / 10Y: done cells show R and trades, others "done/cells state" (5Y/10Y: `held` until 3Y is done; a track whose 3Y isn't promising runs them last, in free time: its task title ends "(free time)"). **Run next** moves a version to the front of the queue |

**Cores** (bottom, owner 2026-10-06; [CORES.md](CORES.md)): one column per core of `research.cores` (Core 1-4 = the backtests, formations, evolver and knowledge lanes, Core 5-6 = any lane), side by side; on top the task on that core now (a progress bar in 10% steps, or "since HH:MM UTC" for a task that can't measure itself; "helping <lane>" when it serves another lane), then the next 3 tasks that core will take (another lane's named), one line each, the same height, cut with "…". Asleep, each core shows the task it stopped greyed out with a zzz. Its head starts with the work line of both machines ("VPS 4/4 · PC 6/8 (…)", part of the version). Live: it asks `/p/research/cores?v=<version>` every 2 s and the server answers 204 until something changed (`lab_pages.core_columns`, `cores_ctx`).

Every change rewrites `control/research.yaml` and **commits only that file** (`research: … (owner, web panel)`); invalid times show an inline error and change nothing.

### WebHarvester

The free research agents (owner, 2026-10-06; [FREE_RESEARCH.md](FREE_RESEARCH.md); `lab_pages.harvester_ctx`). Top: the agent's state (WORKING, IDLE, WAITING for the free models' limit, ASLEEP with research) and tiles for results in 24 h / 7 days, items found, web searches and results waiting for review. **Working on now**: the running topic, its text, budget and minutes so far. **Topics**: research/topics.yaml in the Executor's order, each running / queued (retry n) / to review / reviewed / failed. **Recent work**: the last 12 results, newest first, with their item kinds; click one for where it searched and its items. Read from TradeLab's side only (the WebHarvester is a black box): topics.yaml, research/inbox/free/, and what the research worker's sync writes, `data/research/harvester_status.json` (the runner's state) and `data/research/harvester.json` (each result's items, kept after the inbox is reviewed).

### Agent

The latest deep-review note (from `research/journal/<date>.md`), **"Reviews today"** (every 4-hour review: time, quick/deep chip, one-line outcome), and **Experiments** (open or done chip, id, question or verdict). Later: open ideas from `IDEAS.md` awaiting the owner's decision.

The Executor's journal feeds it by two conventions: the newest `research/journal/YYYY-MM-DD.md` is the daily note, and its `- ` bullets (up to 5) are the Overview's "Last night" card; a line like `- 16:00 quick: no action · +2.4R over 9 trades` (or `deep`) in today's file is one review. Experiments and the Evolution list stay empty until the evolver and research jobs exist.

### Health

Tiles (uptime, offline gaps, reconnects, orders ok/rejected, last publish), an **Offline gaps** table (start, duration, positions affected, how they were handled) and an **Errors** table grouped by code (count, last seen, example).

### Review

Items needing the owner's decision, each with a one-line reason and **Keep / Pin / Prune** buttons (the recommended one is outlined in accent). Clicking one posts the decision (§6), marks the button as chosen, shows "Prune queued. It will be committed to control/portfolio.yaml." and lowers the nav badge. There are no confirm dialogs: the action is reversible through git, and the Executor sees it on its next review.

## 6. Data contract (JSON API)

Every `/api` endpoint, its shape and the refresh rules are in **[API.md → The web panel's API](API.md#the-web-panels-api)**. The tests in `tests/dashboard/test_api_shapes.py` pin the shapes.

## 7. Access (no login on localhost)

Since 2026-10-17 the panel runs on the VPS, published on its Tailscale address only (`DASHBOARD_HOST`), with no login (`DASHBOARD_AUTH=none` + `DASHBOARD_TRUST_TAILNET=1`: Tailscale is the lock; the safety net accepts this only on a Tailscale address): http://vps1:7777 ([VPS.md](VPS.md#the-panel-on-the-vps-owner-2026-10-17)).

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
├── api.py            reads the analyzer's tables data/analyzer/*.json (or fixtures) → JSON
├── lab_pages.py      the Trader and Research pages + their API (live Lab state)
├── fixtures/         *.json sample data (from the reference) for DASHBOARD_FIXTURES=1
├── templates/        base.html (top bar), one partial per page, login.html
├── static/
│   ├── tokens.css    §3.2 tokens + base styles (from the reference)
│   ├── panel.css     components (from the reference)
│   └── charts.js     equity, daily, spark, ciBar, heatmap (from the reference)
tests/dashboard/      API shape tests against the fixtures and against a real analyzer run, the real status, auth switch, review POST, Trader and Research pages
```

## 9. Quality bar (definition of done)

- **It looks like the reference:** same tokens, spacing, components and charts. Compare side by side.
- Works at 1480 px, 1024 px and 400 px wide, with no sideways page scroll.
- Charts: one y-axis only, labels never overlap, tooltips on every mark, text in text colours (never series colours), and `prefers-reduced-motion` respected.
- Keyboard: visible focus ring (2 px accent), and all actions reachable with the keyboard.
- Every API endpoint has a test that checks the fixture shape, so the analyzer can later fill the same shape.
- Runs with `uvicorn tradelab.dashboard.app:app --port 7777` (fixtures on) **and** as the `dashboard` service in Docker (compose profile `panel`: the PC's, the only panel; the VPS runs none).
- **The PC's panel reads the VPS Lab** when `LAB_VPS_HOST` (or `LAB_URL`) and `LAB_TOKEN` are set: `dashboard/remote.py` replaces the local data source and `lab_pages.CALLS` with calls to the VPS's `lab-api` ([VPS.md](VPS.md#the-pcs-panel-reads-the-vps-phase-3)); the pages are unchanged, a VPS that does not answer shows "not reachable". The VPS Manager app shows the VPS and every container's CPU, RAM and disk; there is no VPS page or link in this panel.
- No login on localhost. Login page mode is tested.

## 10. How to start (for whoever builds it)

1. Open `docs/design/panel-reference.html` in a browser and read its CSS and JS. Most of the work is splitting it into `tokens.css`, `panel.css`, `charts.js` and templates.
2. Write the fixtures (§6 shapes) from the reference's sample data.
3. Build the FastAPI app with fixture mode, then the pages one by one, starting with the Overview.
4. Add the tests (§9).
5. Keep the approved look. If something seems worth changing, propose it in `IDEAS.md` instead of changing it.
