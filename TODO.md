# TradeLab: what's left

**Names:** the **Trader** is the deployable trading bot; the **Lab** is the powerful local unit that runs analysis and research. How things work: the [README](README.md) and its doc map; the AI Manager starts at [CLAUDE.md](CLAUDE.md). Done tasks are removed from this file (the history is git).

## 1 · You

| # | Step |
|---|---|
| 1 | Make a GitHub token and paste it into `.env` as `GIT_TOKEN` ([docs/GITHUB.md](docs/GITHUB.md)); the AI then checks `tradelab git status --fetch` and switches on `git.publish` / `git.pull` in `control/bot.yaml` |
| 2 | Send the partner draft [z_inbox/TL-2026-09-29-02.md](z_inbox/TL-2026-09-29-02.md) (3 items: a data trap, our history source, which gold formations they tested) |

## 2 · Running now

- **The Trader** trades on the IC Markets demo (connected, no strategies yet: execution isn't built). Broker checks, symbol maps and the read-only live tests passed on 2026-09-29; `live_trading` failed only on the SL/TP result, which I-007 fixed: rerun `pytest tests/live -m live_trading` to confirm.
- **Backfill** caches M1 bars through the Trader: [results/BACKFILL.md](results/BACKFILL.md). Periods 1Y, then 3Y for every track; 5Y and 10Y only where 3Y is promising. The cells show `blocked` until the backtester exists; that's expected.
- **History**: M1 from the broker (cTrader), 2016-01 → 2026-09-29 for all 7 symbols (BTCUSD from 2017-06, XTIUSD from 2017-07): 26.3 M bars, 290 MB, no empty or thin months. New days: rerun `bash scripts/history_download_loop.sh` (it only adds); progress: `.venv/Scripts/python scripts/history_download.py --status`. Sources we checked: [research/DATA_SOURCES.md](research/DATA_SOURCES.md).
- **I-009**, the calendar functions (`day_of_month()`, `trading_days_to_month_end()`, `nth_weekday()`) and their four formations: being built in another session.
- **Formations** (30, `formations/`) and **the compendium** (11 topics, `knowledge/`) are in: they wait for the Formationer (AI team, step 2). Not covered yet: daily VIX as a signal (the broker has no VIX symbol mapped; needs a source and cross-symbol data in strategies).

## 3 · To build, in order

| # | Item | Phase | Where it's described |
|---|---|---|---|
| 1 | Execution: risk sizing and the `control/safety.yaml` limits (daily-loss pause, per-trade money cap), executor, position manager (runs the engine's `manage()` actions), reconciler (`deals_for_position`), wake recovery; the Trader running strategies, building D1/H4 from M1 on the trading day exactly as the Lab does (I-003; never the broker's own D1). A fill whose stops never arrived comes back as `STOPS_MISSING` (I-007): the executor must react | 1 | [ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| 2 | Journal schema in the Lab (decisions with stages, trades with spread and shadow outcomes, `NOT_EVALUATED` events), the traded-versions hash registry (`E_HASH_CHANGED`). Then a week on demo and the L0–L4 freeze | 1 | [ARCHITECTURE.md §3](docs/ARCHITECTURE.md#3-the-journal) |
| 3 | Analyzer, reports, `results/`; the panel's Overview / Strategies / Trades / Agent / Health / Review pages fill from it; backfill results as database rows | 2 | [REPORTS.md](docs/REPORTS.md) |
| 4 | Backtester (the backfill waits for it) on the `Engine` interface (I-001: warm-up, every timeframe + M1, next-bar fills with costs, `sd_r`), walk-forward, research jobs (`control/jobs`), evolver | 3 | [RESEARCH.md](docs/RESEARCH.md), [EVOLUTION.md](docs/EVOLUTION.md) |

## Decided from the partner's reply, still to build

You decided these on 2026-09-29 ([z_inbox/sent/TL-2026-09-29-01.md](z_inbox/sent/TL-2026-09-29-01.md) #7–#9).

| Area | Decision | Built with |
|---|---|---|
| Shadow trades | Record `static_bracket` and `no_manage` for every trade from day one, on M1 bars; SL/TP order inside a bar from M1, stop first when a minute touches both, counted | backtester + journal |
| Cost model | One per symbol (spread, commission, slippage), shared by backtest and live; the Trader's recorded spreads and ticks replace the estimates | backtester + executor |
| Evidence rule | Act only when the standard error shows ≥ 0.1R, never below **100 trades** (retirement stays at 30 + the CI rule). The fit table uses the same rule (the limits are set in `control/evolution.yaml`; the code isn't built) | evolver + analyzer |
| Multiple testing | Count every variant ever tried; FDR across the whole search. (The 6-month holdout is built: I-002) | evolver |
| Analysis | Regime tag on every result; episodes as the unit with day-clustered CIs; uptime journal ("not evaluated" ≠ "rejected") | analyzer + journal |
| Partner | Validate their `mtf_pullback_xau` when it arrives (`tradelab validate --run-python` after review); share our solutions as descriptions, code on request; messages by hand | when their file arrives |

## 4 · AI team

How it works: [docs/AI_TEAM.md](docs/AI_TEAM.md) (one AI Manager + a research subagent; the Formationer is Python).

| # | Step | Needs |
|---|---|---|
| 1 | The gate + auto-merge workflows, the Manager routine (`agent/prompts/manager.md`) | the GitHub token (You #1) and the analyzer's BRIEF |
| 2 | **Formationer** (Python, `src/tradelab/formations/`): detect formations in 5Y history, event study vs baseline, then a mini-backtest; discovery of new shapes; alternates with backfill in the research worker | the backtester |
| 3 | Partner-message automation: `tradelab partner draft` / `receive`, secret scan | when doing it by hand gets tedious |

## Later

- **VIX as a signal** (not traded): a strategy reads another symbol's values (e.g. `vix@D1 > 25` as a risk-off filter for NAS100 and gold), with a VIX data source. Natural gas (`XNGUSD`) joins once the cost model exists ([control/symbols.yaml](control/symbols.yaml)).
- The VPS: [DOCKER.md → Move the Trader to a VPS](docs/DOCKER.md#move-the-trader-to-a-vps). It needs its **own** token pair. Then the automatic takeover when the VPS is offline for 15 min (the manual `tradelab trader takeover` exists).
- Alerts to your phone (today: the panel's Trader page and `data/lab/alerts.jsonl`).
- Partner messages by a shared repo instead of by hand (propose it to them).
