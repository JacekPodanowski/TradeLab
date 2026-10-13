# SINCE · 2026-10-13

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-13 11:18, 99f17b0)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - gold_friday_calendar_long@v1 (new): 3Y +0.08R/tr ±0.10 on 151 · 5Y +0.06R/tr ±0.07 on 254 · 10Y +0.06R/tr ±0.05 on 507
  - gold_friday_reversal@v1 (new): 3Y +0.05R/tr ±0.17 on 153 · 5Y +0.03R/tr ±0.12 on 255 · 10Y +0.05R/tr ±0.08 on 510
  - gold_turn_of_month@v1 (new): 3Y +0.23R/tr ±0.28 on 45 · 5Y +0.20R/tr ±0.21 on 75 · 10Y +0.14R/tr ±0.14 on 150
  - … 1 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - third_friday_intraday_reversal: rejected (doesn't pay: excess +0.07 R (q 0.598), but as a trade -0.13R after costs, 90% CI top -0.04)
- evolver: 4 search(es) → results/EVOLVER.md: 3 kept, 1 refused, 0 error(s)
  - gold_friday_calendar_long: nothing (no evolution: no step better on train, at full and half steps)
  - gold_friday_reversal: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 1 archived, 5 imported
- archived: 1 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **third_friday_intraday_reversal** · rejected; 234 events; excess +0.07 R; as a trade -0.14R after costs on 234
- nothing new: job answers, version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_four_ema_long@v1 (both tests answered) … (36 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 4 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte; strategy xrp_d1_adx_directional: v1: 59 trades over 10Y (under 100): u …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, gaussian_macd_rsi …
- formations inconclusive on all 10 years: trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06, disc_usdjpy_h1_252699_up06 …

## Inventor: since its last run (2026-10-13 00:17, 7d22e14)
- backfill: 18 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v3 (new): 3Y +0.11R/tr ±0.07 on 1748 · 5Y +0.07R/tr ±0.05 on 2831 · 10Y +0.05R/tr ±0.04 on 5209
  - index_orb@v4 (new): 3Y +0.11R/tr ±0.15 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.15R/tr ±0.09 on 1676
  - vwap_trend_pullback@v1 (new): 3Y +0.17R/tr ±0.15 on 518 · 5Y +0.19R/tr ±0.13 on 785 · 10Y +0.07R/tr ±0.10 on 1282
  - … 15 more
- formation verdicts: 7 new or moved → results/formations/INDEX.md:
  - herd_climax_reversal_wide: needs_more_data (59 events < 100)
  - disc_usdjpy_h1_252699_up06: needs_more_data (inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522)
  - … 5 more
- job answers: 17 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v4, auto-placebo-ger40_h1_dual_ma_long_trend-v5, auto-placebo-ichimoku_gold_breakout-v1 …
- evolver: 11 search(es) → results/EVOLVER.md: 9 kept, 2 refused, 0 error(s)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
  - gold_friday_calendar_long: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 26 archived, 1 duplicate, 37 imported, 1 invalid
  - nr7_breakout: duplicate (knowledge/failed.md names it: - **K-volatility-003 · Compression comes before ex)
- archived: 233 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **ichimoku_cloud_confluence** · 3Y -0.23R/tr ±0.15 on 1121: loses now, the interval is below 0
  - 2026-10-13 · **jp225_orb** · 3Y -0.048R/tr on 428 (not above +0.02: no edge now), 10Y -84.8R (-0.07R/tr) on 1236: none overall
  - … 231 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, gaussian_macd_rsi …
- formations inconclusive on all 10 years: trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06, disc_usdjpy_h1_252699_up06 …

## Inbox: 2 file(s) waiting → research/inbox/free/<name>.md
- gold-session-and-calendar-rules-after-costs: testable 4 (3 strategy, 1 rule), files imported 3
- index-calendar-effects-nas100-us500-ger40: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
