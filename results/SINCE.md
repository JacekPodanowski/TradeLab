# SINCE · 2026-10-16

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-15 23:17, f533f9b)
- backfill: 11 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi@v4 (new): 3Y +0.14R/tr ±0.06 on 492 · 5Y +0.13R/tr ±0.04 on 813 · 10Y +0.07R/tr ±0.03 on 1629
  - pgo_breakout_f@v1 (new): 3Y +0.04R/tr ±0.14 on 275 · 5Y +0.11R/tr ±0.11 on 459 · 10Y +0.10R/tr ±0.08 on 831
  - keltner_d1_trend@v2 (new): 3Y +0.31R/tr ±0.26 on 184 · 5Y +0.29R/tr ±0.20 on 280 · 10Y +0.12R/tr ±0.13 on 539
  - … 8 more
- formation verdicts: 4 new or moved → results/formations/INDEX.md:
  - index_expiry_morning_reversion: needs_more_data (inconclusive: excess +0.15 R, q 0.313; as a trade -0.12R after costs on 234)
  - pgo_breakout: needs_more_data (edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0)
  - … 2 more
- job answers: 22 new → results/jobs/<name>.md: auto-placebo-golden_master-v10, auto-placebo-index_orb-v2, auto-placebo-keltner_d1_trend-v2 …
- evolver: 7 search(es) → results/EVOLVER.md: 7 kept, 0 refused, 0 error(s)
  - golden_master: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
  - index_tiny_gap_fade: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 19 archived, 17 imported
- archived: 27 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-16 · **ema200_adx_gold_cross** · 3Y +0.129R/tr on 782 works now, but 10Y -155.8R (-0.06R/tr) on 2515: a new regime, or l
  - 2026-10-16 · **fx_ema_cross_daily_trend** · 3Y +0.041R/tr on 319 works now, but 10Y -18.6R (-0.02R/tr) on 981: a new regime, or 
  - … 25 more
- strategies made from formations: pgo_breakout_f → strategies/
- nothing new: version switches

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (60 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 9 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ftse_rebalance_auction_short, gaussian_macd_rsi …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inventor: since its last run (2026-10-16 00:26, 9143b4c)
- backfill: 11 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi@v4 (new): 3Y +0.14R/tr ±0.06 on 492 · 5Y +0.13R/tr ±0.04 on 813 · 10Y +0.07R/tr ±0.03 on 1629
  - pgo_breakout_f@v1 (new): 3Y +0.04R/tr ±0.14 on 275 · 5Y +0.11R/tr ±0.11 on 459 · 10Y +0.10R/tr ±0.08 on 831
  - keltner_d1_trend@v2 (new): 3Y +0.31R/tr ±0.26 on 184 · 5Y +0.29R/tr ±0.20 on 280 · 10Y +0.12R/tr ±0.13 on 539
  - … 8 more
- formation verdicts: 4 new or moved → results/formations/INDEX.md:
  - index_expiry_morning_reversion: needs_more_data (inconclusive: excess +0.15 R, q 0.313; as a trade -0.12R after costs on 234)
  - pgo_breakout: needs_more_data (edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0)
  - … 2 more
- job answers: 20 new → results/jobs/<name>.md: auto-placebo-golden_master-v10, auto-placebo-keltner_d1_trend-v2, auto-placebo-tokyo_fix_gotobi-v4 …
- evolver: 7 search(es) → results/EVOLVER.md: 7 kept, 0 refused, 0 error(s)
  - golden_master: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
  - index_tiny_gap_fade: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 12 archived, 17 imported
- archived: 16 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-16 · **tokyo_fix_runup_long** · 3Y -0.06R/tr ±0.05 on 492: loses now, the interval is below 0
  - 2026-10-16 · **aroon_cross** · 3Y -0.017R/tr on 3485 (not above +0.02: no edge now), 10Y -560.7R (-0.05R/tr) on 11071: none over
  - … 14 more
- strategies made from formations: pgo_breakout_f → strategies/
- nothing new: version switches

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ftse_rebalance_auction_short, gaussian_macd_rsi …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inbox: 12 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-0047: testable 2 (1 formation, 1 rule), files imported 1
- explore-20261016-0111: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261016-0126: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261016-0147: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261016-0211: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261016-0234: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261016-0321: testable 4 (1 strategy, 1 formation, 2 rule), files imported 2
- indicator-libraries-open-source-catalogue: testable 2 (1 formation, 1 rule), files imported 1
- indicator-sources-formulas-and-licences: testable 3 (2 strategy, 1 rule), files imported 2
- market-data-apis-for-indicators-and-vix: testable 5 (5 rule), files imported 0
- vix-free-daily-history-source: testable 4 (4 rule), files imported 0
- vix-risk-off-filter-rules-after-costs: testable 4 (4 rule), files imported 0
