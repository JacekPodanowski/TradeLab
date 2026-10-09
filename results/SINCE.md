# SINCE · 2026-10-09

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-09 15:54, f48d2f7)
- backfill: 21 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v1: 3Y +0.09R/tr ±0.07 on 639 · 5Y +0.04R/tr ±0.05 on 1004 · 10Y +0.05R/tr ±0.05 on 1754
  - tsmom_12m@v1: 3Y +0.06R/tr ±0.11 on 207 · 5Y +0.08R/tr ±0.08 on 348 · 10Y -0.01R/tr ±0.06 on 677
  - fx_ema_cross_daily_trend@v1: 3Y +0.04R/tr ±0.14 on 319 · 5Y +0.05R/tr ±0.11 on 446 · 10Y -0.02R/tr ±0.07 on 981
  - … 18 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - island_reversal_top_wide: needs_more_data (21 events < 100)
  - island_reversal_bottom_wide: needs_more_data (AttributeError: 'NoneType' object has no attribute 'get')
  - … 1 more
- job answers: 4 new → results/jobs/<name>.md: auto-placebo-xauusd_h4_breakout_ema-v1, auto-placebo-xauusd_h4_donchian-v1, auto-stress-xauusd_h4_breakout_ema-v1 …
- evolver: 3 search(es) → results/EVOLVER.md: 0 kept, 3 refused, 0 error(s)
- drafts from the free agents → research/intake.jsonl: 12 archived, 19 imported, 4 invalid
- archived: 18 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **atcandle_breakout_trail** · 3Y -0.003R/tr on 1229 (not above +0.02: no edge now), 10Y -88.6R (-0.02R/tr) on 4047:
  - 2026-10-09 · **elder_impulse** · 3Y -0.103R/tr on 344 (not above +0.02: no edge now), 10Y -84.1R (-0.08R/tr) on 1017: none overa
  - … 16 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: supertrend_ema200_trend@v1 (tests: none yet) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): none
- 'looks broken' items: none
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_orb30_break, xauusd_asia_drift
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inventor: since its last run (2026-10-07 12:30, c1c7d3e)
- backfill: 21 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v1: 3Y +0.09R/tr ±0.07 on 639 · 5Y +0.04R/tr ±0.05 on 1004 · 10Y +0.05R/tr ±0.05 on 1754
  - tsmom_12m@v1: 3Y +0.06R/tr ±0.11 on 207 · 5Y +0.08R/tr ±0.08 on 348 · 10Y -0.01R/tr ±0.06 on 677
  - fx_ema_cross_daily_trend@v1: 3Y +0.04R/tr ±0.14 on 319 · 5Y +0.05R/tr ±0.11 on 446 · 10Y -0.02R/tr ±0.07 on 981
  - … 18 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - island_reversal_top_wide: needs_more_data (21 events < 100)
  - island_reversal_bottom_wide: needs_more_data (AttributeError: 'NoneType' object has no attribute 'get')
  - … 1 more
- job answers: 8 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-placebo-xauusd_h4_breakout_ema-v1 …
- evolver: 20 search(es) → results/EVOLVER.md: 0 kept, 18 refused, 2 error(s)
- drafts from the free agents → research/intake.jsonl: 25 archived, 37 imported, 6 invalid
- archived: 46 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none ov
  - 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: no
  - … 44 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 3
  - index_orb: pin ['v2'], prune ['v1'] (was -, -)
  - compendium entry index_orb v2 over v1 · 2026-10-09
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_orb30_break, xauusd_asia_drift
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: 27 file(s) waiting → research/inbox/free/<name>.md
- explore-20261007-1203: testable 2 (1 strategy, 1 rule), files imported 0
- explore-20261007-1240: testable 2 (2 strategy), files imported 1
- explore-20261007-1304: testable 2 (2 formation), files imported 0
- explore-20261007-1331: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261007-1413: testable 2 (1 formation, 1 rule), files imported 0
- explore-20261007-1453: testable 2 (1 strategy, 1 rule), files imported 0
- explore-20261007-1521: testable 2 (2 strategy), files imported 2
- explore-20261007-1544: testable 3 (2 strategy, 1 formation, 1 rule), files imported 2
- explore-20261007-1639: testable 1 (1 strategy), files imported 1
- explore-20261007-1707: testable 4 (2 strategy, 2 formation), files imported 2
- explore-20261007-1724: testable 4 (3 strategy, 1 formation), files imported 1
- explore-20261007-1744: testable 1 (1 formation), files imported 0
- explore-20261007-1813: testable 3 (1 strategy, 2 formation), files imported 0
- explore-20261007-1826: testable 2 (2 strategy), files imported 1
- explore-20261007-1857: testable 5 (3 strategy, 1 formation, 1 rule), files imported 3
- explore-20261007-1924: testable 5 (2 strategy, 2 formation, 1 rule), files imported 4
- explore-20261007-1942: testable 4 (1 strategy, 2 formation, 1 rule), files imported 2
- fibonacci-swing-retracement-levels: testable 2 (1 formation, 1 rule), files imported 1
- general-economic-laws: testable 10 (1 strategy, 1 formation, 8 rule), files imported 0
- london-tokyo-open-breakout-fx: testable 2 (2 formation), files imported 2
- nasdaq-open-slippage-evidence: testable 3 (3 rule), files imported 0
- … 6 more files: the Manager's task 4 lists them
