# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager writes only its Last runs line, Waiting for the Lab, the
Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Manager; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines** (owner, 2026-10-07): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 5 of 10 (2026-10-15: tokyo_fix_gotobi v1 joins, on the demo; 2026-10-13: keltner_breakout v3 joins; 2026-10-12: ger40_h1_dual_ma_long_trend; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
exam comes before real money):
- **index_orb@v2** (NAS100 opening-range breakout; replaced v1 2026-10-09): 10Y +0.16R ±0.09 on 1,676; placebo p
  0.001; cost-fragile: break-even ~2-3 points of slippage a fill (audit A-25); NAS100 only (6 other opens failed).
- **supertrend_ema200_trend@v4** (H1/H4 Supertrend flip, EMA 200, the H4 trend; BTCUSD, XAUUSD; a 3-ATR stop, replaced
  v2 2026-10-09): 3Y +0.21 ±0.14 on 471, 5Y +0.14 ±0.11, 10Y +0.17 ±0.09 on 1,312; placebo p 0.015/0.001; 3x slippage
  10Y +0.135. Trades on the demo.
- **ger40_h1_dual_ma_long_trend@v1** (harvested; long GER40 at the 17:00 Berlin H1 close above SMA 185 and SMA 16, 67/185-
  point bracket, held up to a day; proven 2026-10-12): 3Y +0.26 ±0.13 on 283, 5Y +0.15 ±0.10, 10Y +0.11 ±0.07 on 950;
  direction placebo p 0.001, **timing placebo p 0.012 / 0.002** (buying at 17:00 any day: +0.01R), 3x slippage 10Y +0.074.
- **keltner_breakout@v3** (harvested; long on a close above the upper Keltner band, out below its mid-line, a 1.5-ATR stop;
  BTCUSD, XAUUSD, NAS100, XTIUSD, GER40 H1/H4; proven 2026-10-13): 3Y +0.11 ±0.07 on 1,748, 5Y +0.07 ±0.05, 10Y +0.05 ±0.04
  on 5,209; direction and **timing placebo p 0.001 / 0.001**. **Thin and cost-fragile:** 3x slippage 10Y -0.005R (the H1
  tracks); oil loses on every period. Not on the demo.
- **tokyo_fix_gotobi@v1** (harvested; short USDJPY/EURJPY/GBPJPY at the 09:55 JST fix on gotobi days, 25 min hold, 20-pip stop; proven 2026-10-15): 3Y +0.26 ±0.09 on 162, 5Y +0.17 ±0.04 on 813, 10Y +0.08 ±0.02 on 1,629; direction placebo p 0.001 (flipped -0.29R); **thin:** 3x slippage 10Y +0.026 ±0.023; GBPJPY loses on 10Y. On the demo (worked.md K-fx-001).
- **xauusd_h4_donchian@v1** and **xauusd_h4_breakout_ema@v1** (one MQL5 rule twice: long gold on an H4 close above the
  20-bar high, above the EMA 200, 2R): above 0 in every period, but **candidates: the drift** (I-023): the timing placebo
  (10Y p 0.14 / 0.29) says the drift above the EMA 200 earns, not the breakout. Their home is direction 9.

**Where we stand (2026-10-16):** **golden_master v10 meets the Proven bar on its numbers (3Y +0.43 ±0.27 on 141, 5Y +0.36 ±0.23, 10Y +0.18 ±0.17 on 311) but its timing p (0.001) came from a level-stop placebo that flattered it: counted only once job timing-level-stops confirms it**; five proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin,
tokyo_fix_gotobi: thin; only tokyo beats luck across the library, results/COMPARE.md) plus two gold drift candidates; the gold longs are one bet (they all lost in 2020-22). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs
- Manager (Sonnet 5.5) · 2026-10-16 11:40 UTC · Lab ok (doctor's Trader/cron fails are stale snapshots: ops trader_status shows connected, 1 position) · cleared 12 inbox files (7 explore reports, their drafts already tested or archived by the Lab; 5 VIX/indicator reports moved to research/owner/ for T-153); ger40 v7 and tokyo v5 not pinned (swing rule); waits for the Lab's verdicts on pgo_breakout_f and the new imports
- Developer (Opus 5.5) · 2026-10-16 11:20 UTC · Measure what each trade really costs on the demo (T-157, the Execution Lab part 1): done · analyzer/costs.py in the nightly run → results/COSTS.md, results/data/costs_measured.csv (every demo fill per symbol x order type x local hour against the model, the median's 90% interval, a config/costs.yaml proposal only on ≥ 30 fills outside the model); job index-orb-v2-measured-slippage (index_orb@v2, keltner v3 NAS100 at the measured 4.5 points) · tests: test_costs_measured.py (12), test_analyzer.py, scripts/test_changed.py (282) · left: Haiku check T-166; part 2 (T-158, limit entries in the backtester) now in Opus 2 · AI team: T-156 (the Lab's nightly test run) still waits
- Keeper · 2026-10-16 10:20 UTC · Lab ok (the harvester's free topics timed out again: restarted 10:13; the Trader trades, 2 positions) · did: harvester restart (ops), two candidates to For you (ger40 v7, tokyo v5: placebo and 3x stress pass, not switched), T-154 skipped (PC only), digest in research/journal/2026-10-16.md · left for the Manager: the free-model choice (below); the level-stops placebo answer (golden_master v10 decision)
- Inventor (Opus 5.5) · 2026-10-16 06:45 UTC · Lab queue empty · **the significant step: the timing placebo fixed for level stops (direction 9; tools audit) and 9 tests (directions 1, 2)**: the engine's trade rows carry their 1R, a level stop's version and twin are compared on its median 1R (keltner_d1_trend's twin won +3.25R a trade beside the mid-line; golden_master's lost to costs over a tiny 1R); job timing-level-stops re-runs five versions; tokyo_fix_gotobi v5 (30-pip stop), ger40 v7 (12-month gate), new family fx_carry_calm; jobs tokyo-fix-wide-stop-sweep, tokyo-fix-day-split, supertrend-d1-gate, golden-master-gate-new-markets, breakout-expanding-vol-markets (again). Read: golden_master v10 on the Proven bar (pending), donchian v6 / breakout_ema v2 above v1 but still the drift (10Y timing p 0.06 / 0.08), tokyo v4, keltner_d1 v2, usd_month_end_hedge_flow, Fibonacci dead.
- Researcher (Sonnet 5.5) · 2026-10-16 06:00 UTC · contained tech flush, index 32; K-mass-006 added (formation fear_index_sharp_drop_rebound); K-mass-005 mild-fear control leans supported (excess -0.43R on 66 events)
- Developer (Opus 5.5) · 2026-10-16 02:40 UTC · The Reality Check over a sweep's variants: done · research/jobs.py keeps each sweep variant's (and filter `+`'s) daily R on 5Y/10Y in data/research/jobs/daily/<id>-<hash>.json (out of state.json once the job is done); research/luck.py puts them into the library and family bootstraps (clipped to the backfill's days; luck.csv v3, column `sweeps`), and its stepdown sums each draw's runs from prefix sums (identical p, ~3x faster) · tests: test_luck.py (a version kept from a sweep of 60 noise values stops being a discovery, counts, clipping, the run sums), test_jobs.py (a real sweep's daily file equals the backtest's series), full suite · left: only sweeps answered from now on carry daily R (older ones count in N); Haiku check T-164 · AI team: T-156 (the Lab's nightly test run) still waits
- Inventor (Opus 5.5) · 2026-10-16 00:40 UTC · Lab queue empty · **the significant step: 7 strategies, 2 formations, 3 jobs (directions 1, 2, 4, 9 part 3) and two job-tool fixes**: golden_master v10 (D1 SMA 200 gate), xauusd_h4_donchian v6 and xauusd_h4_breakout_ema v2 (12-month gate), keltner_d1_trend v2 (1.5 band), tokyo_fix_gotobi v4 (40-minute hold), new families tokyo_fix_runup_long and usd_month_end_hedge_flow; formations fib_0618_retracement_bounce + its 70% control; jobs breakout-expanding-vol-markets, tokyo-fix-stop-sweep, index-longs-d1-gate; a sweep now refuses holds past session.max_hold (tokyo's 30/40-minute variants were the 25-minute cap, counted as tries), a filter job may run on new markets. Read: supertrend v11, tokyo v2, pension dead.
- Manager · 2026-10-15 23:30 UTC · Lab ok (doctor's trader/cron fails were stale: trader_status shows TRADING, heartbeat 0.5 s, 3 positions) · demo pass: 0 on / 0 off / 4 unchanged; v11 and tokyo v2/v3 not pinned (swing score / timing p 1.000); index_orb v2 placebo+stress re-queued (ran empty 10-10) · not done this run: the 54 survivors, 8 'looks broken' items and the harvested-draft reviews (inbox empty) wait for the next Manager
- Keeper · 2026-10-15 22:25 UTC · Lab ok (the harvester's free topics timed out for two days: restarted, T-145 watches) · did: T-151 done (analyzer 544 MiB of its 1.5 GiB cap, no restart since, nightly 73.5 s), T-133 checked (six filed discovered formations all needs_more_data; their shape charts missing from main: T-163 to Opus 2), T-126 moved to Opus 2 (its sizing blocker met), three switch candidates to For you (supertrend v11, tokyo_fix_gotobi v2 and v3), no old branch to delete · left for the Manager: keltner v8 (T-152) waits (no keltner_breakout@v6 rows in backtests.csv); the digest is in research/journal/2026-10-15.md
- Developer (Opus 5.5) · 2026-10-15 13:40 UTC · The multiple-testing gates over our own R streams: done · research/luck.py (daily on the Lab → results/data/luck.csv; COMPARE.md → Against luck and a column; `tradelab research luck`): each trading version and candidate's Deflated Sharpe at N = every family and N = every try, and the studentised Reality Check with a Romano-Wolf p among every backfilled version and among its family; tests/unit/test_luck.py (planted edge vs the best of 60 noise tries, FWER on pure noise, the ledger's tries counted) · seen on the Lab: of the 5 proven only tokyo_fix_gotobi beats luck across the library (5Y; 10Y mixed), the other four `luck can explain it` (each still beats its own family's search) · left: sweep variants in the bootstrap (For the Developer) · AI team: For the Inventor, the luck verdict in the Phase-4 count; T-156 still waits
## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-07 · (Manager) **Leads, untested (low priors):** End Of Day YEN (USDJPY M15), 1 Spike Trader (USDCAD D1), BTC turn
  of the candle (needs a minute-of-hour function), weekly BTC EMA20 + ATR ratchet; repo takes and audit leads in A-27.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- Keeper (2026-10-16): the harvester restarted 10:13 UTC; every free topic since 10-15 14:24 timed out on opencode/big-pickle. Next run: topics finishing again → done; still timing out → the free-model choice (the owner's). The timing-level-stops answer (10:09) is in for you: it decides golden_master v10.
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.
- Harvester (Keeper, 2026-10-14): the restart of 2026-10-13 22:11 did not help: every topic since has timed out on the free model (explore-20261014-0420 and -0621 failed twice; -0822 timed out at 09:23, the container restarted itself). The choice of free model is the owner's (T-145 watch to 2026-10-20; the candidates list is For you).
- K-mass-003 (Keeper, 2026-10-13): fear_index_extreme_fear_rebound has 38 events (needs_more_data, +0.234 R, interval [-0.311, +0.779]); crypto_fear_extreme_fear_rebound has 82 (needs_more_data, -0.336 R, [-0.661, -0.010]). Both under 100: nothing to decide yet; the widened fear copy is inconclusive (342 events, q 0.587). Your call on the wait.
- Harvester: explore-20261012-1552, -1752 and -1954 timed out on the free model (opencode/big-pickle), 'free limit?' waits since 21:54 UTC. The Keeper can't see inside the black box: watch whether results arrive; if not, a free-model change is the owner's.
- docs: the Keeper's hours are fixed (KEEPER.md, TODO.md, MANAGER.md, the prompts, docs/AI_TEAM.md, docs/DOCKER.md, docs/DEVELOPER.md). The Inventor's and Manager's UTC hours in README, docs/AI_TEAM.md, docs/GITHUB.md, docs/DOCKER.md and agent/prompts/inventor.md are T-141 (Haiku 1), a Keeper task.
- keltner_breakout@v3 meets the Proven bar (PLAN.md top): its knowledge rule in knowledge/worked.md → Proven (the Keltner close-above-band trend entry with a signal exit), with its 3x slippage fail on 10Y.
- T-97 (the Keeper's first runs, Sonnet): its blocker (the Keeper's first two runs) is met once this run ends; left in Later for you to move.
- Keeper (2026-10-15 22:25 UTC): the six filed discovered formations are all needs_more_data and their shape charts are missing from main (T-163, Opus 2); keltner_breakout@v8 (T-152) waits: results/data/backtests.csv has no keltner_breakout@v6 rows (the table tops out at v4).

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- (Developer) The mood on the Trader: the `sentiment` indicator is unknown there (its image has no results/), so a mood rule
  that proves out can't trade; it needs the daily reading in the bundle or the Trader's own read (a new data source for the
  Trader: IDEAS.md first). Only worth it once a mood formation or filter passes.
- (Developer) Other symbols on the Trader: a rule reading `close@XAGUSD` / `symbol:` backtests now, but the Trader's tracks
  stay NOT_EVALUATED (its feed loads one symbol; trading.py drops the "XAGUSD:H1" keys). Needs the feed to load them and the
  bar closes to line up across symbols. Only worth it once such a rule proves out.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** No entry filter by trend or levels helps (v3, v5, v6); BTCUSD and XAUUSD only; 3-ATR
   stop; break-even 1.5-3R all equal. v9 (2.0 band) on the demo, 3.07 / 3.00 / 3.15. · 2026-10-15: v10 (2.5 band) 3.39 / 3.20
   / 3.01: higher on 3Y and 5Y, lower on 10Y (the Lab's switch decides). **vol-regime-winners: flips in a calm regime (ATR 14
   < 0.9 ATR 100) +0.20R (10Y, 707) vs +0.07 for the rest**: **v11** = v9 + that filter. · 2026-10-16: **v11 dead**: swing score 2.54 / 2.62 / 2.91 against v9's 3.07 / 3.00 / 3.15: the
   trades it removes still earn (+0.07), so the total falls more than the swing. **Lesson: a filter wins only when it removes ~0 or losing trades.**
   · 2026-10-16 pm: job **supertrend-d1-gate** (the 200-day SMA / 12-month return, two-sided; never asked: v3-v6 were hourly).
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   Every filter cuts earning trades; v3 (wider stop) and v4 (break-even 3R) dead; 10R and the 5-minute range stay best.
   · 2026-10-15: the premarket filters are noise (with the gap +0.17 vs against +0.14; the D1 trend flips between 5Y and
   10Y): the premarket trend is dead. Entries are exhausted; left: the vol regime (job **vol-regime-winners**).
7. **candidate, the drift: xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 20-bar high, 2 ATR
   stop, 2R). v2 (D1 Supertrend), v3 (trend exit) below v1; no new market (donchian-new-markets). **Timing placebo: the
   10Y edge is the drift above the EMA 200 (p 0.14), not the breakout.** v5 (break-even 1R) above v1 on 3Y (score 3.68
   vs 3.34) and 10Y (2.05 vs 1.69), below on 5Y (2.58 vs 2.71): no switch. Its home is direction 9. · 2026-10-16: the 12-month gate keeps +0.194 on 215 (10Y), removes -0.135 on 59:
   **v6** = v1 + the gate, and **xauusd_h4_breakout_ema v2** the same (+0.170 vs -0.131). Expanding vol at the break: breakout_ema
   +0.363 on 103 vs +0.022, donchian not-calm +0.286 vs +0.031, gold alone < 100 on 3Y: job **breakout-expanding-vol-markets** (10 markets).
   · 2026-10-16 pm: **v6 3.34 / 3.07 / 2.00 vs v1 3.34 / 2.71 / 1.69, breakout_ema v2 2.76 / 2.73 / 1.91 vs 2.76 / 2.50 / 1.32**: the gate
   helps (10Y intervals now above 0), but the 10Y timing p 0.062 / 0.082: **still the drift**. The expanding-vol job was refused
   (it ran before the new-markets fix landed): sent again.
9. **works (all four periods positive): golden_master** (harvested; XAUUSD H1 MACD-below-zero pullback above the EMA 200,
   long only). v7 (break-even 1.5R, 4R) 2.67 / 2.47 / 1.17; lost: v2, v3, v5, v6, v8, v9 (the Supertrend exit), other markets,
   M30, H4, levels, other break-evens. **v10** = v7 + the D1 SMA 200 gate (gold-longs-d1-gate: removed -0.021 on 100).
   · 2026-10-16 pm: **v10 on the Proven bar** (3Y +0.43 ±0.27 on 141, 5Y +0.36 ±0.23, 10Y +0.18 ±0.17 on 311; direction p 0.027 / 0.043;
   3x slippage 10Y +0.11; score 2.54 / 2.50 / 1.68 vs v7 2.67 / 2.47 / 1.17: no switch, 3Y lower), its timing p 0.001 from the flawed
   level-stop placebo: **job timing-level-stops** decides; job **golden-master-gate-new-markets** (silver, indices, bitcoin with the gate).
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12; the trend at the cash close, Lou, Polk & Skouras 2019).
   GER40 H1 only (other indices, M30/M15, the New York twin failed); v2-v5 below v1; **v6 (260-point target) on the demo**,
   3.57 / 3.03 / 3.01; 67 points stays the best stop. A broken 3-touch level before the close +0.375R on 131 (10Y) but 65 on
   5Y: read again on more data. · 2026-10-16: calm cuts remove earning trades (+0.09): no version (v11's lesson); job
   **index-longs-d1-gate** (the D1 gates and the 2022 fall).
   · 2026-10-16 pm: the 12-month gate removes +0.073 a trade (10Y; the average +0.126), the SMA 200 gate +0.232: **v7** = v6 + the 12-month gate.
14. **works: keltner_breakout** (harvested; long on a close above the upper Keltner band, out below its mid-line). v3 proven;
   **v6 (the 2.5 band) beats v4 on every period (2.43 / 2.11 / 2.20) and passes 3x slippage**: fewer, stronger breaks beat
   costs. Lost or no help: v2, v5 (1-ATR stop), v7 (the mirror short), new markets, length, trend filters, M30, levels,
   break-even 1.0-2.5R, stops 2-3 ATR, the vol regime; oil loses on every period (dropping it is selection: refused).
   · 2026-10-15: loses in gold's 2020-22 fall (-36R) and in 2022 (-22R).
16. **keltner_d1_trend** (2026-10-15, invented, direction 2): an H4 close above the daily Keltner band (20, 2 ATR), stop and
   exit the daily mid-line, up to 60 days; 8 markets. **Mechanism:** the trend funds' daily systems see the band break and buy
   for days. **promising**: 3Y +0.29 ±0.25 (131), 5Y +0.28 ±0.20, 10Y +0.12 ±0.13 (377); the indices lose; no new market; calm
   hurts it. · 2026-10-16 pm: **v2 (1.5 band) below v1** (1.82 / 2.22 / 1.48 vs 1.91 / 2.26): the wider net adds noise. **Its
   timing placebo was broken** (the twin's tiny 1R beside the mid-line: +0.71R a trade, p 0.54): tool fixed, job timing-level-stops.
17. **The years the trend fell** (direction 9 part 3): every long-only gold rule lost in 2020-22 (one bet; only the two-sided
   supertrend held); in 2022 index_orb +35R. The daily gates fix the gold longs (Inventions 7, 9); keltner v6 no help.
18. **tokyo_fix_gotobi** (proven 2026-10-15): **v2** = the Friday before a weekend gotobi (the rollback its rule states but
   never coded), **v3** = the 30th as a gotobi. · 2026-10-16: **v2 dead** (score 2.83 / 4.19 / 1.79 vs 3.33 / 4.41 / 3.35;
   its 10Y is one GBPJPY trade on the 2016-10-07 flash crash); v3 higher on 3Y and 10Y, lower on 5Y: no switch. Hold
   sweep: 15 < 20 < 25 min, its 30/40 were capped by max_hold: **v4** (40 min); job **tokyo-fix-stop-sweep**.
   · 2026-10-16 pm: **v4 dead** (2.32 / 3.04 / 2.47 vs v1 3.33 / 4.41 / 3.35: the unwind is done by 25 minutes). The stop sweep: the edge at
   equal swing rises with the stop, 10 → 30 pips, on every period (a tight stop cuts unwinds that pay): **v5** (30 pips), job
   **tokyo-fix-wide-stop-sweep** (30-60) and **tokyo-fix-day-split** (the 25th and month end vs the rest). **tokyo_fix_runup_long**
   (long into the fix) archived (3Y -0.06 ±0.05 on 492): only the unwind is tradeable.
23. **fx_carry_calm** (2026-10-16, invented, direction 2): long USDJPY / EURJPY / GBPJPY / USDCHF on an H4 close over the daily
   SMA 50 while daily ATR 20 < 0.9 x ATR 100; out under the SMA 50 or when ATR 20 > 1.2 x ATR 100; 2-D1-ATR stop, 40 days.
   **Mechanism:** carry money drifts the high-yielder up in calm markets and unwinds all at once when volatility rises (Brunnermeier,
   Nagel & Pedersen 2008); our costs pay no swap to us, so the backfill sees the price drift alone. Proves: 3Y-10Y above 0 on 100 and
   the timing placebo; kills: 10Y at or below 0, or the calm gate's removed side earning as much (a filter job next).

## Waiting for the Lab

- (none: timing-level-stops answered 2026-10-16 10:09 UTC, results/jobs/timing-level-stops.md, Keeper removed the wait)

## Research plan

The Manager and the Keeper keep the free agents' topics full (MANAGER.md task 5, KEEPER.md task 3: topics chosen from this plan's directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-15 (Keeper):** method-shuffled-paths-robustness-test (direction 6: T-82), method-many-rules-false-discovery-control (direction 8: which scan lines are luck), method-correlated-drift-bets-risk-budget (direction 9 part 3), slow-trend-monthly-rebalance-after-costs (direction 2), levels-close-confirmed-break-and-flip-evidence (direction 3). The five failed topics of 2026-10-13 are still listed for the Manager.
- **Next:** a platform that yields a strategy surviving our backfill gets a deeper second scan; an economics
  effect larger than our costs out of sample becomes a formation with its knowledge rule.

## Directions (the Inventor's: pick the top one that isn't waiting)

1. **Evolve the two proven strategies** (task 2): one change per version, the kinds that worked first (the next
   timeframe up must agree), then exits, cost robustness, filters; research-job sweeps for one parameter.
2. **Slow, low-turnover designs** (owner, 2026-10-06: H1 to monthly welcome): fewer, larger moves that costs can't
   eat; skip the expensive hours (rollover, news minutes).
3. **Levels, v2: the lifecycle** (direction 1 since 2026-10-06): touches and youth (Chung & Bellotti), a
   close-confirmed break that flips or expires a level; a formation before any strategy (v1 failed everywhere).
4. **Fibonacci retracements**: **closed 2026-10-16** (61.8% bounce -0.03R excess on 16,949 events, its 70% control the same, the deep
   continuation and the reaction before it: the number carries nothing).
5. **Other session opens for index_orb's idea**: closed (every open tried failed) unless a new reason appears.
6. **Evolve the evolver**: the climb replaced the search (T-69, 2026-10-09); read its first chains in
   results/EVOLUTIONS.md; next: a "jump" variant to the level the MFE hints point to if one-step moves are too slow,
   and the shuffled-paths test (T-82).
7. **GitHub repos for the technical side** (owner, 2026-10-05): research/REPOS.md, scanned by `repo-*` topics.
8. **Formation discovery** (owner-approved 2026-10-09, I-021): parts 1-4 done 2026-10-12/13 (the scan, the `shape`
   candidates, their test: 10 rejected; the 16 Formationer symbols on H1/H4, paced; results/formations/discover/INDEX.md).
   Next: take out the lines that stop paying (each costs ~10-24 BH trials).

9. **Long-term investing: its own research section** (owner, 2026-10-12): if holding gold long is among the best
   investments of the decade, do it. Drift strategies (gold breakouts, buy-and-hold, slow long-only trend rules) get
   their own track, on one yardstick with the day-trading ones (swing score + worst drawdown, I-024). Parts: (1)
   baselines (**done 2026-10-12**: results/BASELINES.md: hold, `sma200`, `mom12` per symbol, 3Y/5Y/10Y after costs and
   swaps); (2) one comparison page (**done 2026-10-14**: results/COMPARE.md: each long-only version per track against
   holding its symbol, every version against its random entries); (3) risks: drift bets fail together, size them as one bet, test the years the trend fell (**started 2026-10-15**: Inventions 17); **the risk book** (results/RISK.md, 2026-10-15) measures who is one bet and sizes the demo by itself; (4) the verdict
   for the owner: does a long-term book beat the day-trading one per unit of swing, in what share. Not counted in the
   10 proven (I-023) until the owner says how the two books are scored.
10. **The Execution Lab** (owner-chosen 2026-10-15, IDEAS.md D-03; the Developer's): pay less for the same signals: (1) measured costs (T-157 **done 2026-10-16**: results/COSTS.md nightly; NAS100's
   demo slippage is ~10x the model, job index-orb-v2-measured-slippage), (2) limit entries in the backtester (T-158), (3, 5) the execution job and results/EXECUTION.md (T-159), (4) the Trader (T-160).

## Next improvements (task G, the Inventor's)

1. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md). The
   invented filters made 0-71 cuts a round (T-147); none kept yet on the winners.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-16 · The timing placebo measures a level stop's version and twin on its median 1R (the engine's trade rows carry `risk`). Dead: tokyo_fix_gotobi v4 (40 min), keltner_d1_trend v2, usd_month_end_hedge_flow, tokyo_fix_runup_long, the Fibonacci formations (direction 4 closed).
- 2026-10-16 · The Reality Check bootstraps the research jobs' sweep variants beside the backfilled versions (research/jobs.py daily R → research/luck.py, luck.csv `sweeps`).
- 2026-10-16 · Dead: pension_rebalance_month_end (3Y -0.04, 5Y -0.07, 10Y +0.00 on 425); silver_lags_gold_daily_break (wide copy -0.15R on 4,618); supertrend v11, tokyo_fix_gotobi v2. Job tool: a sweep refuses holds past session.max_hold; a filter job may run on new markets.
- 2026-10-15 · The Lab writes an auto-regime job per family; dead: keltner_first_pullback, golden_master v9, ger40_four_ema_long; the climb's base is the best finished version by the 10Y score.
- 2026-10-14 and older: the evolver invents filters (T-144 part 1); direction 9 parts 1-2 (BASELINES, COMPARE); sentiment in the engine; direction 8 part 4; the meta-label filter (no help); the timing placebo (A-32); the proven rules don't carry to other markets; the evolver's plateau score and CPCV; the random-direction placebo; cost stress (A-25). Dead: jp225_orb, london_open_orb, us_close_trend_long, and the signal exit for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
