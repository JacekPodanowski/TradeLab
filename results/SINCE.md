# SINCE · 2026-11-06

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-11-02 10:10, bfcf0da)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - usdjpy_h1_donchian_engine@v1 (new): 3Y +0.31R/tr ±0.24 on 197 · 5Y +0.43R/tr ±0.19 on 332 · 10Y +0.29R/tr ±0.14 on 638
  - first_hour_range_continuation@v1 (new): 3Y +0.54R/tr ±0.68 on 27 · 5Y +0.40R/tr ±0.52 on 37 · 10Y +0.61R/tr ±0.44 on 100
  - stagge_dax_turnaround@v1 (new): 3Y +0.14R/tr ±0.24 on 46 · 5Y +0.15R/tr ±0.18 on 89 · 10Y +0.13R/tr ±0.12 on 182
  - … 6 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - us_index_930_retest_continuation: rejected (no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.15R after costs on 3973)
  - us_index_930_midpoint_reversion: rejected (no edge: excess +0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 14908)
- job answers: 32 new → results/jobs/<name>.md: auto-news-btc_peak_hours_21utc-v1, auto-news-gold_h1_bb_newhigh_breakout-v1, auto-news-h_usdjpy_london_open_momentum_2-v1 …
- evolver: 12 search(es) → results/EVOLVER.md: 11 kept, 1 refused, 0 error(s)
  - aroon_bb_dip_scalp: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
  - btc_h1_macd_d1_trend: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 104 archived, 1 duplicate, 111 imported, 5 invalid
  - nas100_overnight_drift: duplicate (knowledge/failed.md names it: - **K-indices-001 · Trend profits come overnight, )
- archived: 105 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-11-03 · **gold_monday_short** · 3Y -0.107R/tr on 153 (not above +0.02: no edge now), 10Y -14.9R (-0.03R/tr) on 512: none ov
  - 2026-11-03 · **bearish_comeback_eth_m15** · 3Y -0.19R/tr ±0.03 on 3902: loses now, the interval is below 0
  - … 103 more
- nothing new: version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (77 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Inventor last wrote 2026-11-02 08:50 UTC (3.8 days old, limit 49 h); Developer last wrote 2026-10-31 22:00 UTC (5.3 days old, limit 49 h); Keeper last wrote 2026-11-01 06:40 UTC (4.9 days old, limit 49 h); Executor last wrote 2026-11-02 10:15 UTC (3.8 days old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: 2 → results/ARCHIVE.md: strategy trend_filter_200dma_h4: v1: 48 trades over 10Y (under 50): un; strategy xauusd_horizon_coil_breakout: v1: 31 trades over 10Y (under 5
- archive rule lists 0 strategy family(ies), 2 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): rsi2_us_index_dip, trend_filter_200dma_h4, xauusd_horizon_coil_breakout

## Inventor: since its last run (2026-11-02 08:14, 5edc69f)
- backfill: 10 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v8 (new): 3Y +0.81R/tr ±0.48 on 217 · 5Y +0.64R/tr ±0.36 on 338 · 10Y +0.33R/tr ±0.22 on 651
  - usdjpy_h1_donchian_engine@v1 (new): 3Y +0.31R/tr ±0.24 on 197 · 5Y +0.43R/tr ±0.19 on 332 · 10Y +0.29R/tr ±0.14 on 638
  - first_hour_range_continuation@v1 (new): 3Y +0.54R/tr ±0.68 on 27 · 5Y +0.40R/tr ±0.52 on 37 · 10Y +0.61R/tr ±0.44 on 100
  - … 7 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - us_index_930_retest_continuation: rejected (no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.15R after costs on 3973)
  - us_index_930_midpoint_reversion: rejected (no edge: excess +0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 14908)
- job answers: 38 new → results/jobs/<name>.md: auto-news-btc_peak_hours_21utc-v1, auto-news-gold_h1_bb_newhigh_breakout-v1, auto-news-h_usdjpy_london_open_momentum_2-v1 …
- evolver: 13 search(es) → results/EVOLVER.md: 12 kept, 1 refused, 0 error(s)
  - aroon_bb_dip_scalp: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
  - btc_h1_macd_d1_trend: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 104 archived, 1 duplicate, 111 imported, 5 invalid
  - nas100_overnight_drift: duplicate (knowledge/failed.md names it: - **K-indices-001 · Trend profits come overnight, )
- archived: 105 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-11-03 · **gold_monday_short** · 3Y -0.107R/tr on 153 (not above +0.02: no edge now), 10Y -14.9R (-0.03R/tr) on 512: none ov
  - 2026-11-03 · **bearish_comeback_eth_m15** · 3Y -0.19R/tr ±0.03 on 3902: loses now, the interval is below 0
  - … 103 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): rsi2_us_index_dip, trend_filter_200dma_h4, xauusd_horizon_coil_breakout

## Inbox: 63 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-0541: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261017-1835: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261017-1937: testable 2 (2 strategy), files imported 2
- explore-20261018-0854: testable 2 (2 strategy), files imported 2
- explore-20261019-0136: testable 1 (1 formation), files imported 1
- explore-20261024-0825: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261024-0906: testable 2 (1 strategy, 1 rule), files imported 0
- explore-20261024-0947: testable 2 (2 strategy), files imported 2
- explore-20261024-1028: testable 4 (3 strategy, 1 formation), files imported 4
- explore-20261024-1109: testable 5 (3 strategy, 2 formation), files imported 5
- explore-20261024-1150: testable 4 (3 strategy, 1 formation), files imported 3
- explore-20261024-1231: testable 2 (2 strategy), files imported 2
- explore-20261024-1312: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261024-1353: testable 1 (1 strategy), files imported 1
- explore-20261024-1434: testable 2 (1 formation, 1 rule), files imported 1
- explore-20261024-1515: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261024-1556: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261024-1637: testable 4 (4 strategy), files imported 4
- … 45 more files: the Executor's task 4 lists them
