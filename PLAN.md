# PLAN.md: the Manager's development plan

The Manager's own file (MANAGER.md): where the app is going, what is being researched and built, and what
waits for the Lab. Kept short and current; finished directions leave with one line in Done.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-06): ≥ 5 proven profitable strategies, aiming for 10, then live with real money (the owner decides). Score: 1 of 5 (index_orb, cost-fragile: A-25).** Building strategies is the primary job; repos, research and app
improvements feed it. Every run moves at least one candidate strategy forward (built, backfilled, read, fixed or archived).
**Where we stand (2026-10-06):** one proven edge, index_orb (NAS100 opening-range breakout: +0.14 to +0.15R a
trade on 5 and 10 years after costs), **but cost-fragile**: it is proven only below ~1-2 points of slippage a fill
(10Y +0.02R ±0.085 at 2 points, −0.06R at 3; audit A-25); the Trader's real fills decide (T-53). 11 families
and 32 formations failed and are archived (knowledge/failed.md). Under test: london_breakout_au (paused),
xauusd_asia_drift, us_open_orb, xtiusd_pit_orb, nas100_orb_retrace, sr_trend_bounce (levels and trend, direction 1),
nas100_orb30_break (the cost-robust ORB), xauusd_london_continuation, tsmom_12m, nas100_overnight_drift,
nas100_close_momentum (new 2026-10-06) and 17 formations. Every family's direction faces a random-direction
placebo (A-26, jobs sent).

## Last run

- 2026-10-06 ~06:30 UTC · owner session (not the routine) · **the free inbox read: 11 results** (repos, placebo, levels), sources checked (16 repos exist; Aliipou/backtest-audit has no licence). Built **the random-direction placebo** (audit A-26: `job: placebo`, `strategy.invert.flip`, `evidence.stats.direction_placebo`) and sent placebo-orb (index_orb, nas100_orb_retrace, 5Y/10Y) and placebo-others (6 families, 5Y). Built **xauusd_london_continuation** (Task 3; tsmom-backtest, MIT). Knowledge: K-gold-003/004 new, K-liquidity-002/004 sources, 3 archived formations' rules moved to failed.md. Audit A-27 (the evolver's search robustness). Next: the placebo answers (T-57), the new family's backfill.
- 2026-10-06 06:07 UTC · Lab online (last `lab:` 06:06) · **index_orb's break-even slippage is below 2 points a
  fill** (10Y +0.02R ±0.085 at 2, −0.06R at 3, −0.18R at 5). Built **nas100_orb30_break** (30-minute range, stop
  at its middle: several times index_orb's risk, so costs are a small share of R) and 2 stress jobs at 3 points.
  Archived btc_night_drift, fx_post_fix_drift (stuck, no edge) and ny_sweep_london_range_reversal; 3 fixing rules
  → failed.md; the Formationer retries an errored test daily. Free inbox: see the journal. Next: the stress jobs,
  the filter jobs, the study-3 formation verdicts, the new families' backfill.
- 2026-10-06 00:07 UTC · Lab online until 18:10 UTC (results since the last run) · **index_orb loses at 7 points
  of NAS100 slippage** (5Y −0.13R ±0.105 on 868, 10Y −0.29R ±0.07 on 1,687); the 3-point job was refused by old
  code, so jobs at 2, 3 and 5 points are sent. Found why the Trader's 6.8 points may overstate: slippage was
  measured from a quote seconds old; fixed (fresh quote, `drift` and `quote_age_s` recorded; T-53 rebuild). Built
  the evolver's coarse grid (improvement 2, first half) and formation ny_sweep_london_range_reversal (direction 0).
  Inbox: 2 new files reviewed (5 items dropped, placebo references to A-26), 5 old ones deleted. Next: the
  slippage break-even, the grid searches, the new formation's verdict.

## Waiting for the Lab

- **Levels and trend (direction 1, sent 2026-10-06):** the filter jobs levels-trend-filters-orb and
  levels-trend-filters-others → results/jobs/; the formations sr_multi_touch_bounce and
  structure_bos_with_daily_trend → their verdicts; sr_trend_bounce's backfill (14 tracks) → results/BACKFILL.md;
  3 of the 6 level and trend topics are back and read (2026-10-06, T-56); trend-detection-market-structure,
  multi-timeframe-trend-alignment-evidence and sr-levels-as-trade-filters → research/inbox/free/.
- **The random-direction placebo** (audit A-26, sent 2026-10-06): jobs placebo-orb and placebo-others → results/jobs/ (TODO T-57). A family below its placebo gets no rescue by filters or sweeps.
- **xauusd_london_continuation** (new 2026-10-06, XAUUSD and BTCUSD M5) → its backfill, 1Y to 10Y.
- Formation **xauusd_london_session_continuation** (new 2026-10-06, MIT repo lead) → its verdict.
- **The cost-robust ORB** (A-25, sent 2026-10-06 06:07): nas100_orb30_break's backfill → results/BACKFILL.md;
  jobs index-orb-range-stress (index_orb with 5/15/30-minute ranges at 3 points) and orb30-break-stress → results/jobs/.
  A wider range that holds at 3 points becomes index_orb's next version or the family that replaces it. index_orb's
  own live slippage: the Trader's `drift` + `slippage` after the T-53 rebuild (break-even read: below 2 points).
- **The evolver's grid searches** (search.grid_points 5, 2026-10-06): every family is searched again → results/EVOLVER.md.
- The Formationer's study-3 re-test of every formation (owner fix 2026-10-06): pwh_pwl_sweep_reversal_eurusd (study 2:
  edge +0.51 ATR, trade −0.04R: a strategy with other exits if the edge holds), nas100_opex_pin_inverse,
  nas100_down_week_long, double_bottom_top (improvement 0). xauusd_asia_drift's 10Y (paused).
- The backfill of us_open_orb, xtiusd_pit_orb (queued 16:33) and nas100_orb_retrace (new 16:35): 1Y, 3Y, then 5Y/10Y.
- The 16 `repo-*` topics (the owner's repo list, research/REPOS.md): one agent at a time, so they come back over
  a day or two; review what arrived each run.

## Directions (pick the top one that isn't waiting; one at a time)

0. **GitHub repos first** (owner, 2026-10-05, top source; it serves the 5-10 strategy target). Public repos with code and published results
   (backtests, replications, validation tools) are our best source: their rules are exact and their numbers
   checkable. The free agents find repos (topics that ask for them); the Manager opens a specific repo itself for
   detail (README, the file its tests import, its results). Licence first (paid / "no AI" → describe, never copy);
   a repo's numbers are a lead, our backtest decides. · 2026-10-05: the first scan read (nq-intraday-breakout,
   zarattini-2023-orb-qqq, nas-orb-backtester → nas100_orb_retrace; LiquiditySweep → a formation candidate:
   NY sweeps the same day's London low, a 5-min break of structure, long to the London high); 4 topics sent.
   · 2026-10-06: github-session-open-repos read (5 repos, none with costs and enough trades: dropped; nothing new
   beyond nas100_orb_retrace); LiquiditySweep built as formation ny_sweep_london_range_reversal (both sides,
   NAS100/XAUUSD/EURUSD M5); 3 GitHub topics still queued.
   · 2026-10-06: 7 repo/GitHub results read (REPOS.md): taking purgedcv (A-28) and overfit-detector (A-27) and
   tsmom-backtest (xauusd_london_continuation); the rest methods only or dropped. 9 `repo-*` topics still queued.
   **Next task: the owner's 57-repo list** (2026-10-05, research/REPOS.md, the register). Piece by piece:
   the free agents scan every repo (16 `repo-*` topics: one per valuable repo, the small ones grouped, each
   answered in a fixed short form so the review stays cheap); each run the Manager reads the answers that came
   back, drops the `nothing` repos in one line, opens the `take` ones itself (only the files the answer names),
   and builds what they do better into our app (a TOOLS_AUDIT item, an improvement below, a formation or a
   strategy; task G sizes). ★ first: purged CV, backtest-overfit (PBO/DSR), backtest-audit, backtrader's and
   backtesting.py's fill rules, freqtrade's lookahead check. A repo whose part passed our tests becomes a
   **proven source** in REPOS.md. Done when every repo in REPOS.md is proven or dropped.
1. **Support and resistance levels, and the trend detectors** (owner, 2026-10-06: a level detector, a trend
   detector for small and big trends by timeframe, a strategy on them, and whether they make our other
   strategies better). Lead: Chung & Bellotti (arXiv 2101.07410): bounces rise with a level's touches and fade
   with its age (Osler's FX levels weaker; volume-profile levels on CFD tick volume are suspect). In stages:
   - **A · The detectors, v1 (done 2026-10-06):** `sr_levels` (swing pivots grouped into zones: support and
     resistance with touches and age) and `structure` (the market-structure trend: the last break of a swing
     point; the same detector on M15/H1 is the small trend, on H4/D1 the big one), built into the engine
     (STRATEGY_FORMAT.md §3.5): exactly mirror-symmetric, no lookahead, a finite memory.
   - **B · Do they hold at all?** Formations sr_multi_touch_bounce (a level touched 3+ times holds) and
     structure_bos_with_daily_trend (an H1 break in the daily trend continues) → the Formationer's verdicts.
     If levels don't beat random prices there, D gets no new versions until E brings a better detector.
   - **C · Do they make our families better?** Filter jobs levels-trend-filters-orb (index_orb,
     nas100_orb_retrace; 5Y and 10Y) and levels-trend-filters-others (the 6 other families; 5Y): the H4 trend
     agrees, the daily trend agrees, room to the next tested H1 level → results/jobs/. A filter whose `+` beats
     the base and whose `-` falls below it (100+ trades each, outside the intervals, 5Y and 10Y agree) becomes
     that family's next version (one real change, its reason in the lineage); a filter that helps nowhere is
     one line in knowledge/failed.md.
   - **D · The strategy:** sr_trend_bounce v1 (a bounce off a level tested twice, in the big trend's direction;
     M15 inside H4, H1 inside D1; all 7 symbols; stop beyond the level, 2R) → backfill 1Y to 10Y, then the
     evolver (touches, target, buffer; optional filters: the small trend agrees, room to the next level, a
     young level). Its learned context (touches, age, room) shows whether Chung & Bellotti's effect is there.
   - **E · Detectors v2 from research:** the 6 topics at the top of research/topics.yaml (detection
     algorithms, hold/break evidence, GitHub S/R backtests, trend detection, multi-timeframe alignment, levels
     as filters). Candidates: other level types (prior day and week high/low, round numbers), zone width,
     broken-level handling, a zigzag or efficiency-ratio trend. Each one tested as a new formation or filter
     job before it goes into a strategy.
   - Next: read B and C as they come back; D after its 3Y backfill; E as the topics return. · 2026-10-06: 3 topics
     back (T-56 holds them): first touches of structural levels and round numbers are no better than placebo
     levels (Krüger 2026, 15 markets); touch count and youth are the claim worth testing (Chung & Bellotti,
     Garzarelli); v2 candidates: a close-confirmed break, flip and expiry, a double-touch strength score.
2. **Fibonacci retracements and extensions.** Do 38.2 / 50 / 61.8% retracements of a measured swing hold more
   than other levels on our symbols? A formation first; worth a strategy only if it beats a random level.
   (The swing points can now come from `structure`'s last_high / last_low.)
3. **Market structure.** Higher highs and higher lows, breaks of structure, pullbacks within a trend on H1/H4,
   entries on M15. A cleaner trend filter than the EMA ones that failed. · 2026-10-06: the `structure`
   detector is built and tested as a trend filter on every family (direction 1, stages B and C).
4. **Make index_orb better and broader.** Its exits (target, time stop), a volatility filter, the same idea on
   other session opens (London for EURUSD/GBPUSD, the Tokyo open for USDJPY, the US open for XTIUSD and
   XAUUSD). Use research jobs (control/jobs/) for sweeps.
5. **Low-turnover designs.** Costs killed the textbook families: fewer, larger moves (daily and H4 swing
   setups, wider targets), and strategies that skip the expensive hours (rollover, news minutes).
6. **Read the new knowledge tests** as they come back (`tradelab knowledge check`): a confirmed rule moves to the compendium and is built on; a failed one leaves.
7. **Evolve the evolver.** Its first passes found nothing to keep (36 searches, ~2,600 backtests, best +0.14R
   under a +0.15R bar, then +0.10R). Find out why and make it useful: research how professionals search
   strategy variants (walk-forward optimisation, parameter-stability plateaus, combinatorial purged
   cross-validation, genetic or Bayesian search, regime-conditioned parameters), then **upgrade it directly**:
   no IDEAS.md proposal, it doesn't really work now and there is nothing to lose (owner, 2026-10-05; CLAUDE.md
   task G). Start with index_orb: which of its changes the evolver should try (exits, filters, sessions,
   symbols), and whether 60 months find more than 36 did. · 2026-10-05: the search-methods topic is back (rules
   in improvement 2); research jobs now take a cost stress.
8. **Evolve the winners.** index_orb (and every strategy that becomes proven) gets one improvement a week:
   through the evolver or a research-job sweep (control/jobs/), or by hand as a new version with its reason.

## Next improvements (task G)

0. **Formations → strategies, first pass** (owner, 2026-10-06; MANAGER.md task 1 step 6). The Formationer is
   fixed (study 3, Done below), so every formation is re-tested by itself, now with an after-costs number each.
   Next run: read the new verdicts; build strategies on nas100_opex_pin_inverse (its plain trade +0.05R spans 0:
   exits), nas100_down_week_long and double_bottom_top if they still show an edge in R; archive what
   `tradelab archive suggest` lists (rejected, and `watch_formations`: inconclusive on the full period) unless
   another symbol, timeframe or session is a specific fix. New: pwh_pwl_sweep_reversal_eurusd (EURUSD only).
1. **The evolver's search, scored for overfitting** (audit A-27 plateau and search on noise, A-28 CPCV; free inbox 2026-10-06): a plateau score on the
   finalist (the mean of its grid neighbours over its own result, ≥ 0.7; CyberTraderX/overfit-detector, MIT) and
   the in-sample/out-of-sample rank agreement of the whole grid (Spearman ≥ 0.5), then combinatorial purged
   cross-validation in place of the 3 walk-forward folds (eslazarev/purged-cross-validation, MIT). TODO T-58, T-59.
   (The random-direction placebo, A-26: built 2026-10-06, Done.)
2. **The evolver searches wider** (strategy-variant-search-methods read 2026-10-05): a coarse grid over every
   `tune` value (not ±1 step); pick the optimum of the smoothed surface (bandwidth ≈ 0.06 of the axis), not the
   raw best; judge by the stitched out-of-sample t-statistic (not walk-forward efficiency); at most 1 free
   parameter per 200 out-of-sample trades. Reference code: purgedcv (MIT). · 2026-10-06: **the coarse grid is
   built** (`search.grid_points: 5`, neighbours checked on both sides); left: the smoothed-surface optimum and the
   stitched OOS t-statistic (a gate change: check it doesn't loosen decide.evolver_oos), the 1-per-200 rule.
3. **index_orb's next version: filters** · 2026-10-05: three more candidates for its optional filters: the bar
   closes in its own direction's half (`orb.close > orb.mid` for a long; TradingStats' "internal direction"),
   NAS100's 09:25-09:30 bar agrees (Zarattini replication: t 2.05, but 76% of it from 2022), and the OR/ATR band.
   A hand v2 with only new optional filters would trade the same signals beside v1 once proven: give v2 one
   real change (or retire v1 with it). **The opening-range size filter** (free inbox 2026-10-05): an optional filter `orb.size` between two
   multiples of the daily ATR, thresholds from our own 20th/80th percentiles; goes in with index_orb's next
   version (the evolver tries it). Distrust a gain that sits in one year. Untested idea (Wojtek0110's ES ORB repo,
   2026-10-06): trade only when the premarket (03:00-09:29 ET) trend agrees with the bar.
4. **A plain-MA control** beside every family's backfill (an untuned moving-average rule on the same track):
   a strategy that doesn't beat it has no edge of its own (free inbox; audit item when built).
5. **Families stuck in the backfill** (a 3Y interval that touches 0 from below never meets the archive rule):
   decide them by hand. · 2026-10-06: btc_night_drift and fx_post_fix_drift archived by hand; a rule for it
   (e.g. 3Y upper bound < +0.02R on 500+ trades) is left for the monthly meta-review (a statistics rule: owner).

## Knowledge rules and their tests

Every rule in knowledge/ has a test since 2026-10-06 (owner session): 6 new tests built (formations
pdh_pdl_break_continuation, btc_20d_momentum, trend_crash_rebound; strategies tsmom_12m, nas100_overnight_drift,
nas100_close_momentum), the tool facts tied to the unit test or audit item that applies them, 8 untestable rules
moved out (research/dropped.jsonl). `tradelab knowledge check` lists every rule under test with its tests' state;
a new rule gets its test in the same run (MANAGER.md task 2, step 5).

## Done

- 2026-10-06 · The random-direction placebo (audit A-26, owner session): `job: placebo` pairs each trade with the
  same signal traded the other way at the same distances and draws the direction at random (p ≤ 0.05 = beats
  a coin); jobs for every family sent.
- 2026-10-06 · The Formationer retries a test that errored (once a day, last), so new code reaches it without a hand reset.

- 2026-10-06 · Level and trend detectors (direction 1 A, owner): `sr_levels` and `structure` in the engine;
  the filter job kind (`job: filter`: +kept / -removed beside the base); sr_trend_bounce, 2 formations, 2 jobs;
  the harvester runs topics in topics.yaml's order (top first).
- 2026-10-06 · The Formationer fixed (study 3, owner): each event is the claim's trade in R against the same
  trade on random bars (a placebo), so the rejection rule can fire; the after-costs backtest runs for every
  formation (a screen; a sure loser is rejected); claim warnings; `archive suggest` lists the inconclusive ones;
  4 flat formations archived (turtle soup, Tokyo fix, PM auction, month-end fix).
- 2026-10-06 · The evolver's coarse grid (improvement 2, first half): each tune param tries 5 values over its range.
- 2026-10-05 · Cost stress for research jobs (audit A-25): `costs:` in a job file, never cheaper than the model.

- 2026-10-03 · Archived 9 failed families and 23 rejected formations; the knowledge folder split into
  compendium.md (proven), the topic files (under test) and failed.md (2026-10-05).
