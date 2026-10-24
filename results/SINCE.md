# SINCE · 2026-10-24

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-23 17:11, cdd47b4)
- backfill: 1 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - engulfing_zone_retest@v1 (new): 3Y -0.13R/tr ±0.03 on 3556 · 5Y -0.16R/tr ±0.02 on 5974 · 10Y -0.23R/tr ±0.01 on 11731
- drafts from the free agents → research/intake.jsonl: 1 archived, 1 imported
- archived: 1 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-24 · **engulfing_zone_retest** · 3Y -0.13R/tr ±0.03 on 3556: loses now, the interval is below 0
- nothing new: formation verdicts, job answers, evolver searches, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (79 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy crypto_xsec_momentum_2w2w: v1: 94 trades over 10Y (under 100); strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy ftse_rebalance_auction_short_wide: v1: 80 trades over 10Y (un …
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Inventor: since its last run (2026-10-21 23:08, 186f7de)
- backfill: 5 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - eu_close_selloff_continuation_f@v1 (new): 3Y +0.17R/tr ±0.21 on 85 · 5Y +0.13R/tr ±0.15 on 183 · 10Y +0.21R/tr ±0.11 on 313
  - xauusd_forecast_to_fill@v1 (new): 3Y +0.14R/tr ±0.11 on 318 · 5Y +0.09R/tr ±0.09 on 454 · 10Y +0.04R/tr ±0.07 on 835
  - engulfing_zone_retest@v1 (new): 3Y -0.13R/tr ±0.03 on 3556 · 5Y -0.16R/tr ±0.02 on 5974 · 10Y -0.23R/tr ±0.01 on 11731
  - … 2 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - eu_close_selloff_continuation: needs_more_data (edge +0.20 R (q 0.040), +0.05R/trade, CI spans 0)
  - xagusd_weekend_gap_fill: rejected (doesn't pay: excess +0.07 R (q 0.701), but as a trade -0.29R after costs, 90% CI top -0.19)
  - … 1 more
- job answers: 5 new → results/jobs/<name>.md: auto-placebo-xauusd_forecast_to_fill-v1, auto-regime-xauusd_forecast_to_fill-v1, auto-stress-xauusd_forecast_to_fill-v1 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: too_few (too few trades to check (each evolution under 100 on check))
  - xauusd_forecast_to_fill: noise (the climb finds as much on shuffled prices: gain +2.489R a trade; 2 of 9 shuffled paths at)
- drafts from the free agents → research/intake.jsonl: 13 archived, 13 imported
- archived: 20 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-22 · **keltner_first_pullback** · 3Y +0.020R/tr on 415 works now, but 10Y -82.0R (-0.06R/tr) on 1281: a new regime, or l
  - 2026-10-22 · **pension_rebalance_month_end** · 3Y -0.038R/tr on 130 (not above +0.02), but 10Y +0.3R (+0.00R/tr) on 425: an edge
  - … 18 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 1
  - tokyo_fix_gotobi: pin ['v5'], prune ['v1', 'v6', 'v7'] (was ['v5'], ['v1'])
- strategies made from formations: eu_close_selloff_continuation_f → strategies/

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Researcher: since its last run (2026-10-22 04:05, b3fdeb5)
- nothing new: answers to the Researcher's tests

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): none

## Inbox: 1 file(s) waiting → research/inbox/free/<name>.md
- explore-20261018-1057: testable 2 (1 strategy, 1 rule), files imported 1
