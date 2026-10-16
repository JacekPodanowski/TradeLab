# SINCE · 2026-10-16

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-15 23:17, f533f9b)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi@v4 (new): 3Y +0.14R/tr ±0.06 on 492 · 5Y +0.13R/tr ±0.04 on 813 · 10Y +0.07R/tr ±0.03 on 1629
  - golden_master@v10 (new): 3Y +0.43R/tr ±0.27 on 141 · 5Y +0.36R/tr ±0.23 on 183 · 10Y +0.18R/tr ±0.17 on 311
  - xauusd_h4_donchian@v6 (new): 3Y +0.51R/tr ±0.24 on 103 · 5Y +0.40R/tr ±0.21 on 131 · 10Y +0.19R/tr ±0.16 on 215
  - … 6 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - pgo_breakout: needs_more_data (edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0)
- job answers: 10 new → results/jobs/<name>.md: auto-placebo-golden_master-v10, auto-placebo-index_orb-v2, auto-placebo-tokyo_fix_gotobi-v4 …
- drafts from the free agents → research/intake.jsonl: 7 archived, 3 imported
- archived: 14 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-16 · **ema200_adx_gold_cross** · 3Y +0.129R/tr on 782 works now, but 10Y -155.8R (-0.06R/tr) on 2515: a new regime, or l
  - 2026-10-16 · **fx_ema_cross_daily_trend** · 3Y +0.041R/tr on 319 works now, but 10Y -18.6R (-0.02R/tr) on 981: a new regime, or 
  - … 12 more
- strategies made from formations: pgo_breakout_f → strategies/
- nothing new: evolver searches, version switches

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (58 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 8 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy index_event_day_ftse_uk100: v1: 80 trades over 10Y (under 100 …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, gaussian_macd_rsi, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inventor: since its last run (2026-10-16 00:26, 9143b4c)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi@v4 (new): 3Y +0.14R/tr ±0.06 on 492 · 5Y +0.13R/tr ±0.04 on 813 · 10Y +0.07R/tr ±0.03 on 1629
  - golden_master@v10 (new): 3Y +0.43R/tr ±0.27 on 141 · 5Y +0.36R/tr ±0.23 on 183 · 10Y +0.18R/tr ±0.17 on 311
  - xauusd_h4_donchian@v6 (new): 3Y +0.51R/tr ±0.24 on 103 · 5Y +0.40R/tr ±0.21 on 131 · 10Y +0.19R/tr ±0.16 on 215
  - … 6 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - pgo_breakout: needs_more_data (edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0)
- job answers: 8 new → results/jobs/<name>.md: auto-placebo-golden_master-v10, auto-placebo-tokyo_fix_gotobi-v4, auto-placebo-xauusd_h4_breakout_ema-v2 …
- drafts from the free agents → research/intake.jsonl: 3 imported
- archived: 3 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-16 · **tokyo_fix_runup_long** · 3Y -0.06R/tr ±0.05 on 492: loses now, the interval is below 0
  - 2026-10-16 · **fib_0618_retracement_bounce** (+ its inverse) · rejected (its inverse too); 16,949 events; excess -0.03 R
  - … 1 more
- strategies made from formations: pgo_breakout_f → strategies/
- nothing new: evolver searches, version switches

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, gaussian_macd_rsi, ger40_ma_stack_rsi_engulf_long …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inbox: 6 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-0047: testable 2 (1 formation, 1 rule), files imported 1
- indicator-libraries-open-source-catalogue: testable 2 (1 formation, 1 rule), files imported 1
- indicator-sources-formulas-and-licences: testable 3 (2 strategy, 1 rule), files imported 2
- market-data-apis-for-indicators-and-vix: testable 5 (5 rule), files imported 0
- vix-free-daily-history-source: testable 4 (4 rule), files imported 0
- vix-risk-off-filter-rules-after-costs: testable 4 (4 rule), files imported 0
