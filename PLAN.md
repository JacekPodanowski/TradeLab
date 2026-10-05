# PLAN.md: the Manager's development plan

The Manager's own file (MANAGER.md): where the app is going, what is being researched and built, and what
waits for the Lab. Kept short and current; finished directions leave with one line in Done.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Where we stand (2026-10-05):** one proven edge, index_orb (NAS100 opening-range breakout: +0.14 to +0.15R a
trade on 5 and 10 years after costs). 9 textbook families and 23 formations failed and are archived
(knowledge/failed.md). Under test: london_breakout_au (paused), btc_night_drift, xauusd_asia_drift, fx_post_fix_drift, us_open_orb, xtiusd_pit_orb,
nas100_orb_retrace and 16 formations (25 archived).

## Last run

- 2026-10-05 16:35 UTC · Lab online (last `lab:` 16:23 UTC) · the owner's finding first: the GitHub repo scan
  reviewed, **GitHub repos are direction 0** and the 4 new topics ask for repos (the rule text waits for the owner:
  the routine can't edit MANAGER.md/CLAUDE.md). Archived 2 rejected formations (NFP continuation, WTI Friday).
  The 4 other inbox files reviewed: built **nas100_orb_retrace**; audit A-26 (placebo). Built the **cost stress
  for research jobs** (A-25) and sent index-orb-slippage-3 / -7. Fixed the tests main had broken (4). Next: read the
  slippage jobs, the new families' backfill, the 4 GitHub topics.
- 2026-10-05 ~15:30 UTC (labelled 18:07) · the first routine run: london_breakout_au paused, us_open_orb and
  xtiusd_pit_orb built, audit A-25, 4 topics (all read 16:35).

## Waiting for the Lab

- **index_orb under slippage stress** (A-25): jobs index-orb-slippage-3 and -7 (5Y and 10Y at 3 and 7 points a
  fill, model 0.5) → results/jobs/. If the Lab refused them as "unknown keys: costs", it ran old code: edit the
  files (any change) so they run again.
- The first backtests of btc_night_drift, xauusd_asia_drift and fx_post_fix_drift on 5Y and 10Y, and the
  Formationer's verdicts on the 16 open formations.
- The backfill of us_open_orb, xtiusd_pit_orb (queued 16:33) and nas100_orb_retrace (new 16:35): 1Y, 3Y, then 5Y/10Y.
- The 4 GitHub topics: github-session-open-repos, github-gold-fx-intraday-repos, github-placebo-and-plateau-code,
  validatedstrategies-orb-placebo (research/topics.yaml).

## Directions (pick the top one that isn't waiting; one at a time)

0. **GitHub repos first** (owner, 2026-10-05, top priority). Public repos with code and published results
   (backtests, replications, validation tools) are our best source: their rules are exact and their numbers
   checkable. The free agents find repos (topics that ask for them); the Manager opens a specific repo itself for
   detail (README, the file its tests import, its results). Licence first (paid / "no AI" → describe, never copy);
   a repo's numbers are a lead, our backtest decides. · 2026-10-05: the first scan read (nq-intraday-breakout,
   zarattini-2023-orb-qqq, nas-orb-backtester → nas100_orb_retrace; LiquiditySweep → a formation candidate:
   NY sweeps the same day's London low, a 5-min break of structure, long to the London high); 4 topics sent.
1. **Support and resistance levels.** · 2026-10-05: the first results are weak (Osler's 1996-98 levels, practitioner
   heuristics, an unfound "reach" table); the testable lead is Chung & Bellotti (arXiv 2101.07410): bounce
   chance rises with prior touches and fades with age. Needs a level indicator (swing levels with a touch count
   and age) before a formation: an app improvement. Volume-profile levels on CFD tick volume are suspect.
   How do levels form (prior day, week, swing highs and lows, round
   numbers, volume nodes), how often do they hold or break, and can a level make our entries better (index_orb
   entries near a level, stops beyond one)? Research topics → a formation per level type → a strategy that
   trades the best one.
2. **Fibonacci retracements and extensions.** Do 38.2 / 50 / 61.8% retracements of a measured swing hold more
   than other levels on our symbols? A formation first; worth a strategy only if it beats a random level.
3. **Market structure.** Higher highs and higher lows, breaks of structure, pullbacks within a trend on H1/H4,
   entries on M15. A cleaner trend filter than the EMA ones that failed.
4. **Make index_orb better and broader.** Its exits (target, time stop), a volatility filter, the same idea on
   other session opens (London for EURUSD/GBPUSD, the Tokyo open for USDJPY, the US open for XTIUSD and
   XAUUSD). Use research jobs (control/jobs/) for sweeps.
5. **Low-turnover designs.** Costs killed the textbook families: fewer, larger moves (daily and H4 swing
   setups, wider targets), and strategies that skip the expensive hours (rollover, news minutes).
6. **Build tests for the knowledge rules** (below): one or two a run.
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

1. **A random-direction placebo** (audit A-26): N seeded runs of a family with the direction drawn at random at the
   same entries; the real result's rank is its p-value. Medium: an engine option + a job kind `placebo`. Waits
   for github-placebo-and-plateau-code for the method.
2. **The evolver searches wider** (strategy-variant-search-methods read 2026-10-05): a coarse grid over every
   `tune` value (not ±1 step); pick the optimum of the smoothed surface (bandwidth ≈ 0.06 of the axis), not the
   raw best; judge by the stitched out-of-sample t-statistic (not walk-forward efficiency); at most 1 free
   parameter per 200 out-of-sample trades. Reference code: purgedcv (MIT). Medium; next run's build.
3. **index_orb's next version: filters** · 2026-10-05: three more candidates for its optional filters: the bar
   closes in its own direction's half (`orb.close > orb.mid` for a long; TradingStats' "internal direction"),
   NAS100's 09:25-09:30 bar agrees (Zarattini replication: t 2.05, but 76% of it from 2022), and the OR/ATR band.
   A hand v2 with only new optional filters would trade the same signals beside v1 once proven: give v2 one
   real change (or retire v1 with it). **The opening-range size filter** (free inbox 2026-10-05): an optional filter `orb.size` between two
   multiples of the daily ATR, thresholds from our own 20th/80th percentiles; goes in with index_orb's next
   version (the evolver tries it). Distrust a gain that sits in one year.
4. **A plain-MA control** beside every family's backfill (an untuned moving-average rule on the same track):
   a strategy that doesn't beat it has no edge of its own (free inbox; audit item when built).
5. **Families stuck in the backfill:** btc_night_drift and fx_post_fix_drift never get 5Y/10Y (3Y not
   promising) and never meet the archive rule (3Y interval touches 0): decide them by hand or add a rule.

## Knowledge rules waiting for a test (Task 2, step 4)

Each needs a formation or a strategy that tests it (knowledge/README.md); the cost rules may become one
formation that checks our cost model's assumptions against the bars.

- K-algo-003 · Closing auctions and leveraged ETFs push in the direction of the day into the close
- K-algo-005 · Triggered stops cascade: breaks through stop clusters run further than normal moves
- K-algo-006 · Managed-futures (CTA) returns are mostly 1-12-month trend following
- K-costs-001 · The fill is the next price, not the signal bar's close
- K-costs-002 · Published raw spreads are a floor, not an average
- K-costs-003 · Spreads and slippage jump exactly when breakouts fire
- K-costs-004 · Short targets need a big edge: cost over 20-25% of the target is a warning
- K-costs-005 · Holding overnight costs swap, three times on Wednesdays
- K-crypto-002 · Bitcoin trends over 1-4 weeks
- K-fx-002 · Risk-off unwinds carry trades: the yen jumps
- K-indices-001 · Trend profits come overnight, reversal profits intraday
- K-indices-002 · The pre-FOMC drift has faded since publication
- K-liquidity-003 · EUR and GBP are thin in Asian hours; that is where flash crashes happen
- K-sessions-002 · The FX day ends at 17:00 New York
- K-sessions-004 · Scheduled US releases spike volatility (direction rejected 2026-10-05; needs a range claim)
- K-sessions-003 · For two to three weeks a year, London and New York are one hour closer
- K-trends-001 · 1-12-month moves tend to continue (time-series momentum)
- K-trends-004 · Short horizons reverse, medium horizons continue
- K-trends-005 · Trend following crashes after a fall plus a volatility spike
- K-volatility-001 · Volatility clusters and changes slowly
- K-volatility-002 · Intraday volatility is U-shaped
- K-volatility-004 · Index volatility rises after falls; gold's after rises

## Done

- 2026-10-05 · Cost stress for research jobs (audit A-25): `costs:` in a job file, never cheaper than the model.

- 2026-10-03 · Archived 9 failed families and 23 rejected formations; the knowledge folder split into
  compendium.md (proven), the topic files (under test) and failed.md (2026-10-05).
