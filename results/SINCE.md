# SINCE · 2026-10-09

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-09 17:28, 4952826)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - w52wh_long@v1 (new): 3Y +0.10R/tr ±0.16 on 85 · 5Y +0.13R/tr ±0.14 on 105 · 10Y +0.09R/tr ±0.09 on 227
  - ichimoku_kijun_cross@v1 (new): 3Y +0.04R/tr ±0.12 on 405 · 5Y +0.05R/tr ±0.09 on 677 · 10Y -0.01R/tr ±0.06 on 1374
  - atcandle_breakout_trail@v1 (new): 3Y -0.00R/tr ±0.09 on 1229 · 5Y +0.04R/tr ±0.07 on 2079 · 10Y -0.02R/tr ±0.05 on 4047
  - … 1 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - xauusd_m1_sweep_reclaim: rejected (no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.34R after costs on 13909)
- drafts from the free agents → research/intake.jsonl: 2 archived, 11 imported, 4 invalid
- archived: 6 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **btc_expiry_reversal** · rejected; 1,122 events; excess +0.06 R; as a trade -0.46R after costs on 1,122
  - 2026-10-09 · **h_btc_expiry_reversal** · rejected; 2,556 events; excess +0.01 R; as a trade -0.55R after costs on 2,524
  - … 4 more
- nothing new: job answers, evolver searches, version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: index_orb@v1 (tests: none yet); index_orb@v2 (both tests answered); supertrend_ema200_trend@v1 (tests: none yet) … (5 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): none
- 'looks broken' items: none
- archive rule lists 1 strategy family(ies), 1 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, ichimoku_kijun_cross, nas100_midday_long …
- formations inconclusive on all 10 years: pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inventor: since its last run (2026-10-07 12:30, c1c7d3e)
- backfill: 10 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v2 (new): 3Y +0.13R/tr ±0.16 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.16R/tr ±0.09 on 1676
  - supertrend_ema200_trend@v3 (new): 3Y +0.11R/tr ±0.14 on 313 · 5Y +0.09R/tr ±0.12 on 493 · 10Y +0.07R/tr ±0.09 on 882
  - w52wh_long@v1 (new): 3Y +0.10R/tr ±0.16 on 85 · 5Y +0.13R/tr ±0.14 on 105 · 10Y +0.09R/tr ±0.09 on 227
  - … 7 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - xauusd_m1_sweep_reclaim: rejected (no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.34R after costs on 13909)
- job answers: 4 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-stress-index_orb-v2 …
- evolver: 17 search(es) → results/EVOLVER.md: 0 kept, 15 refused, 2 error(s)
- drafts from the free agents → research/intake.jsonl: 14 archived, 26 imported, 6 invalid
- archived: 33 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none ov
  - 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: no
  - … 31 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 3
  - index_orb: pin ['v2'], prune ['v1'] (was -, -)
  - compendium entry index_orb v2 over v1 · 2026-10-09
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, ichimoku_kijun_cross, nas100_midday_long …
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
- explore-20261007-1707: testable 4 (2 strategy, 2 formation), files imported 2
- explore-20261007-1724: testable 4 (3 strategy, 1 formation), files imported 1
- explore-20261007-1744: testable 1 (1 formation), files imported 0
- explore-20261007-1813: testable 3 (1 strategy, 2 formation), files imported 0
- explore-20261007-1826: testable 2 (2 strategy), files imported 1
- explore-20261007-1857: testable 5 (3 strategy, 1 formation, 1 rule), files imported 3
- explore-20261007-1924: testable 5 (2 strategy, 2 formation, 1 rule), files imported 4
- general-economic-laws: testable 10 (1 strategy, 1 formation, 8 rule), files imported 0
- nasdaq-open-slippage-evidence: testable 3 (3 rule), files imported 0
- pepperstone-vs-ic-markets: testable 3 (3 rule), files imported 0
- placebo-and-edge-or-luck-tests-in-practice: testable 5 (5 rule), files imported 0
- quantconnect-strategy-library-fx-gold-indices: testable 3 (2 strategy, 1 rule), files imported 0
- slow-fx-carry-trend-gold-swing-rules: testable 4 (2 strategy, 2 rule), files imported 0
