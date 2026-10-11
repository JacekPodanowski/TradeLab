# SINCE · 2026-10-11

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-11 19:52, 7367f5f)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - crypto_donchian_trend@v2 (new): 3Y +0.53R/tr ±0.62 on 50 · 5Y +0.54R/tr ±0.48 on 75 · 10Y +0.54R/tr ±0.39 on 126
  - xauusd_h4_donchian@v5 (new): 3Y +0.50R/tr ±0.21 on 105 · 5Y +0.27R/tr ±0.17 on 160 · 10Y +0.15R/tr ±0.12 on 301
  - crypto_donchian_trend@v3 (new): 3Y +0.22R/tr ±0.53 on 67 · 5Y +0.24R/tr ±0.42 on 106 · 10Y +0.18R/tr ±0.34 on 174
  - … 6 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - hidden_bull_div_xau_m1: rejected (edge +0.01 R (q 0.032) doesn't pay: -0.54R after costs; with a 3.1-ATR stop -0.23R)
- job answers: 8 new → results/jobs/<name>.md: auto-placebo-bb_rsi_mean_reversion_h4-v1, auto-placebo-bb_rsi_mean_reversion_h4-v2, auto-placebo-golden_master-v4 …
- evolver: 6 search(es) → results/EVOLVER.md: 6 kept, 0 refused, 0 error(s)
  - bb_rsi_mean_reversion_h4: nothing (no evolution: no step better on train, at full and half steps)
  - crypto_donchian_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 14 archived, 17 imported, 2 invalid
- archived: 14 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-11 · **us500_ema_adx_trend** · 3Y -0.078R/tr on 184 (not above +0.02: no edge now), 10Y -118.6R (-0.19R/tr) on 633: none
  - 2026-10-11 · **nq_intraday_breakout_fill_audit** · 3Y -0.05R/tr ±0.04 on 3039: loses now, the interval is below 0
  - … 12 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); golden_master@v1 (both tests answered) … (18 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4
- 'looks broken' items: 4 → results/ARCHIVE.md: strategy halloween_index_long: v1: 54 trades over 10Y (under 100): unt; strategy metals_january_long: v1: 23 trades over 10Y (under 100): unte; strategy santa_claus_index_long: v1: 30 trades over 10Y (under 100): u …
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, gold_pullback_window …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inventor: since its last run (2026-10-11 21:31, bd73c67)
- backfill: 7 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - crypto_donchian_trend@v2 (new): 3Y +0.53R/tr ±0.62 on 50 · 5Y +0.54R/tr ±0.48 on 75 · 10Y +0.54R/tr ±0.39 on 126
  - xauusd_h4_donchian@v5 (new): 3Y +0.50R/tr ±0.21 on 105 · 5Y +0.27R/tr ±0.17 on 160 · 10Y +0.15R/tr ±0.12 on 301
  - crypto_donchian_trend@v3 (new): 3Y +0.22R/tr ±0.53 on 67 · 5Y +0.24R/tr ±0.42 on 106 · 10Y +0.18R/tr ±0.34 on 174
  - … 4 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - hidden_bull_div_xau_m1: rejected (edge +0.01 R (q 0.032) doesn't pay: -0.54R after costs; with a 3.1-ATR stop -0.23R)
- job answers: 6 new → results/jobs/<name>.md: auto-placebo-bb_rsi_mean_reversion_h4-v2, auto-placebo-golden_master-v4, auto-placebo-xauusd_h4_donchian-v5 …
- evolver: 5 search(es) → results/EVOLVER.md: 5 kept, 0 refused, 0 error(s)
  - bb_rsi_mean_reversion_h4: nothing (no evolution: no step better on train, at full and half steps)
  - crypto_donchian_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 5 archived, 6 imported, 2 invalid
- archived: 5 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-11 · **smash_day_reversal** · 3Y -0.21R/tr ±0.05 on 3045: loses now, the interval is below 0
  - 2026-10-11 · **xauusd_power_of_3** · 3Y -0.007R/tr on 362 (not above +0.02: no edge now), 10Y -53.8R (-0.05R/tr) on 1136: none o
  - … 3 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, gold_pullback_window …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inbox: 14 file(s) waiting → research/inbox/free/<name>.md
- explore-20261011-2025: testable 3 (2 formation, 1 rule), files imported 2
- explore-20261011-2045: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261011-2101: testable 3 (2 formation, 1 rule), files imported 2
- explore-20261011-2120: testable 3 (1 strategy, 1 formation, 1 rule), files imported 1
- explore-20261011-2140: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261011-2202: testable 1 (1 formation), files imported 1
- explore-20261011-2223: testable 3 (1 strategy, 2 rule), files imported 1
- explore-20261011-2245: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261011-2303: testable 1 (1 rule), files imported 0
- mql5-usdjpy-audusd-usdcad-h1-h4-rules: testable 1 (1 strategy), files imported 0
- repo-breakout-fill-and-slippage-models: testable 4 (2 strategy, 2 rule), files imported 2
- tv-eurusd-gbpusd-h4-d1-strategy-scripts: testable 1 (1 strategy), files imported 1
- tv-nas100-us500-h1-h4-strategy-scripts: testable 3 (2 strategy, 1 rule), files imported 2
- weekly-monthly-trend-rotation-indices-gold: testable 3 (2 strategy, 1 rule), files imported 0
