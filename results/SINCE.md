# SINCE · 2026-10-13

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-12 23:22, 3c40060)
- backfill: 5 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - ichimoku_gold_breakout@v1 (new): 3Y +0.15R/tr ±0.12 on 347 · 5Y +0.06R/tr ±0.10 on 547 · 10Y +0.04R/tr ±0.07 on 1050
  - rsi2_index_cfd_dip@v1 (new): 3Y +0.13R/tr ±0.13 on 89 · 5Y +0.09R/tr ±0.12 on 117 · 10Y +0.04R/tr ±0.09 on 212
  - three_down_close_50sma@v1 (new): 3Y +0.26R/tr ±0.22 on 41 · 5Y +0.24R/tr ±0.20 on 70 · 10Y +0.04R/tr ±0.14 on 136
  - … 2 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - outside_day_reversal: needs_more_data → rejected (no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.26R after costs on 3812)
- drafts from the free agents → research/intake.jsonl: 2 archived, 6 imported
- archived: 2 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **ichimoku_cloud_confluence** · 3Y -0.23R/tr ±0.15 on 1121: loses now, the interval is below 0
  - 2026-10-13 · **outside_day_reversal** · rejected; 3,884 events; excess +0.00 R; as a trade -0.26R after costs on 3,812
- nothing new: job answers, evolver searches, version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_four_ema_long@v1 (both tests answered) … (29 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 4 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte; strategy xrp_d1_adx_directional: v1: 59 trades over 10Y (under 100): u …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inventor: since its last run (2026-10-12 12:41, 24ad9d3)
- backfill: 12 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v7 (new): 3Y +0.21R/tr ±0.14 on 471 · 5Y +0.14R/tr ±0.11 on 755 · 10Y +0.17R/tr ±0.09 on 1312
  - keltner_breakout@v1 (new): 3Y +0.07R/tr ±0.05 on 1641 · 5Y +0.04R/tr ±0.04 on 2660 · 10Y +0.03R/tr ±0.03 on 4926
  - ger40_h1_dual_ma_long_trend@v3 (new): 3Y +0.17R/tr ±0.11 on 283 · 5Y +0.10R/tr ±0.08 on 477 · 10Y +0.08R/tr ±0.05 on 950
  - … 9 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - outside_day_reversal: needs_more_data → rejected (no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.26R after costs on 3812)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-ger40_four_ema_long-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v3 …
- evolver: 4 search(es) → results/EVOLVER.md: 4 kept, 0 refused, 0 error(s)
  - ger40_four_ema_long: nothing (no evolution: no step better on train, at full and half steps)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 14 archived, 19 imported, 1 invalid
- archived: 19 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-12 · **dual_thrust** · 3Y -0.05R/tr ±0.03 on 6618: loses now, the interval is below 0
  - 2026-10-12 · **stc_cycle_reversal** · 3Y -0.007R/tr on 2643 (not above +0.02: no edge now), 10Y -470.0R (-0.06R/tr) on 8348: non
  - … 17 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - supertrend_ema200_trend: pin ['v7'], prune ['v1', 'v2', 'v3', 'v4', 'v5', 'v6'] (was ['v4'], ['v1', 'v2', 'v3', 'v5', 'v6'])
  - worked.md entry supertrend_ema200_trend v7 over v4 · 2026-10-12
- strategies made from formations: lw_vol_breakout_f → strategies/

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inbox: 2 file(s) waiting → research/inbox/free/<name>.md
- ichimoku-and-cloud-rules-gold-indices-with-costs: testable 5 (4 strategy, 1 rule), files imported 4
- index-daily-dip-buy-rules-after-costs: testable 3 (2 strategy, 1 rule), files imported 2
