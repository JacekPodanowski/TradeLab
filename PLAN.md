# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Manager writes only its Last runs line, Waiting for the Lab, the
Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Manager; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines** (owner, 2026-10-07): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 4 of 10 (2026-10-13: keltner_breakout v3 joins; 2026-10-12: ger40_h1_dual_ma_long_trend; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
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
- **xauusd_h4_donchian@v1** and **xauusd_h4_breakout_ema@v1** (one MQL5 rule twice: long gold on an H4 close above the
  20-bar high, above the EMA 200, 2R): above 0 in every period, but **candidates: the drift** (I-023): the timing placebo
  (10Y p 0.14 / 0.29) says the drift above the EMA 200 earns, not the breakout. Their home is direction 9.

**Where we stand (2026-10-13):** four proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin) plus two gold drift candidates, two on the demo (index_orb v2, supertrend
v7). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs

- Keeper (Haiku 5.5) · 2026-10-14 22:35 UTC · broken: the analyzer restarts at its 768 MiB cap (For you; a restart at 22:20 did not help), the harvester's free topics time out (restarted 22:23) · checked T-147 (passes: Inventor line in For the Inventor), restarted both, T-97 moved to Sonnet 1 (its blocker met), T-148 added (knowledge check's FAILED list), the candidate check (supertrend v9 For you; keltner v7 fails its 3× stress on 10Y) · left for the Manager: the knowledge check's three K-mass rules (not moved), the free model (owner's), the analyzer cap (owner's)
- Developer (Opus 5.5) · 2026-10-14 13:30 UTC · Let the evolver invent filters (T-144): part 1 of 2 done · evolver/features.py, the backtest's per-trade feature record, the climb's features run, decide.climb_invented (1.5 se), the null chains invent too; 7 new tests in test_features.py, 2 in test_climb.py, 1 in test_strategy_engine.py, the full suite · left: exits and entries (T-144 part 2, Later, blocked by part 1 earning its keep), the Lab check T-147 (Haiku, Later)
- Inventor (Opus 5.5) · 2026-10-14 12:40 UTC · Lab queue empty · **the significant step: 3 versions and 7 jobs (directions 1, 3)**: golden_master v8 (6R), supertrend v9 (2.0 band), keltner v7 (the mirror short); jobs: golden_master 6-12R, supertrend band 1.5-2.5, keltner break-even, index_orb premarket filters, levels as room / strong-break filters on the four winners, the ger40 v6 stop sweep re-sent. Read: keltner v6 and golden_master v7 won (v6 passes 3x slippage), supertrend v8 lost.
- Manager (Sonnet 5.5) · 2026-10-14 13:10 UTC · Lab ok (doctor 17 of 20, the 3 fails are snapshot lag and the harvester's free-model timeouts) · cleared the inbox (17 files, 0 left; 24 drafts, 5 survivors checked; eurusd_dom16_long and usdjpy_dom7_short archived, 85 trades) · demo: no switch (vwap_trend_pullback interval below 0, ger40_four_ema_long v2 edge within noise, keltner v6 waits for its timing row) · 5 topics added · waits: COMPARE rows for keltner v5/v6, T-143
- Manager (Sonnet 5.5) · 2026-10-15 00:00 UTC · Lab broken: analyzer at its 768 MiB cap (owner's RAM_ANALYZER_MB), harvester topics time out; Trader TRADING, 5 positions · supertrend_ema200_trend pin v7→v9 (prune v7) on the demo; inbox empty; 48 draft survivors not yet reviewed · waiting: owner's RAM step, T-148
- Keeper (Haiku 5.5) · 2026-10-14 10:10 UTC · Lab ok (doctor 17 of 20 pass; the Trader TRADING, 0 positions, bundle the same, VPS checkout clean at 10:01; the three fails: the cron and Trader lines are snapshot lag, the harvester times out) · T-146 done (comparison page on main); the candidates list (For you); Lab digest in the journal; 2 lines for the Manager · left: the cron check (PC only, Haiku 1), T-145 watch (to 2026-10-20), T-133 (blocked)
- Researcher (Opus 5.5) · 2026-10-14 06:00 · inflation squeeze held, CNN mood 45 (fear), narrow rally (breadth 6) · K-mass-002 contradicted (failed.md), K-mass-001/003 inconclusive (crypto fear went the wrong way), K-mass-004 added: two greed-side tests (crypto_extreme_greed_pullback, fear_index_extreme_greed_pullback)

## For the Inventor

- Keeper (2026-10-14, T-147): the first chains with invented filters are in results/EVOLUTIONS.md: 49 round rows with `invented:` since the deploy, 0 to 71 cuts made a round (e.g. `body <= -0.419, range20 <= 0.254, trend_h4 <= 1.35; 43 cuts made`); no evolver error in results/ERRORS.md. Which of them were kept is in those rows.
Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

- 2026-10-10 · (Manager) **Code to build (kind 3):** (a) a second-symbol series in expressions (gold/silver ratio z-score came up in 8 inbox files, pairs trading, lead-lag; no cross-symbol input exists); (b) TD Sequential: 7 drafts refused as a state, not a one-bar event: a `count` of consecutive closes vs close[4] indicator would let the formation fire once per setup.
- 2026-10-07 · (Manager) **Leads, untested (low priors):** End Of Day YEN (USDJPY M15), 1 Spike Trader (USDCAD D1), BTC turn
  of the candle (needs a minute-of-hour function), weekly BTC EMA20 + ATR ratchet; repo takes and audit leads in A-27.

## For the Manager

- Keeper (2026-10-14 22:35): `tradelab knowledge check` lists K-mass-001, K-mass-003 and K-mass-004 as FAILED, but their formations are `needs_more_data` (under 100 events; archived): I did not move them (undecided). T-148 fixes the tool; decide the three rules after it.
- Keeper (2026-10-14 22:35): the analyzer (the reports) is at its memory cap and restarting (For you: RAM_ANALYZER_MB); BRIEF.md is 10 h old. Nothing for you to decide before the owner's step.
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

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** v7 (v4's 3-ATR stop, break-even 2R) trades. v3, v5 (D1 Supertrend), v6 (EMA slope)
   lost: **no entry filter helps; every flip in the trend earns.** New markets fail twice: BTCUSD and XAUUSD only.
   · 2026-10-14: the sweep turns at 2.5 ATR (10Y +237R vs +223R at 3, +204R at 2): **v8** = v7 + a 2.5-ATR stop. Entry
   jobs (v7's lesson: the next gain is the entry): **supertrend-v7-mult-sweep** (band 2/3/4/5), **-len-sweep** (10/20).
   · 2026-10-14 pm: v8 lost on the score (10Y 2.65 vs v7 2.87: +14R for more swing); length 20 is noise (5Y up, 10Y down).
   The band sweep: 2.0 trades 2,135 flips for +234.9R (5Y +148R vs +106R): **v9** = v7 + a 2.0 band; job
   **supertrend-v9-mult-fine** (1.5/2.0/2.5) and **levels-room-supertrend** (2 ATR of room to the next level).
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   No filter can raise its total (every tested filter cut earning trades): change exits and stops. v3 (stop 0.1 ATR
   beyond the bar) dead: 10Y +238.1R vs +259.9R, the wider stop costs more than the sweeps. Next (one per version): a
   later, calmer entry; the premarket trend. · 2026-10-13: **v4** = v2 + break-even at 3R (a day that reverses from 3R
   gives back 4R; kill: lower score, the big days retest the open). · 2026-10-13: v4 dead: 10Y score 2.82 vs 2.81, 3Y
   1.21 vs 1.36 (the big days do retest the open). Left: the later entry, the premarket trend.
   · 2026-10-14: jobs **index-orb-v2-range-sweep** (5/15/30-minute range: the later entry; the 2026-10-10 range job never
   ran, `failed: missing`) and **index-orb-v2-target-sweep** (2/3/5/10R on 5Y/10Y; the old one was 1Y on old costs).
   · 2026-10-14 pm: 10R and the 5-minute range stay best (15 min: 5Y +194R but 10Y +139R vs +260R). Job
   **index-orb-v2-premarket-filters** (with the overnight gap, with the D1 EMA 20): the premarket trend.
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
   · 2026-10-14 pm: **v7 wins** (score 2.67 / 2.47 / 1.17 vs v4 2.42 / 2.01 / 0.80; direction and timing placebo strong); M30
   and H4 lose on 10Y. The 3-6R sweep still rises at 6R (10Y +58.7R): **v8** = v7 + a 6R target; job
   **golden-master-v8-target-top** (6-12R: a trend run, not a target, if it keeps rising).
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
   · 2026-10-14 pm: that job was refused at 00:20, before the default-range fix reached the Lab: re-sent.
13. **ger40_four_ema_long** (harvested, with the Inventor): v1 ran with a stop at the price 350 (`price: $sl_points`),
   +0.00R on 2,910: broken, not failed. · 2026-10-12: validate warns W_PRICE_CONSTANT, the intake refuses it; **v2** =
   the source's 350-point stop (kill: 10Y at or below 0). · 2026-10-13: v2 above 0 in every period but thin (10Y +0.008
   ±0.008 on 2,910, 3Y +0.026): the 350-point stop is far from where trades end; next: an ATR stop. · 2026-10-13: job
   **ger40-four-ema-stop-sweep** (150-350 points) first; a version on its answer.
14. **works: keltner_breakout** (harvested 2026-10-12; long on a close above the upper Keltner band, out below its mid-line):
   3Y +0.07 ±0.06 on 1,641, 10Y +0.03 ±0.03 on 4,926: many trades, a thin edge. · 2026-10-13: **v2** = v1 + the D1
   Supertrend agreeing, **v3** = v1 with a 1.5-ATR stop (supertrend v4's lesson: the signal exit keeps the winners).
   · 2026-10-13: v2 lower (10Y score 0.89); **v3 proven** (above: score 2.14 / 1.82 / 1.72 vs v1 1.84 / 1.46 / 1.33, both
   placebos p 0.001), but 3x slippage 10Y -0.005R: the lesson carried a third time. **v4** = v3 + break-even at 1.5R; jobs
   **keltner-v3-new-markets** (8), **-stop-sweep** (1-2 ATR), **-band-sweep** (1.5-3 ATR: fewer, stronger breakouts beat costs?).
   · 2026-10-14: v4 above v3 on every period (2.21 / 1.90 / 1.87) but fails 3x slippage on 10Y too; new markets fail (10Y
   -0.08R on 7,873): its five only. Stop sweep climbs to 1.0 ATR (10Y +412R vs +257R); band 2.5 keeps the total on 2/3 of
   the trades (+0.072R/tr vs +0.049). **v5** = v4 + 1-ATR stop, **v6** = v4 + 2.5-ATR band (the cost fix); jobs
   **keltner-v4-len-sweep** (10/20/50), **-trend-filters** (H4 Supertrend, EMA 200), **-m30** (M30 on its markets).
   · 2026-10-14 pm: **v6 (2.5 band) beats v4 on every period (2.43 / 2.11 / 2.20) and passes 3x slippage (10Y +56.5R)**: the
   cost fix worked; the Lab's switch rule decides. v5 (1-ATR stop) mixed (10Y up, 3Y/5Y down). Length, trend filters
   and M30: no help (the filtered-out trades earn too; oil loses everywhere). **v7** = v6 + the mirror short (does the
   downside break carry information?); jobs **keltner-v6-be-sweep** (1-2.5R), **levels-room-long-winners** (room to
   resistance, a broken 3-touch level: keltner v6, golden_master v7, ger40 v6).

## Waiting for the Lab

- The 9 new symbols' M1 history (US500, GER40, XAGUSD done; AUDUSD, USDCAD, ETHUSD, XRPUSD, SOLUSD, XMRUSD) →
  then the held backfill cells and the widened formations (`*_wide`) on every symbol, by themselves.

## Research plan

The Manager and the Keeper keep the free agents' topics full (MANAGER.md task 5, KEEPER.md task 3: topics chosen from this plan's directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-13 (Keeper):** method-price-path-clustering-before-moves (direction 8: the scan's clustering rule), method-evolutionary-search-step-rules (direction 6: the jump and step rule), levels-touch-count-and-age-effect (direction 3), fibonacci-retracement-reaction-vs-random (direction 4), low-turnover-index-trend-rules-after-costs (direction 2; the one database scan).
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
   holding its symbol, every version against its random entries); (3) risks: drift bets fail together, size them as one bet, test the years the trend fell; (4) the verdict
   for the owner: does a long-term book beat the day-trading one per unit of swing, in what share. Not counted in the
   10 proven (I-023) until the owner says how the two books are scored.

## Next improvements (task G, the Inventor's)

1. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md)

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-14 · The evolver invents filters (T-144 part 1; evolver/features.py, `climb.invent`): exits and entries are part 2.
- 2026-10-14 · Direction 9 part 2, the comparison page (results/COMPARE.md, research/compare.py).
- 2026-10-14 · Sweeps read the evolver's default ranges (a role alone); dead: the signal exit kind for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
- 2026-10-13 · Sentiment in the engine: the `sentiment` indicator (point in time) and K-mass-003's two formations.
- 2026-10-13 · Direction 8 part 4; dead: jp225_orb, london_open_orb (index_orb is NAS100-only), bb_rsi_mean_reversion_h4 v2,
  rsi_trend_pullback v2, us_close_trend_long.
- 2026-10-12 · Direction 9 part 1, the baselines (results/BASELINES.md); the meta-label filter (T-79): no help on either winner.
- 2026-10-11 and older: validate refuses unread `close:` keys; the timing placebo (A-32); supertrend v2 over v1; the proven rules don't carry to other markets; the evolver's plateau score and
  CPCV; the Formationer fixed; the random-direction placebo; cost stress for research jobs (A-25).
