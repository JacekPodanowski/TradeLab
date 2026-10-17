# SINCE · 2026-10-17

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-16 23:21, 5096fe8)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v9 (new): 3Y +0.21R/tr ±0.09 on 981 · 5Y +0.15R/tr ±0.08 on 1212 · 10Y +0.12R/tr ±0.06 on 2205
  - keltner_breakout@v10 (new): 3Y +0.18R/tr ±0.09 on 1129 · 5Y +0.09R/tr ±0.07 on 1728 · 10Y +0.07R/tr ±0.05 on 3139
  - h_ichimoku_tk_cloud@v1 (new): 3Y +0.04R/tr ±0.05 on 2293 · 5Y +0.05R/tr ±0.04 on 3834 · 10Y +0.02R/tr ±0.03 on 7282
  - … 5 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - vol_control_relever_wide: needs_more_data (inconclusive: excess +0.08 R, q 0.767; as a trade +0.08R after costs on 147)
  - vol_control_relever: needs_more_data (55 events < 100)
- job answers: 21 new → results/jobs/<name>.md: auto-placebo-h_ichimoku_tk_cloud-v1, auto-placebo-keltner_breakout-v10, auto-placebo-keltner_breakout-v9 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - keltner_breakout: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 11 archived, 12 imported
- archived: 15 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-17 · **btc_asian_sweep_reclaim** · 3Y +0.047R/tr on 422 works now, but 10Y -107.6R (-0.11R/tr) on 997: a new regime, or 
  - 2026-10-17 · **tsmom_12m** · 3Y +0.063R/tr on 207 works now, but 10Y -7.9R (-0.01R/tr) on 677: a new regime, or luck?; 7 days wi
  - … 13 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (68 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, fx_carry_calm …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, vol_control_relever_wide, disc_audusd_h1_252699_down06 …

## Inventor: since its last run (2026-10-17 06:20, eae3e96)
- backfill: 2 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - nas100_macd_session@v2 (new): 3Y +0.07R/tr ±0.11 on 225 · 5Y +0.09R/tr ±0.09 on 360 · 10Y +0.03R/tr ±0.06 on 648
  - bear_year_breakdown_reversal@v1 (new): 3Y -0.15R/tr ±0.27 on 15 · 5Y +0.03R/tr ±0.14 on 73 · 10Y -0.10R/tr ±0.10 on 155
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - vol_control_relever_wide: needs_more_data (inconclusive: excess +0.08 R, q 0.767; as a trade +0.08R after costs on 147)
  - vol_control_relever: needs_more_data (55 events < 100)
- job answers: 8 new → results/jobs/<name>.md: auto-regime-envelope_reversion_index-v1, auto-regime-golden_master-v10, auto-regime-keltner_d1_trend-v4 …
- archived: 3 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-17 · **bear_year_breakdown_reversal** · 10Y -0.097R/tr on 155 (not above +0.02: no edge now), 10Y -15.1R (-0.10R/tr) on 
  - 2026-10-17 · **trend_consensus_flip** · rejected; 767 events; excess +0.01 R; as a trade -0.02R after costs on 863
  - … 1 more
- nothing new: evolver searches, imports, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, fx_carry_calm …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, trend_crash_rebound_wide, vol_control_relever_wide, disc_audusd_h1_252699_down06 …

## Inbox: 7 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-2314: testable 1 (1 strategy), files imported 1
- explore-20261017-0111: testable 1 (1 strategy), files imported 1
- explore-20261017-0128: testable 4 (4 strategy), files imported 4
- explore-20261017-0139: testable 1 (1 rule), files imported 0
- explore-20261017-0203: testable 4 (1 strategy, 1 formation, 2 rule), files imported 2
- explore-20261017-0226: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261017-0315: testable 3 (2 formation, 1 rule), files imported 2
