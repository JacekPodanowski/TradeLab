# SINCE · 2026-10-19

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-17 23:11, 9299e40)
- backfill: 14 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v13 (new): 3Y +0.22R/tr ±0.10 on 837 · 5Y +0.21R/tr ±0.10 on 937 · 10Y +0.19R/tr ±0.07 on 1721
  - index_orb@v5 (new): 3Y +0.16R/tr ±0.17 on 428 · 5Y +0.19R/tr ±0.14 on 628 · 10Y +0.22R/tr ±0.11 on 1116
  - supertrend_ema200_trend@v14 (new): 3Y +0.30R/tr ±0.13 on 398 · 5Y +0.27R/tr ±0.13 on 438 · 10Y +0.27R/tr ±0.11 on 717
  - … 11 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - cta_month_turn_strong_year_wide: needs_more_data (inconclusive: excess +0.05 R, q 0.535; as a trade -0.02R after costs on 1000)
- job answers: 35 new → results/jobs/<name>.md: auto-placebo-concretum_donchian_trend-v1, auto-placebo-index_orb-v5, auto-placebo-nas100_macd_session-v3 …
- evolver: 8 search(es) → results/EVOLVER.md: 6 kept, 2 refused, 0 error(s)
  - apex_180d_breakout_wide: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
  - concretum_donchian_trend_wide: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 6 archived
- archived: 9 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-18 · **gold_pullback_window** · 3Y +0.070R/tr on 1379 works now, but 10Y -596.4R (-0.13R/tr) on 4725: a new regime, or l
  - 2026-10-18 · **rsi_trend_pullback** · 3Y +0.042R/tr on 1517 works now, but 10Y -159.2R (-0.03R/tr) on 4713: a new regime, or luc
  - … 7 more
- strategies made from formations: cta_month_turn_strong_year_f → strategies/
- nothing new: version switches

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (75 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, cta_month_turn_strong_year_f, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, vol_control_relever_wide …

## Inventor: since its last run (2026-10-18 23:05, 337f8f5)
- drafts from the free agents → research/intake.jsonl: 3 archived
- archived: 4 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-19 · **ger40_ma_stack_rsi_engulf_long** · 3Y +0.099R/tr on 182 works now, but 10Y -1.9R (-0.00R/tr) on 537: a new regime
  - 2026-10-19 · **gold_day_session_trend** · 3Y +0.177R/tr on 182 works now, but 10Y -28.0R (-0.03R/tr) on 870: a new regime, or lu
  - … 2 more
- nothing new: backfill, formation verdicts, job answers, evolver searches, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, cta_month_turn_strong_year_f, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, vol_control_relever_wide …

## Inbox: nothing waiting
