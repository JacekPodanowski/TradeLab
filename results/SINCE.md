# SINCE · 2026-10-09

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-07 06:14, bdd9203)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v2 (new): 3Y +0.11R/tr ±0.08 on 471 · 5Y +0.08R/tr ±0.07 on 755 · 10Y +0.09R/tr ±0.06 on 1312
  - supertrend_ema200_trend@v3 (new): 3Y +0.11R/tr ±0.14 on 313 · 5Y +0.09R/tr ±0.12 on 493 · 10Y +0.07R/tr ±0.09 on 882
  - … 6 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - liquidity_sweep_bos: needs_more_data (93 events < 100)
  - liquidity_sweep_bos_wide: rejected (no edge: excess -0.01 R, 90% CI top +0.09 < 0.1; as a trade -0.27R after costs on 317)
- job answers: 6 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v2, auto-placebo-supertrend_ema200_trend-v3 …
- evolver: 17 search(es) → results/EVOLVER.md: 0 kept, 15 refused, 2 error(s)
- drafts from the free agents → research/intake.jsonl: 12 archived, 15 imported, 2 invalid
- archived: 27 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none ov
  - 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: no
  - … 25 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 4
  - index_orb: pin ['v2'], prune ['v1'] (was -, -)
  - supertrend_ema200_trend: pin ['v2'], prune ['v1'] (was -, -)
- nothing new: strategies from formations

Decisions left for the Manager:
- survivors to check: index_orb@v1 (tests: none yet); index_orb@v2 (both tests answered); supertrend_ema200_trend@v1 (tests: none yet) … (5 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): none
- 'looks broken' items: none
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_midday_long, nas100_orb30_break, opening_range_breakout …
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide
- compendium entries marked why TODO: 1 (index_orb v2 over v1 · 2026-10-09) → knowledge/compendium.md

## Inventor: since its last run (2026-10-07 12:30, c1c7d3e)
- backfill: 7 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v3 (new): 3Y +0.11R/tr ±0.14 on 313 · 5Y +0.09R/tr ±0.12 on 493 · 10Y +0.07R/tr ±0.09 on 882
  - nas100_midday_long@v1 (new): 3Y +0.03R/tr ±0.03 on 1541 · 5Y +0.02R/tr ±0.02 on 2574 · 10Y -0.00R/tr ±0.02 on 5144
  - … 4 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - liquidity_sweep_bos: needs_more_data (93 events < 100)
  - liquidity_sweep_bos_wide: rejected (no edge: excess -0.01 R, 90% CI top +0.09 < 0.1; as a trade -0.27R after costs on 317)
- job answers: 4 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-stress-index_orb-v2 …
- evolver: 17 search(es) → results/EVOLVER.md: 0 kept, 15 refused, 2 error(s)
- drafts from the free agents → research/intake.jsonl: 12 archived, 15 imported, 2 invalid
- archived: 27 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none ov
  - 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: no
  - … 25 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 3
  - index_orb: pin ['v2'], prune ['v1'] (was -, -)
  - compendium entry index_orb v2 over v1 · 2026-10-09
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_midday_long, nas100_orb30_break, opening_range_breakout …
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: 26 file(s) waiting → research/inbox/free/<name>.md
- best-broker-for-automated-trading: testable 1 (1 rule), files imported 0
- broker-costs-comparison: testable 4 (4 rule), files imported 0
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
- explore-20261007-1707: testable 4 (2 strategy, 2 formation), files imported 0
- explore-20261007-1724: testable 4 (3 strategy, 1 formation), files imported 0
- explore-20261007-1744: testable 1 (1 formation), files imported 0
- explore-20261007-1813: testable 3 (1 strategy, 2 formation), files imported 0
- explore-20261007-1826: testable 2 (2 strategy), files imported 0
- explore-20261007-1857: testable 5 (3 strategy, 1 formation, 1 rule), files imported 0
- … 7 more files: the Manager's task 4 lists them
