# SINCE · 2026-10-09

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-10 00:24, d03ce3e)
- backfill: 19 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v1: 3Y +0.12R/tr ±0.16 on 514 · 5Y +0.14R/tr ±0.12 on 868 · 10Y +0.15R/tr ±0.09 on 1687
  - supertrend_ema200_trend@v4 (new): 3Y +0.21R/tr ±0.14 on 471 · 5Y +0.14R/tr ±0.11 on 755 · 10Y +0.17R/tr ±0.09 on 1312
  - supertrend_ema200_trend@v3: 3Y +0.11R/tr ±0.14 on 313 · 5Y +0.10R/tr ±0.12 on 493 · 10Y +0.07R/tr ±0.09 on 882
  - … 16 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - nas100_turn_of_month_wide: needs_more_data (inconclusive: excess +0.07 R, q 0.556; as a trade +0.03R after costs on 218)
  - session_extreme_shallow_fade: rejected (no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.20R after costs on 8852)
- job answers: 2 new → results/jobs/<name>.md: auto-placebo-supertrend_ema200_trend-v4, auto-stress-supertrend_ema200_trend-v4
- evolver: 14 search(es) → results/EVOLVER.md: 14 kept, 0 refused, 0 error(s)
  - ema200_adx_gold_cross: nothing (no evolution: no step better on train, at full and half steps)
  - fx_ema_cross_daily_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 11 archived, 8 imported
- archived: 22 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **eurusd_london_morning_short** · 3Y -0.26R/tr ±0.14 on 1546: loses now, the interval is below 0
  - 2026-10-09 · **gbpusd_friday_london_short** · 3Y -0.278R/tr on 309 (not above +0.02: no edge now), 10Y -203.6R (-0.20R/tr) on 10
  - … 20 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 2
  - supertrend_ema200_trend: pin ['v4'], prune ['v1', 'v2', 'v3'] (was ['v2'], ['v1'])
  - compendium entry supertrend_ema200_trend v4 over v3 · 2026-10-09
- nothing new: strategies from formations

Decisions left for the Manager:
- survivors to check: index_orb@v1 (tests: none yet); index_orb@v2 (both tests answered); supertrend_ema200_trend@v1 (tests: none yet) … (8 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema
- 'looks broken' items: 1 → results/ARCHIVE.md: strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, ichimoku_kijun_cross, ichimoku_tk_cloud …
- formations inconclusive on all 10 years: cp_broadening_top_wide, nas100_turn_of_month_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide
- compendium entries marked why TODO: 1 (supertrend_ema200_trend v4 over v3 · 2026-10-09) → knowledge/compendium.md

## Inventor: since its last run (2026-10-07 12:30, c1c7d3e)
- backfill: 27 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - index_orb@v1: 3Y +0.12R/tr ±0.16 on 514 · 5Y +0.14R/tr ±0.12 on 868 · 10Y +0.15R/tr ±0.09 on 1687
  - supertrend_ema200_trend@v4 (new): 3Y +0.21R/tr ±0.14 on 471 · 5Y +0.14R/tr ±0.11 on 755 · 10Y +0.17R/tr ±0.09 on 1312
  - … 24 more
- formation verdicts: 5 new or moved → results/formations/INDEX.md:
  - island_reversal_top_wide: needs_more_data (21 events < 100)
  - cp_broadening_top_wide: needs_more_data (inconclusive: excess +0.07 R, q 0.719; as a trade -0.10R after costs on 229)
  - … 3 more
- job answers: 10 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-placebo-supertrend_ema200_trend-v4 …
- evolver: 22 search(es) → results/EVOLVER.md: 14 kept, 6 refused, 2 error(s)
  - ema200_adx_gold_cross: nothing (no evolution: no step better on train, at full and half steps)
  - fx_ema_cross_daily_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 36 archived, 50 imported, 6 invalid
- archived: 82 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none ov
  - 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: no
  - … 80 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 5
  - index_orb: pin ['v2'], prune ['v1'] (was -, -)
  - supertrend_ema200_trend: pin ['v4'], prune ['v1', 'v2', 'v3'] (was ['v2'], ['v1'])
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, ichimoku_kijun_cross, ichimoku_tk_cloud …
- formations inconclusive on all 10 years: cp_broadening_top_wide, nas100_turn_of_month_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: 34 file(s) waiting → research/inbox/free/<name>.md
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
- … 20 more files: the Manager's task 4 lists them
