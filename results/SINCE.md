# SINCE · 2026-10-16

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-16 11:16, 1a2b126)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v8 (new): 3Y +0.14R/tr ±0.08 on 1180 · 5Y +0.10R/tr ±0.06 on 1860 · 10Y +0.07R/tr ±0.05 on 3454
  - supertrend_ema200_trend@v12 (new): 3Y +0.25R/tr ±0.12 on 468 · 5Y +0.17R/tr ±0.09 on 672 · 10Y +0.18R/tr ±0.08 on 1114
  - keltner_d1_trend@v3 (new): 3Y +0.34R/tr ±0.27 on 115 · 5Y +0.30R/tr ±0.24 on 152 · 10Y +0.14R/tr ±0.16 on 288
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - crypto_weekend_monday_continuation: needs_more_data (inconclusive: excess +0.09 R, q 0.324; as a trade -0.06R after costs on 574)
  - crypto_weekend_monday_continuation_wide: rejected (no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.18R after costs on 7943)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-keltner_breakout-v8, auto-placebo-keltner_d1_trend-v3, auto-placebo-supertrend_ema200_trend-v12 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - crypto_weekend_monday_continuation_f: nothing (no evolution: no step better on train, at full and half steps)
  - keltner_breakout: nothing (no evolution: no step better on train, at full and half steps)
- archived: 4 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-16 · **sge_am_auction_unwind** (+ its inverse) · rejected (its inverse too); 2,579 events; excess -0.06 R
  - 2026-10-16 · **sge_pm_auction_unwind** (+ its inverse) · rejected (its inverse too); 2,580 events; excess -0.04 R
  - … 2 more
- strategies made from formations: crypto_weekend_monday_continuation_f → strategies/
- nothing new: imports, version switches

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (65 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 9 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01 …

## Inventor: since its last run (2026-10-16 11:25, 4da896f)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v8 (new): 3Y +0.14R/tr ±0.08 on 1180 · 5Y +0.10R/tr ±0.06 on 1860 · 10Y +0.07R/tr ±0.05 on 3454
  - supertrend_ema200_trend@v12 (new): 3Y +0.25R/tr ±0.12 on 468 · 5Y +0.17R/tr ±0.09 on 672 · 10Y +0.18R/tr ±0.08 on 1114
  - keltner_d1_trend@v3 (new): 3Y +0.34R/tr ±0.27 on 115 · 5Y +0.30R/tr ±0.24 on 152 · 10Y +0.14R/tr ±0.16 on 288
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - crypto_weekend_monday_continuation: needs_more_data (inconclusive: excess +0.09 R, q 0.324; as a trade -0.06R after costs on 574)
  - crypto_weekend_monday_continuation_wide: rejected (no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.18R after costs on 7943)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-keltner_breakout-v8, auto-placebo-keltner_d1_trend-v3, auto-placebo-supertrend_ema200_trend-v12 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - crypto_weekend_monday_continuation_f: nothing (no evolution: no step better on train, at full and half steps)
  - keltner_breakout: nothing (no evolution: no step better on train, at full and half steps)
- archived: 4 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-16 · **sge_am_auction_unwind** (+ its inverse) · rejected (its inverse too); 2,579 events; excess -0.06 R
  - 2026-10-16 · **sge_pm_auction_unwind** (+ its inverse) · rejected (its inverse too); 2,580 events; excess -0.04 R
  - … 2 more
- strategies made from formations: crypto_weekend_monday_continuation_f → strategies/
- nothing new: imports, version switches

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01 …
- the change didn't bite (the same trades as the parent to the cent; fix the version, it is no result): keltner_breakout@v8 = keltner_breakout@v6 (1Y, 3Y, 5Y, 10Y) → results/data/backtests.csv

## Inbox: nothing waiting
