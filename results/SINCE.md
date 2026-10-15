# SINCE · 2026-10-15

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-14 23:17, 3ef70ff)
- backfill: 13 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v10 (new): 3Y +0.26R/tr ±0.12 on 579 · 5Y +0.18R/tr ±0.09 on 915 · 10Y +0.14R/tr ±0.07 on 1635
  - keltner_d1_trend@v1 (new): 3Y +0.29R/tr ±0.25 on 131 · 5Y +0.28R/tr ±0.20 on 197 · 10Y +0.12R/tr ±0.13 on 377
  - usdjpy_spx_selloff_rebound@v1 (new): 3Y +0.12R/tr ±0.16 on 179 · 5Y +0.06R/tr ±0.12 on 311 · 10Y +0.07R/tr ±0.09 on 593
  - … 10 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - fear_index_mild_fear_control: needs_more_data (66 events < 100)
  - fear_index_mild_fear_control_wide: rejected (no edge: excess -0.09 R, 90% CI top +0.07 < 0.1; as a trade +0.00R after costs on 1657)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-keltner_d1_trend-v1, auto-placebo-supertrend_ema200_trend-v10, auto-placebo-usdjpy_spx_selloff_rebound-v1 …
- evolver: 35 search(es) → results/EVOLVER.md: 32 kept, 3 refused, 0 error(s)
  - bb_rsi_mean_reversion_h4: noise (the climb finds as much on shuffled prices: gain +2.141R a trade; 2 of 4 shuffled paths at)
  - chandelier_exit_trend: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 13 archived, 22 imported
- archived: 15 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-15 · **crt_sweep_entry** · 3Y -0.16R/tr ±0.01 on 28913: loses now, the interval is below 0
  - 2026-10-15 · **hidden_rsi_divergence_cont** · 3Y -0.032R/tr on 2239 (not above +0.02: no edge now), 10Y -466.3R (-0.06R/tr) on 7
  - … 13 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (51 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 8 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy index_event_day_ftse_uk100: v1: 80 trades over 10Y (under 100 …
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inventor: since its last run (2026-10-15 00:25, 9d018da)
- backfill: 13 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v10 (new): 3Y +0.26R/tr ±0.12 on 579 · 5Y +0.18R/tr ±0.09 on 915 · 10Y +0.14R/tr ±0.07 on 1635
  - keltner_d1_trend@v1 (new): 3Y +0.29R/tr ±0.25 on 131 · 5Y +0.28R/tr ±0.20 on 197 · 10Y +0.12R/tr ±0.13 on 377
  - usdjpy_spx_selloff_rebound@v1 (new): 3Y +0.12R/tr ±0.16 on 179 · 5Y +0.06R/tr ±0.12 on 311 · 10Y +0.07R/tr ±0.09 on 593
  - … 10 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - fear_index_mild_fear_control: needs_more_data (66 events < 100)
  - fear_index_mild_fear_control_wide: rejected (no edge: excess -0.09 R, 90% CI top +0.07 < 0.1; as a trade +0.00R after costs on 1657)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-keltner_d1_trend-v1, auto-placebo-supertrend_ema200_trend-v10, auto-placebo-usdjpy_spx_selloff_rebound-v1 …
- evolver: 35 search(es) → results/EVOLVER.md: 32 kept, 3 refused, 0 error(s)
  - bb_rsi_mean_reversion_h4: noise (the climb finds as much on shuffled prices: gain +2.141R a trade; 2 of 4 shuffled paths at)
  - chandelier_exit_trend: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 13 archived, 19 imported
- archived: 15 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-15 · **crt_sweep_entry** · 3Y -0.16R/tr ±0.01 on 28913: loses now, the interval is below 0
  - 2026-10-15 · **hidden_rsi_divergence_cont** · 3Y -0.032R/tr on 2239 (not above +0.02: no edge now), 10Y -466.3R (-0.06R/tr) on 7
  - … 13 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inbox: 16 file(s) waiting → research/inbox/free/<name>.md
- explore-20261014-2323: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261015-0017: testable 4 (1 strategy, 3 formation), files imported 4
- explore-20261015-0047: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261015-0106: testable 1 (1 strategy), files imported 1
- explore-20261015-0123: testable 1 (1 strategy), files imported 1
- explore-20261015-0143: testable 1 (1 formation), files imported 1
- explore-20261015-0201: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261015-0230: testable 3 (1 strategy, 2 rule), files imported 1
- explore-20261015-0250: testable 2 (1 formation, 1 rule), files imported 1
- explore-20261015-0314: testable 2 (2 strategy), files imported 1
- explore-20261015-0325: testable 3 (2 strategy, 1 rule), files imported 1
- explore-20261015-0344: testable 2 (1 strategy, 1 rule), files imported 1
- method-correlated-drift-bets-risk-budget: testable 4 (4 rule), files imported 0
- method-many-rules-false-discovery-control: testable 5 (5 rule), files imported 0
- method-shuffled-paths-robustness-test: testable 4 (4 rule), files imported 0
- slow-trend-monthly-rebalance-after-costs: testable 4 (2 strategy, 2 rule), files imported 2
