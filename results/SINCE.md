# SINCE · 2026-10-22

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-21 17:11, b133c90)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - eu_close_selloff_continuation_f@v1 (new): 3Y +0.17R/tr ±0.21 on 85 · 5Y +0.13R/tr ±0.15 on 183 · 10Y +0.21R/tr ±0.11 on 313
  - xauusd_orb_m15ny@v1 (new): 3Y -0.27R/tr ±0.07 on 1238 · 5Y -0.34R/tr ±0.05 on 2068 · 10Y -0.44R/tr ±0.03 on 4134
  - vwap_mean_reversion@v1 (new): 3Y running · 5Y running · 10Y running
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - eu_close_selloff_continuation: needs_more_data (edge +0.20 R (q 0.040), +0.05R/trade, CI spans 0)
  - nas100_stress_day_peak_fade: needs_more_data (inconclusive: excess +0.19 R, q 0.462; as a trade +0.07R after costs on 120)
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 5 archived, 7 imported
- archived: 7 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-22 · **keltner_first_pullback** · 3Y +0.020R/tr on 415 works now, but 10Y -82.0R (-0.06R/tr) on 1281: a new regime, or l
  - 2026-10-22 · **pension_rebalance_month_end** · 3Y -0.038R/tr on 130 (not above +0.02), but 10Y +0.3R (+0.00R/tr) on 425: an edge
  - … 5 more
- strategies made from formations: eu_close_selloff_continuation_f → strategies/
- nothing new: job answers, version switches

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (78 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy crypto_xsec_momentum_2w2w: v1: 94 trades over 10Y (under 100); strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy ftse_rebalance_auction_short_wide: v1: 80 trades over 10Y (un …
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, nas100_stress_day_peak_fade …

## Inventor: since its last run (2026-10-21 23:08, 186f7de)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - eu_close_selloff_continuation_f@v1 (new): 3Y +0.17R/tr ±0.21 on 85 · 5Y +0.13R/tr ±0.15 on 183 · 10Y +0.21R/tr ±0.11 on 313
  - xauusd_orb_m15ny@v1 (new): 3Y -0.27R/tr ±0.07 on 1238 · 5Y -0.34R/tr ±0.05 on 2068 · 10Y -0.44R/tr ±0.03 on 4134
  - vwap_mean_reversion@v1 (new): 3Y running · 5Y running · 10Y running
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - eu_close_selloff_continuation: needs_more_data (edge +0.20 R (q 0.040), +0.05R/trade, CI spans 0)
  - nas100_stress_day_peak_fade: needs_more_data (inconclusive: excess +0.19 R, q 0.462; as a trade +0.07R after costs on 120)
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 5 archived, 7 imported
- archived: 7 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-22 · **keltner_first_pullback** · 3Y +0.020R/tr on 415 works now, but 10Y -82.0R (-0.06R/tr) on 1281: a new regime, or l
  - 2026-10-22 · **pension_rebalance_month_end** · 3Y -0.038R/tr on 130 (not above +0.02), but 10Y +0.3R (+0.00R/tr) on 425: an edge
  - … 5 more
- strategies made from formations: eu_close_selloff_continuation_f → strategies/
- nothing new: job answers, version switches

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, nas100_stress_day_peak_fade …

## Researcher: since its last run (2026-10-21 04:07, 9927c08)
- K-mass-009: job law-fear-trend-regime-2 answered → results/jobs/law-fear-trend-regime-2.md: JOB law-fear-trend-regime-2 | filter | keltner_d1_trend@v4, crypto_donchian_trend@v4, xauu

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): K-mass-009

## Inbox: 6 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-2018: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261017-0325: testable 3 (1 formation, 2 rule), files imported 1
- explore-20261017-0527: testable 2 (1 formation, 1 rule), files imported 1
- explore-20261017-0728: testable 2 (2 rule), files imported 0
- explore-20261017-0929: nothing testable → read for: leads
- explore-20261017-1130: testable 2 (1 formation, 1 rule), files imported 1
