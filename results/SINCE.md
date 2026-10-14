# SINCE · 2026-10-14

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-13 23:17, a7d4ad5)
- backfill: 12 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v5 (new): 3Y +0.13R/tr ±0.08 on 1919 · 5Y +0.09R/tr ±0.06 on 3093 · 10Y +0.07R/tr ±0.05 on 5674
  - keltner_breakout@v6 (new): 3Y +0.14R/tr ±0.08 on 1180 · 5Y +0.10R/tr ±0.06 on 1860 · 10Y +0.07R/tr ±0.05 on 3454
  - supertrend_ema200_trend@v8 (new): 3Y +0.24R/tr ±0.16 on 471 · 5Y +0.16R/tr ±0.13 on 755 · 10Y +0.18R/tr ±0.11 on 1312
  - … 9 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - opening_week_tuesday_tell: needs_more_data (inconclusive: excess +0.05 R, q 0.914; as a trade -0.05R after costs on 252)
  - opening_week_tuesday_tell_wide: rejected (no edge: excess -0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 12892)
- job answers: 24 new → results/jobs/<name>.md: auto-placebo-envelope_reversion_index-v1, auto-placebo-gold_h4_donchian_2r-v1, auto-placebo-golden_master-v7 …
- evolver: 7 search(es) → results/EVOLVER.md: 7 kept, 0 refused, 0 error(s)
  - envelope_reversion_index: nothing (no evolution: no step better on train, at full and half steps)
  - gold_h4_donchian_2r: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 16 archived, 23 imported, 1 invalid
- archived: 17 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-14 · **fib_retracement_pullback** · 3Y -0.07R/tr ±0.05 on 1435: loses now, the interval is below 0
  - 2026-10-14 · **dax_h4_trend_ma200_macd** · 3Y -0.020R/tr on 658 (not above +0.02: no edge now), 10Y -85.2R (-0.04R/tr) on 2293: 
  - … 15 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (46 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 7 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy eurusd_dom16_long: v1: 85 trades over 10Y (under 100): untest …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, eurusd_dom16_long …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inventor: since its last run (2026-10-14 00:19, aeefef8)
- backfill: 12 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v5 (new): 3Y +0.13R/tr ±0.08 on 1919 · 5Y +0.09R/tr ±0.06 on 3093 · 10Y +0.07R/tr ±0.05 on 5674
  - keltner_breakout@v6 (new): 3Y +0.14R/tr ±0.08 on 1180 · 5Y +0.10R/tr ±0.06 on 1860 · 10Y +0.07R/tr ±0.05 on 3454
  - supertrend_ema200_trend@v8 (new): 3Y +0.24R/tr ±0.16 on 471 · 5Y +0.16R/tr ±0.13 on 755 · 10Y +0.18R/tr ±0.11 on 1312
  - … 9 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - opening_week_tuesday_tell: needs_more_data (inconclusive: excess +0.05 R, q 0.914; as a trade -0.05R after costs on 252)
  - opening_week_tuesday_tell_wide: rejected (no edge: excess -0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 12892)
- job answers: 24 new → results/jobs/<name>.md: auto-placebo-envelope_reversion_index-v1, auto-placebo-gold_h4_donchian_2r-v1, auto-placebo-golden_master-v7 …
- evolver: 7 search(es) → results/EVOLVER.md: 7 kept, 0 refused, 0 error(s)
  - envelope_reversion_index: nothing (no evolution: no step better on train, at full and half steps)
  - gold_h4_donchian_2r: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 16 archived, 23 imported, 1 invalid
- archived: 17 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-14 · **fib_retracement_pullback** · 3Y -0.07R/tr ±0.05 on 1435: loses now, the interval is below 0
  - 2026-10-14 · **dax_h4_trend_ma200_macd** · 3Y -0.020R/tr on 658 (not above +0.02: no edge now), 10Y -85.2R (-0.04R/tr) on 2293: 
  - … 15 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, eurusd_dom16_long …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inbox: 17 file(s) waiting → research/inbox/free/<name>.md
- explore-20261014-0046: nothing testable → read for: tools
- explore-20261014-0105: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261014-0115: testable 2 (1 formation, 1 rule), files imported 1
- explore-20261014-0138: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261014-0155: testable 2 (2 formation), files imported 2
- explore-20261014-0220: testable 3 (2 strategy, 1 formation), files imported 3
- explore-20261014-0239: testable 2 (1 strategy, 1 rule), files imported 2
- explore-20261014-0258: testable 1 (1 strategy), files imported 1
- explore-20261014-0337: testable 1 (1 rule), files imported 0
- explore-20261014-0355: nothing testable → read for: leads
- fibonacci-retracement-reaction-vs-random: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- levels-touch-count-and-age-effect: testable 3 (2 formation, 1 rule), files imported 2
- low-turnover-index-trend-rules-after-costs: testable 3 (2 strategy, 1 rule), files imported 1
- method-evolutionary-search-step-rules: testable 2 (2 rule), files imported 0
- method-price-path-clustering-before-moves: testable 1 (1 formation), files imported 0
- mql5-codebase-gold-index-h1-h4-scan: testable 3 (3 strategy), files imported 3
- prorealcode-index-fx-h1-strategy-scan: testable 4 (4 strategy), files imported 1
