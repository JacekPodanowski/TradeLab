# SINCE · 2026-10-11

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Manager: since its last run (2026-10-11 19:52, 7367f5f)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - bb_rsi_mean_reversion_h4@v1 (new): 3Y +0.05R/tr ±0.07 on 371 · 5Y +0.03R/tr ±0.06 on 630 · 10Y +0.00R/tr ±0.04 on 1302
  - nas100_macd_session@v1 (new): 3Y +0.05R/tr ±0.09 on 361 · 5Y +0.08R/tr ±0.07 on 599 · 10Y -0.03R/tr ±0.05 on 1180
  - intraday_zscore_reversion@v1 (new): 3Y -0.09R/tr ±0.00 on 49042 · 5Y -0.09R/tr ±0.00 on 81921 · 10Y -0.10R/tr ±0.00 on 160990
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - adr_exhaustion_reversal: rejected (no edge: excess +0.03 R, 90% CI top +0.05 < 0.1; as a trade -0.13R after costs on 10303)
  - gold_london_open_0815: rejected (no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 2574)
- job answers: 2 new → results/jobs/<name>.md: auto-placebo-bb_rsi_mean_reversion_h4-v1, auto-stress-bb_rsi_mean_reversion_h4-v1
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - bb_rsi_mean_reversion_h4: nothing (no evolution: no step better on train, at full and half steps)
  - nas100_macd_session: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 9 archived, 11 imported
- archived: 9 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-11 · **us500_ema_adx_trend** · 3Y -0.078R/tr on 184 (not above +0.02: no edge now), 10Y -118.6R (-0.19R/tr) on 633: none
  - 2026-10-11 · **nq_intraday_breakout_fill_audit** · 3Y -0.05R/tr ±0.04 on 3039: loses now, the interval is below 0
  - … 7 more
- nothing new: version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); golden_master@v1 (both tests answered); golden_master@v2 (both tests answered) … (15 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4
- 'looks broken' items: 4 → results/ARCHIVE.md: strategy halloween_index_long: v1: 54 trades over 10Y (under 100): unt; strategy metals_january_long: v1: 23 trades over 10Y (under 100): unte; strategy santa_claus_index_long: v1: 30 trades over 10Y (under 100): u …
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, halloween_index_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inventor: since its last run (2026-10-11 17:05, d7b5888)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - index_orb@v3 (new): 3Y +0.13R/tr ±0.15 on 508 · 5Y +0.14R/tr ±0.12 on 860 · 10Y +0.14R/tr ±0.09 on 1675
  - supertrend_ema200_trend@v6 (new): 3Y +0.26R/tr ±0.16 on 368 · 5Y +0.16R/tr ±0.13 on 596 · 10Y +0.18R/tr ±0.11 on 1033
  - xauusd_h4_donchian@v4 (new): 3Y +0.51R/tr ±0.24 on 103 · 5Y +0.32R/tr ±0.19 on 156 · 10Y +0.14R/tr ±0.14 on 291
  - … 5 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - adr_exhaustion_reversal: rejected (no edge: excess +0.03 R, 90% CI top +0.05 < 0.1; as a trade -0.13R after costs on 10303)
  - gold_london_open_0815: rejected (no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 2574)
- job answers: 12 new → results/jobs/<name>.md: auto-placebo-bb_rsi_mean_reversion_h4-v1, auto-placebo-golden_master-v2, auto-placebo-index_orb-v3 …
- evolver: 18 search(es) → results/EVOLVER.md: 17 kept, 1 refused, 0 error(s)
  - bb_rsi_mean_reversion_h4: nothing (no evolution: no step better on train, at full and half steps)
  - ema200_adx_gold_cross: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 9 archived, 11 imported
- archived: 15 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-11 · **xtiusd_ma_cross_long** · 10Y -0.03R/tr on 12 trades: about 1 trade a year, can never reach 100; the source itself
  - 2026-10-11 · **xtiusd_seasonal_driving_long** · 10Y +0.40R/tr ±1.12 on 17 trades: about 2 trades a year, can never reach 100, in
  - … 13 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 5
  - index_orb: pin ['v2'], prune ['v1', 'v3'] (was ['v2'], ['v1'])
  - tsmom_12m: pin -, prune ['v2', 'v3'] (was -, ['v2'])
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, halloween_index_long …
- formations inconclusive on all 10 years: trend_crash_rebound_wide

## Inbox: 8 file(s) waiting → research/inbox/free/<name>.md
- explore-20261011-2025: testable 3 (2 formation, 1 rule), files imported 2
- explore-20261011-2045: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261011-2101: testable 3 (2 formation, 1 rule), files imported 2
- mql5-usdjpy-audusd-usdcad-h1-h4-rules: testable 1 (1 strategy), files imported 0
- repo-breakout-fill-and-slippage-models: testable 4 (2 strategy, 2 rule), files imported 2
- tv-eurusd-gbpusd-h4-d1-strategy-scripts: testable 1 (1 strategy), files imported 1
- tv-nas100-us500-h1-h4-strategy-scripts: testable 3 (2 strategy, 1 rule), files imported 2
- weekly-monthly-trend-rotation-indices-gold: testable 3 (2 strategy, 1 rule), files imported 0
