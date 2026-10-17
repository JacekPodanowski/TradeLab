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
  on 5,209; direction and **timing placebo p 0.001 / 0.001**. v6 on the demo. **v9 (+ the 12-month gate, 2026-10-17) the strongest:**
  3Y +0.21 ±0.09 on 981, 5Y +0.15 ±0.08, 10Y +0.12 ±0.06 on 2,205; score 3.13 / 2.68 / 2.98 vs v6 2.43 / 2.11 / 2.20; placebo and timing
  p 0.001; 3x slippage 10Y +0.075 ±0.058 (passes). The Lab's switch decides v6 → v9.
- **tokyo_fix_gotobi@v1** (harvested; short USDJPY/EURJPY/GBPJPY at the 09:55 JST fix on gotobi days, 25 min hold, 20-pip stop; proven 2026-10-15): 3Y +0.26 ±0.09 on 162, 5Y +0.17 ±0.04 on 813, 10Y +0.08 ±0.02 on 1,629; direction placebo p 0.001 (flipped -0.29R); **thin:** 3x slippage 10Y +0.026 ±0.023; GBPJPY loses on 10Y. On the demo (worked.md K-fx-001).
- **xauusd_h4_donchian@v1** and **xauusd_h4_breakout_ema@v1** (one MQL5 rule twice: long gold on an H4 close above the
  20-bar high, above the EMA 200, 2R): above 0 in every period, but **candidates: the drift** (I-023): the timing placebo
  (10Y p 0.14 / 0.29) says the drift above the EMA 200 earns, not the breakout. Their home is direction 9.

**Where we stand (2026-10-16):** **golden_master v10 is a drift candidate, not proven**: on one unit its timing p is 0.046 (5Y) but 0.085 (10Y), so its 10-year edge is the uptrend its filters allow, not the MACD trigger (the level-stop placebo had flattered it, p 0.001); five proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin,
tokyo_fix_gotobi: thin; only tokyo beats luck across the library, results/COMPARE.md) plus two gold drift candidates; the gold longs are one bet (they all lost in 2020-22). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs
- Keeper (Haiku) · 2026-10-17 22:20 UTC · Lab ok except the harvester (free topics still time out: restarted 22:19 UTC, the free-model choice is the owner's) and the TWIN report (keltner v6 row missing, For the Manager) · nightly tests: the 3 reds pass on main now; T-171 and T-164 done; T-168 stopped (Opus task named); T-170 waits in Later for the Trader's update at 00:07 UTC; keltner v12 and supertrend v13 passed the candidate tests (For you, not switched); no new topics (the free model answers none: the 5 failed ones wait); the Lab digest in the journal; the TWIN and the 10 'looks broken' items left for the Manager
- Inventor (Opus 5.5) · 2026-10-17 12:50 UTC · Lab queue empty · **the significant step: the strength law (K-trends-011) becomes three versions and four jobs (directions 1, 9 part 3)**: keltner_breakout v11 (the gate at +25%) and v12 (+ the last month up), supertrend v13 (the gate at ±10%); jobs trend-mom12-volscaled, trend-mom12-strength-wide, trend-strong-new-markets-keltner/-supertrend; formation commodity_strong_year_band_fade (K-trends-012). Read: **the trend edge sits in strong years** (keltner v9 above +25%: 3.41 / 3.71 vs 2.68 / 2.98; supertrend v12 above 10%: 3.71 / 3.94 vs 2.85 / 3.36, the removed flips lose); the band stays 2.5; the dollar and mood gates, bear_year_breakdown_reversal and trend_consensus_flip dead.
- Keeper (Haiku 5.5) · 2026-10-17 10:20 UTC · Lab ok (doctor: 4 fails, all checked: the Trader trading, git clean, cron running; the nightly's 3 reds fixed on main; the harvester still timing out) · T-166 closed (NAS100 slippage job: index_orb@v2 10Y -0.148 on 1,676); the rest left for the Manager (digest in research/journal/2026-10-17.md; candidates' tests not checked)
- Researcher (Sonnet 5.5) · 2026-10-17 06:00 UTC · broad risk-off, index 18 (extreme fear, first close under 25 since the engine reads it); K-mass-006 answered inconclusive (576 events, excess -0.01 R), K-mass-007 (the streak) added, not testable yet
- Inventor (Opus 5.5) · 2026-10-17 06:40 UTC · Lab queue empty · **the significant step: the gate law's short side becomes a strategy and its refinements jobs (directions 1, 9 part 3)**, and the auto-regime split fixed (refused on a name clash: keltner_d1 v4, golden_master v10, envelope_reversion; indicators now rg_*); 9 tests: bear_year_breakdown_reversal (K-trends-010), nas100_macd_session v2 (the only rescue), formations trend_consensus_flip, vol_control_relever, jobs keltner-v9-band-sweep, trend-year-dip-resume, trend-mom12-strength, trend-mood-gate, gold-dollar-gate. Read: **keltner v9 beats v6 on every score**, v10 / keltner_d1 v4 / crypto_donchian v4 dead (the gated shorts lose), 10 rescue families released to the archive.
- Manager (Sonnet 5.5) · 2026-10-17 11:30 UTC · Lab ok (doctor: Trader errors are 10-16, harvester topics still timing out = the owner's free-model choice, nightly reds fixed on main) · cleared 7 inbox files (12 drafts: 11 archived by the Lab, 1 archived by me, h_ichimoku_tk_cloud v1 survives at 10Y +0.02R, coded as its Rules); demo unchanged (keltner v9 beats v6 on the swing score and both tests but the Lab has not switched: the 10Y paired gain is below the rule, so v6 stays); built `tradelab todo check` (T-172); the 10 'looks broken' items wait for the next run.
## For the Inventor

Handoffs from the Manager, only its three kinds (MANAGER.md: a tool that is wrong, a question about a working
strategy, code to build), at most 3 lines each; the Inventor removes what it took.

## For the Manager

Handoffs from the Inventor (a Manager task it saw undone), at most 3 lines each; the Manager removes what it did.
- Keeper (2026-10-17 22:20): results/TWIN.md (10-16 22:15, not rewritten by the 10-17 analyzer nightly) has no keltner_breakout@v6 row, though v6 is the demo's pin and sized in control/sizing.yaml: the analyzer's twin step or its replay drops it; an Opus task (T-168 stopped, its reason under TODO.md).
- Keeper (2026-10-17 22:20): the free topics still time out (log to 09:29 UTC; the harvester restarted 22:19 UTC); the 5 failed topics in topics.yaml wait for the free model, and no new topic was added, so the waiting list is under the Keeper's floor of 5 until it answers (the owner's choice, T-145 watch to 10-20). Keeper's candidate tests: keltner_breakout v12 and supertrend_ema200_trend v13 pass them (For you).
- (Inventor 2026-10-16) tokyo_fix_gotobi v5's pin: its timing p 1.000 is a tool artefact (a 09:55 entry's anytime twin is itself; answers now say "not measurable"), and a lower R a trade is the wider 30-pip unit, not a worse trade (more pips a trade: 3.9 vs 3.6). By the swing score it is higher on 3Y, 5Y and 10Y (3.63 / 4.60 / 3.79 vs 3.33 / 4.41 / 3.35): judge it again by the switch's own reason.
- Keeper (2026-10-17): the harvester's topics still time out (log to 09:29 UTC today, 75 timeouts since 10-12); not restarted again: the free-model choice is the owner's (T-145 watch to 10-20). The nightly's red tests are fixed on main.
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

1. **works: supertrend_ema200_trend.** BTCUSD, XAUUSD; 3-ATR stop; v9 (2.0 band) on the demo, 3.07 / 3.00 / 3.15. Dead or no switch:
   entry filters by trend or levels (v3, v5, v6), break-even 1.5-3R, v10 (2.5 band), v11 (calm vol: the cut trades earned +0.07), new
   markets with or without the gate. · 2026-10-17: **v12 (+ the 12-month gate) 3.24 / 2.85 / 3.36**: higher on 3Y and 10Y, lower on 5Y
   (the cut flips earned +0.085 there): no switch. **Lesson: a filter wins only when it removes ~0 or losing trades.** · 12:50: **v13 (the
   gate at ±10%)**: the flips of a 0-10% year lose (10Y -0.060 on 299), the rest 3.71 / 3.94 (trend-mom12-strength). Waits for its backfill.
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
   · 2026-10-17: **v4 dead** (v2 + a gated mirror short): 1.53 / 1.52 / 1.70 vs v2 1.39 / 1.80 / 2.20, its 37 shorts ~-0.35R (K-trends-010).
   New markets were answered 2026-10-11 (v1 on 6: 10Y +0.20 ±0.26): no road to 100 trades; it waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12; the trend at the cash close, Lou, Polk & Skouras 2019). GER40 H1
   only; **v6 (260-point target) on the demo**, 3.57 / 3.03 / 3.01; v2-v5 below v1; calm cuts and v7 (the 12-month gate: 3.57 / 3.35 /
   2.84, the cut trades earn +0.073) no switch. A broken 3-touch level before the close +0.375R on 131 (10Y) but 65 on 5Y: read later.
14. **works: keltner_breakout** (harvested; long on a close above the upper Keltner band, out below its mid-line). v3 proven; v6
   (the 2.5 band) beats v4 on every period and passes 3x slippage. Lost or no help: v2, v5, v7 (the mirror short), new markets (with
   the gate too), length, trend filters, M30, levels, break-evens, stops, the vol regime; oil loses (dropping it is selection: refused).
   · 2026-10-17: **v9 (+ the 12-month gate) beats v6 on every score (3.13 / 2.68 / 2.98)**, placebo, timing and 3x pass (top); the cut
   breaks lost (10Y -0.031 on 884); 12 months beats 3 and 6; v10 (+ gated mirror short) dead. · 12:50: the band stays 2.5 (2.0: 2.56, 3.0:
   1.61 on 10Y); mood and dollar gates no help. **v11 (the gate at +25%: removed breaks +0.010 on 1,084) and v12 (+ the month up: removed
   +0.066)** wait for their backfills; the % gate is not scale-free (GER40 keeps 110 of 427): job trend-mom12-volscaled.
16. **keltner_d1_trend** (2026-10-15, invented, direction 2): an H4 close above the daily Keltner band (20, 2 ATR), out at the daily
   mid-line, 8 markets; the trend funds' daily systems buy for days. **promising**: v1 3Y +0.29 ±0.25 (131), 5Y +0.28 ±0.20, 10Y
   +0.12 ±0.13 (377); trigger real (timing p 0.002 / 0.003). v2 (1.5 band), v3 (the gate: lower 5Y), 2.5/3.0 bands (< 100 on 3Y) no.
   · 2026-10-17: **v4 dead** (gated mirror short: its 112 shorts ~-0.17R): the evidence of 27. Its regime job (refused: name clash) runs again.
18. **works: tokyo_fix_gotobi** (proven 2026-10-15). Dead: v2, v4 (40 min), v3 mixed, long into the fix; every day pays but the 10th
   (no version: picking days). **v5 (30-pip stop) above v1 on every score (3.63 / 4.60 / 3.79 vs 3.33 / 4.41 / 3.35)**, placebo and
   3x pass, not pinned by the Manager (its timing p 1.000 was the tool, now "not measurable"; For the Manager).
26. **The 12-month gate as a law of our trend rules** (2026-10-17, K-trends-009; directions 1, 9 part 3; was 17: the years the trend fell): entries against the year's
   return earn ~0 (keltner v6, supertrend v9, the gold breakouts); index_orb is the exception (against the year +0.25 vs +0.10, 10Y).
   Tests: trend-mom-gate-length (3/6/12 months), trend-mom12-rescue-a/b (11 families that lost over 10Y, `# iterating` until they
   answer: a + side above 0 on 5Y and 10Y → a gated version, else the archive), every new candidate's auto-regime job.
   · 2026-10-17 06:40: the rescue saves only **nas100_macd_session (v2 = + the gate**: 5Y +0.093, 10Y +0.032); ten released to the archive
   (marks removed). 3/6/12 months: 12 is best for keltner, supertrend's 6 is 3.48 at 10Y but lower on 5Y. Next: jobs trend-mom12-strength
   (does the edge grow with the year's move?), trend-year-dip-resume (with the year, against the last 1-3 months), gold-dollar-gate.
   · 12:50: **it grows with the move (K-trends-011)**; dip-resume splits (supertrend's flips after a down month earn more, keltner's less);
   gold-dollar-gate no help. Next: the strength gate on the library (trend-mom12-strength-wide), vol-scaled, new markets.
29. **commodity_strong_year_band_fade** (2026-10-17 12:50, formation, K-trends-012): keltner's oil breaks lose MORE in a strong year
   (-0.247 on 138, 10Y) while every other market earns more: producers hedge into strong rallies (hedging pressure, de Roon et al. 2000).
   A short on an oil or gas close above the 2.5-ATR band in a year up 10%+, 1 ATR within a day. Kill: rejected; proves: confirmed → a family.

## Waiting for the Lab

- (Inventor 2026-10-17 12:50) keltner_breakout v11's 3Y backfill (running); its jobs not yet answered. The v12 and v13 backfills, their placebo and stress jobs, and the formation commodity_strong_year_band_fade came in (Keeper 2026-10-17 22:20: For you, and the Manager's review).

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

- 2026-10-17 12:50 · Dead: bear_year_breakdown_reversal (10Y -0.097 on 155: K-trends-010's long side), trend_consensus_flip (excess +0.01,
  the agreement day carries nothing), gold-dollar-gate, trend-mood-gate; vol_control_relever waits as _wide (needs data). nas100_macd_session
  v2 3Y +0.07 / 5Y +0.09 / 10Y +0.03 (score 0.97 / 1.76 / 0.82): promising at best, in trend-mom12-strength-wide.
- 2026-10-17 06:40 · Dead: keltner_breakout v10, keltner_d1_trend v4, crypto_donchian_trend v4 (the gated shorts), keltner with the gate on new
  markets, the 12-month rescue of ten families. Tool: the auto-regime split names its indicators rg_* (no more refusals on a clash).
- 2026-10-17 · Dead: sge_am/pm_auction_unwind (+0.06R excess, -0.22R after M5 costs), crypto_weekend_monday_continuation, supertrend new markets.
- 2026-10-16 · Tools: swing score in job answers, "not measurable" timing for fixed-time entries, level-stop timing placebo, sweep Reality
  Check. Dead: fx_carry_calm, golden_master new markets, tokyo v2/v4, keltner_d1 v2, Fibonacci (direction 4), silver_lags_gold, supertrend v11 and 5 more.
- 2026-10-15 and older: the Lab writes an auto-regime job per family; the climb's base is the best finished version by the 10Y score; the evolver invents filters (T-144 part 1); direction 9 parts 1-2 (BASELINES, COMPARE); sentiment in the engine; direction 8 part 4; the meta-label filter (no help); the timing placebo (A-32); the proven rules don't carry to other markets; the evolver's plateau score and CPCV; the random-direction placebo; cost stress (A-25). Dead: keltner_first_pullback, golden_master v9, ger40_four_ema_long, jp225_orb, london_open_orb, us_close_trend_long, and the signal exit for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
