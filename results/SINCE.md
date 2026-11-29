# SINCE · 2026-11-29

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-11-02 10:10, bfcf0da)
- backfill: 20 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - usdjpy_h1_donchian_engine@v1 (new): 3Y +0.31R/tr ±0.24 on 197 · 5Y +0.43R/tr ±0.19 on 332 · 10Y +0.29R/tr ±0.14 on 638
  - us_index_preopen_high_opening_drive@v1 (new): 3Y +0.22R/tr ±0.16 on 281 · 5Y +0.17R/tr ±0.12 on 473 · 10Y +0.08R/tr ±0.07 on 1032
  - first_hour_range_continuation@v1 (new): 3Y +0.54R/tr ±0.68 on 27 · 5Y +0.40R/tr ±0.52 on 37 · 10Y +0.61R/tr ±0.44 on 100
  - … 17 more
- formation verdicts: 4 new or moved → results/formations/INDEX.md:
  - gold_daily_sign_alternation: needs_more_data (0 events < 100)
  - level_age_breakout_continuation: rejected (no edge: excess +0.04 R, 90% CI top +0.08 < 0.1; as a trade -0.06R after costs on 2067)
  - … 2 more
- job answers: 70 new → results/jobs/<name>.md: auto-news-btc_peak_hours_21utc-v1, auto-news-gbpjpy_monday_seasonal_long-v1, auto-news-gold_h1_bb_newhigh_breakout-v1 …
- evolver: 25 search(es) → results/EVOLVER.md: 24 kept, 1 refused, 0 error(s)
  - aroon_bb_dip_scalp: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
  - bernstein_sma18_reversal_m30: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 216 archived, 4 duplicate, 227 imported, 12 invalid
  - nas100_overnight_drift: duplicate (knowledge/failed.md names it: - **K-indices-001 · Trend profits come overnight, )
  - xtiusd_last_half_hour_momentum: duplicate (knowledge/failed.md names it: - **XTIUSD first half hour predicts the last half )
- archived: 219 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-11-03 · **gold_monday_short** · 3Y -0.107R/tr on 153 (not above +0.02: no edge now), 10Y -14.9R (-0.03R/tr) on 512: none ov
  - 2026-11-03 · **bearish_comeback_eth_m15** · 3Y -0.19R/tr ±0.03 on 3902: loses now, the interval is below 0
  - … 217 more
- nothing new: version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (79 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Inventor last wrote 2026-11-02 08:50 UTC (27.6 days old, limit 49 h); Developer last wrote 2026-10-31 22:00 UTC (29.0 days old, limit 49 h); Keeper last wrote 2026-11-01 06:40 UTC (28.6 days old, limit 49 h); Executor last wrote 2026-11-02 10:15 UTC (27.5 days old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: 5 → results/ARCHIVE.md: strategy jp225_msci_review_close_short: v1: 39 trades over 10Y (under ; strategy nas100_witching_day_short: v1: 40 trades over 10Y (under 50):; strategy trend_filter_200dma_h4: v1: 48 trades over 10Y (under 50): un …
- archive rule lists 0 strategy family(ies), 2 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): jp225_msci_review_close_short, nas100_witching_day_short, trend_filter_200dma_h4, xauusd_horizon_coil_breakout

## Inventor: since its last run (2026-11-02 08:14, 5edc69f)
- backfill: 21 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v8 (new): 3Y +0.81R/tr ±0.48 on 217 · 5Y +0.64R/tr ±0.36 on 338 · 10Y +0.33R/tr ±0.22 on 651
  - usdjpy_h1_donchian_engine@v1 (new): 3Y +0.31R/tr ±0.24 on 197 · 5Y +0.43R/tr ±0.19 on 332 · 10Y +0.29R/tr ±0.14 on 638
  - us_index_preopen_high_opening_drive@v1 (new): 3Y +0.22R/tr ±0.16 on 281 · 5Y +0.17R/tr ±0.12 on 473 · 10Y +0.08R/tr ±0.07 on 1032
  - … 18 more
- formation verdicts: 4 new or moved → results/formations/INDEX.md:
  - gold_daily_sign_alternation: needs_more_data (0 events < 100)
  - level_age_breakout_continuation: rejected (no edge: excess +0.04 R, 90% CI top +0.08 < 0.1; as a trade -0.06R after costs on 2067)
  - … 2 more
- job answers: 76 new → results/jobs/<name>.md: auto-news-btc_peak_hours_21utc-v1, auto-news-gbpjpy_monday_seasonal_long-v1, auto-news-gold_h1_bb_newhigh_breakout-v1 …
- evolver: 26 search(es) → results/EVOLVER.md: 25 kept, 1 refused, 0 error(s)
  - aroon_bb_dip_scalp: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
  - bernstein_sma18_reversal_m30: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 216 archived, 4 duplicate, 227 imported, 12 invalid
  - nas100_overnight_drift: duplicate (knowledge/failed.md names it: - **K-indices-001 · Trend profits come overnight, )
  - xtiusd_last_half_hour_momentum: duplicate (knowledge/failed.md names it: - **XTIUSD first half hour predicts the last half )
- archived: 219 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-11-03 · **gold_monday_short** · 3Y -0.107R/tr on 153 (not above +0.02: no edge now), 10Y -14.9R (-0.03R/tr) on 512: none ov
  - 2026-11-03 · **bearish_comeback_eth_m15** · 3Y -0.19R/tr ±0.03 on 3902: loses now, the interval is below 0
  - … 217 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): jp225_msci_review_close_short, nas100_witching_day_short, trend_filter_200dma_h4, xauusd_horizon_coil_breakout

## Inbox: 138 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-0541: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261016-0742: testable 2 (1 formation, 1 rule), files imported 1
- explore-20261016-0943: testable 5 (5 strategy), files imported 5
- explore-20261017-1835: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261017-1937: testable 2 (2 strategy), files imported 2
- explore-20261018-0854: testable 2 (2 strategy), files imported 2
- explore-20261018-1400: testable 2 (2 strategy), files imported 2
- explore-20261019-0136: testable 1 (1 formation), files imported 1
- explore-20261024-0825: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261024-0906: testable 2 (1 strategy, 1 rule), files imported 0
- explore-20261024-0947: testable 2 (2 strategy), files imported 2
- explore-20261024-1028: testable 4 (3 strategy, 1 formation), files imported 4
- explore-20261024-1109: testable 5 (3 strategy, 2 formation), files imported 5
- explore-20261024-1150: testable 4 (3 strategy, 1 formation), files imported 3
- … 124 more files: the Executor's task 4 lists them
