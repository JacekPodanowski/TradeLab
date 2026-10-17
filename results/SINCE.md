# SINCE · 2026-10-17

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-16 23:21, 5096fe8)
- backfill: 7 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v9 (new): 3Y +0.21R/tr ±0.09 on 981 · 5Y +0.15R/tr ±0.08 on 1212 · 10Y +0.12R/tr ±0.06 on 2205
  - keltner_breakout@v10 (new): 3Y +0.18R/tr ±0.09 on 1129 · 5Y +0.09R/tr ±0.07 on 1728 · 10Y +0.07R/tr ±0.05 on 3139
  - h_ichimoku_tk_cloud@v1 (new): 3Y +0.04R/tr ±0.05 on 2293 · 5Y +0.05R/tr ±0.04 on 3834 · 10Y +0.02R/tr ±0.03 on 7282
  - … 4 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - gold_r5_last_half_hour_momentum: rejected (no edge: excess +0.02 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 2496)
  - silver_r12_last_half_hour_momentum: rejected (no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.47R after costs on 2434)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-h_ichimoku_tk_cloud-v1, auto-placebo-keltner_breakout-v10, auto-placebo-keltner_breakout-v9 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - keltner_breakout: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 9 archived, 12 imported
- archived: 10 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-17 · **btc_asian_sweep_reclaim** · 3Y +0.047R/tr on 422 works now, but 10Y -107.6R (-0.11R/tr) on 997: a new regime, or 
  - 2026-10-17 · **tsmom_12m** · 3Y +0.063R/tr on 207 works now, but 10Y -7.9R (-0.01R/tr) on 677: a new regime, or luck?; 7 days wi
  - … 8 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (68 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- archive rule lists 0 strategy family(ies), 2 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, fx_carry_calm …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01 …

## Inventor: since its last run (2026-10-17 00:23, ca6dac8)
- backfill: 7 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v9 (new): 3Y +0.21R/tr ±0.09 on 981 · 5Y +0.15R/tr ±0.08 on 1212 · 10Y +0.12R/tr ±0.06 on 2205
  - keltner_breakout@v10 (new): 3Y +0.18R/tr ±0.09 on 1129 · 5Y +0.09R/tr ±0.07 on 1728 · 10Y +0.07R/tr ±0.05 on 3139
  - h_ichimoku_tk_cloud@v1 (new): 3Y +0.04R/tr ±0.05 on 2293 · 5Y +0.05R/tr ±0.04 on 3834 · 10Y +0.02R/tr ±0.03 on 7282
  - … 4 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - gold_r5_last_half_hour_momentum: rejected (no edge: excess +0.02 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 2496)
  - silver_r12_last_half_hour_momentum: rejected (no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.47R after costs on 2434)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-h_ichimoku_tk_cloud-v1, auto-placebo-keltner_breakout-v10, auto-placebo-keltner_breakout-v9 …
- drafts from the free agents → research/intake.jsonl: 8 archived, 12 imported
- archived: 8 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-17 · **gold_reversion_m1_costgate** · 3Y -0.14R/tr ±0.10 on 144: loses now, the interval is below 0
  - 2026-10-17 · **eia_ng_storage_short** · 3Y -0.26R/tr ±0.09 on 154: loses now, the interval is below 0
  - … 6 more
- nothing new: evolver searches, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, fx_carry_calm …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01 …

## Inbox: 7 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-2314: testable 1 (1 strategy), files imported 1
- explore-20261017-0111: testable 1 (1 strategy), files imported 1
- explore-20261017-0128: testable 4 (4 strategy), files imported 4
- explore-20261017-0139: testable 1 (1 rule), files imported 0
- explore-20261017-0203: testable 4 (1 strategy, 1 formation, 2 rule), files imported 2
- explore-20261017-0226: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261017-0315: testable 3 (2 formation, 1 rule), files imported 2
