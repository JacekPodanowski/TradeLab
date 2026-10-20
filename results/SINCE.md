# SINCE · 2026-10-20

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Executor: since its last run (2026-10-20 12:14, cd74bd8)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - chande_kroll_trend@v1 (new): 3Y -0.02R/tr ±0.02 on 743 · 5Y -0.01R/tr ±0.02 on 1225 · 10Y -0.02R/tr ±0.01 on 2436
  - nasdaq100_peak_hours@v1 (new): 3Y +0.02R/tr ±0.03 on 2783 · 5Y +0.01R/tr ±0.02 on 4669 · 10Y -0.03R/tr ±0.02 on 9086
  - elder_ray_bull_bear@v1 (new): 3Y -0.03R/tr ±0.01 on 4758 · 5Y -0.02R/tr ±0.01 on 7886 · 10Y -0.04R/tr ±0.00 on 16081
  - … 1 more
- drafts from the free agents → research/intake.jsonl: 3 archived, 5 imported
- archived: 3 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-20 · **chande_kroll_trend** · 3Y -0.017R/tr on 743 (not above +0.02: no edge now), 10Y -52.9R (-0.02R/tr) on 2436: none 
  - 2026-10-20 · **elder_ray_bull_bear** · 3Y -0.03R/tr ±0.01 on 4758: loses now, the interval is below 0
  - … 1 more
- nothing new: formation verdicts, job answers, evolver searches, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (77 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 8 → results/ARCHIVE.md: strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy ftse_rebalance_auction_short_wide: v1: 80 trades over 10Y (un; strategy index_event_day_ftse_uk100: v1: 80 trades over 10Y (under 100 …
- with the Inventor (7 days): crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide, fx_carry_calm, index_event_day_ftse_uk100 …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Inventor: since its last run (2026-10-19 23:08, dcfdda3)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - chande_kroll_trend@v1 (new): 3Y -0.02R/tr ±0.02 on 743 · 5Y -0.01R/tr ±0.02 on 1225 · 10Y -0.02R/tr ±0.01 on 2436
  - nasdaq100_peak_hours@v1 (new): 3Y +0.02R/tr ±0.03 on 2783 · 5Y +0.01R/tr ±0.02 on 4669 · 10Y -0.03R/tr ±0.02 on 9086
  - elder_ray_bull_bear@v1 (new): 3Y -0.03R/tr ±0.01 on 4758 · 5Y -0.02R/tr ±0.01 on 7886 · 10Y -0.04R/tr ±0.00 on 16081
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - nikkei_tokyo_fix_dip: rejected (no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.04R after costs on 2572)
  - letf_big_day_close: rejected (no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.02R after costs on 323)
- job answers: 3 new → results/jobs/<name>.md: auto-regime-tokyo_fix_gotobi-v5, crypto-breaks-year-strength, law-fear-trend-regime
- drafts from the free agents → research/intake.jsonl: 9 archived, 5 imported
- archived: 11 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-20 · **gaussian_macd_rsi** · 3Y +0.052R/tr on 123 works now, but 10Y -3.9R (-0.01R/tr) on 455: a new regime, or luck?; 7
  - 2026-10-20 · **ichimoku_chikou_kijun_di** · 3Y +0.043R/tr on 157 works now, but 10Y -32.6R (-0.06R/tr) on 546: a new regime, or 
  - … 9 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - tokyo_fix_gotobi: pin ['v5'], prune ['v1'] (was ['v1'], -)
  - worked.md entry tokyo_fix_gotobi v5 over v1 · 2026-10-20
- nothing new: evolver searches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide, fx_carry_calm, index_event_day_ftse_uk100 …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Researcher: since its last run (2026-10-20 04:05, 0dbc979)
- K-mass-009: job law-fear-trend-regime answered → results/jobs/law-fear-trend-regime.md: JOB law-fear-trend-regime | filter | supertrend_ema200_trend@v13, keltner_breakout@v13, in

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): K-mass-009

## Inbox: 3 file(s) waiting → research/inbox/free/<name>.md
- ctrader-cbots-gold-fx-h1-h4-scan: testable 1 (1 strategy), files imported 1
- tv-nas100-us500-h1-h4-published-rules-b: testable 2 (2 strategy), files imported 2
- tv-nas100-us500-h1-h4-published-rules: testable 3 (2 strategy, 1 rule), files imported 2
