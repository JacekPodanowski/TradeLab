# Research: research mode, backfill, bar data, research jobs

Everything the Lab does in its free time. The statistics rules for changing strategies are in [EVOLUTION.md](EVOLUTION.md).

## Research mode

- **On by default.** The `research` worker (low CPU priority) always works in the background.
- Pause it for a set time on the panel's **Research** page (1 h, 3 h, 8 h, until hh:mm, "meditation" 2 h) or with `tradelab research off --for 3h`.
- Quiet windows (e.g. Mon–Fri 09:00–16:00 off) and one-off windows live in `control/research.yaml`; every change there is committed.
- Rule order: override > one-off window > recurring window > default. Windows may cross midnight; DST is handled.
- **All at once** (`src/tradelab/research/worker.py`, the scheduler: [Cores](#cores-all-research-at-once-at-most-5)): backfill cells, [research job](#research-jobs) runs, the evolver's backtest units, formation tests, the evidence calibrator (weekly) and the **bar data check** (weekly, `research/datacheck.py`: broken bars, wick spikes and minute-to-minute jumps in the M1 cache → `results/DATA.md`, report only, only changed months read again; tools audit A-13). A lane with nothing to do looks again after 5 minutes.
- **OFF = asleep** (Sleep, meditation, a quiet window): every running task saves its place and stops (it resumes there), the worker processes end, and the heavy work waits: the [hourly top-up](#bar-data-m1-is-the-base), the WebHarvester's agents and the analyzer's scheduled runs ([CORES.md → Sleep](CORES.md#sleep-the-research-stops-its-place-saved-the-lab-goes-light)). ON: the top-up and the stale-data check run as before.

## Cores: all research at once, at most 6

The full picture (the rule, each lane's queue, Sleep, the panel's Cores card): [CORES.md](CORES.md).

(owner, 2026-10-06; `research/scheduler.py`, `planners.py`, `lanes.py`, `control/bot.yaml` `research.cores`.) The `research` service is a coordinator with `research.cores` worker processes, one per core, and one scheduler: every piece of research is a short task, and the work comes in four **lanes**, so a long research job never holds formations or the evolver back:

| Lane | Runs |
|---|---|
| backtests | the backfill grid: every strategy on 1Y / 3Y / 5Y / 10Y |
| formations | the Formationer, one formation test after another |
| evolver | the evolver's backtest units, one per task |
| knowledge | research jobs (filters, placebos, cost stress, sweeps: tests of what we know), the weekly evidence calibrator and bar check |

All research together uses at most **`research.cores` (6 of the PC's 8)**. Core 1-4 belong to the four lanes and take their own lane's next task first; only when its lane is empty does a core help another (the longest-waiting); cores 5 and 6 always take the longest-waiting task. The planners (one per lane, in the coordinator) are the single writer of every result; the coordinator also keeps the schedule file, the top-up, the harvester and `data/research/status.json` (each core's task now and next, shown live on the panel's Research page). `backfill.workers` and `parallel.workers` now only set how many backtests a shell's command runs side by side.

## Formations

The formations lane tests one formation at a time from `formations/` (an event study against a baseline, then a mini-backtest), one task on one core; a verdict also writes its result line into the knowledge rules that name the formation ([CORES.md → Results into knowledge](CORES.md#results-into-knowledge)). Details: [AI_TEAM.md → Formationer](AI_TEAM.md#formationer-python-tool-formerly-the-patterner). Code: `src/tradelab/formations/` (`tradelab.formations.step(root, data, cache, stop)`, one formation per call); verdicts in each file's `status` / `results`, reports in `results/formations/` (INDEX.md), every test counted in `data/formations/tests.jsonl`.

## Backfill

Fills an empty grid: every strategy version × **active** symbol ([control/symbols.yaml](../control/symbols.yaml)) × timeframe × **1Y / 3Y / 5Y / 10Y** (owner, 2026-09-29; 1M was dropped as too short to say anything).

- **1Y is the goal:** every track gets its 1-year result first. Then **3Y for every track**. **5Y and 10Y run in the spare time, once the 3Y cell is done, on tracks whose 3Y result is promising** (the `screen.backfill` gate) **or whose 1Y or 3Y net result is positive** (owner, 2026-10-05: a positive period is never left untested on the long ones; a gate for more testing, not a verdict). **The other tracks run their 5Y/10Y too, last** (owner, 2026-10-06): their cells are `spare` tasks, after every other backfill cell, taken by a core only when no research lane has other work (docs/CORES.md). Their cells show `held` until the 3Y result exists. **Every cell of a symbol whose M1 history is still downloading shows `held` too** (Inventor, 2026-10-07): it starts once the download is complete (or has stopped for a day), so a new symbol is never backfilled through the Trader, which the broker rate-limits (the same rule as the Formationer's widening). A new version jumps the queue; `tradelab research backfill --next family@vN` moves one to the front.
- **Steps, not a rolling window.** A cell's dates are fixed when it starts: 12 / 36 / 60 / 120 full months ending where the **holdout** begins. A done cell stays done, unless the cost model changed (next point).
- **A new cost model reruns the grid** (T-39, `backfill.rerun_old_costs` in `control/bot.yaml`). A done cell measured under an older cost model than the backtester's (`costs_v`; a result without it is model 1) is **`stale`**: it runs again on fresh dates in the normal order (1Y, then 3Y), its old result file kept beside the new one as `<SYMBOL>_<TF>_<PERIOD>.costs_v<N>.json` and its old total in `state.json` (`previous`). A stale 3Y cell holds its 5Y and 10Y cells, which are then gated again on the new 3Y result. The analyzer reads only cells of the current cost model, so old and new numbers never mix; BACKFILL.md counts the stale cells, and its **Costs** section puts each version's old-cost mean R per trade and N beside the same cells' current ones, and lists the 5Y/10Y tracks the new 3Y result moved to the back (they ran under the old costs) or made promising (they never ran).
- **One cell, one task** (the backtests lane, [CORES.md](CORES.md)): a cell runs whole on a core through `backtest.run.backtest`, exactly the numbers of `run_cell` (tested); a stopped cell (research asleep) saves the engine state after its last month and resumes there; a cell cut off by a restart is queued again. A shell's `tradelab research backfill` runs fresh cells `backfill.workers` side by side through `evolver/pool.py`. Measured on the Lab: 8 index_orb year backtests, 185 s on 1 core, 60 s on 4, the same numbers.
- **The evolver waits for the rerun** (`backfill.evolver_waits`): while any 1Y/3Y cell is still from an older cost model, the evolver lane takes no task (the research status says why under `waiting`), because its parents' trades come from those cells; searching first would backtest every parent from scratch.
- **The holdout** (the last 6 full months before the current month) is never backfilled, ranked or shown in BACKFILL.md: it is the sealed final exam ([EVOLUTION.md](EVOLUTION.md)). `tradelab research holdout family@vN --yes` runs a version's holdout cells for its final check; the result stays in `data/research/`, and every opening is recorded, because a second look is no longer out of sample. A cell dated under the old rule (ending inside the holdout) is re-dated when it next runs.
- No work is lost: a stopped cell resumes from its last month (above); `run_cell` (the holdout, the tests) checkpoints after every month. A failed cell retries once, then once more each time the Lab runs new code (a fix may have landed; `code` in its state). Months before a symbol's first bar (BTCUSD, XTIUSD in a 10Y cell) are skipped, not evaluated. An unreachable Trader pauses the cell without counting an attempt.
- Progress: `results/BACKFILL.md` and the panel. Each done cell writes `data/research/backfill/<family>/v<N>/<SYMBOL>_<TF>_<PERIOD>.json` (the backtester's summary below); `state.json` keeps the summary without the per-trade lists.
- **What the backtest engine gets** (the `Engine` interface in `src/tradelab/research/backfill.py`, I-001): a warm-up before the period (10 × each indicator's longest length, or `requirements.history_bars`, whichever is more), then every month's bars of **every timeframe the track reads plus M1**.

## The backtester

`src/tradelab/backtest/` (README Phase 3): `engine.py` (`BackfillEngine`, the backfill's engine), `fills.py` (orders, stops and targets on bid bars), `shadow.py` (shadow outcomes of one trade).

- **The Trader's own code.** It runs `strategy.engine.Track` like the Trader does: on every bar close, open positions are managed first (`manage()`: a close goes out at the next open; a new SL/TP applies from the next bar), then `entry()`. `one_position`, `max_per_day` (counted on fills, per local day) and `allow_reverse` (the opposite position closes as `REVERSE`) work as in the Trader.
- **Fills.** A signal fills at the **next bar's open**, never at the signal bar's close. The bars are bid bars: a long buys at bid + spread and sells at the bid; a short sells at the bid, and its stop and target trigger on the ask (bid + spread). Costs come from `config/costs.yaml` (`execution.costs.costs_for`; a symbol without a line fails the cell): spread, commission (round trip) and slippage on market orders and stops; a take-profit fills at its price. A stop gapped through fills at the first price beyond it. A fill already at or beyond its stop or target is **skipped** and counted (`skipped_why`). **Stop and limit entries** (`open.<side>.order: {type: stop|limit, price: <expr>, expire_bars: N}`, T-10): the price is evaluated on the signal bar; the order waits up to `expire_bars` bars (default 1; a new signal of the same side replaces it) and fills at the first M1 minute that reaches it: a stop `slippage` worse (at the open plus slippage when the bar opens beyond it), a limit at its price (or at a better open); unfilled ones count as `EXPIRED`. The new position's stop and target are checked from the fill minute on, the fill minute included (stop first). Not on a mirrored side. ⚠ **The Trader sends market orders only**: a strategy with stop or limit entries is research-only until the Trader places pending orders (IDEAS.md).
- **R** is measured from the fill to the first stop, net of all costs: `(move − commission + swaps) / |fill − first stop|`.
- **Swaps and the spread by hour** (T-10, `backtest/extra.py`, tools audit A-24): `config/costs.yaml` gives each symbol a `swap` per unit per rollover (the trading-day close; `triple: wed` for FX and metals, `fri` for indices and oil, `none` for crypto, charged every day) and a `spread_by_hour` factor table (default: the 17:00 New York rollover ×4, 18:00 ×1.5). Every R (real trades and shadows) pays the swaps of the rollovers held; a bar in a listed hour trades at the wider spread (fills, stop triggers on the ask, and the strategy's `spread` series). The swaps are rough, conservative estimates (a swap the broker would pay counts as 0) until the Trader's recorded swaps replace them. **`costs_v`** in every result: 2 = with these costs; results without it are v1 (before 2026-09-30) and **not comparable** with v2.
- **Inside a bar**, a bar that touches both levels is settled on its M1 minutes (`both_in_bar`); when one minute touches both, the stop goes first (`stop_first`). An exit is `SL`, `TP`, `BE` or `TRAIL` (a stop moved by break-even or trailing), or the strategy's `FLATTEN`, `TIME`, `SIGNAL`, `REVERSE`; `END` = still open when the period ends (closed at the last close).
- **Months.** The state (JSON, checkpointed every month) keeps the last N bars per timeframe (N from the warm-up plan), the open positions, the orders for the next open and the trades. A bar is processed once the month's M1 covers it (a D1 or H4 bar opening on a month's last evening waits for the next month), so a checkpointed run gives exactly the result of one run.
- **Shadow outcomes** of every trade (TSF `shadow:`, from the partner's finding that management cost them 0.14R a trade): `static_bracket` = the first SL and TP untouched, held until one fills (still open at the end: marked at the last close, counted in `static_open_at_end`; none for a trade without a first TP, counted in `static_no_tp`: held to the stop only, it measured buy-and-hold, up to +261R on one gold trade in 2025); `no_manage` = the same bracket with the strategy's own exits (time exit, flatten, exit signal) but no stop or target moves. Both keep running after the real trade closes. `backtest.shadow.outcomes(side, entry, sl, tp, m1_bars, until, costs=)` gives the same two for one live trade (for the analyzer).
- **The result** (`finish()`): `r` (total), `trades`, `pf`, `max_dd_r`, `sd_r`, `mean_r`, `win_rate`, `trades_r` (in exit order), `exits` (per reason), `skipped`, `skipped_why`, `unfilled`, `both_in_bar`, `stop_first`, `signals`, `not_evaluated_bars` (the track lacked its `requirements` history), `shadow` (the two sums), `costs`, `costs_v`, `extra` (swap and hour factors used), `swap_r` (the swaps' total in R), `pending_unfilled`, and `trade_log` (`open, exit, side, r, exit_reason, static_bracket_r, no_manage_r` per trade).
- **Never in backtests:** a loss limit. The backtester never applies a loss limit (owner, 2026-10-02): it measures a strategy's raw edge, trade by trade, and a limit that skips trades after losses would hide how bad the bad days are; loss limits are the Trader's live safety (control/safety.yaml).
- **Not modelled yet:** a spread that varies with news, partial fills; spreads by hour measured from the Trader's data (today one factor table).
- Speed: a 1Y cell on M15 or H1 takes about 10 s on the Lab.
- **Data check:** each cell counts its M1 bars per month. Months without bars (the broker's history starts later) or under half the median month get a data warning, shown as `!` in BACKFILL.md, so a "5Y" result on two years of bars can't pass as five years.
- **Reading BACKFILL.md:** `n<100` means too few trades to conclude anything ([EVOLUTION.md](EVOLUTION.md)).

## Bar data (M1 is the base)

- Only **M1** bars are downloaded, kept in `data/bars/<broker>/<symbol>/M1/<yyyy-mm>.csv.gz` with `coverage.json`. Every other timeframe is built from them, so all timeframes come from one source: M5 … H1 on UTC hours, **D1 and H4 on the symbol's trading day** (`trading_day:` in control/symbols.yaml: 17:00 New York for FX, metals, index and energy CFDs, the UTC day for crypto), like the broker's charts. A bar is returned only when complete; one that opens on a month's last evening belongs to that month. About 300 MB for 5 years × ~10 symbols.
- **Fast reads** (2026-10-06; `market/bar_cache.py`): a month is parsed once into numpy arrays and kept beside its file as `<yyyy-mm>.npy` (~1.4 MB a month, ~1.3 GB for the whole history; used only while at least as new as the .csv.gz, rewritten when the month changes, safe to delete), timeframes are built with numpy, a backtest reads a range once for all its timeframes and gets plain rows, not a Python object per minute. Measured on real cells: 3-30× faster (a 1Y index_orb M5 cell 30 s → 7 s, nas100_overnight_drift M30 135 s → 4.5 s), every number identical (tested against the old path). The Formationer's event study reads the same arrays. The engine's bar loop then got the same treatment (a bar with nothing open skips the fills, M1 ranges and spreads computed once a month, entry() only where it can decide): another ~1.5-2.4× on intraday cells (index_orb M5 3Y 7.3 s → 3.3 s), compared field by field on 44 real cells (7,893 trades): no difference. Then the month works on arrays (the saved state keeps JSON lists of only its tails) and the per-bar indicator loops read plain floats (session_range, prev_day, structure, ema, supertrend, squeeze, vwap, price_at: 304 outputs bit-identical on real bars): the 44 cells 81 s → 30 s in all. `sr_levels` stays as it is (faster would change its summation order).
- **The bar source is the Trader** (`GET /bars`): there is one broker token pair and the Trader holds it; the Lab never logs in to the broker ([BROKER.md → Who logs in](BROKER.md#who-logs-in)). No setting.
- **The hourly top-up:** every active symbol, the M1 minutes missing from the end of its cache up to now (2 minutes' margin), run by the research worker every hour, also while research is paused; after a top-up where every symbol failed (the Trader away), again after 5 minutes. One at a time (`data/research/topup.lock`). `tradelab research topup` runs it now; `--check` only shows how current the cache is.
- **Stale data:** a symbol whose cache ends more than 2 h ago while its market has been open for those 2 h (crypto always; the rest Sunday 17:00 → Friday 17:00 New York) → an alert `BARS_STALE` in `data/lab/alerts.jsonl` (the panel; `BARS_CURRENT` when it catches up), a WHY line in the BRIEF and HEALTH.md's `## BAR DATA`.
- **Bulk download:** `docker compose exec research python scripts/history_download.py` fills the cache through the Trader, from **2016-01-01** (about 10 years, already done; later runs only add, so it is for a new symbol): one symbol at a time, 5 days per request, a 1-second pause, slower by itself when throttled, saved every month (`--status` shows progress). `scripts/history_download_loop.sh` reruns it (in the container) after a crash. One source only, the broker; what else we checked: [research/DATA_SOURCES.md](../research/DATA_SOURCES.md).
- **The backtest resolves a bar that touches both the stop and the target with its M1 bars**; when a single minute still touches both, the stop goes first (results can only be too pessimistic), and those cases are counted ([the backtester](#the-backtester)).
- No historical ticks. The Trader records live ticks and spreads from now on, for the cost model and the backtest–live comparison.

## One backtest

`tradelab.backtest.run.backtest(strategy_path_or_doc, symbol, tf, start, end, cache=None)` gives exactly a backfill cell's numbers for any period (the warm-up, then the engine month by month; the summary above plus `start`, `end`, `data_warning`, `m1_bars`). It takes a file or a TSF document (an evolver variant). A period ending after the holdout begins raises `HoldoutError`. Without `cache` it reads the Lab's bar cache (a missing range is fetched when a source is configured, else refused). The evolver, the Formationer and research jobs all use it. By hand: `tradelab research backtest <file> --symbol --tf --from --to [--json]`.

## Research jobs

**Candidates test themselves** (owner, 2026-10-06; `src/tradelab/research/candidates.py`): a strategy version
profitable in every backfill period (1Y, 3Y, 5Y and 10Y finished, a total above 0 in each, ≥ 100 trades from 3Y
on) is a candidate for a good strategy. Within 10 minutes the research worker writes its two jobs,
`auto-placebo-<family>-v<N>.yaml` (its direction against a coin, 5Y and 10Y) and `auto-stress-<family>-v<N>.yaml`
(5Y and 10Y at 3 times the model's slippage on its symbols), unless a job of that kind already names it; the Lab
publishes them with their answers. `tradelab research candidates [--write]` lists them (and writes what's missing).
Once both jobs have answered, `switch_better` applies "a better version replaces the older one" (CLAUDE.md task F) and drafts the compendium entry; `--switch` runs it by hand. The Lab also archives what the rule lists (`tradelab archive auto`, results/ARCHIVE.md).

`control/jobs/<id>.yaml` let the Manager use the Lab as an instrument (`src/tradelab/research/jobs.py`):

```yaml
job: sweep                        # backtest | sweep | filter | placebo  (walkforward, compare, replay: later)
question: "Is 10R still best on NAS100 after costs?"
strategies: [index_orb@v1]        # a sweep: exactly one (or target: family@vN)
symbols: [NAS100]                 # optional: the version's active symbols; a backtest or placebo may name any other
                                  # active symbol or timeframe M1-H4 (new markets: a job first, not a new family;
                                  # a run on a symbol still downloading waits for it)
timeframes: [M5]                  # optional: its timeframes
periods: [1Y]                     # optional (1Y): 1Y 3Y 5Y 10Y (the backfill's) or {from: YYYY-MM-DD, to: YYYY-MM-DD}
params: {rr: [2, 3, 5, 10]}       # a sweep only: `evolution.tune` params, values inside their bounds
costs: {NAS100: {slippage: 7}}    # optional cost stress: spread / commission / slippage over config/costs.yaml
```

- **Filter jobs** (`job: filter`, 2026-10-06): does a condition make existing strategies better? `indicators:` are added to every listed strategy (a name it already uses is refused; their timeframes become context timeframes), and each entry of `filters:` (a condition, or `{long: ..., short: ...}`) runs as two variants beside the version: `+name` with the filter added (the trades it keeps) and `-name` with its negation (the trades it removes). It helps when `+` beats the base and `-` is below it, by more than the intervals. A condition still unknown (a NaN level, the warm-up) blocks both. Every `+` variant is counted for the evolver's FDR like a sweep's. Example: `control/jobs/levels-trend-filters-orb.yaml`.

```yaml
job: filter
strategies: [index_orb@v1, nas100_orb_retrace@v1]
periods: [5Y, 10Y]
indicators: {st_h4: {fn: structure, swing: 3, tf: H4}}
filters: {trend_h4: {long: "st_h4.dir == 1", short: "st_h4.dir == -1"}}
```

- **Placebo jobs** (`job: placebo`, tools audit A-26, 2026-10-06): does a version's direction carry an edge, or only *when* it trades? Each listed version runs beside its flip (`strategy.invert.flip`: the same signals traded the other way, the stop and target at the same distances from the entry, so R is in the same unit; price levels are mirrored around the signal bar's close, distance levels, break-even and trailing carry over; `manage` rules and `update: each_bar` are refused). The trades are paired by entry time over the version's tracks, and the direction is drawn at random per signal `draws` times (default 2,000; `evidence.stats.direction_placebo`, a paired sign-flip test). The answer adds a table: signals paired (and unpaired: a position that blocked a later signal), the real and flipped mean R, the random median and 95th percentile, p, and a verdict: `beats the placebo` (p ≤ 0.05), `no better than a random direction`, or `too few to conclude` (under 100 pairs); over 20% unpaired is flagged as a weak pairing. A version that can't beat its placebo gets no rescue by filters or sweeps (its result is timing). Nothing is counted for the FDR. Example: `control/jobs/placebo-orb.yaml`.

- **Cost stress** (`costs:`, tools audit A-25): the job's runs use these values for the named symbols instead of `config/costs.yaml`'s (swaps and the hourly spread factors stay the symbol's own). A stress test only adds costs: a value below the model's, an unknown field or a symbol the job doesn't run is refused. The answer names the stressed costs under its question.

- Every run (version or variant × symbol × timeframe × period) goes through `backtest()`. A sweep also runs the version itself (`base`), and applies each value in the base params and in every override that sets it.
- **Refused with its reason** (`results/jobs/<id>.md` says `REFUSED`): an unknown key or kind, a missing version, a symbol or timeframe it doesn't trade, a period reaching into the holdout, a param outside `evolution.tune` or a frozen strategy, more params than `max_changes_per_version`, more than 200 runs. Edit the file and it runs again (its content hash changed).
- **The answer:** `results/jobs/<id>.md`: per variant and period (tracks pooled: N, R, mean R/trade ±90%, and `screen ✓` when the gate `screen.job` says it's worth a closer look), then every run (PF, max DD, `n<100`, `!` data warning). A pause checkpoints after each run (`data/research/jobs/state.json`).
- **Multiple testing:** every sweep variant is appended to `data/research/jobs/variants.jsonl`, which the evolver counts in its total ([EVOLUTION.md](EVOLUTION.md)); the BRIEF's `JOBS` line shows answered, refused and waiting jobs and the variants tried.
- `tradelab research jobs` lists them; `tradelab research job <id>` runs one now in the foreground.
