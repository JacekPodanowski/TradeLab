# SINCE · 2026-11-01

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-31 10:10, 558e9ce)
- backfill: 2 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - ftse_event_day_auction_short@v1 (new): 3Y +0.21R/tr ±0.24 on 24 · 5Y +0.14R/tr ±0.23 on 39 · 10Y +0.28R/tr ±0.19 on 78
  - keltner_ema_scalper@v1 (new): 3Y -0.29R/tr ±0.04 on 3588 · 5Y -0.32R/tr ±0.03 on 5895 · 10Y -0.43R/tr ±0.02 on 11022
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - failed_breakout_prev_day_high_reversal: rejected (no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.29R after costs on 79927)
- job answers: 18 new → results/jobs/<name>.md: auto-news-overnight_intraday_reversal-v1, auto-placebo-chandelier_exit_trend-v1, auto-placebo-crypto_ma_momentum_d1-v1 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - opex_week_mon_fri_long: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 16 archived, 1 duplicate, 17 imported, 2 invalid
  - camarilla_h3_l3_fade: duplicate (knowledge/failed.md names it: - **K-liquidity-005 · Camarilla pivot levels: H3 /)
- archived: 16 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-11-01 · **btc_monday_hour_drift** · 3Y -0.052R/tr on 312 (not above +0.02: no edge now), 10Y -268.9R (-0.29R/tr) on 922: no
  - 2026-11-01 · **opex_week_mon_fri_long** · 6-month check failed: -13.4R on 18 trades
  - … 14 more
- nothing new: version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (73 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Executor last wrote 2026-10-31 00:00 UTC (29.7 h old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: 1 → results/ARCHIVE.md: strategy trend_filter_200dma_h4: v1: 48 trades over 10Y (under 50): un
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, elder_ray_bull_bear_power, pdh_failed_breakout_short, trend_filter_200dma_h4

## Inventor: since its last run (2026-10-31 08:10, b192e67)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v7 (new): 3Y +0.59R/tr ±0.41 on 207 · 5Y +0.50R/tr ±0.31 on 319 · 10Y +0.26R/tr ±0.20 on 602
  - ftse_event_day_auction_short@v1 (new): 3Y +0.21R/tr ±0.24 on 24 · 5Y +0.14R/tr ±0.23 on 39 · 10Y +0.28R/tr ±0.19 on 78
  - keltner_ema_scalper@v1 (new): 3Y -0.29R/tr ±0.04 on 3588 · 5Y -0.32R/tr ±0.03 on 5895 · 10Y -0.43R/tr ±0.02 on 11022
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - failed_breakout_prev_day_high_reversal: rejected (no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.29R after costs on 79927)
- job answers: 22 new → results/jobs/<name>.md: auto-news-keltner_d1_trend-v7, auto-news-overnight_intraday_reversal-v1, auto-placebo-chandelier_exit_trend-v1 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - keltner_d1_trend: nothing (no evolution: no step better on train, at full and half steps)
  - opex_week_mon_fri_long: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 16 archived, 1 duplicate, 17 imported, 2 invalid
  - camarilla_h3_l3_fade: duplicate (knowledge/failed.md names it: - **K-liquidity-005 · Camarilla pivot levels: H3 /)
- archived: 17 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-31 · **gold_friday_calendar_long v4** (the weekday control of v3, answered) · Mon-Wed holds earn -0.001R/tr [-0.036, +0.
  - 2026-11-01 · **btc_monday_hour_drift** · 3Y -0.052R/tr on 312 (not above +0.02: no edge now), 10Y -268.9R (-0.29R/tr) on 922: no
  - … 15 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 1
  - gold_friday_calendar_long: pin -, prune ['v4'] (was -, -)
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, elder_ray_bull_bear_power, pdh_failed_breakout_short, trend_filter_200dma_h4

## Inbox: 15 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-1215: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261017-2038: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261018-0956: testable 2 (2 strategy), files imported 1
- explore-20261018-1158: nothing testable → read for: leads
- explore-20261018-1258: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261018-1501: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261018-1625: testable 3 (2 strategy, 1 rule), files imported 1
- explore-20261018-1726: testable 3 (1 strategy, 1 formation, 1 rule), files imported 2
- explore-20261018-1827: testable 5 (4 strategy, 1 rule), files imported 3
- explore-20261018-1929: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261018-2030: testable 2 (2 strategy), files imported 1
- explore-20261018-2131: testable 1 (1 strategy), files imported 1
- explore-20261018-2232: testable 3 (2 strategy, 1 rule), files imported 1
- explore-20261018-2333: testable 1 (1 strategy), files imported 1
- explore-20261019-0034: testable 2 (2 strategy), files imported 1
