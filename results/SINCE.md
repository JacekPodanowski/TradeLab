# SINCE · 2026-10-16

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-15 23:17, f533f9b)
- backfill: 14 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi@v4 (new): 3Y +0.14R/tr ±0.06 on 492 · 5Y +0.13R/tr ±0.04 on 813 · 10Y +0.07R/tr ±0.03 on 1629
  - tokyo_fix_gotobi@v5 (new): 3Y +0.13R/tr ±0.03 on 492 · 5Y +0.12R/tr ±0.02 on 813 · 10Y +0.06R/tr ±0.02 on 1629
  - ger40_h1_dual_ma_long_trend@v7 (new): 3Y +0.31R/tr ±0.15 on 283 · 5Y +0.28R/tr ±0.14 on 300 · 10Y +0.14R/tr ±0.08 on 642
  - … 11 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - fear_index_sharp_drop_rebound: needs_more_data (64 events < 100)
  - pgo_breakout: needs_more_data (edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0)
  - … 1 more
- job answers: 31 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v7, auto-placebo-golden_master-v10, auto-placebo-index_orb-v2 …
- evolver: 8 search(es) → results/EVOLVER.md: 8 kept, 0 refused, 0 error(s)
  - fx_carry_calm: too_few (too few trades to check (each evolution under 100 on check))
  - golden_master: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
- drafts from the free agents → research/intake.jsonl: 19 archived, 17 imported
- archived: 28 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-16 · **ema200_adx_gold_cross** · 3Y +0.129R/tr on 782 works now, but 10Y -155.8R (-0.06R/tr) on 2515: a new regime, or l
  - 2026-10-16 · **fx_ema_cross_daily_trend** · 3Y +0.041R/tr on 319 works now, but 10Y -18.6R (-0.02R/tr) on 981: a new regime, or 
  - … 26 more
- strategies made from formations: pgo_breakout_f → strategies/
- nothing new: version switches

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (62 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 9 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ftse_rebalance_auction_short, fx_carry_calm …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01 …

## Inventor: since its last run (2026-10-16 06:32, a0df5c9)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi@v5 (new): 3Y +0.13R/tr ±0.03 on 492 · 5Y +0.12R/tr ±0.02 on 813 · 10Y +0.06R/tr ±0.02 on 1629
  - ger40_h1_dual_ma_long_trend@v7 (new): 3Y +0.31R/tr ±0.15 on 283 · 5Y +0.28R/tr ±0.14 on 300 · 10Y +0.14R/tr ±0.08 on 642
  - fx_carry_calm@v1 (new): 3Y +0.02R/tr ±0.11 on 84 · 5Y -0.02R/tr ±0.10 on 96 · 10Y +0.01R/tr ±0.09 on 225
- job answers: 10 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v7, auto-placebo-tokyo_fix_gotobi-v5, auto-stress-ger40_h1_dual_ma_long_trend-v7 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - fx_carry_calm: too_few (too few trades to check (each evolution under 100 on check))
- nothing new: formation verdicts, imports, archived, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ftse_rebalance_auction_short, fx_carry_calm …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01 …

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
