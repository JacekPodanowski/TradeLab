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

**Where we stand (2026-10-16):** **golden_master v10 is a drift candidate, not proven**: on one unit its timing p is 0.046 (5Y) but 0.085 (10Y), so its 10-year edge is the uptrend its filters allow, not the MACD trigger (the level-stop placebo had flattered it, p 0.001); five proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin,
tokyo_fix_gotobi: thin; only tokyo beats luck across the library, results/COMPARE.md) plus two gold drift candidates; the gold longs are one bet (they all lost in 2020-22). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs
- Researcher (Sonnet 5.5) · 2026-10-17 06:00 UTC · broad risk-off, index 18 (extreme fear, first close under 25 since the engine reads it); K-mass-006 answered inconclusive (576 events, excess -0.01 R), K-mass-007 (the streak) added, not testable yet
- Manager (Sonnet 5.5) · 2026-10-16 23:20 UTC · Lab ok · keltner_breakout v6 on the demo (v8 archived: same as v6); T-132 review of 74 families (3 differ from the pin, For you); waits for the Lab's verdicts on supertrend v12 / keltner_d1 v3.
- Inventor (Opus 5.5) · 2026-10-17 00:40 UTC · Lab queue empty · **the significant step: the 12-month gate becomes a library check (directions 1, 9 part 3)**: every candidate's auto-regime job now asks `d1_mom12_with` (research/candidates.py), knowledge rule K-trends-009; 8 tests: keltner_breakout v9 (+ the gate: its removed breaks lose -0.031, 10Y) and v10 (v9's gated mirror short), keltner_d1_trend v4 and crypto_donchian_trend v4 (gated mirror shorts), jobs trend-mom12-rescue-a/b (11 families with me marked `# iterating`), trend-mom-gate-length, keltner-gate-new-markets. Read: supertrend v12 no switch (5Y lower), keltner_d1 v3 no switch, the SGE auctions and the crypto Monday dead, tokyo's days all pay but the 10th.
- Inventor (Opus 5.5) · 2026-10-16 11:40 UTC · Lab queue empty · **the significant step: 8 tests (directions 1, 2, 9 part 3) and two job-tool fixes**: supertrend v12 (the 12-month gate: the flips against it earn +0.013 over 10Y), keltner_d1_trend v3 (the same gate); jobs trend-mom12-gate (keltner v6, index_orb, crypto_donchian, keltner_d1), tokyo-fix-each-day, supertrend-gate-new-markets; formations sge_am/pm_auction_unwind (gold after the Shanghai benchmark auctions, tokyo's mechanism), crypto_weekend_monday_continuation (btc_weekend_monday_fade's never-tested inverse); a sweep's or filter's answer shows each row's swing score; a fixed-time entry's timing test says "not measurable" (tokyo's p 1.000 was its twin being itself). Read: golden_master v10 the drift (10Y timing p 0.085), keltner_d1_trend's trigger real (p 0.002/0.003), tokyo v5 above v1 on all three scores, ger40 v7 no switch, fx_carry_calm dead.
- Manager (Sonnet 5.5) · 2026-10-16 11:40 UTC · Lab ok (doctor's Trader/cron fails are stale snapshots: ops trader_status shows connected, 1 position) · cleared 12 inbox files (7 explore reports, their drafts already tested or archived by the Lab; 5 VIX/indicator reports moved to research/owner/ for T-153); ger40 v7 and tokyo v5 not pinned (swing rule); waits for the Lab's verdicts on pgo_breakout_f and the new imports
- Developer (Opus 5.5) · 2026-10-17 02:40 UTC · Simulate limit entries in the backtester (T-158, the Execution Lab part 2): done · a limit at the signal ask/bid improved by k ticks, filled only on a trade-through at its price (never better on a gap), the wait ending in a market order or MISSED; the Trader refuses it until T-160 · tests: test_backtest_passive.py (22), scripts/test_changed.py, the full suite · left: T-159 (the execution job) now in Opus 1, no Lab check needed (no file uses it yet) · AI team: T-172 (`tradelab todo check`: TODO.md carried a duplicated block for a day, fixed in this run)
- Developer (Opus 5.5) · 2026-10-16 11:20 UTC · Measure what each trade really costs on the demo (T-157, the Execution Lab part 1): done · analyzer/costs.py in the nightly run → results/COSTS.md, results/data/costs_measured.csv (every demo fill per symbol x order type x local hour against the model, the median's 90% interval, a config/costs.yaml proposal only on ≥ 30 fills outside the model); job index-orb-v2-measured-slippage (index_orb@v2, keltner v3 NAS100 at the measured 4.5 points) · tests: test_costs_measured.py (12), test_analyzer.py, scripts/test_changed.py (282) · left: Haiku check T-166; part 2 (T-158, limit entries in the backtester) now in Opus 2 · AI team: T-156 (the Lab's nightly test run) still waits

## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- (Inventor 2026-10-16) tokyo_fix_gotobi v5's pin: its timing p 1.000 is a tool artefact (a 09:55 entry's anytime twin is itself; answers now say "not measurable"), and a lower R a trade is the wider 30-pip unit, not a worse trade (more pips a trade: 3.9 vs 3.6). By the swing score it is higher on 3Y, 5Y and 10Y (3.63 / 4.60 / 3.79 vs 3.33 / 4.41 / 3.35): judge it again by the switch's own reason.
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
- (Researcher) A mood-history statistic (K-mass-007): from results/data/sentiment.csv, how long the index stays under 40 after a close under 25 (and how fast it returns above 50), against random days; a short CLI/report is enough. Would show whether a mood strategy should buy the first extreme-fear close or wait for the index to recover.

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
   · 2026-10-16 11:40: **the 12-month gate cuts the right trades**: with it 3Y +0.247 / 5Y +0.170 / 10Y +0.182 (468 / 672 / 1,114), against
   it +0.077 / +0.085 / +0.013; the SMA 200 gate's removed side earns more on 3Y/5Y (no). **v12** = v9 + the gate; job
   **supertrend-gate-new-markets** (ether, silver, indices, USDJPY, with and without it).
   · 2026-10-17: **v12 3.24 / 2.85 / 3.36 vs v9 3.07 / 3.00 / 3.15**: higher on 3Y and 10Y (10Y +0.18 ±0.09 on 1,114), lower on 5Y (the
   flips it cut earned +0.085 there): no switch. New markets lose with the gate too (10Y -0.029 on 3,766): dead.
2. **works: index_orb.** v2 (skips opening bars under 0.08 daily ATR) trades; cost-fragile (break-even ~2-3 points).
   Every filter cuts earning trades; v3 (wider stop) and v4 (break-even 3R) dead; 10R and the 5-minute range stay best.
   · 2026-10-17: at the demo's measured 4.5 points of slippage it loses (10Y -0.148 on 1,676): the Execution Lab (direction 10)
   decides whether it can trade; its trades against the 12-month return earn more (+0.25 vs +0.10): not a filter.
   · 2026-10-15: the premarket filters are noise (with the gap +0.17 vs against +0.14; the D1 trend flips between 5Y and
   10Y): the premarket trend is dead. Entries are exhausted; left: the vol regime (job **vol-regime-winners**).
7. **candidate, the drift: xauusd_h4_donchian** (harvested; long gold above the EMA 200 on an H4 20-bar high, 2 ATR
   stop, 2R). v2, v3, v5 no switch; no new market. **v6** (+ the 12-month gate) 3.34 / 3.07 / 2.00 vs v1 3.34 / 2.71 / 1.69, and
   **xauusd_h4_breakout_ema v2** the same (2.76 / 2.73 / 1.91 vs 2.76 / 2.50 / 1.32): 10Y intervals above 0, but timing p 0.062 / 0.082:
   **still the drift** (direction 9). 2026-10-16: expanding vol on 10 markets dead (see Done).
9. **candidate, the drift: golden_master** (harvested; XAUUSD H1 MACD-below-zero pullback above the EMA 200, long only). v7
   (break-even 1.5R, 4R) 2.67 / 2.47 / 1.17; lost: v2, v3, v5, v6, v8, v9, other markets, M30, H4, levels, break-evens. **v10** (+ the
   D1 SMA 200 gate) 3Y +0.43 ±0.27 on 141, 5Y +0.36 ±0.23, 10Y +0.18 ±0.17 on 311, score 2.54 / 2.50 / 1.68 (no switch).
   · 2026-10-16 11:40: timing on one unit p 0.046 (5Y) / **0.085 (10Y)**: the drift, not proven; new markets lose (10Y -0.138 on 1,580).
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
   · 2026-10-17: **v4** = v2 + a mirror short only in a falling year (365-day return): the bear markets add trades toward 100.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12; the trend at the cash close, Lou, Polk & Skouras 2019).
   GER40 H1 only; v2-v5 below v1; **v6 (260-point target) on the demo**, 3.57 / 3.03 / 3.01; 67 points the best stop. A broken
   3-touch level before the close +0.375R on 131 (10Y) but 65 on 5Y: read again later. Calm cuts remove earning trades (+0.09).
   · 2026-10-16 11:40: **v7 (+ the 12-month gate) 3.57 / 3.35 / 2.84**: better on 5Y (2022), worse on 10Y: the cut trades still earn
   (+0.073). No switch (the Manager kept v6).
14. **works: keltner_breakout** (harvested; long on a close above the upper Keltner band, out below its mid-line). v3 proven;
   **v6 (the 2.5 band) beats v4 on every period (2.43 / 2.11 / 2.20) and passes 3x slippage**: fewer, stronger breaks beat
   costs. Lost or no help: v2, v5 (1-ATR stop), v7 (the mirror short), new markets, length, trend filters, M30, levels,
   break-even 1.0-2.5R, stops 2-3 ATR, the vol regime; oil loses on every period (dropping it is selection: refused).
   · 2026-10-15: loses in gold's 2020-22 fall (-36R) and in 2022 (-22R).
   · 2026-10-17: **the 12-month gate cuts its losers**: with it 3.13 / 2.68 / 2.98 (10Y +0.122 on 2,205), against it -0.031 (884):
   **v9** = v6 + the gate; **v10** = v9 + its gated mirror short (v7's short was ungated); jobs keltner-gate-new-markets, trend-mom-gate-length.
16. **keltner_d1_trend** (2026-10-15, invented, direction 2): an H4 close above the daily Keltner band (20, 2 ATR), stop and
   exit the daily mid-line, up to 60 days; 8 markets. **Mechanism:** the trend funds' daily systems see the band break and buy
   for days. **promising**: 3Y +0.29 ±0.25 (131), 5Y +0.28 ±0.20, 10Y +0.12 ±0.13 (377); the indices lose. v2 (1.5 band) below v1.
   · 2026-10-16 11:40: **the trigger is real** (timing on one unit p 0.002 / 0.003). **v3** = v1 + the 12-month gate. The band sweep (2026-10-15) already
   answered: 2.5 / 3.0 earn more a trade but fall under 100 trades on 3Y (81 / 58): no version.
   · 2026-10-17: v3 2.02 / 2.03 / 1.46 vs v1 1.91 / 2.26 / 1.42: lower on 5Y (the cut breaks earned +0.24 on 38), no switch. **v4** = v3 + its
   mirror short, gated (the trend books are two-sided; more trades).
18. **works: tokyo_fix_gotobi** (proven 2026-10-15). Dead: v2 (the Friday rollback), v4 (40 min: the unwind is done by 25);
   v3 (the 30th) mixed; long into the fix archived. The stop sweep: the edge at equal swing rises 10 → 30 pips, flat 30-60.
   · 2026-10-16 11:40: **v5 (30 pips) above v1 on every score (3.63 / 4.60 / 3.79 vs 3.33 / 4.41 / 3.35)**, placebo and 3x stress pass,
   not pinned by the Manager (timing p 1.000, lower R a trade; For the Manager); its timing p 1.000 was the tool (a 09:55 entry's twin is itself: now
   "not measurable"). · 2026-10-17: job tokyo-fix-each-day: every day pays but the 10th (10Y -0.014 on 255); the 20th is the
   strongest (+0.129); no version: dropping a day is picking one of six, and without the 10th the score falls on 3Y and 5Y.
26. **The 12-month gate as a law of our trend rules** (2026-10-17, K-trends-009; directions 1, 9 part 3; was 17: the years the trend fell): entries against the year's
   return earn ~0 (keltner v6, supertrend v9, the gold breakouts); index_orb is the exception (against the year +0.25 vs +0.10, 10Y).
   Tests: trend-mom-gate-length (3/6/12 months), trend-mom12-rescue-a/b (11 families that lost over 10Y, `# iterating` until they
   answer: a + side above 0 on 5Y and 10Y → a gated version, else the archive), every new candidate's auto-regime job.

## Waiting for the Lab

- (Inventor 2026-10-17 00:40) keltner_breakout v9, v10, keltner_d1_trend v4, crypto_donchian_trend v4 backfills; jobs
  trend-mom12-rescue-a, trend-mom12-rescue-b, trend-mom-gate-length, keltner-gate-new-markets.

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
   demo slippage is ~10x the model, job index-orb-v2-measured-slippage), (2) limit entries in the backtester (T-158 **done 2026-10-17**: `order: {type: limit, offset_ticks, wait_bars, then}`, a trade-through fills), (3, 5) the execution job and results/EXECUTION.md (T-159), (4) the Trader (T-160).

## Next improvements (task G, the Inventor's)

1. **The climb's first chains** (direction 6): do the MFE hints point where the steps went? (results/EVOLUTIONS.md). The
   invented filters made 0-71 cuts a round (T-147); none kept yet on the winners.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-17 · Dead: sge_am/pm_auction_unwind (gold rises after the Shanghai auctions, +0.06R excess q 0.002, but -0.22R after M5 costs),
  crypto_weekend_monday_continuation (-0.06R after costs, its wide copy rejected), supertrend on new markets with the gate.
- 2026-10-16 · Tools: job answers show each row's swing score; a fixed-time entry's timing test reads "not measurable"; the timing placebo
  measures a level stop on its median 1R; the Reality Check bootstraps sweep variants; a sweep refuses holds past max_hold; filter jobs
  on new markets. Dead: fx_carry_calm, golden_master on new markets, the gold breakouts' expanding vol, tokyo v2 and v4, keltner_d1 v2,
  usd_month_end_hedge_flow, tokyo_fix_runup_long, Fibonacci (direction 4 closed), pension_rebalance_month_end, silver_lags_gold, supertrend v11.
- 2026-10-15 and older: the Lab writes an auto-regime job per family; the climb's base is the best finished version by the 10Y score; the evolver invents filters (T-144 part 1); direction 9 parts 1-2 (BASELINES, COMPARE); sentiment in the engine; direction 8 part 4; the meta-label filter (no help); the timing placebo (A-32); the proven rules don't carry to other markets; the evolver's plateau score and CPCV; the random-direction placebo; cost stress (A-25). Dead: keltner_first_pullback, golden_master v9, ger40_four_ema_long, jp225_orb, london_open_orb, us_close_trend_long, and the signal exit for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
