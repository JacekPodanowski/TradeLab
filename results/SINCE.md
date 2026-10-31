# SINCE · 2026-10-31

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Executor: since its last run (2026-10-29 10:15, 8adc1d8)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v7 (new): 3Y +0.59R/tr ±0.41 on 207 · 5Y +0.50R/tr ±0.31 on 319 · 10Y +0.26R/tr ±0.20 on 602
  - elder_ray_bull_bear_power@v1 (new): 3Y +0.06R/tr ±0.11 on 390 · 5Y -0.01R/tr ±0.09 on 625 · 10Y -0.10R/tr ±0.06 on 1212
  - pdh_failed_breakout_short@v1 (new): 3Y +0.05R/tr ±0.14 on 575 · 5Y +0.01R/tr ±0.10 on 915 · 10Y -0.10R/tr ±0.07 on 1891
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - london_outer_level_take: rejected (no edge: excess -0.02 R, 90% CI top +0.00 < 0.1; as a trade -0.24R after costs on 10244)
  - ib_retest_continuation: rejected (no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.21R after costs on 12892)
- job answers: 4 new → results/jobs/<name>.md: auto-news-keltner_d1_trend-v7, auto-placebo-keltner_d1_trend-v7, auto-regime-keltner_d1_trend-v7 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - keltner_d1_trend: nothing (no evolution: no step better on train, at full and half steps)
  - pdh_failed_breakout_short: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 23 archived, 25 imported, 1 invalid
- archived: 24 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-30 · **vortex_trend** · 3Y -0.09R/tr ±0.04 on 3645: loses now, the interval is below 0
  - 2026-10-30 · **macd_zero_cross** · 3Y -0.020R/tr on 2978 (not above +0.02: no edge now), 10Y -678.8R (-0.07R/tr) on 10079: none 
  - … 22 more
- nothing new: version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (73 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Developer last wrote 2026-10-28 22:00 UTC (2.5 days old, limit 49 h); Executor last wrote 2026-10-29 10:20 UTC (47.0 h old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: 1 → results/ARCHIVE.md: strategy trend_filter_200dma_h4: v1: 48 trades over 10Y (under 50): un
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, elder_ray_bull_bear_power, pdh_failed_breakout_short, trend_filter_200dma_h4

## Inventor: since its last run (2026-10-31 08:10, b192e67)
- backfill: 1 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v7 (new): 3Y +0.59R/tr ±0.41 on 207 · 5Y +0.50R/tr ±0.31 on 319 · 10Y +0.26R/tr ±0.20 on 602
- job answers: 3 new → results/jobs/<name>.md: auto-news-keltner_d1_trend-v7, auto-placebo-keltner_d1_trend-v7, auto-regime-keltner_d1_trend-v7
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - keltner_d1_trend: nothing (no evolution: no step better on train, at full and half steps)
- nothing new: formation verdicts, imports, archived, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, elder_ray_bull_bear_power, pdh_failed_breakout_short, trend_filter_200dma_h4

## Inbox: 12 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-1617: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261016-1817: testable 1 (1 formation), files imported 1
- explore-20261017-1331: testable 2 (2 strategy), files imported 2
- explore-20261017-1532: testable 4 (4 strategy), files imported 4
- explore-20261017-1733: testable 1 (1 formation), files imported 1
- explore-20261017-2139: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261018-0144: testable 3 (3 strategy), files imported 3
- explore-20261018-0245: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261018-0447: testable 2 (2 strategy), files imported 2
- explore-20261018-0548: testable 3 (2 strategy, 1 rule), files imported 1
- explore-20261018-0649: testable 3 (3 strategy), files imported 3
- explore-20261018-0752: testable 3 (1 strategy, 2 formation), files imported 3
