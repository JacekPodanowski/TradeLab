# Reports: compact, grouped, easy to diagnose

Reports are produced automatically by the **analyzer** layer from the cleaned journal. The bot commits them to `results/` in the repo: `BRIEF.md` **every 4 hours**, and everything else every night. They are written for **two readers**: the Executor (few tokens, no hunting) and you (the same data as charts on the web panel at `localhost:7777`).

Rules every report follows:

1. **Read order is fixed:** `BRIEF.md` → (only if needed) `SUMMARY.md` → `REVIEW.md` → `HEALTH.md` → `families/<x>.md` → `data/*.csv`. Each file stands alone. Deeper files are opened only when needed.
2. **Tables, not prose.** Column sets stay the same over time, so reports from two weeks can be compared line by line.
3. **Only exceptions are listed.** Things that are fine aren't mentioned. Errors are **grouped by type with counts**, not listed line by line.
4. **Numbers are rounded** (R to 2 decimals, % to whole numbers). Times are UTC. The legend appears once at the top.
5. **Codes, not sentences:** `W-SLIP`, `E-GAP`, etc. (table below).
6. **Size budget:** BRIEF ≤ 60 lines, SUMMARY ≤ 120 lines, each family file ≤ 80 lines. The analyzer's tests fail if a report goes over budget.
7. **Deltas over totals** in the BRIEF: what changed in the last 4 hours, plus only the top and bottom few. Unchanged things aren't repeated.
8. **Pointers, not copies.** When something needs a closer look, the BRIEF points to the exact file and section instead of pasting it.

## From journal to reports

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

## Layout

```
results/
├── BRIEF.md              every 4h: the ONLY file a quick agent review reads
├── SUMMARY.md            nightly: leaderboard + flags + evolution + account
├── REVIEW.md             only the things that need a decision (agent or you)
├── HEALTH.md             uptime, sleep gaps, reconnects, errors grouped
├── BACKFILL.md           the research worker: the backfill grid (+ after a cost model change: old costs beside new)
├── EVOLVER.md            the research worker, after each evolver step: what it waits for, the chain in progress, each family's last chain, events (T-43)
├── EVOLUTIONS.md         every finished climb chain: a row per round (change, train before → after, MFE hints, kept), the check, the pick (T-69)
├── evolutions/           each chain's evolutions as <family>_v<N>_e<k>.tsf.yaml, for reading only (never loaded)
├── LAB.md                lab-sync: the code each Lab worker runs, git switches, CPU (GITHUB.md §5)
├── SINCE.md              lab-sync, every few minutes (research/since.py): per agent (Executor, Inventor) what changed since its last
│                         `manager:` / `inventor:` commit (PLAN.md → Last runs as the fallback), the decisions left for it, one card
│                         per inbox file; ≤ 80 lines, each names the report to open; a source not built yet says so (T-70); the Inventor's
│                         decisions flag a version whose backfill equals its parent's to the cent (the change didn't bite)
├── DATA.md               the research worker, weekly: suspect M1 bars per symbol (broken, wick spikes, jumps); each symbol's Friday close and where the weekend flatten misses
├── BASELINES.md          the research worker, weekly (research/baselines.py; PLAN.md direction 9): per active symbol, buy and
│                         hold and two long-only trend rules (above the 200-day average; up over 12 months) on 3Y/5Y/10Y after
│                         costs and swaps: total % · swing score · worst drawdown in days of swing; the long-only yardstick
├── COMPARE.md            the research worker, every 10 min when it changed (research/compare.py; PLAN.md direction 9 part 2):
│                         each enabled family's trading version and each candidate not pruned against its yardsticks: a long-only
│                         one (`drift`) per track against holding its symbol (swing score, drawdown in days of swing, the best
│                         trend rule; `beats holding` / `mixed` / `holding is better` on ≥ 100 trades in 3Y, 5Y and 10Y), every
│                         one against its random entries (its placebo job's timing rows, 5Y and 10Y), and against luck (the
│                         Deflated Sharpe and the Reality Check over every version we backfilled, from luck.csv)
├── SENTIMENT.md          the research worker, daily from 05:00 Polish time (research/sentiment.py): CNN's Fear & Greed today,
│                         its seven indicators' scores, the crypto Fear & Greed; for the Researcher (RESEARCHER.md)
├── families/
│   └── london_breakout.md   lineage, variant comparison, best/worst segments, MFE/MAE, skips
├── charts/               <family>_equity.svg (cumulative R per variant), <family>_hours.svg (E by hour × weekday) by the analyzer, which removes only those two kinds;
│                         disc_*_shape.svg (a discovered formation's shape, formations/discover.py); SVG, dark theme
├── jobs/<job-id>.md      answers to research jobs from control/jobs/
├── data/
│   ├── trades.csv        one row per trade, compact columns (for deep dives)
│   ├── variants.csv
│   ├── backtests.csv
│   ├── findings.csv
│   ├── baselines.csv     one row per symbol × rule × period: BASELINES.md's figures plus entries, exposure, costs, swaps, worst 12 months
│   ├── compare.csv       one row per version × track (and its ALL row) × period: score, drawdown in days of swing, hold's, the gain
│   ├── luck.csv          the research worker, once a day (research/luck.py): per version × 5Y/10Y the trades, Sharpe a trade,
│                         the DSR at N = families and N = every try, the Reality Check's library and family p (the jobs'
│                         sweep variants in its bootstrap: `sweeps`), the verdict
│   ├── sentiment.csv     one row a day: CNN's Fear & Greed (since 2021) and its indicators' raw values, the crypto index (since 2018)
│   ├── vix.csv           the research worker, daily from 05:00 Polish time (research/vix.py): one row a US trading day, Cboe's
│                         closes of the VIX (since 1990), VIX3M, VXN, GVZ, OVX (since 2009); the `vix` indicator reads it
│   └── invert.csv        every version the invert screen judged (written every run)
└── history/
    └── 2026-W40/         weekly frozen copy
```

## BRIEF.md (every 4 hours, for the Executor)

The quick-review input. It is written at 03:45, 07:45 … 23:45 UTC, before the gate decides whether to wake the Executor, and replaced each time; the previous one moves to `history/brief/`. It has fixed line prefixes and no legend (the legend is the Codes section below, which the Executor knows). Tracks are written `variant SYMBOL@TF`.

```markdown
# BRIEF 2026-09-28T16:00Z | window 12:00→16:00 | DEMO
STATUS  ok | eq 1,012,400 (+0.24% 4h, +12,400 since start; base 1,000,000 demo) | open 6 pos, risk 0.06% (600) | kill-DD 1.8/20%
NEEDS_ACTION no
Δ4h     trades 9 | R +2.4 | P/L +240 | W/L 5/4 | cost 0.05R/tr
BEST    index_orb@v2 NAS100@M5 +2.1 | london_breakout_au@v1 XAUUSD@M15 +1.0
WORST   vwap_reversion@v1 US30@M5 -1.0 | ema_pullback@v1 EURUSD@M30 -0.9
NEAR    rsi2_reversion@v1 RETIRE ~3tr | london_breakout_au@v1 HANDOVER XAUUSD ~2tr
TF      best today M15 +1.8 | worst M5 -0.4
FLAGS   new - | open RETIRE?:rsi2_reversion@v1, W-SLIP:XAUUSD
EVOLVER -
JOBS    done - | running backfill | backfill cells done 8
FORMS   confirmed - | needs data 3 | rejected 5 | untested 26 → formations/INDEX.md
EVIDENCE finding α 0.1 | eta 3 | forward good 0 bad 0 | last move -
INVERT  pdh_pdl_sweep@v1 3Y n 638 E -0.24 flip +0.19 (no_manage) → `tradelab strategy invert`
HEALTH  gaps 0 | reconnects 0 | errors 0
DATA    last Trader row 15:30 | trades 612 | open 6
```

`INVERT` (only when there is one) lists the versions and formations that pass `screen.invert` / `screen.invert_formation` ([EVIDENCE.md §2](EVIDENCE.md)); a new one adds a `WHY` line once. `(no_manage)` = judged on the no_manage shadow, for `strategy invert --drop-management`. A backtest cell carries `cost_r` (the round-trip costs per trade in R) since T-22; older cells show no candidates until rerun. `data/invert.csv` (every run, T-43) lists every version the gate judged, passed or not: `variant,period,mode,n,e,hi,cost_r,flip_r,passed,why` (`flip_r` = −hi − 2·cost_r, shown even when the interval already stopped the gate).

`FORMS` counts the formations by verdict (the Formationer, [AI_TEAM.md](AI_TEAM.md#formationer-python-tool-formerly-the-patterner)); a formation confirmed in the window adds a `WHY` line.

When `NEEDS_ACTION yes`, a `WHY` block follows, with one line per reason and a pointer:

```markdown
NEEDS_ACTION yes
WHY 1 new E-GAP 2h10m, 1 position closed offline → HEALTH.md#gaps
WHY 2 job done orb-rr-sweep → jobs/orb-rr-sweep.md
WHY 3 PROMOTE london_breakout@v3 (P=0.84) → families/london_breakout.md#lineage
```

`NEEDS_ACTION` is computed by the analyzer, never guessed. It is `yes` if any of these happened in the window:

- a new `E-*` or `W-*` flag
- a health gap > 30 min, or errors
- kill-DD above 50% of its limit
- a research job finished
- the evolver created, promoted, retired, dropped or specialized something
- a new `REVIEW.md` item
- R in the window below −10R

## SUMMARY.md (example)

```markdown
# SUMMARY 2026-10-05 W40 | DEMO | eq 1,012,400 (+1.2% 7d, +12,400 since start; base 1,000,000 demo) | open risk 0.06% | up 99.1%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E, clustered by exit day PF=profit factor DD=max DD in R
       E30=last 30 trades cost=spread+slippage+commission in R ★=champion ◆=challenger ✕=retired v=verdict (FAV/AVOID/OPEN; n<100: none yet)

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant               |st|N  |WR|E    |CI          |PF |DD  |E30  |cost R|v    |
|index_orb@v2          |★ |164|31|+0.31|+0.05..+0.58|1.6|-6.1|+0.42|0.04  |FAV  |
|london_breakout@v3    |◆ |33 |52|+0.19|-0.07..+0.44|1.4|-4.0|+0.19|0.06  |n<100|
|rsi2_reversion@v1     |★ |71 |63|-0.09|-0.25..+0.06|0.9|-9.2|-0.21|0.11  |n<100|
...
(N<10: 6 variants hidden → variants.csv)

## FLAGS
|code    |item                   |detail|
|RETIRE? |rsi2_reversion@v1      |upper CI -0.02 after 41 tr|
|W-SLIP  |XAUUSD                 |slip 0.08R avg (3x base)|
|W-DECAY |ema_pullback@v1        |E30 -0.30 < CI low -0.05|

## COSTS (recorded vs config/costs.yaml, price units; slippage last 30 days)
|symbol|N  |spread|model|x   |slip|model|cost R|
|XAUUSD|212|0.21  |0.15 |1.4x|0.12|0.1  |0.06  |

## BACKTESTS (backfill before the holdout; best 8 / worst 4 by E, N≥30; iid CI)
|variant|track|period|N|E|CI|PF|DD|v|

## EVOLUTION 7d
|when |event   |variant           |change                   |why (finding)|
|10-03|NEW ◆   |london_breakout@v3|rr 2.0→1.5; +adx_min     |F-0412,F-0419|
|10-04|PROMOTE |index_orb@v2      |P(better)=0.86           |            |

## ACCOUNT 7d
trades 212 | E +0.07 | P/L +1,480 | best day +14.2R | worst -9.8R | gaps 3 (total 11h40m) | errors 4 (see HEALTH)
```

## COSTS.md (nightly: the measured cost model, T-157)

`analyzer/costs.py`, the Execution Lab's part 1 (IDEAS.md D-03): every fill the Trader made, against
config/costs.yaml's figure for the same order type and hour (backtest/fills.py's reading: a stop entry and a stop exit
pay `slippage`, a market order `market_slippage` x `slippage`, a limit entry and a take-profit nothing; the spread is
`spread` x the local hour's `spread_by_hour` factor).
- **Samples:** entry slippage from the `open` rows (a market order against the bar close's quote, the price the
  backtest fills at: its `slippage` against the fresh quote + the `drift` its `order` row records, A-25, every order
  that recorded one, not only the last 30 days; a stop or limit entry against its order price, `order_type`), exit slippage from the `trade` rows (SL / BE / TRAIL against the stop it
  left on, TP against its target; `OFFLINE_*` closes are no fills), the spread from the `open` rows at the signal
  bar's close. + = worse for us; price units; every fill since the start (one per position).
- **Per symbol x order type** (and per local hour in results/data/costs_measured.csv): the count, the median and its
  distribution-free 90% interval (order statistics), the model, `x model`. The spread's `x model` is the median of
  measured / model at each fill's own hour, so the hour factors are already in it.
- **Proposals, never the switch:** with ≥ 30 fills of one symbol and type and an interval that excludes the model, the
  suggested config/costs.yaml value (a market order's slippage divided by its `market_slippage` share; the spread's
  good-hours figure x the median ratio). Fewer fills: `descriptive (n < 30)`. A limit or target filled better than
  the model's 0 is never credited. **Changing config/costs.yaml is the Executor's reviewed step** (it moves every
  backtest: the reason in its comment).
- **The Trader's delay** (kind `drift` in the csv): each symbol's market-entry drift alone and its share of the
  market entry's cost; never a proposal (a delay is fixed in the Trader, not in config/costs.yaml).
- **Swaps** (kind `swap`, A-02, 2026-10-25): each trade held over a rollover that recorded its `swap` (the Trader
  writes it on its trade rows since 2026-10-25) gives the swap charged per unit and night in price units, as
  config/costs.yaml writes it (negative = paid): swap x |entry - initial stop| / (risk at the fill x nights), the
  nights counted as the backtester counts them (backtest/extra.py `nights`, the triple day three times). Per symbol x
  side against the model's `swap.long` / `swap.short`; a proposal by the same ≥ 30 rule; a swap paid to us stays 0.
- SUMMARY.md → COSTS stays the 30-day per-symbol view that feeds W-SLIP and W-COST.

## TWIN.md (nightly: each demo trade beside its backtest twin, T-155)

`analyzer/twin.py`: does the Trader trade what the Lab proved? Every version the demo Trader loaded in the last 30
days (the hash registry: from its first load until now while the newest load lists it, else until its last load) is
backtested track by track over those days (`backtest/run.py replay`: the same engine and the bar cache; the days lie
in the sealed holdout, which only this execution check reads: never a trial, never a score, never recorded).
- **Pairing:** by signal bar and side (the trade's signal decision, `bar_time`; the engine's `signal`, the bar's
  close), else an entry within one bar. A twin still open at the window's end and trades past the cached bars are
  left out.
- **Per version:** tracks, paired, **missed** (the twin traded, the demo didn't: a feed gap, a refused order, a
  NOT_EVALUATED track), **extra** (the demo traded, the twin didn't: a duplicate, a restart), the **R gap** (demo R -
  twin R, + the demo did better) with its interval, the mean **entry gap** in the twin's R (+ the demo paid more), the
  share with the same exit reason, and the worst 5 pairs. results/data/twin.csv lists every pair, missed and extra.
- **Verdict:** under 100 pairs `n < 100: descriptive` (CLAUDE.md, Never). From 100, `WORSE than its backtest` when
  the mean R gap is below minus the version's 3Y interval half-width (over all its tracks): a cost the backtest
  misses, a For you line for the Executor; else `within`.

## EXECUTION.md (when an execution job closes: the Execution Lab, T-159)

`research/execution.py` `report`, from every answered `job: execution` (data/research/jobs/state.json; a version's
newest job only): per version what it pays now (the model's round trip a trade in R, and the demo's measured
market-entry slippage per symbol from results/data/costs_measured.csv, T-157) and each entry it was tried with
(`own (market)`, then `limit <k>t <n>b <then>`): N, mean R ±90%, the swing score, the signals paired with the
version's, the R saved a paired trade ±90%, the version's trades the limit missed with their mean R, and the limits
filled / turned to market / missed. **best** = the variant whose score beats the version's in every period on ≥ 100
trades and a total above 0: a candidate for a new version, made one only by the better-version switch; it trades only
once the Trader places such entries (T-160). How the job works: RESEARCH.md → Research jobs.

## REVIEW.md

Items that need a human only. Each has a recommendation and the one-line reason:

```markdown
|#|family         |item                 |rec  |reason|
|1|london_breakout|cap 10/10 reached    |PRUNE v2,v5,v6|E<0, superseded by v7|
|2|rsi2_reversion |champion bad         |PRUNE family? |all 4 variants E CI<0.05|
```

## HEALTH.md

```markdown
# HEALTH 7d | uptime 99.1% | gaps 3 | reconnects 5 | orders 431 ok / 6 rejected
## GAPS (sleep/offline)
|start UTC       |dur   |positions affected|closed offline|
|10-02 23:10     |7h55m |3                 |1 (OFFLINE_SL)|
## ERRORS (grouped)
|code        |count|first      |last       |example|
|ORD_10016   |4    |10-01 07:00|10-04 07:00|invalid stops XAUUSD (SL<stop level)|
|BROKER_TMO  |2    |10-02 23:10|10-02 23:10|websocket timeout after resume|
```

## Codes

| Code | Meaning |
|---|---|
| `W-SLIP` | Slippage above 2× its 30-day baseline |
| `W-SPREAD` | Spread filter blocking > 30% of triggers |
| `W-LOWN` | Variant active 10+ days with < 10 trades |
| `W-DECAY` | Rolling E30 below the lower end of the all-time CI |
| `W-CAP` | Family at the 10-variant cap |
| `RETIRE?` / `PROMOTE?` | The rule is met (retire: ≥ 30 trades and the upper end of the 90% CI < 0, or DD ≤ −15R); the evolver acts on it once it exists, until then REVIEW.md recommends a prune |
| `W-COST` | The recorded median spread is over 1.5× the one in `config/costs.yaml` (≥ 20 trades): the backtests pay too little |
| `W-MANUAL` | Closed trades without a strategy version (manual or foreign), not counted |
| `E-HASH` | A traded version's file changed (its numbers would mix two strategies) |
| `E-GAP` | Offline gap; positions may have closed without management |
| `E-RECON` | Broker and journal disagreed and were reconciled |
| `ORD_<code>` | Broker order rejection, grouped by the broker's error code |
| `BROKER_*` | Connection problems with the broker's API (disconnects, auth, token refresh, rate limits) |

## trades.csv columns

`id,variant,sym,side,t_in,t_out,px_in,px_out,sl0,risk,r,mfe_r,mae_r,bars,exit,slip_r,spread_r,hour,wd,vol_reg,trend_reg,ctx`, then (added) `tf,cost_r,static_bracket_r,no_manage_r,outlier,pnl`

`ctx` is compact JSON holding the strategy's `learn.context` values and the on/off state of each optional filter. `risk` is the stop distance in price units; `pnl` is the money result (demo only); `hour`/`wd` are of the exit (UTC); `outlier` = 1 for a loss beyond 1.5R. `mfe_r` / `mae_r` (the best and worst move between fill and exit, in R), `vol_reg` (the symbol's D1 ATR(14) tercile against its last 252 days: low/mid/high) and `trend_reg` (the D1 EMA(50) slope over 10 days in ATR: up > 0.5, down < −0.5, else flat) come from the Lab's bar cache, read only up to the entry for the regimes (`analyzer/segments.py`, kept in `data/analyzer/tags.json`); they and the shadow columns stay empty until the cache covers the trade.

`families/<x>.md` → MANAGEMENT: per variant, the E and the SD of the same trades three ways (real, first bracket untouched, no stop/target moves); `variants.csv` carries `e_bracket`, `e_no_manage`, `sd_bracket`, `sd_no_manage`. Management changes the spread as well as the mean, and the trades needed to pin E down grow with SD² (the partner's TB-1 #14), so each mode's SD is measured, never borrowed.

`findings.csv`: `variant,family,kind,dim,value,n,e,n_rest,e_rest,effect,se,p,q,kept,note`, one row per segment tested (entry hour, weekday, symbol, side, vol_reg, trend_reg, exit; `effect` = the segment's E minus the rest's, day-clustered) and per MFE/MAE check (`losers_mfe_1r`: share of losers that first reached +1R; `winners_reach_tp`: share of winners that hit the first target, `e` = their median MFE). `kept` = the rule of [EVOLUTION.md](EVOLUTION.md) §4: ≥ 15 trades on both sides, |effect| ≥ 0.15R, BH q ≤ 0.1 over the family's segments × its variants ever tried. The kept ones appear in `families/<x>.md` under FINDINGS, with the two charts.

## As built (2026-09-30)

`src/tradelab/analyzer/` (Part 3 of TODO.md §3): `load` (inputs) → `clean` → `metrics` → `flags` → `reports` + `panel`, run by `run.py`.

- **Input.** Part 1's typed journal tables through `tradelab.journal.read` (the run first repeats the idempotent import, so it never misses a pull); Part 2's backfill cells `data/research/backfill/<family>/v<N>/*.json` (the holdout cells `HO` are never read); `strategies/`, `control/portfolio.yaml`, `evolution.yaml`, `safety.yaml`, `bot.yaml`, `config/costs.yaml`.
- **Clean.** One trade per broker position (a takeover can record it twice), trades without `strategy@vN` dropped and counted (`W-MANUAL`), R = money result / money at risk at the filled lots (price R as the fallback), `OFFLINE_` closes marked, losses beyond 1.5R marked as outliers (kept in the numbers).
- **Statistics** (`stats.py`). The interval of E is 90% ([EVIDENCE.md](EVIDENCE.md): the decide tier), clustered by the trade's UTC exit day (the CR1 sandwich estimator, Student's t with days − 1 degrees of freedom): episodes, not trades, are independent. No interval with one trading day. Verdicts come from the gates `decide.verdict` / `decide.verdict_avoid` and the retire flag from `commit.retire` (the evolver's own gates, so the reports and the evolver never disagree). Verdicts (`FAV` / `AVOID` / `OPEN`) only from 100 trades; below that the column says `n<100`. Backtest cells report R per trade without dates, so their intervals are iid (narrower than they would be clustered).
- **Status** of a version (★ ◆ ✕) comes from `control/portfolio.yaml`, which the evolver writes too: pruned or `retired` = retired; the pinned active version, else `champion:`, else the oldest active one = champion; the rest are challengers.
- **Health.** Down time = `GAP` events ∪ `NOT_EVALUATED` minutes ∪ restarts (from the Trader's last row before a `TRADER_STARTED`). The window ends at the last collected row, not at now (rows arrive every 4 h). Errors grouped: rejected orders as `ORD_<code>`, and the `LOOP_ERROR`, `TRACK_ERROR`, `RECONCILE_ERROR`, `BROKER_*` … events by code. A dropped socket (`BROKER_DISCONNECTED`, then `BROKER_CONNECTED`) is a reconnect, not an error: the Trader connects again at once.
- **NEEDS_ACTION** is computed from the list above; "new" means not in the previous run's `data/analyzer/state.json`. A research job counts as finished when `results/jobs/<id>.md` changed in the window.
- **Money** (owner, 2026-09-30): on the demo account BRIEF and SUMMARY show equity and P/L in money, with the base stated (the demo's start equity, 1,000,000), and `trades.csv` has `pnl`. On a live account `results/` (which goes to git) shows % change and R only, and `pnl` stays empty. The panel (localhost only) always shows money.
- **Budgets** (BRIEF 60, SUMMARY 120, REVIEW / HEALTH / family 80 lines): tables are cut to fit with a pointer to the CSV; `tests/unit/test_analyzer.py` fails when a report goes over.
- **Files.** `BRIEF.md` (the previous one moves to `history/brief/`, kept 30 days); nightly also `SUMMARY.md`, `REVIEW.md` (open items only; decided ones are in `control/portfolio.yaml`), `HEALTH.md`, `families/<family>.md` (families with live trades or backtests), `data/trades.csv`, `data/variants.csv`, `data/backtests.csv`, and the weekly copy `history/<year>-W<nn>/`. The panel's tables go to `data/analyzer/*.json` (docs/API.md).
- **backtests.csv** (T-119): one row per backfill cell (variant × symbol × tf × period) and one per **version × period over all its done tracks** (`symbol` and `tf` = `ALL`: its trades in exit order, the interval clustered by exit day). The last columns: `score` (the swing score, docs/EVOLUTION.md §4.2), `sd_day` (the sd of its daily R) and `tracks` (1 for a cell; the tracks an `ALL` row holds), `wins` (trades above 0 R) and `be_wr` (the break-even win rate %, average loss ÷ (average win + average loss), docs/EVIDENCE.md §10; both empty for a cell without its trades). `score` is empty for a cell without a trade log. research/sizing.py reads the 10Y `ALL` rows.
- **RISK.md / risk.csv** (owner, 2026-10-15; research/risk.py, daily): the risk book. For the demo book and the wide book (the demo plus each family's candidate): the clusters that lose together (weekly R correlated ≥ 0.30 or quarterly ≥ 0.40), the five sizing schemes (equal R, equal swing, cluster, risk parity `erc`, hierarchical risk parity `hrp`: Lopez de Prado's tree on the weekly correlation, split along its own branches, then each cluster capped at the median member's swing; PLAN.md direction 11 part 4) fitted on the first half of the weeks and scored on the second at equal swing (Sharpe, total, worst drawdown, worst 52 weeks), the stress windows (gold's 2020-22 fall, 2022, Covid), the cluster factors and, for the demo book, each applicable scheme's full-sample weights (scaled to a mean of 1; every book's raw weights are `weight` rows in risk.csv); clusters merge by average linkage (one chance pair never chains a group); the verdict picks, among what the Trader can apply (equal swing, cluster, hrp), the scheme at least as good as equal R on Sharpe, worst drawdown and worst 52 weeks, or cutting the worst drawdown ≥ 10% at ≤ 5% Sharpe cost. The demo verdict switches control/sizing.yaml by itself (`mode: auto`). No strategy is removed for its risk (owner). `RISK_V` in the header: a new method redoes the day's report at once.
- **BOOK.md / book.csv / daily_r.csv** (owner-chosen 2026-10-18, PLAN.md direction 11 parts 1-3 and 5; research/book.py, daily, `tradelab book [--write]`): the Book's map, managed by the Researcher. **daily_r.csv**: one row a day, one column per trading version and candidate (the risk book's wide book), the R of its 10Y backfill summed by exit day (blank = no bars that day, 0 = bars and no exit: the swing score's days; `book.read_daily` reads it back). **BOOK.md**: each member's 10Y R, swing score, worst drawdown (in its own daily sd) and longest spell under water (days); then for 10Y, gold's 2020-22 fall and the 2022 bear: the demo and wide books and every cluster as its own book (members at equal swing, each scaled to a daily sd of 1 over its 10Y): score, its members' mean score, **gain** (score ÷ mean: ~√k for k independent members, ~1 for one bet), drawdown, days under water, R. Clusters over 10Y are the risk book's (weekly ≥ 0.30 or quarterly ≥ 0.40, average linkage); in a bad window weekly ≥ 0.30 over ≥ 26 weeks, with the pairs that are one bet only there and who lost. **The marginal test (10Y)** (part 3, `decide.book_marginal`): each candidate against the demo book, each demo member against the other demo members (leave one out): the book's swing score without → with it at equal swing, the paired daily gain in standard errors, the share of years it did at least as well, the gate (≥ 1.3 se on ≥ 100 trades) and BH at q 0.10 over everything tested together; ranked by the gain, the ones that raise the demo book named on top, demo members the book does better without (≤ −1.3 se) named too; the members table's **marginal** column and book.csv's `marginal` column (member rows of 10Y; the note: book without → with, years, pass, fdr) carry the same gain. **The book's exam (10Y)** (part 5): the demo and the wide book, each at equal swing and with the risk book's hrp weights (full sample), in three lines a book: **Placebo** (each member's daily R given a random sign day by day, 1,000 seeded books: the real swing score, the placebo's 95% line, the share beaten, p; pass when it beats 95%), **Worst drawdown** (the deepest fall in the book's daily sd, its high → the day of a new high, in days; `now` = still under water; the longest spell under water beside it), **The years the trend fell** (the book's swing score in 2018, 2020, 2021, 2022 and all four together, the 10Y scaling); book.csv `exam` rows (name `<book> <scheme>`, value = score, dd and dd_days = the worst drawdown, the note = placebo, worst span, the years). The Researcher decides from it whether hrp replaces equal swing. Information only (no ledger trial, nothing sized); the periods end before the holdout. `BOOK_V` in the header: a new method redoes the day's report at once.
- **Schedule.** The `analyzer` service (`tradelab analyze worker`) runs the BRIEF at `schedule.brief_minute` every `brief_every_hours` (03:45 … 23:45) and everything at `schedule.analyze_at` (22:15), from `control/bot.yaml`; a run the PC slept through happens once on wake. By hand: `tradelab analyze [--brief]`.

**Not built yet:** segments by `learn.context` quantiles, optional filters and skip codes (they need the decisions joined to outcomes), the "stopped, then price went the planned way" check on live trades (backtest trades carry it as `post_r` since T-69), the shadow outcomes on live trades (waiting for Part 2's `backtest/shadow.py`), `W-SLIP` against a 30-day baseline (today: against `config/costs.yaml`), `PROMOTE?` (needs the evolver's bootstrap), `jobs/`. The EVOLVER line, the EVOLUTION 7d table and their WHY lines come from `analyzer/evolution.py`, which reads the evolver's `data/evolver/events.jsonl`.

## Dashboard pages

The pages and the dark visual style (a single soft coral accent) are specified in [FRONTEND.md](FRONTEND.md). The panel reads the same cleaned analyzer tables as these reports, so the charts and `SUMMARY.md` always agree.
