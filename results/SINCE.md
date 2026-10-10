# SINCE · 2026-10-10

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-09 23:10, 2dbb099)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v5 (new): 3Y +0.20R/tr ±0.18 on 274 · 5Y +0.09R/tr ±0.12 on 479 · 10Y +0.18R/tr ±0.12 on 845
  - xauusd_h4_donchian@v3 (new): 3Y +0.51R/tr ±0.42 on 72 · 5Y +0.20R/tr ±0.29 on 118 · 10Y +0.15R/tr ±0.22 on 224
  - xauusd_h4_donchian@v2 (new): 3Y +0.41R/tr ±0.28 on 77 · 5Y +0.26R/tr ±0.22 on 116 · 10Y +0.12R/tr ±0.16 on 218
  - … 5 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - cp_falling_wedge_wide: needs_more_data → rejected (no edge: excess -0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.21R after costs on 431)
- job answers: 15 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-placebo-supertrend_ema200_trend-v5 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - tsmom_12m: nothing (no evolution: no step better on train, at full and half steps)
  - xauusd_h4_donchian: nothing (no evolution: no step better on train, at full and half steps)
- archived: 1 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-10 · **cp_falling_wedge_wide** · rejected; 425 events; excess -0.02 R; as a trade -0.21R after costs on 431
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 1
  - tsmom_12m: pin -, prune ['v2'] (was -, -)
- nothing new: imports, strategies from formations

Decisions left for the Manager:
- survivors to check: index_orb@v1 (tests: none yet); index_orb@v2 (both tests answered); supertrend_ema200_trend@v1 (tests: none yet) … (9 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema
- 'looks broken' items: 4 → results/ARCHIVE.md: strategy halloween_index_long: v1: 54 trades over 10Y (under 100): unt; strategy metals_january_long: v1: 23 trades over 10Y (under 100): unte; strategy santa_claus_index_long: v1: 30 trades over 10Y (under 100): u …
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, halloween_index_long, ichimoku_kijun_cross …
- formations inconclusive on all 10 years: cp_broadening_top_wide, nas100_turn_of_month_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inventor: since its last run (2026-10-10 00:11, add576a)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v5 (new): 3Y +0.20R/tr ±0.18 on 274 · 5Y +0.09R/tr ±0.12 on 479 · 10Y +0.18R/tr ±0.12 on 845
  - xauusd_h4_donchian@v3 (new): 3Y +0.51R/tr ±0.42 on 72 · 5Y +0.20R/tr ±0.29 on 118 · 10Y +0.15R/tr ±0.22 on 224
  - xauusd_h4_donchian@v2 (new): 3Y +0.41R/tr ±0.28 on 77 · 5Y +0.26R/tr ±0.22 on 116 · 10Y +0.12R/tr ±0.16 on 218
  - … 5 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - cp_falling_wedge_wide: needs_more_data → rejected (no edge: excess -0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.21R after costs on 431)
- job answers: 15 new → results/jobs/<name>.md: auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3, auto-placebo-supertrend_ema200_trend-v5 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - tsmom_12m: nothing (no evolution: no step better on train, at full and half steps)
  - xauusd_h4_donchian: nothing (no evolution: no step better on train, at full and half steps)
- archived: 1 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-10 · **cp_falling_wedge_wide** · rejected; 425 events; excess -0.02 R; as a trade -0.21R after costs on 431
- nothing new: imports, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, halloween_index_long, ichimoku_kijun_cross …
- formations inconclusive on all 10 years: cp_broadening_top_wide, nas100_turn_of_month_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: nothing waiting
