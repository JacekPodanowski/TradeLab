# SINCE · 2026-10-20

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-20 12:14, cd74bd8)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - gold_btc_dual_mom@v1 (new): 3Y +0.10R/tr ±0.09 on 162 · 5Y +0.07R/tr ±0.07 on 242 · 10Y +0.04R/tr ±0.06 on 409
  - gold_treasury_regime_momentum@v1 (new): 3Y +1.10R/tr ±1.34 on 5 · 5Y +1.10R/tr ±1.34 on 5 · 10Y +0.08R/tr ±1.14 on 15
  - ict_nas_prebos_retest@v1 (new): 3Y running · 5Y running · 10Y running
- job answers: 3 new → results/jobs/<name>.md: auto-placebo-gold_btc_dual_mom-v1, auto-regime-gold_btc_dual_mom-v1, auto-stress-gold_btc_dual_mom-v1
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - gold_btc_dual_mom: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 5 archived, 10 imported
- archived: 5 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-20 · **chande_kroll_trend** · 3Y -0.017R/tr on 743 (not above +0.02: no edge now), 10Y -52.9R (-0.02R/tr) on 2436: none 
  - 2026-10-20 · **elder_ray_bull_bear** · 3Y -0.03R/tr ±0.01 on 4758: loses now, the interval is below 0
  - … 3 more
- nothing new: formation verdicts, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (78 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 9 → results/ARCHIVE.md: strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy ftse_rebalance_auction_short_wide: v1: 80 trades over 10Y (un; strategy gold_treasury_regime_momentum: v1: 15 trades over 10Y (under  …
- with the Inventor (7 days): crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide, fx_carry_calm, gold_treasury_regime_momentum …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Inventor: since its last run (2026-10-19 23:08, dcfdda3)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - gold_btc_dual_mom@v1 (new): 3Y +0.10R/tr ±0.09 on 162 · 5Y +0.07R/tr ±0.07 on 242 · 10Y +0.04R/tr ±0.06 on 409
  - gold_treasury_regime_momentum@v1 (new): 3Y +1.10R/tr ±1.34 on 5 · 5Y +1.10R/tr ±1.34 on 5 · 10Y +0.08R/tr ±1.14 on 15
  - ict_nas_prebos_retest@v1 (new): 3Y running · 5Y running · 10Y running
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - nikkei_tokyo_fix_dip: rejected (no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.04R after costs on 2572)
  - letf_big_day_close: rejected (no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.02R after costs on 323)
- job answers: 6 new → results/jobs/<name>.md: auto-placebo-gold_btc_dual_mom-v1, auto-regime-gold_btc_dual_mom-v1, auto-regime-tokyo_fix_gotobi-v5 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - gold_btc_dual_mom: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 11 archived, 10 imported
- archived: 13 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-20 · **gaussian_macd_rsi** · 3Y +0.052R/tr on 123 works now, but 10Y -3.9R (-0.01R/tr) on 455: a new regime, or luck?; 7
  - 2026-10-20 · **ichimoku_chikou_kijun_di** · 3Y +0.043R/tr on 157 works now, but 10Y -32.6R (-0.06R/tr) on 546: a new regime, or 
  - … 11 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - tokyo_fix_gotobi: pin ['v5'], prune ['v1'] (was ['v1'], -)
  - worked.md entry tokyo_fix_gotobi v5 over v1 · 2026-10-20
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide, fx_carry_calm, gold_treasury_regime_momentum …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Researcher: since its last run (2026-10-20 04:05, 0dbc979)
- K-mass-009: job law-fear-trend-regime answered → results/jobs/law-fear-trend-regime.md: JOB law-fear-trend-regime | filter | supertrend_ema200_trend@v13, keltner_breakout@v13, in

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): K-mass-009

## Inbox: 7 file(s) waiting → research/inbox/free/<name>.md
- crypto-btc-eth-h4-d1-published-trend-rules: testable 2 (2 strategy), files imported 2
- ctrader-cbots-gold-fx-h1-h4-scan-b: testable 1 (1 strategy), files imported 1
- ctrader-cbots-gold-fx-h1-h4-scan: testable 1 (1 strategy), files imported 1
- quantconnect-d1-trend-and-carry-rules-after-costs-b: testable 3 (1 strategy, 2 rule), files imported 1
- quantconnect-d1-trend-and-carry-rules-after-costs: testable 2 (1 strategy, 1 rule), files imported 1
- tv-nas100-us500-h1-h4-published-rules-b: testable 2 (2 strategy), files imported 2
- tv-nas100-us500-h1-h4-published-rules: testable 3 (2 strategy, 1 rule), files imported 2
