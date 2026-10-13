# SINCE · 2026-10-13

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-12 23:22, 3c40060)
- backfill: 15 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v3 (new): 3Y +0.11R/tr ±0.07 on 1748 · 5Y +0.07R/tr ±0.05 on 2831 · 10Y +0.05R/tr ±0.04 on 5209
  - index_orb@v4 (new): 3Y +0.11R/tr ±0.15 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.15R/tr ±0.09 on 1676
  - vwap_trend_pullback@v1 (new): 3Y +0.17R/tr ±0.15 on 518 · 5Y +0.19R/tr ±0.13 on 785 · 10Y +0.07R/tr ±0.10 on 1282
  - … 12 more
- formation verdicts: 11 new or moved → results/formations/INDEX.md:
  - herd_climax_reversal_wide: needs_more_data (59 events < 100)
  - disc_usdjpy_h1_252699_up06: needs_more_data (inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522)
  - … 9 more
- job answers: 17 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v4, auto-placebo-ger40_h1_dual_ma_long_trend-v5, auto-placebo-ichimoku_gold_breakout-v1 …
- evolver: 7 search(es) → results/EVOLVER.md: 6 kept, 1 refused, 0 error(s)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
  - ichimoku_dax_kumo: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 20 archived, 1 duplicate, 29 imported, 1 invalid
  - nr7_breakout: duplicate (knowledge/failed.md names it: - **K-volatility-003 · Compression comes before ex)
- archived: 219 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **ichimoku_cloud_confluence** · 3Y -0.23R/tr ±0.15 on 1121: loses now, the interval is below 0
  - 2026-10-13 · **jp225_orb** · 3Y -0.048R/tr on 428 (not above +0.02: no edge now), 10Y -84.8R (-0.07R/tr) on 1236: none overall
  - … 217 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_four_ema_long@v1 (both tests answered) … (35 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 4 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte; strategy xrp_d1_adx_directional: v1: 59 trades over 10Y (under 100): u …
- archive rule lists 0 strategy family(ies), 5 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, gaussian_macd_rsi …
- formations inconclusive on all 10 years: trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06, disc_usdjpy_h1_252699_up06 …

## Inventor: since its last run (2026-10-13 00:17, 7d22e14)
- backfill: 15 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v3 (new): 3Y +0.11R/tr ±0.07 on 1748 · 5Y +0.07R/tr ±0.05 on 2831 · 10Y +0.05R/tr ±0.04 on 5209
  - index_orb@v4 (new): 3Y +0.11R/tr ±0.15 on 508 · 5Y +0.15R/tr ±0.12 on 860 · 10Y +0.15R/tr ±0.09 on 1676
  - vwap_trend_pullback@v1 (new): 3Y +0.17R/tr ±0.15 on 518 · 5Y +0.19R/tr ±0.13 on 785 · 10Y +0.07R/tr ±0.10 on 1282
  - … 12 more
- formation verdicts: 11 new or moved → results/formations/INDEX.md:
  - herd_climax_reversal_wide: needs_more_data (59 events < 100)
  - disc_usdjpy_h1_252699_up06: needs_more_data (inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522)
  - … 9 more
- job answers: 17 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v4, auto-placebo-ger40_h1_dual_ma_long_trend-v5, auto-placebo-ichimoku_gold_breakout-v1 …
- evolver: 7 search(es) → results/EVOLVER.md: 6 kept, 1 refused, 0 error(s)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
  - ichimoku_dax_kumo: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 20 archived, 1 duplicate, 29 imported, 1 invalid
  - nr7_breakout: duplicate (knowledge/failed.md names it: - **K-volatility-003 · Compression comes before ex)
- archived: 219 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **ichimoku_cloud_confluence** · 3Y -0.23R/tr ±0.15 on 1121: loses now, the interval is below 0
  - 2026-10-13 · **jp225_orb** · 3Y -0.048R/tr on 428 (not above +0.02: no edge now), 10Y -84.8R (-0.07R/tr) on 1236: none overall
  - … 217 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, gaussian_macd_rsi …
- formations inconclusive on all 10 years: trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06, disc_usdjpy_h1_252699_up06 …

## Inbox: 15 file(s) waiting → research/inbox/free/<name>.md
- explore-20261013-0056: testable 3 (3 strategy), files imported 2
- explore-20261013-0118: testable 3 (3 formation), files imported 3
- explore-20261013-0138: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261013-0200: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261013-0218: testable 1 (1 strategy), files imported 1
- explore-20261013-0241: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261013-0258: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261013-0321: testable 3 (1 strategy, 1 formation, 1 rule), files imported 1
- explore-20261013-0347: testable 3 (2 strategy, 1 formation), files imported 3
- explore-20261013-0426: testable 3 (1 formation, 2 rule), files imported 1
- fx-majors-d1-h4-trend-rules-after-costs: testable 2 (1 strategy, 1 formation), files imported 2
- gold-fx-d1-short-term-patterns-exact-rules: testable 4 (4 strategy), files imported 3
- ichimoku-and-cloud-rules-gold-indices-with-costs: testable 5 (4 strategy, 1 rule), files imported 4
- index-daily-dip-buy-rules-after-costs: testable 3 (2 strategy, 1 rule), files imported 2
- oil-xtiusd-trend-and-inventory-day-rules: testable 2 (1 formation, 1 rule), files imported 1
