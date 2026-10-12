# SINCE · 2026-10-12

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-12 11:09, f706a9d)
- backfill: 16 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v7 (new): 3Y +0.21R/tr ±0.14 on 471 · 5Y +0.14R/tr ±0.11 on 755 · 10Y +0.17R/tr ±0.09 on 1312
  - ger40_h1_dual_ma_long_trend@v3 (new): 3Y +0.17R/tr ±0.11 on 283 · 5Y +0.10R/tr ±0.08 on 477 · 10Y +0.08R/tr ±0.05 on 950
  - ger40_h1_dual_ma_long_trend@v2 (new): 3Y +0.25R/tr ±0.13 on 283 · 5Y +0.15R/tr ±0.10 on 477 · 10Y +0.08R/tr ±0.07 on 950
  - … 13 more
- job answers: 10 new → results/jobs/<name>.md: auto-placebo-ger40_four_ema_long-v1, auto-placebo-ger40_four_ema_long-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v2 …
- evolver: 6 search(es) → results/EVOLVER.md: 5 kept, 1 refused, 0 error(s)
  - ger40_four_ema_long: nothing (no evolution: no step better on train, at full and half steps)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 2 archived, 12 imported
- archived: 2 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-12 · **ger40_daily_sma_adx_long** · 5Y -0.082R/tr on 145 (not above +0.02: no edge now), 10Y -45.6R (-0.15R/tr) on 311: 
  - 2026-10-12 · **dual_thrust** · 3Y -0.05R/tr ±0.03 on 6618: loses now, the interval is below 0
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 3
  - worked.md entry index_orb v2 over v1 · 2026-10-09
  - worked.md entry supertrend_ema200_trend v2 over v1 · 2026-10-07
- nothing new: formation verdicts, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_four_ema_long@v1 (both tests answered) … (28 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 6 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte; strategy xauusd_quiet_donchian: v1: 24 trades over 10Y (under 100): un …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inventor: since its last run (2026-10-12 12:41, 24ad9d3)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v7 (new): 3Y +0.21R/tr ±0.14 on 471 · 5Y +0.14R/tr ±0.11 on 755 · 10Y +0.17R/tr ±0.09 on 1312
  - ger40_h1_dual_ma_long_trend@v3 (new): 3Y +0.17R/tr ±0.11 on 283 · 5Y +0.10R/tr ±0.08 on 477 · 10Y +0.08R/tr ±0.05 on 950
  - ger40_h1_dual_ma_long_trend@v2 (new): 3Y +0.25R/tr ±0.13 on 283 · 5Y +0.15R/tr ±0.10 on 477 · 10Y +0.08R/tr ±0.07 on 950
  - … 5 more
- job answers: 6 new → results/jobs/<name>.md: auto-placebo-ger40_four_ema_long-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v3 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 1 archived, 3 imported
- archived: 1 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-12 · **dual_thrust** · 3Y -0.05R/tr ±0.03 on 6618: loses now, the interval is below 0
- nothing new: formation verdicts, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inbox: 7 file(s) waiting → research/inbox/free/<name>.md
- explore-20261012-1215: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261012-1233: testable 5 (4 strategy, 1 rule), files imported 3
- ger40-dax-intraday-long-trend-variants: testable 4 (4 strategy), files imported 4
- gold-d1-turtle-and-channel-exits-numbers: testable 3 (2 strategy, 1 rule), files imported 1
- index-overnight-and-trend-hold-rules: testable 3 (3 rule), files imported 0
- sol-eth-h4-d1-rules-with-fees: testable 3 (1 strategy, 2 rule), files imported 1
- xagusd-silver-h4-d1-trend-rules: testable 2 (2 strategy), files imported 1
