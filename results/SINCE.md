# SINCE · 2026-10-13

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-13 11:18, 99f17b0)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi@v1 (new): 3Y +0.18R/tr ±0.05 on 492 · 5Y +0.17R/tr ±0.04 on 813 · 10Y +0.08R/tr ±0.02 on 1629
  - concretum_donchian_trend@v1 (new): 3Y +1.14R/tr ±1.16 on 16 · 5Y +0.20R/tr ±0.72 on 29 · 10Y +2.81R/tr ±3.03 on 41
  - crypto_ma_momentum_d1@v1 (new): 3Y +0.28R/tr ±0.46 on 59 · 5Y +0.12R/tr ±0.30 on 95 · 10Y +0.64R/tr ±0.98 on 138
  - … 5 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - d1_breakout_reading_fade: rejected (no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.10R after costs on 3942)
- job answers: 2 new → results/jobs/<name>.md: auto-placebo-gold_friday_calendar_long-v1, auto-stress-gold_friday_calendar_long-v1
- evolver: 5 search(es) → results/EVOLVER.md: 3 kept, 2 refused, 0 error(s)
  - gold_friday_calendar_long: nothing (no evolution: no step better on train, at full and half steps)
  - gold_friday_reversal: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 2 archived, 11 imported
- archived: 2 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **vol_regime_momentum_d1** · 3Y +0.006R/tr on 1099 (not above +0.02: no edge now), 10Y -7.9R (-0.00R/tr) on 2752: n
  - 2026-10-13 · **third_friday_intraday_reversal** · rejected; 234 events; excess +0.07 R; as a trade -0.14R after costs on 234
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_four_ema_long@v1 (both tests answered) … (37 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 5 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte …
- archive rule lists 1 strategy family(ies), 1 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06, disc_usdjpy_h1_252699_up06 …

## Inventor: since its last run (2026-10-13 00:17, 7d22e14)
- backfill: 22 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v3 (new): 3Y +0.11R/tr ±0.07 on 1748 · 5Y +0.07R/tr ±0.05 on 2831 · 10Y +0.05R/tr ±0.04 on 5209
  - index_orb@v4 (new): 3Y +0.11R/tr ±0.15 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.15R/tr ±0.09 on 1676
  - tokyo_fix_gotobi@v1 (new): 3Y +0.18R/tr ±0.05 on 492 · 5Y +0.17R/tr ±0.04 on 813 · 10Y +0.08R/tr ±0.02 on 1629
  - … 19 more
- formation verdicts: 7 new or moved → results/formations/INDEX.md:
  - herd_climax_reversal_wide: needs_more_data (59 events < 100)
  - disc_usdjpy_h1_252699_up06: needs_more_data (inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522)
  - … 5 more
- job answers: 19 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v4, auto-placebo-ger40_h1_dual_ma_long_trend-v5, auto-placebo-gold_friday_calendar_long-v1 …
- evolver: 12 search(es) → results/EVOLVER.md: 9 kept, 3 refused, 0 error(s)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
  - gold_friday_calendar_long: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 27 archived, 1 duplicate, 43 imported, 1 invalid
  - nr7_breakout: duplicate (knowledge/failed.md names it: - **K-volatility-003 · Compression comes before ex)
- archived: 234 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **ichimoku_cloud_confluence** · 3Y -0.23R/tr ±0.15 on 1121: loses now, the interval is below 0
  - 2026-10-13 · **jp225_orb** · 3Y -0.048R/tr on 428 (not above +0.02: no edge now), 10Y -84.8R (-0.07R/tr) on 1236: none overall
  - … 232 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06, disc_usdjpy_h1_252699_up06 …

## Inbox: 6 file(s) waiting → research/inbox/free/<name>.md
- crypto-btc-eth-d1-trend-rules-with-fees: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261013-1210: testable 4 (2 strategy, 1 formation, 1 rule), files imported 3
- fx-carry-and-volatility-regime-rules-d1: testable 3 (1 strategy, 2 rule), files imported 1
- gold-session-and-calendar-rules-after-costs: testable 4 (3 strategy, 1 rule), files imported 3
- index-calendar-effects-nas100-us500-ger40: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- tradingview-xauusd-m15-h1-strategy-scan: testable 3 (3 strategy), files imported 0
