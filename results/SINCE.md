# SINCE · 2026-10-18

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Executor: since its last run (2026-10-17 23:11, 9299e40)
- backfill: 15 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v13 (new): 3Y +0.22R/tr ±0.10 on 837 · 5Y +0.21R/tr ±0.10 on 937 · 10Y +0.19R/tr ±0.07 on 1721
  - index_orb@v5 (new): 3Y +0.16R/tr ±0.17 on 428 · 5Y +0.19R/tr ±0.14 on 628 · 10Y +0.22R/tr ±0.11 on 1116
  - supertrend_ema200_trend@v14 (new): 3Y +0.30R/tr ±0.13 on 398 · 5Y +0.27R/tr ±0.13 on 438 · 10Y +0.27R/tr ±0.11 on 717
  - … 12 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - cta_month_turn_strong_year: needs_more_data (inconclusive: excess +0.06 R, q 0.409; as a trade +0.02R after costs on 635)
  - cta_month_turn_strong_year_wide: needs_more_data (inconclusive: excess +0.05 R, q 0.535; as a trade -0.02R after costs on 1000)
- job answers: 26 new → results/jobs/<name>.md: auto-placebo-index_orb-v5, auto-placebo-nas100_macd_session-v3, auto-placebo-supertrend_ema200_trend-v14 …
- evolver: 5 search(es) → results/EVOLVER.md: 3 kept, 2 refused, 0 error(s)
  - concretum_donchian_trend_wide: nothing (no evolution: no step better on train, at full and half steps)
  - cta_month_turn_strong_year_f: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
- drafts from the free agents → research/intake.jsonl: 3 archived
- archived: 5 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-18 · **gold_pullback_window** · 3Y +0.070R/tr on 1379 works now, but 10Y -596.4R (-0.13R/tr) on 4725: a new regime, or l
  - 2026-10-18 · **rsi_trend_pullback** · 3Y +0.042R/tr on 1517 works now, but 10Y -159.2R (-0.03R/tr) on 4713: a new regime, or luc
  - … 3 more
- strategies made from formations: cta_month_turn_strong_year_f → strategies/
- nothing new: version switches

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (75 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, cta_month_turn_strong_year_f, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, vol_control_relever_wide …

## Inventor: since its last run (2026-10-18 06:19, c46c321)
- backfill: 10 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v5 (new): 3Y +0.16R/tr ±0.17 on 428 · 5Y +0.19R/tr ±0.14 on 628 · 10Y +0.22R/tr ±0.11 on 1116
  - concretum_donchian_trend_wide@v1 (new): 3Y +1.20R/tr ±0.87 on 112 · 5Y +0.47R/tr ±0.59 on 172 · 10Y +0.30R/tr ±0.52 on 316
  - apex_180d_breakout_wide@v1 (new): 3Y +0.84R/tr ±0.62 on 150 · 5Y +0.47R/tr ±0.48 on 199 · 10Y +0.26R/tr ±0.34 on 348
  - … 7 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - cta_month_turn_strong_year: needs_more_data (inconclusive: excess +0.06 R, q 0.409; as a trade +0.02R after costs on 635)
  - cta_month_turn_strong_year_wide: needs_more_data (inconclusive: excess +0.05 R, q 0.535; as a trade -0.02R after costs on 1000)
- job answers: 14 new → results/jobs/<name>.md: auto-placebo-index_orb-v5, auto-placebo-xrp_d1_bb_breakout_wide-v1, auto-regime-xrp_d1_bb_breakout_wide-v1 …
- evolver: 3 search(es) → results/EVOLVER.md: 3 kept, 0 refused, 0 error(s)
  - concretum_donchian_trend_wide: nothing (no evolution: no step better on train, at full and half steps)
  - cta_month_turn_strong_year_f: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
- drafts from the free agents → research/intake.jsonl: 1 archived
- archived: 3 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-18 · **xagusd_h1_ema_cross_wide** · 3Y -0.26R/tr ±0.14 on 152: loses now, the interval is below 0
  - 2026-10-18 · **cta_mid_month_strong_year_control** · rejected; 720 events; excess -0.06 R; as a trade -0.10R after costs on 665
  - … 1 more
- strategies made from formations: cta_month_turn_strong_year_f → strategies/
- nothing new: version switches

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, cta_month_turn_strong_year_f, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, vol_control_relever_wide …

## Inbox: nothing waiting
