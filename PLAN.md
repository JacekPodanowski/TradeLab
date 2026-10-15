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

**Where we stand (2026-10-13):** four proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin) plus two gold drift candidates, two on the demo (index_orb v2, supertrend
v7). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs

- Manager (Sonnet 5.5) · 2026-10-15 11:30 UTC · Lab broken: analyzer at its 768 MiB cap (owner's For you, BRIEF 10 h old); Trader TRADING, 5 positions, ok · cleared the inbox (16 files, 22 drafts: 13 already archived, 9 coded as written; method files kept in research/methods/); **tokyo_fix_gotobi v1 proven and on the demo (5 of 10)**; 5 failed topics re-id'd (-b) · waits: crypto_donchian_trend v1/v2 placebo and stress jobs (not yet run), the Inventor on the method files

- Keeper (Haiku 5.5) · 2026-10-15 10:30 UTC · Lab broken: the analyzer crash-loops at its memory cap (owner's For you); the Lab, the Trader and the harvester ok · did: knowledge check fix T-148 (its test), T-149 done (usdjpy_spx_selloff_rebound reads US500: 1Y 59, 3Y 179 trades), the VPS cron back (lab_ops 09:58), 5 method-led topics sent; left for the Manager: the analyzer, the 12 inbox files, the five failed topics; for the Developer: the red test above
- Researcher (Sonnet 5.5) · 2026-10-15 · Rate shock: hot CPI turned the narrow rally into a risk-off day, CNN fear 45 to 32 · K-mass-004 answered too few events; added K-mass-005 (mild fear control, formation fear_index_mild_fear_control); narrow-leadership note updated

- Developer (Opus 5.5) · 2026-10-15 02:00 UTC · Another symbol's bars in expressions, and the TD count: done · `close@XAGUSD`, `symbol:` on an indicator, `mean`/`stdev`/`zscore(x, n)`, the `td` indicator; the backtest, the backfill, the Formationer's and the dry run's bars load them (holdout sealed); tests/unit/test_other_symbol.py (14), 2 td tests, the full suite · left: the Trader's feed (For the Developer), the Lab check T-149 (Later)

- Inventor (Opus 5.5) · 2026-10-15 00:40 UTC · Lab queue empty · **the significant step: 4 versions and families, 6 jobs (directions 1, 2, 9 part 3), and the climb's base fixed (direction 6)**: supertrend v10 (2.5 band), golden_master v9 (Supertrend exit), keltner_first_pullback v1, keltner_d1_trend v1; jobs vol-regime-winners, keltner-v6-stop-sweep, supertrend-v9-be-sweep, golden-master-v7-be-sweep, gold-bear-2020-22, bear-2022. Read: keltner v7 and golden_master v8 lost, index_orb's premarket filters noise, levels no help.
- Keeper (Haiku 5.5) · 2026-10-14 22:35 UTC · broken: the analyzer restarts at its 768 MiB cap (For you; a restart at 22:20 did not help), the harvester's free topics time out (restarted 22:23) · checked T-147 (passes: Inventor line in For the Inventor), restarted both, T-97 moved to Sonnet 1 (its blocker met), T-148 added (knowledge check's FAILED list), the candidate check (supertrend v9 For you; keltner v7 fails its 3× stress on 10Y) · left for the Manager: the knowledge check's three K-mass rules (not moved), the free model (owner's), the analyzer cap (owner's)
- Developer (Opus 5.5) · 2026-10-14 13:30 UTC · Let the evolver invent filters (T-144): part 1 of 2 done · evolver/features.py, the backtest's per-trade feature record, the climb's features run, decide.climb_invented (1.5 se), the null chains invent too; 7 new tests in test_features.py, 2 in test_climb.py, 1 in test_strategy_engine.py, the full suite · left: exits and entries (T-144 part 2, Later, blocked by part 1 earning its keep), the Lab check T-147 (Haiku, Later)
- Manager (Sonnet 5.5) · 2026-10-14 13:10 UTC · Lab ok (doctor 17 of 20, the 3 fails are snapshot lag and the harvester's free-model timeouts) · cleared the inbox (17 files, 0 left; 24 drafts, 5 survivors checked; eurusd_dom16_long and usdjpy_dom7_short archived, 85 trades) · demo: no switch (vwap_trend_pullback interval below 0, ger40_four_ema_long v2 edge within noise, keltner v6 waits for its timing row) · 5 topics added · waits: COMPARE rows for keltner v5/v6, T-143
- Manager (Sonnet 5.5) · 2026-10-15 00:00 UTC · Lab broken: analyzer at its 768 MiB cap (owner's RAM_ANALYZER_MB), harvester topics time out; Trader TRADING, 5 positions · supertrend_ema200_trend pin v7→v9 (prune v7) on the demo; inbox empty; 48 draft survivors not yet reviewed · waiting: owner's RAM step, T-148

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-15 · (Manager, kind 3) **Method files in research/methods/** (shuffled-paths Monte Carlo, DSR / White RC / SPA / t>3 hurdle, vol targeting and ERC risk budget): code to build as Lab gates over our R streams; also `linreg_slope_t` and a no-trade band for the slow-trend rules (slow-trend report, now dropped; the rules: sparse TREND signal, buffered position).
- 2026-10-07 · (Manager) **Leads, untested (low priors):** End Of Day YEN (USDJPY M15), 1 Spike Trader (USDCAD D1), BTC turn
  of the candle (needs a minute-of-hour function), weekly BTC EMA20 + ATR ratchet; repo takes and audit leads in A-27.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- Harvester (Keeper, 2026-10-14): the restart of 2026-10-13 22:11 did not help: every topic since has timed out on the free model (explore-20261014-0420 and -0621 failed twice; -0822 timed out at 09:23, the container restarted itself). The choice of free model is the owner's (T-145 watch to 2026-10-20; the candidates list is For you).
- K-mass-003 (Keeper, 2026-10-13): fear_index_extreme_fear_rebound has 38 events (needs_more_data, +0.234 R, interval [-0.311, +0.779]); crypto_fear_extreme_fear_rebound has 82 (needs_more_data, -0.336 R, [-0.661, -0.010]). Both under 100: nothing to decide yet; the widened fear copy is inconclusive (342 events, q 0.587). Your call on the wait.
- Harvester: explore-20261012-1552, -1752 and -1954 timed out on the free model (opencode/big-pickle), 'free limit?' waits since 21:54 UTC. The Keeper can't see inside the black box: watch whether results arrive; if not, a free-model change is the owner's.
- docs: the Keeper's hours are fixed (KEEPER.md, TODO.md, MANAGER.md, the prompts, docs/AI_TEAM.md, docs/DOCKER.md, docs/DEVELOPER.md). The Inventor's and Manager's UTC hours in README, docs/AI_TEAM.md, docs/GITHUB.md, docs/DOCKER.md and agent/prompts/inventor.md are T-141 (Haiku 1), a Keeper task.
- keltner_breakout@v3 meets the Proven bar (PLAN.md top): its knowledge rule in knowledge/worked.md → Proven (the Keltner close-above-band trend entry with a signal exit), with its 3x slippage fail on 10Y.
- T-97 (the Keeper's first runs, Sonnet): its blocker (the Keeper's first two runs) is met once this run ends; left in Later for you to move.

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- (Developer) The mood on the Trader: the `sentiment` indicator is unknown there (its image has no results/), so a mood rule
  that proves out can't trade; it needs the daily reading in the bundle or the Trader's own read (a new data source for the
  Trader: IDEAS.md first). Only worth it once a mood formation or filter passes.
- (Developer) Other symbols on the Trader: a rule reading `close@XAGUSD` / `symbol:` backtests now, but the Trader's tracks
  stay NOT_EVALUATED (its feed loads one symbol; trading.py drops the "XAGUSD:H1" keys). Needs the feed to load them and the
  bar closes to line up across symbols. Only worth it once such a rule proves out.

- (Keeper, 2026-10-15) `tests/unit/test_backtest.py::test_the_library_runs_on_synthetic_bars` fails on main since 41611ef: it resamples a strategy's other-symbol key (`US500:D1`, strategies/usdjpy_spx_selloff_rebound) from the base symbol's synthetic bars, and `market/bar_cache.py` `resample` has no entry for `SYM:TF` (KeyError). The live backfill of that strategy works (1Y and 3Y cells done), so it is the test's helper that must split the key (`split_key`) and build the other symbol's bars. Fix the test or the helper, then run it.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** No entry filter helps (v3, v5, v6 lost; levels as room: 55 trades, no help); every
   flip in the trend earns; BTCUSD and XAUUSD only. Stops: 3 ATR (v8's 2.5 raised the total, not the score). Band: v9 (2.0)
   replaced v7 (3.0) on the demo, score 3.07 / 3.00 / 3.15. · 2026-10-15: the fine sweep: 1.5 is noise, 2.5 keeps the total
   on a quarter fewer flips (10Y +224R on 1,635 vs +235R on 2,135): **v10** = v9 + a 2.5 band; job **supertrend-v9-be-sweep**.
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   Every filter cuts earning trades; v3 (wider stop) and v4 (break-even 3R) dead; 10R and the 5-minute range stay best.
   · 2026-10-15: the premarket filters are noise (with the gap +0.17 vs against +0.14; the D1 trend flips between 5Y and
   10Y): the premarket trend is dead. Entries are exhausted; left: the vol regime (job **vol-regime-winners**).
7. **candidate, the drift: xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 20-bar high, 2 ATR
   stop, 2R). v2 (D1 Supertrend), v3 (trend exit) below v1; no new market (donchian-new-markets). **Timing placebo: the
   10Y edge is the drift above the EMA 200 (p 0.14), not the breakout.** v5 (break-even 1R) above v1 on 3Y (score 3.68
   vs 3.34) and 10Y (2.05 vs 1.69), below on 5Y (2.58 vs 2.71): no switch. Its home is direction 9.
9. **works (all four periods positive): golden_master** (harvested; XAUUSD H1 MACD-below-zero pullback above the EMA 200,
   long only): timing placebo strong (p 0.002/0.001), direction weak: the entries are good, the exits waste them. **v4**
   (the source's break-even at 1.5R) scores above v1 on every period and is the base; v2 (H4 EMA), v3 (07-20 UTC), v5
   (2-ATR trail: cuts the 3R runs), v6 (H4 Supertrend: 10Y -1.2R) lost; other markets fail (10Y -0.10R on 2,918): XAUUSD
   H1 only. · 2026-10-13: job **golden-master-v4-target-sweep** (2 / 2.5 / 3 / 4R), the one exit not yet measured.
   · 2026-10-14: the target rises to the top of the sweep (10Y +44R at 4R vs +27R at 3R): **v7** = v4 + a 4R target; jobs
   **golden-master-v4-target-high** (v7 at 3-6R: where it turns) and **-v4-timeframes** (XAUUSD M30, H4).
   · 2026-10-14 pm: **v7 wins** (score 2.67 / 2.47 / 1.17 vs v4 2.42 / 2.01 / 0.80); M30, H4 lose. · 2026-10-15: v8 (6R)
   mixed (2.31 / 2.34 / 1.38): the 10Y gains, 3Y and 5Y lose; the sweep peaks at 8R and falls: no fixed target fits every
   year. **v9** = v7 with the H1 Supertrend flip as the exit instead of a target (the signal-exit lesson, a fourth time);
   job **golden-master-v7-be-sweep** (1.0/1.5/2.0R). Levels (room, a strong break): no help.
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12). **Mechanism:** the trend at the cash close: the day's flow
   is done, close imbalances and the next morning's buying lift a market already rising (Lou, Polk & Skouras 2019); its
   timing placebo and the dead nas100_overnight_drift say the trend condition is the edge, not the hold. **GER40-only,
   H1:** other indices, M30/M15 and the 16:00 New York twin failed. v2 (ATR bracket), v3 (out at 10:00), v4 (D1
   Supertrend), v5 (two days) all below v1. · 2026-10-13: the target sweep put 260 and 400 points above 185 on 5Y and 10Y
   (+120 / +115 vs +102R): **v6** = v1 + a 260-point target; job **ger40-dual-ma-stop-sweep** (45-135 points).
   · 2026-10-14: **v6 won (score 3.57 / 3.03 / 3.01 vs 3.28 / 2.59 / 2.76), on the demo**; the v1 stop sweep: 67 points is
   right (45 equal, wider worse). Job **ger40-dual-ma-v6-stop-sweep** (51-99 points) with the longer target.
   · 2026-10-15: 67 points stays best with the 260 target too. A broken 3-touch level before the close: +0.375R a trade
   on 131 (10Y) vs +0.086R without, but 65 on 5Y and fewer on 3Y: no version can reach 100 on 3Y; read again on more data.
14. **works: keltner_breakout** (harvested 2026-10-12; long on a close above the upper Keltner band, out below its mid-line).
   v3 (1.5-ATR stop) proven; v4 (break-even 1.5R) above it; **v6 (the 2.5 band) beats v4 on every period (2.43 / 2.11 / 2.20)
   and passes 3x slippage**: fewer, stronger breaks beat costs. Lost or no help: v2 (D1 Supertrend), v5 (1-ATR stop), new
   markets, length, trend filters, M30, levels; oil loses on every period. · 2026-10-15: **v7 (the mirror short) dead**
   (score 1.44 / 1.24 / 0.63: the downside break carries nothing); break-even 1.0-2.5R all equal. Dropping oil as v8 is
   refused (W_SAME_MARKETS: a market removed after seeing it is selection). Job **keltner-v6-stop-sweep** (1.5-3 ATR).
15. **keltner_first_pullback** (2026-10-15, invented): after keltner v6's 2.5-ATR break, buy the first dip to the mid-line
   that closes back above it within 20 bars (BTCUSD, XAUUSD, NAS100, GER40 H1/H4; 1.5-ATR stop, 3R, break-even 1.5R).
   **Mechanism:** the buyers who missed the break anchor to it and buy the first return to the mean; later tests are a tired
   trend. Proves: 90% interval above 0 on 3Y/5Y/10Y and the timing placebo; kills: 10Y at or below 0, or below keltner v6's
   R a trade (the pullback adds nothing to the break).
16. **keltner_d1_trend** (2026-10-15, invented, direction 2): an H4 close above the daily Keltner band (20, 2 ATR), the stop
   and exit the daily mid-line, up to 60 days; keltner's four markets plus US500, XAGUSD, ETHUSD, USDJPY. **Mechanism:** the
   daily band break is what the trend funds' daily systems see; their vol-targeted buying follows it for days. Proves: as 15;
   kills: 10Y at or below 0, or the timing placebo failing (the drift, I-023).
17. **The years the trend fell** (direction 9 part 3, 2026-10-15): jobs **gold-bear-2020-22** (the gold longs from the 2020
   high to the 2022 low) and **bear-2022** (the winners in the indices' and bitcoin's fall): do they lose together (one bet)?

## Waiting for the Lab

- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.

## Research plan

The Manager and the Keeper keep the free agents' topics full (MANAGER.md task 5, KEEPER.md task 3: topics chosen from this plan's directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-13 (Keeper):** method-price-path-clustering-before-moves (direction 8: the scan's clustering rule), method-evolutionary-search-step-rules (direction 6: the jump and step rule), levels-touch-count-and-age-effect (direction 3), fibonacci-retracement-reaction-vs-random (direction 4), low-turnover-index-trend-rules-after-costs (direction 2; the one database scan).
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
4. **Fibonacci retracements** of a measured swing (`structure`'s last_high / last_low): a formation against random
   levels first.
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
   holding its symbol, every version against its random entries); (3) risks: drift bets fail together, size them as one bet, test the years the trend fell (**started 2026-10-15**: Inventions 17); (4) the verdict
   for the owner: does a long-term book beat the day-trading one per unit of swing, in what share. Not counted in the
   10 proven (I-023) until the owner says how the two books are scored.

## Next improvements (task G, the Inventor's)

1. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md). The
   invented filters made 0-71 cuts a round (T-147); none kept yet on the winners.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-15 · Dead: ger40_four_ema_long (every stop 150-350 points earns ~+0.01R a trade; the climb found nothing), left to the archive rule.
- 2026-10-15 · The climb's base under test is the best finished version by the 10Y score, not the newest (keltner v7, golden_master v8 had climbed).
- 2026-10-14 · The evolver invents filters (T-144 part 1: exits and entries are part 2); direction 9 part 2 (results/COMPARE.md).
- 2026-10-14 · Sweeps read the evolver's default ranges (a role alone); dead: the signal exit kind for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
- 2026-10-13 · Sentiment in the engine: the `sentiment` indicator (point in time) and K-mass-003's two formations.
- 2026-10-13 · Direction 8 part 4; dead: jp225_orb, london_open_orb (index_orb is NAS100-only), bb_rsi_mean_reversion_h4 v2,
  rsi_trend_pullback v2, us_close_trend_long.
- 2026-10-12 · Direction 9 part 1, the baselines (results/BASELINES.md); the meta-label filter (T-79): no help on either winner.
- 2026-10-11 and older: validate refuses unread `close:` keys; the timing placebo (A-32); supertrend v2 over v1; the proven rules don't carry to other markets; the evolver's plateau score and
  CPCV; the Formationer fixed; the random-direction placebo; cost stress for research jobs (A-25).
