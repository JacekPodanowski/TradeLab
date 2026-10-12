# SINCE · 2026-10-12

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-12 11:09, f706a9d)
- backfill: 17 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v7 (new): 3Y +0.21R/tr ±0.14 on 471 · 5Y +0.14R/tr ±0.11 on 755 · 10Y +0.17R/tr ±0.09 on 1312
  - keltner_breakout@v1 (new): 3Y +0.07R/tr ±0.05 on 1641 · 5Y +0.04R/tr ±0.04 on 2660 · 10Y +0.03R/tr ±0.03 on 4926
  - ger40_h1_dual_ma_long_trend@v3 (new): 3Y +0.17R/tr ±0.11 on 283 · 5Y +0.10R/tr ±0.08 on 477 · 10Y +0.08R/tr ±0.05 on 950
  - … 14 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - ib_midpoint_reversal: rejected (no edge: excess -0.03 R, 90% CI top +0.03 < 0.1; as a trade -0.12R after costs on 1241)
- job answers: 16 new → results/jobs/<name>.md: auto-placebo-ger40_four_ema_long-v1, auto-placebo-ger40_four_ema_long-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v2 …
- evolver: 8 search(es) → results/EVOLVER.md: 7 kept, 1 refused, 0 error(s)
  - ger40_four_ema_long: nothing (no evolution: no step better on train, at full and half steps)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 11 archived, 22 imported, 1 invalid
- archived: 14 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-12 · **ger40_daily_sma_adx_long** · 5Y -0.082R/tr on 145 (not above +0.02: no edge now), 10Y -45.6R (-0.15R/tr) on 311: 
  - 2026-10-12 · **dual_thrust** · 3Y -0.05R/tr ±0.03 on 6618: loses now, the interval is below 0
  - … 12 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 5
  - supertrend_ema200_trend: pin ['v7'], prune ['v1', 'v2', 'v3', 'v4', 'v5', 'v6'] (was ['v4'], ['v1', 'v2', 'v3', 'v5', 'v6'])
  - worked.md entry index_orb v2 over v1 · 2026-10-09
- strategies made from formations: lw_vol_breakout_f → strategies/

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_four_ema_long@v1 (both tests answered) … (28 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 6 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte; strategy xauusd_quiet_donchian: v1: 24 trades over 10Y (under 100): un …
- archive rule lists 2 strategy family(ies), 0 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide
- worked.md entries marked why TODO: 1 (supertrend_ema200_trend v7 over v4 · 2026-10-12) → knowledge/worked.md

## Inventor: since its last run (2026-10-12 12:41, 24ad9d3)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v7 (new): 3Y +0.21R/tr ±0.14 on 471 · 5Y +0.14R/tr ±0.11 on 755 · 10Y +0.17R/tr ±0.09 on 1312
  - keltner_breakout@v1 (new): 3Y +0.07R/tr ±0.05 on 1641 · 5Y +0.04R/tr ±0.04 on 2660 · 10Y +0.03R/tr ±0.03 on 4926
  - ger40_h1_dual_ma_long_trend@v3 (new): 3Y +0.17R/tr ±0.11 on 283 · 5Y +0.10R/tr ±0.08 on 477 · 10Y +0.08R/tr ±0.05 on 950
  - … 6 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - ib_midpoint_reversal: rejected (no edge: excess -0.03 R, 90% CI top +0.03 < 0.1; as a trade -0.12R after costs on 1241)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-ger40_four_ema_long-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v3 …
- evolver: 4 search(es) → results/EVOLVER.md: 4 kept, 0 refused, 0 error(s)
  - ger40_four_ema_long: nothing (no evolution: no step better on train, at full and half steps)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 10 archived, 13 imported, 1 invalid
- archived: 13 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-12 · **dual_thrust** · 3Y -0.05R/tr ±0.03 on 6618: loses now, the interval is below 0
  - 2026-10-12 · **stc_cycle_reversal** · 3Y -0.007R/tr on 2643 (not above +0.02: no edge now), 10Y -470.0R (-0.06R/tr) on 8348: non
  - … 11 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - supertrend_ema200_trend: pin ['v7'], prune ['v1', 'v2', 'v3', 'v4', 'v5', 'v6'] (was ['v4'], ['v1', 'v2', 'v3', 'v5', 'v6'])
  - worked.md entry supertrend_ema200_trend v7 over v4 · 2026-10-12
- strategies made from formations: lw_vol_breakout_f → strategies/

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inbox: 15 file(s) waiting → research/inbox/free/<name>.md
- explore-20261012-1215: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261012-1233: testable 5 (4 strategy, 1 rule), files imported 3
- explore-20261012-1253: testable 3 (2 formation, 1 rule), files imported 2
- explore-20261012-1305: testable 3 (1 strategy, 1 formation, 1 rule), files imported 1
- explore-20261012-1345: testable 1 (1 formation), files imported 1
- explore-20261012-1403: testable 1 (1 formation), files imported 1
- explore-20261012-1423: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261012-1441: testable 1 (1 strategy), files imported 0
- explore-20261012-1458: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261012-1511: testable 2 (2 strategy), files imported 2
- ger40-dax-intraday-long-trend-variants: testable 4 (4 strategy), files imported 4
- gold-d1-turtle-and-channel-exits-numbers: testable 3 (2 strategy, 1 rule), files imported 1
- index-overnight-and-trend-hold-rules: testable 3 (3 rule), files imported 0
- sol-eth-h4-d1-rules-with-fees: testable 3 (1 strategy, 2 rule), files imported 1
- … 1 more files: the Manager's task 4 lists them
