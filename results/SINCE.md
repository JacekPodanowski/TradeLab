# SINCE · 2026-10-09

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-09 15:54, f48d2f7)
- backfill: 6 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - xauusd_h4_donchian@v1 (new): 3Y +0.51R/tr ±0.24 on 103 · 5Y +0.32R/tr ±0.19 on 156 · 10Y +0.14R/tr ±0.14 on 291
  - xauusd_h4_breakout_ema@v1 (new): 3Y +0.38R/tr ±0.22 on 114 · 5Y +0.27R/tr ±0.18 on 168 · 10Y +0.10R/tr ±0.13 on 325
  - w52wh_long@v1 (new): 3Y +0.10R/tr ±0.16 on 85 · 5Y +0.13R/tr ±0.14 on 105 · 10Y +0.09R/tr ±0.09 on 227
  - … 3 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - island_reversal_top_wide: needs_more_data (21 events < 100)
  - island_reversal_bottom_wide: needs_more_data (AttributeError: 'NoneType' object has no attribute 'get')
  - … 1 more
- job answers: 2 new → results/jobs/<name>.md: auto-placebo-xauusd_h4_donchian-v1, auto-stress-xauusd_h4_donchian-v1
- evolver: 3 search(es) → results/EVOLVER.md: 0 kept, 3 refused, 0 error(s)
- drafts from the free agents → research/intake.jsonl: 12 archived, 17 imported, 4 invalid
- archived: 18 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **atcandle_breakout_trail** · 3Y -0.003R/tr on 1229 (not above +0.02: no edge now), 10Y -88.6R (-0.02R/tr) on 4047:
  - 2026-10-09 · **elder_impulse** · 3Y -0.103R/tr on 344 (not above +0.02: no edge now), 10Y -84.1R (-0.08R/tr) on 1017: none overa
  - … 16 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: index_orb@v1 (tests: none yet); index_orb@v2 (both tests answered); supertrend_ema200_trend@v1 (tests: none yet) … (7 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema
- 'looks broken' items: 1 → results/ARCHIVE.md: strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, ichimoku_kijun_cross, ichimoku_tk_cloud …
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inventor: since its last run (2026-10-07 12:30, c1c7d3e)
- backfill: 13 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v3 (new): 3Y +0.11R/tr ±0.14 on 313 · 5Y +0.09R/tr ±0.12 on 493 · 10Y +0.07R/tr ±0.09 on 882
  - xauusd_h4_donchian@v1 (new): 3Y +0.51R/tr ±0.24 on 103 · 5Y +0.32R/tr ±0.19 on 156 · 10Y +0.14R/tr ±0.14 on 291
  - … 10 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - island_reversal_top_wide: needs_more_data (21 events < 100)
  - island_reversal_bottom_wide: needs_more_data (AttributeError: 'NoneType' object has no attribute 'get')
  - … 1 more
- job answers: 6 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-placebo-xauusd_h4_donchian-v1 …
- evolver: 20 search(es) → results/EVOLVER.md: 0 kept, 18 refused, 2 error(s)
- drafts from the free agents → research/intake.jsonl: 25 archived, 35 imported, 6 invalid
- archived: 46 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none ov
  - 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: no
  - … 44 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 3
  - index_orb: pin ['v2'], prune ['v1'] (was -, -)
  - compendium entry index_orb v2 over v1 · 2026-10-09
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, ichimoku_kijun_cross, ichimoku_tk_cloud …
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: 28 file(s) waiting → research/inbox/free/<name>.md
- chart-patterns-part1: nothing testable → read for: leads
- chart-patterns-part2: nothing testable → read for: leads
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
- fibonacci-swing-retracement-levels: testable 2 (1 formation, 1 rule), files imported 1
- general-economic-laws: testable 10 (1 strategy, 1 formation, 8 rule), files imported 0
- london-tokyo-open-breakout-fx: testable 2 (2 formation), files imported 2
- … 7 more files: the Manager's task 4 lists them
