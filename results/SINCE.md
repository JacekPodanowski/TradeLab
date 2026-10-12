# SINCE · 2026-10-12

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-11 23:10, 160716e)
- backfill: 12 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - ger40_h1_dual_ma_long_trend@v1 (new): 3Y +0.26R/tr ±0.13 on 283 · 5Y +0.15R/tr ±0.10 on 477 · 10Y +0.11R/tr ±0.07 on 950
  - xrp_d1_bb_breakout@v1 (new): 3Y +0.97R/tr ±1.62 on 22 · 5Y +0.74R/tr ±1.01 on 36 · 10Y +0.66R/tr ±0.71 on 60
  - xrp_d1_adx_directional@v1 (new): 3Y +0.91R/tr ±1.70 on 18 · 5Y +0.62R/tr ±1.02 on 30 · 10Y +0.53R/tr ±0.61 on 59
  - … 9 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - disc_nas100_h1_252699_up06: needs_more_data (edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0)
  - outside_day_reversal: needs_more_data (EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstra)
  - … 1 more
- job answers: 6 new → results/jobs/<name>.md: auto-placebo-ger40_h1_dual_ma_long_trend-v1, auto-placebo-volatility_regime_momentum-v1, auto-placebo-xauusd_d1_regime_pullback-v1 …
- evolver: 7 search(es) → results/EVOLVER.md: 7 kept, 0 refused, 0 error(s)
  - chandelier_exit_trend: nothing (no evolution: no step better on train, at full and half steps)
  - disc_nas100_h1_252699_up06_f: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 19 archived, 31 imported, 2 invalid
- archived: 32 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-12 · **spike_fade** · 3Y -0.032R/tr on 224 (not above +0.02: no edge now), 10Y -8.8R (-0.01R/tr) on 914: none overall
  - 2026-10-12 · **xauusd_london_open_break** · 3Y -0.094R/tr on 485 (not above +0.02: no edge now), 10Y -106.2R (-0.09R/tr) on 1129
  - … 30 more
- strategies made from formations: disc_nas100_h1_252699_up06_f → strategies/
- nothing new: version switches

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); ger40_h1_dual_ma_long_trend@v1 (both tests answered) … (21 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 3 → results/ARCHIVE.md: strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte; strategy xrp_d1_adx_directional: v1: 59 trades over 10Y (under 100): u; strategy xrp_d1_bb_breakout: v1: 60 trades over 10Y (under 100): untes
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, gold_day_session_trend …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inventor: since its last run (2026-10-11 21:31, bd73c67)
- backfill: 19 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - ger40_h1_dual_ma_long_trend@v1 (new): 3Y +0.26R/tr ±0.13 on 283 · 5Y +0.15R/tr ±0.10 on 477 · 10Y +0.11R/tr ±0.07 on 950
  - crypto_donchian_trend@v2 (new): 3Y +0.53R/tr ±0.62 on 50 · 5Y +0.54R/tr ±0.48 on 75 · 10Y +0.54R/tr ±0.39 on 126
  - xauusd_h4_donchian@v5 (new): 3Y +0.50R/tr ±0.21 on 105 · 5Y +0.27R/tr ±0.17 on 160 · 10Y +0.15R/tr ±0.12 on 301
  - … 16 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - disc_nas100_h1_252699_up06: needs_more_data (edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0)
  - outside_day_reversal: needs_more_data (EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstra)
  - … 1 more
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-bb_rsi_mean_reversion_h4-v2, auto-placebo-ger40_h1_dual_ma_long_trend-v1, auto-placebo-golden_master-v4 …
- evolver: 12 search(es) → results/EVOLVER.md: 12 kept, 0 refused, 0 error(s)
  - bb_rsi_mean_reversion_h4: nothing (no evolution: no step better on train, at full and half steps)
  - chandelier_exit_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 24 archived, 37 imported, 4 invalid
- archived: 38 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-11 · **smash_day_reversal** · 3Y -0.21R/tr ±0.05 on 3045: loses now, the interval is below 0
  - 2026-10-11 · **xauusd_power_of_3** · 3Y -0.007R/tr on 362 (not above +0.02: no edge now), 10Y -53.8R (-0.05R/tr) on 1136: none o
  - … 36 more
- strategies made from formations: disc_nas100_h1_252699_up06_f → strategies/
- nothing new: version switches

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, gold_day_session_trend …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inbox: 16 file(s) waiting → research/inbox/free/<name>.md
- crypto-eth-sol-xrp-h4-d1-published-rules: testable 3 (3 strategy), files imported 2
- explore-20261011-2303: testable 1 (1 rule), files imported 0
- explore-20261012-0009: testable 3 (3 formation), files imported 2
- explore-20261012-0025: testable 1 (1 strategy), files imported 1
- explore-20261012-0043: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261012-0104: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261012-0121: testable 3 (2 strategy, 1 formation), files imported 1
- explore-20261012-0133: nothing testable → read for: leads
- explore-20261012-0153: testable 5 (1 strategy, 3 formation, 1 rule), files imported 4
- explore-20261012-0204: testable 4 (3 strategy, 1 rule), files imported 3
- explore-20261012-0224: testable 2 (2 formation), files imported 2
- explore-20261012-0242: testable 4 (2 strategy, 1 formation, 1 rule), files imported 3
- fx-majors-h4-d1-trend-and-reversal-rules: testable 2 (1 strategy, 1 formation), files imported 2
- ger40-xagusd-h1-h4-published-rules: testable 3 (2 strategy, 1 rule), files imported 1
- gold-regime-filters-d1-published: testable 3 (2 strategy, 1 rule), files imported 2
- trend-exit-and-stop-research-for-breakouts: testable 4 (2 strategy, 2 rule), files imported 2
