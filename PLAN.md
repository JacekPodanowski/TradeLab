# PLAN.md: the Manager's development plan

The Manager's own file (MANAGER.md): where the app is going, what is being researched and built, and what
waits for the Lab. Kept short and current; finished directions leave with one line in Done.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Where we stand (2026-10-05):** one proven edge, index_orb (NAS100 opening-range breakout: +0.14 to +0.15R a
trade on 5 and 10 years after costs). 9 textbook families and 23 formations failed and are archived
(knowledge/failed.md). Under test: london_breakout_au (paused), btc_night_drift, xauusd_asia_drift, fx_post_fix_drift, us_open_orb, xtiusd_pit_orb
and 18 formations.

## Last run

- 2026-10-05 18:07 UTC · Lab online (last `lab:` 15:17 UTC) · the first routine run. Read every result since
  10-02: london_breakout_au **paused** (5Y −0.09R/tr ±0.06, 10Y −0.09 ±0.04: it lost before 2023), nothing to
  archive by the rule, the evolver's 36 ev2 searches all refused (T-47 closed). The 9 free-inbox results
  reviewed: 3 formations kept, 17 dropped (journal). Built: **us_open_orb** and **xtiusd_pit_orb** (index_orb's rules on gold/oil/bitcoin at
  the US open, and on oil at its 09:00 ET open), `archive suggest` → a `watch:` list (5Y/10Y below 0), audit
  **A-25** (NAS100 slippage 13.6× the model on 13 fills: index_orb at risk), 4 research topics (levels,
  value area, ORB follow-ups, how to search variants). MANAGER.md: the PC is often off (not an alarm), only
  good news goes to the owner's phone, cloud start-up tips.

## Waiting for the Lab

- The first backtests of btc_night_drift, xauusd_asia_drift and fx_post_fix_drift on 5Y and 10Y (they ran on
  1Y and 3Y: inconclusive to slightly negative), and the Formationer's verdicts on the 15 open formations.
- The evolver's first pass on 60 months: index_orb and london_breakout_au ran at 60 months (10-03, refused);
  the other families are archived, so the evolver has only the 5 live families left.
- The backfill of the 2 new families us_open_orb and xtiusd_pit_orb (1Y, 3Y, then 5Y/10Y), and the
  Formationer's verdicts on nas100_down_week_long, xtiusd_friday_afternoon_long, nfp_first15_continuation.
- The 4 new topics: sr-level-hold-break-rates, sr-volume-profile-value-area, orb-improvements-after-2023,
  strategy-variant-search-methods (research/topics.yaml).

## Directions (pick the top one that isn't waiting; one at a time)

1. **Support and resistance levels.** How do levels form (prior day, week, swing highs and lows, round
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
   symbols), and whether 60 months find more than 36 did.
8. **Evolve the winners.** index_orb (and every strategy that becomes proven) gets one improvement a week:
   through the evolver or a research-job sweep (control/jobs/), or by hand as a new version with its reason.

## Next improvements (task G)

1. **Cost stress in research jobs** (audit A-25): `costs: {NAS100: {slippage: 7}}` in a job file, passed through
   backtest.run to the engine's costs, so index_orb's 5Y/10Y can run at the Trader's recorded slippage.
   Medium: research/jobs.py, backtest/run.py and engine.py, tests.
2. **The evolver searches wider** once strategy-variant-search-methods is back: a coarse grid over every
   `tune` value (not ±1 step) with a plateau rule (a finding must hold for its neighbours too), per fold.
3. **index_orb's opening-range size filter** (free inbox 2026-10-05): an optional filter `orb.size` between two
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
- K-sessions-003 · For two to three weeks a year, London and New York are one hour closer
- K-trends-001 · 1-12-month moves tend to continue (time-series momentum)
- K-trends-004 · Short horizons reverse, medium horizons continue
- K-trends-005 · Trend following crashes after a fall plus a volatility spike
- K-volatility-001 · Volatility clusters and changes slowly
- K-volatility-002 · Intraday volatility is U-shaped
- K-volatility-004 · Index volatility rises after falls; gold's after rises

## Done

- 2026-10-03 · Archived 9 failed families and 23 rejected formations; the knowledge folder split into
  compendium.md (proven), the topic files (under test) and failed.md (2026-10-05).
