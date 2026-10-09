# SINCE · 2026-10-09

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-07 06:14, bdd9203)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v2 (new): 3Y +0.11R/tr ±0.08 on 471 · 5Y +0.08R/tr ±0.07 on 755 · 10Y +0.09R/tr ±0.06 on 1312
  - supertrend_ema200_trend@v3 (new): 3Y +0.11R/tr ±0.14 on 313 · 5Y +0.09R/tr ±0.12 on 493 · 10Y +0.07R/tr ±0.09 on 882
  - … 6 more
- formation verdicts: 4 new or moved → results/formations/INDEX.md:
  - nas100_turn_of_month_wide: needs_more_data → rejected (no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.01R after costs on 1558)
  - d1_level_break_h4_wide: needs_more_data → rejected (doesn't pay: excess +0.04 R (q 0.556), but as a trade -0.11R after costs, 90% CI top -0.07)
  - … 2 more
- job answers: 6 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v2, auto-placebo-supertrend_ema200_trend-v3 …
- evolver: 6 search(es) → results/EVOLVER.md: 0 kept, 4 refused, 2 error(s)
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 2
  - supertrend_ema200_trend: pin ['v2'], prune ['v1'] (was -, -)
  - compendium entry supertrend_ema200_trend v2 over v1 · 2026-10-07
- nothing new: archived
- not built yet (fills in when it lands): imports (T-64), strategies from formations (T-72)

Decisions left for the Manager:
- survivors to check: index_orb@v1 (tests: none yet); index_orb@v2 (both tests answered); supertrend_ema200_trend@v1 (tests: none yet) … (5 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived: not built yet (T-64)
- 'looks broken' items (0 trades, untestable, one-month trades): not built yet (T-68)
- archive rule lists 4 strategy family(ies), 9 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_orb30_break, tsmom_12m, xauusd_asia_drift
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inventor: since its last run (2026-10-07 12:30, c1c7d3e)
- backfill: 6 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v3 (new): 3Y +0.11R/tr ±0.14 on 313 · 5Y +0.09R/tr ±0.12 on 493 · 10Y +0.07R/tr ±0.09 on 882
  - d1_breakout_55_h4@v1 (new): 3Y -0.01R/tr ±0.22 on 211 · 5Y -0.13R/tr ±0.15 on 350 · 10Y -0.03R/tr ±0.19 on 625
  - … 3 more
- formation verdicts: 4 new or moved → results/formations/INDEX.md:
  - nas100_turn_of_month_wide: needs_more_data → rejected (no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.01R after costs on 1558)
  - d1_level_break_h4_wide: needs_more_data → rejected (doesn't pay: excess +0.04 R (q 0.556), but as a trade -0.11R after costs, 90% CI top -0.07)
  - … 2 more
- job answers: 4 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-stress-index_orb-v2 …
- evolver: 2 search(es) → results/EVOLVER.md: 0 kept, 0 refused, 2 error(s)
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 1
  - compendium entry supertrend_ema200_trend v2 over v1 · 2026-10-07
- nothing new: archived
- not built yet (fills in when it lands): imports (T-64), strategies from formations (T-72)

Decisions left for the Inventor:
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_orb30_break, tsmom_12m, xauusd_asia_drift
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: 26 file(s) waiting → research/inbox/free/<name>.md
- best-broker-for-automated-trading: testable 1 (1 rule)
- broker-costs-comparison: testable 4 (4 rule)
- chart-patterns-part1: nothing testable → read for: leads
- chart-patterns-part2: nothing testable → read for: leads
- explore-20261007-1203: testable 2 (1 strategy, 1 rule)
- explore-20261007-1240: testable 2 (2 strategy)
- explore-20261007-1304: testable 2 (2 formation)
- explore-20261007-1331: testable 2 (1 strategy, 1 formation)
- explore-20261007-1413: testable 2 (1 formation, 1 rule)
- explore-20261007-1453: testable 2 (1 strategy, 1 rule)
- explore-20261007-1521: testable 2 (2 strategy)
- explore-20261007-1544: testable 3 (2 strategy, 1 formation, 1 rule)
- explore-20261007-1639: testable 1 (1 strategy)
- explore-20261007-1707: testable 4 (2 strategy, 2 formation)
- explore-20261007-1724: testable 4 (3 strategy, 1 formation)
- explore-20261007-1744: testable 1 (1 formation)
- explore-20261007-1813: testable 3 (1 strategy, 2 formation)
- explore-20261007-1826: testable 2 (2 strategy)
- explore-20261007-1857: testable 5 (3 strategy, 1 formation, 1 rule)
- explore-20261007-1924: testable 5 (2 strategy, 2 formation, 1 rule)
- general-economic-laws: testable 10 (1 strategy, 1 formation, 8 rule)
- nasdaq-open-slippage-evidence: testable 3 (3 rule)
- pepperstone-vs-ic-markets: testable 3 (3 rule)
- placebo-and-edge-or-luck-tests-in-practice: testable 5 (5 rule)
- quantconnect-strategy-library-fx-gold-indices: testable 3 (2 strategy, 1 rule)
- slow-fx-carry-trend-gold-swing-rules: testable 4 (2 strategy, 2 rule)
