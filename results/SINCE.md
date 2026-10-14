# SINCE · 2026-10-14

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-13 23:17, a7d4ad5)
- nothing new: backfill, formation verdicts, job answers, evolver searches, imports, archived, version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_four_ema_long@v1 (both tests answered) … (39 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 5 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inventor: since its last run (2026-10-13 12:32, 79a4565)
- backfill: 5 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v4 (new): 3Y +0.11R/tr ±0.07 on 1753 · 5Y +0.07R/tr ±0.05 on 2837 · 10Y +0.05R/tr ±0.04 on 5220
  - ger40_h1_dual_ma_long_trend@v6 (new): 3Y +0.31R/tr ±0.15 on 283 · 5Y +0.19R/tr ±0.11 on 477 · 10Y +0.13R/tr ±0.07 on 950
  - turtle_fixed_bracket@v2 (new): 3Y +0.15R/tr ±0.20 on 266 · 5Y +0.03R/tr ±0.14 on 459 · 10Y -0.01R/tr ±0.10 on 925
  - … 2 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - fear_index_extreme_fear_rebound_wide: needs_more_data (inconclusive: excess +0.17 R, q 0.587; as a trade +0.08R after costs on 1024)
- job answers: 13 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v6, auto-placebo-keltner_breakout-v4, auto-placebo-tokyo_fix_gotobi-v1 …
- evolver: 5 search(es) → results/EVOLVER.md: 5 kept, 0 refused, 0 error(s)
  - ger40_h1_dual_ma_long_trend: nothing (no evolution: no step better on train, at full and half steps)
  - keltner_breakout: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 4 archived, 2 imported
- archived: 7 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-13 · **rangerevert_london** · 3Y -0.097R/tr on 280 (not above +0.02: no edge now), 10Y -68.1R (-0.07R/tr) on 1006: none 
  - 2026-10-13 · **xngusd_weekday_seasonality** · 3Y -0.41R/tr ±0.05 on 620: loses now, the interval is below 0
  - … 5 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - ger40_h1_dual_ma_long_trend: pin ['v6'], prune ['v1', 'v2', 'v3', 'v4', 'v5'] (was -, -)
  - ger40_h1_dual_ma_long_trend: now trades
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inbox: 1 file(s) waiting → research/inbox/free/<name>.md
- method-price-path-clustering-before-moves: testable 1 (1 formation), files imported 0
