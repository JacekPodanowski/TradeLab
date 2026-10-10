# SINCE · 2026-10-10

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

## Manager: since its last run (2026-10-09 23:10, 2dbb099)
- backfill: 14 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v5 (new): 3Y +0.20R/tr ±0.18 on 274 · 5Y +0.09R/tr ±0.12 on 479 · 10Y +0.18R/tr ±0.12 on 845
  - crypto_donchian_trend@v1 (new): 3Y +0.74R/tr ±0.79 on 45 · 5Y +0.74R/tr ±0.59 on 69 · 10Y +0.62R/tr ±0.46 on 119
  - xauusd_h4_donchian@v3 (new): 3Y +0.51R/tr ±0.42 on 72 · 5Y +0.20R/tr ±0.29 on 118 · 10Y +0.15R/tr ±0.22 on 224
  - … 11 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - quarter_hour_boundary_reversal: needs_more_data (its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_)
  - magic_hour_reversion: rejected (no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.31R after costs on 45349)
- job answers: 17 new → results/jobs/<name>.md: auto-placebo-golden_master-v1, auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3 …
- evolver: 4 search(es) → results/EVOLVER.md: 3 kept, 1 refused, 0 error(s)
  - golden_master: nothing (no evolution: no step better on train, at full and half steps)
  - tsmom_12m: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 20 archived, 1 duplicate, 27 imported, 2 invalid
  - williams_vix_fix_capitulation: duplicate (dropped before: the same claim as atr_spike_mean_reversion (fear spike then boun)
- archived: 22 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-10 · **xauusd_propfirm_mr** · 10Y -0.130R/tr on 114 (not above +0.02: no edge now), 10Y -14.8R (-0.13R/tr) on 114: none 
  - 2026-10-10 · **xauusd_xagusd_ema_rsi** · 3Y +0.013R/tr on 360 (not above +0.02: no edge now), 10Y -160.8R (-0.14R/tr) on 1169: n
  - … 20 more
- version switches and improvements → control/portfolio.yaml, knowledge/compendium.md: 1
  - tsmom_12m: pin -, prune ['v2'] (was -, -)
- nothing new: strategies from formations

Decisions left for the Manager:
- survivors to check: golden_master@v1 (both tests answered); index_orb@v1 (tests: none yet); index_orb@v2 (both tests answered) … (10 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master
- 'looks broken' items: 6 → results/ARCHIVE.md: strategy halloween_index_long: v1: 54 trades over 10Y (under 100): unt; strategy metals_january_long: v1: 23 trades over 10Y (under 100): unte; strategy santa_claus_index_long: v1: 30 trades over 10Y (under 100): u …
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, halloween_index_long …
- formations inconclusive on all 10 years: cp_broadening_top_wide, nas100_turn_of_month_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inventor: since its last run (2026-10-10 00:11, add576a)
- backfill: 14 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v5 (new): 3Y +0.20R/tr ±0.18 on 274 · 5Y +0.09R/tr ±0.12 on 479 · 10Y +0.18R/tr ±0.12 on 845
  - crypto_donchian_trend@v1 (new): 3Y +0.74R/tr ±0.79 on 45 · 5Y +0.74R/tr ±0.59 on 69 · 10Y +0.62R/tr ±0.46 on 119
  - xauusd_h4_donchian@v3 (new): 3Y +0.51R/tr ±0.42 on 72 · 5Y +0.20R/tr ±0.29 on 118 · 10Y +0.15R/tr ±0.22 on 224
  - … 11 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - quarter_hour_boundary_reversal: needs_more_data (its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_)
  - magic_hour_reversion: rejected (no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.31R after costs on 45349)
- job answers: 17 new → results/jobs/<name>.md: auto-placebo-golden_master-v1, auto-placebo-index_orb-v2, auto-placebo-supertrend_ema200_trend-v3 …
- evolver: 4 search(es) → results/EVOLVER.md: 3 kept, 1 refused, 0 error(s)
  - golden_master: nothing (no evolution: no step better on train, at full and half steps)
  - tsmom_12m: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 20 archived, 1 duplicate, 27 imported, 2 invalid
  - williams_vix_fix_capitulation: duplicate (dropped before: the same claim as atr_spike_mean_reversion (fear spike then boun)
- archived: 22 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-10 · **xauusd_propfirm_mr** · 10Y -0.130R/tr on 114 (not above +0.02: no edge now), 10Y -14.8R (-0.13R/tr) on 114: none 
  - 2026-10-10 · **xauusd_xagusd_ema_rsi** · 3Y +0.013R/tr on 360 (not above +0.02: no edge now), 10Y -160.8R (-0.14R/tr) on 1169: n
  - … 20 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asian_sweep_reclaim, ema200_adx_gold_cross, fx_ema_cross_daily_trend, ger40_orb, halloween_index_long …
- formations inconclusive on all 10 years: cp_broadening_top_wide, nas100_turn_of_month_wide, pwh_pwl_sweep_reversal_eurusd_wide, trend_crash_rebound_wide

## Inbox: 15 file(s) waiting → research/inbox/free/<name>.md
- bitcoin-ethereum-h1-h4-published-rules: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261009-2234: testable 3 (1 strategy, 2 rule), files imported 1
- explore-20261010-2029: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261010-2050: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261010-2109: testable 3 (2 formation, 1 rule), files imported 1
- explore-20261010-2121: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261010-2132: testable 1 (1 formation), files imported 1
- explore-20261010-2149: testable 4 (3 strategy, 1 rule), files imported 3
- explore-20261010-2159: testable 3 (2 formation, 1 rule), files imported 2
- explore-20261010-2215: testable 4 (2 formation, 2 rule), files imported 1
- explore-20261010-2236: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- fx-majors-h4-d1-published-rules: testable 1 (1 strategy), files imported 0
- oil-xtiusd-published-rules: testable 4 (3 strategy, 1 rule), files imported 3
- tv-us500-ger40-daily-swing-scripts: testable 4 (2 strategy, 2 formation), files imported 1
- tv-xagusd-xauusd-h1-strategy-scripts: testable 5 (4 strategy, 1 formation), files imported 4
