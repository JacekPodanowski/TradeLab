# SINCE · 2026-10-25

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-25 17:09, 05ebbed)
- backfill: 1 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v15 (new): 3Y +0.51R/tr ±0.19 on 231 · 5Y +0.42R/tr ±0.16 on 297 · 10Y +0.45R/tr ±0.16 on 440
- job answers: 2 new → results/jobs/<name>.md: auto-placebo-supertrend_ema200_trend-v15, auto-stress-supertrend_ema200_trend-v15
- archived: 23 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-25 · **crypto_xsec_momentum_2w2w** · 10Y -0.042R/tr on 94 trades, every period negative and too few to ever conclude
  - 2026-10-25 · **crypto_xsec_momentum_top_30d_7d** · 10Y -0.016R/tr on 28 trades, too few to ever conclude
  - … 21 more
- nothing new: formation verdicts, evolver searches, imports, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (81 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Keeper last wrote 2026-10-21 10:50 UTC (4.5 days old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 5 → results/ARCHIVE.md: strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy gold_treasury_regime_momentum: v1: 15 trades over 10Y (under ; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte …
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, ftse_rebalance_auction_short, gold_treasury_regime_momentum, xagusd_h1_ema_cross …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, vol_control_relever_wide

## Inventor: since its last run (2026-10-24 23:06, 3c350a6)
- backfill: 5 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - supertrend_ema200_trend@v15 (new): 3Y +0.51R/tr ±0.19 on 231 · 5Y +0.42R/tr ±0.16 on 297 · 10Y +0.45R/tr ±0.16 on 440
  - pgo_exact_f@v1 (new): 3Y +0.05R/tr ±0.12 on 349 · 5Y +0.07R/tr ±0.10 on 578 · 10Y +0.07R/tr ±0.07 on 1077
  - eu_close_selloff_continuation_f@v3 (new): 3Y +0.19R/tr ±0.21 on 87 · 5Y +0.16R/tr ±0.14 on 192 · 10Y +0.19R/tr ±0.11 on 334
  - … 2 more
- formation verdicts: 3 new or moved → results/formations/INDEX.md:
  - pgo_exact: needs_more_data (edge +0.11 R (q 0.067), +0.00R/trade, CI spans 0)
  - jp225_close_selloff_continuation: rejected (no edge: excess -0.08 R, 90% CI top +0.04 < 0.1; as a trade -0.36R after costs on 256)
  - … 1 more
- job answers: 8 new → results/jobs/<name>.md: auto-placebo-eu_close_selloff_continuation_f-v2, auto-placebo-supertrend_ema200_trend-v15, auto-regime-eu_close_selloff_continuation_f-v2 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - pgo_exact_f: noise (the climb finds as much on shuffled prices: gain +1.343R a trade; 2 of 2 shuffled paths at)
- drafts from the free agents → research/intake.jsonl: 2 archived, 2 imported
- archived: 27 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-25 · **vol_squeeze_breakout** · 3Y -0.12R/tr ±0.03 on 3851: loses now, the interval is below 0
  - 2026-10-25 · **crypto_xsec_momentum_2w2w** · 10Y -0.042R/tr on 94 trades, every period negative and too few to ever conclude
  - … 25 more
- strategies made from formations: pgo_exact_f → strategies/
- nothing new: version switches

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, ftse_rebalance_auction_short, gold_treasury_regime_momentum, xagusd_h1_ema_cross …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, vol_control_relever_wide

## Researcher: since its last run (2026-10-25 04:05, f3b821b)
- nothing new: answers to the Researcher's tests

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): none

## Inbox: nothing waiting
