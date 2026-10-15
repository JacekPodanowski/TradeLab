# SINCE · 2026-10-15

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, 1-3 hours VPS only (at the measured speed).

## Manager: since its last run (2026-10-15 11:19, fd42814)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v11 (new): 3Y +0.32R/tr ±0.21 on 247 · 5Y +0.23R/tr ±0.15 on 381 · 10Y +0.20R/tr ±0.11 on 707
  - pension_rebalance_month_end@v1 (new): 3Y -0.04R/tr ±0.09 on 130 · 5Y running · 10Y running
  - tokyo_fix_gotobi@v2 (new): 3Y +0.13R/tr ±0.05 on 639 · 5Y running · 10Y running
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - silver_lags_gold_daily_break: needs_more_data (91 events < 100)
  - index_daily_band_break_fade: rejected (no edge: excess -0.08 R, 90% CI top +0.01 < 0.1; as a trade -0.09R after costs on 1426)
- job answers: 2 new → results/jobs/<name>.md: auto-regime-bb_rsi_mean_reversion_h4-v2, auto-regime-envelope_reversion_index-v1
- drafts from the free agents → research/intake.jsonl: 1 archived
- archived: 1 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-15 · **flip_retest_close_break** · rejected; 88,553 events; excess -0.00 R; as a trade -0.24R after costs on 148,681
- nothing new: evolver searches, version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (52 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 8 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy index_event_day_ftse_uk100: v1: 80 trades over 10Y (under 100 …
- archive rule lists 0 strategy family(ies), 1 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inventor: since its last run (2026-10-15 12:19, 736718d)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v11 (new): 3Y +0.32R/tr ±0.21 on 247 · 5Y +0.23R/tr ±0.15 on 381 · 10Y +0.20R/tr ±0.11 on 707
  - pension_rebalance_month_end@v1 (new): 3Y -0.04R/tr ±0.09 on 130 · 5Y running · 10Y running
  - tokyo_fix_gotobi@v2 (new): 3Y +0.13R/tr ±0.05 on 639 · 5Y running · 10Y running
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - silver_lags_gold_daily_break: needs_more_data (91 events < 100)
  - index_daily_band_break_fade: rejected (no edge: excess -0.08 R, 90% CI top +0.01 < 0.1; as a trade -0.09R after costs on 1426)
- job answers: 2 new → results/jobs/<name>.md: auto-regime-bb_rsi_mean_reversion_h4-v2, auto-regime-envelope_reversion_index-v1
- nothing new: evolver searches, imports, archived, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inbox: nothing waiting
