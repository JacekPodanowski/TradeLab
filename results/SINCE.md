# SINCE · 2026-10-09

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-09 18:10, bf566c0)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2: 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v2: 3Y +0.11R/tr ±0.08 on 471 · 5Y +0.08R/tr ±0.07 on 755 · 10Y +0.10R/tr ±0.06 on 1312
  - opex_week_long@v1 (new): 3Y running · 5Y running · 10Y running
  - … 1 more
- formation verdicts: 9 new or moved → results/formations/INDEX.md:
  - cp_head_and_shoulders_bottom: needs_more_data (inconclusive: excess +0.08 R, q 0.444; as a trade -0.04R after costs on 413)
  - cp_broadening_top_wide: needs_more_data (inconclusive: excess +0.07 R, q 0.719; as a trade -0.10R after costs on 229)
  - … 7 more
- drafts from the free agents → research/intake.jsonl: 5 imported
- archived: 9 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **cp_123_trend_change** · rejected; 10,201 events; excess +0.02 R; as a trade -0.10R after costs on 10,787
  - 2026-10-09 · **cp_continuation_gap** · rejected; 583 events; excess +0.01 R; as a trade -0.13R after costs on 634
  - … 7 more
- nothing new: job answers, evolver searches, version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: index_orb@v2 (both tests answered); supertrend_ema200_trend@v1 (tests: none yet); supertrend_ema200_trend@v2 (both tests answered) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): none
- 'looks broken' items: none
- archive rule lists 0 strategy family(ies), 5 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_orb30_break, xauusd_asia_drift
- formations inconclusive on all 10 years: cp_broadening_top_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inventor: since its last run (2026-10-07 12:30, c1c7d3e)
- backfill: 22 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v2: 3Y +0.11R/tr ±0.08 on 471 · 5Y +0.08R/tr ±0.07 on 755 · 10Y +0.10R/tr ±0.06 on 1312
  - supertrend_ema200_trend@v1: 3Y +0.09R/tr ±0.07 on 639 · 5Y +0.04R/tr ±0.05 on 1004 · 10Y +0.05R/tr ±0.05 on 1754
  - … 19 more
- formation verdicts: 11 new or moved → results/formations/INDEX.md:
  - island_reversal_top_wide: needs_more_data (21 events < 100)
  - cp_head_and_shoulders_bottom: needs_more_data (inconclusive: excess +0.08 R, q 0.444; as a trade -0.04R after costs on 413)
  - … 9 more
- job answers: 8 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-placebo-xauusd_h4_breakout_ema-v1 …
- evolver: 20 search(es) → results/EVOLVER.md: 0 kept, 18 refused, 2 error(s)
- drafts from the free agents → research/intake.jsonl: 25 archived, 42 imported, 6 invalid
- archived: 55 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none ov
  - 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: no
  - … 53 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 3
  - index_orb: pin ['v2'], prune ['v1'] (was -, -)
  - compendium entry index_orb v2 over v1 · 2026-10-09
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): fx_ema_cross_daily_trend, ger40_orb, nas100_orb30_break, xauusd_asia_drift
- formations inconclusive on all 10 years: cp_broadening_top_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: 29 file(s) waiting → research/inbox/free/<name>.md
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
- explore-20261009-1754: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261009-1819: testable 3 (2 formation, 1 rule), files imported 2
- fibonacci-swing-retracement-levels: testable 2 (1 formation, 1 rule), files imported 1
- general-economic-laws: testable 10 (1 strategy, 1 formation, 8 rule), files imported 0
- london-tokyo-open-breakout-fx: testable 2 (2 formation), files imported 2
- … 7 more files: the Manager's task 4 lists them
