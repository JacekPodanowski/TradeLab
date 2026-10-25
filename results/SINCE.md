# SINCE · 2026-10-25

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-25 07:09, d61a8d8)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - pgo_exact_f@v1 (new): 3Y +0.05R/tr ±0.12 on 349 · 5Y +0.07R/tr ±0.10 on 578 · 10Y +0.07R/tr ±0.07 on 1077
  - eu_close_selloff_continuation_f@v3 (new): 3Y +0.19R/tr ±0.21 on 87 · 5Y +0.16R/tr ±0.14 on 192 · 10Y +0.19R/tr ±0.11 on 334
  - eu_close_selloff_continuation_f@v2 (new): 3Y +0.08R/tr ±0.11 on 275 · 5Y +0.04R/tr ±0.08 on 516 · 10Y +0.06R/tr ±0.07 on 881
  - … 1 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - pgo_exact: needs_more_data (edge +0.11 R (q 0.067), +0.00R/trade, CI spans 0)
  - jp225_close_selloff_continuation: rejected (no edge: excess -0.08 R, 90% CI top +0.04 < 0.1; as a trade -0.36R after costs on 256)
  - … 1 more
- job answers: 4 new → results/jobs/<name>.md: auto-placebo-eu_close_selloff_continuation_f-v2, auto-regime-eu_close_selloff_continuation_f-v2, auto-stress-eu_close_selloff_continuation_f-v2 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - pgo_exact_f: noise (the climb finds as much on shuffled prices: gain +1.343R a trade; 2 of 2 shuffled paths at)
- archived: 2 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-25 · **ger40_close_selloff_continuation** · rejected; 226 events; excess -0.04 R; as a trade -0.14R after costs on 267
  - 2026-10-25 · **jp225_close_selloff_continuation** · rejected; 194 events; excess -0.08 R; as a trade -0.36R after costs on 256
- strategies made from formations: pgo_exact_f → strategies/
- nothing new: imports, version switches

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (80 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Keeper last wrote 2026-10-21 10:50 UTC (3.9 days old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy crypto_xsec_momentum_2w2w: v1: 94 trades over 10Y (under 100); strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy ftse_rebalance_auction_short_wide: v1: 80 trades over 10Y (un …
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Inventor: since its last run (2026-10-24 23:06, 3c350a6)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - pgo_exact_f@v1 (new): 3Y +0.05R/tr ±0.12 on 349 · 5Y +0.07R/tr ±0.10 on 578 · 10Y +0.07R/tr ±0.07 on 1077
  - eu_close_selloff_continuation_f@v3 (new): 3Y +0.19R/tr ±0.21 on 87 · 5Y +0.16R/tr ±0.14 on 192 · 10Y +0.19R/tr ±0.11 on 334
  - eu_close_selloff_continuation_f@v2 (new): 3Y +0.08R/tr ±0.11 on 275 · 5Y +0.04R/tr ±0.08 on 516 · 10Y +0.06R/tr ±0.07 on 881
  - … 1 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - pgo_exact: needs_more_data (edge +0.11 R (q 0.067), +0.00R/trade, CI spans 0)
  - jp225_close_selloff_continuation: rejected (no edge: excess -0.08 R, 90% CI top +0.04 < 0.1; as a trade -0.36R after costs on 256)
  - … 1 more
- job answers: 4 new → results/jobs/<name>.md: auto-placebo-eu_close_selloff_continuation_f-v2, auto-regime-eu_close_selloff_continuation_f-v2, auto-stress-eu_close_selloff_continuation_f-v2 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - pgo_exact_f: noise (the climb finds as much on shuffled prices: gain +1.343R a trade; 2 of 2 shuffled paths at)
- drafts from the free agents → research/intake.jsonl: 2 archived, 2 imported
- archived: 4 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-25 · **vol_squeeze_breakout** · 3Y -0.12R/tr ±0.03 on 3851: loses now, the interval is below 0
  - 2026-10-25 · **h_vol_squeeze_breakout** · rejected; 17,324 events; excess -0.01 R; as a trade -0.17R after costs on 17,528
  - … 2 more
- strategies made from formations: pgo_exact_f → strategies/
- nothing new: version switches

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Researcher: since its last run (2026-10-25 04:05, f3b821b)
- nothing new: answers to the Researcher's tests

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): none

## Inbox: nothing waiting
