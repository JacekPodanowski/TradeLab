# SINCE · 2026-10-28

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Executor: since its last run (2026-10-28 10:17, 28893fa)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi_fade@v1 (new): 3Y +0.18R/tr ±0.04 on 708 · 5Y +0.17R/tr ±0.03 on 1164 · 10Y +0.09R/tr ±0.02 on 2340
  - trend_filter_200dma_h4@v1 (new): 3Y +0.05R/tr ±0.13 on 10 · 5Y -0.01R/tr ±0.05 on 28 · 10Y +0.00R/tr ±0.04 on 48
  - bb_squeeze_breakout_6m_low_f@v1 (new): 3Y +0.11R/tr ±0.20 on 80 · 5Y +0.05R/tr ±0.14 on 141 · 10Y -0.01R/tr ±0.12 on 195
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - bb_squeeze_breakout_6m_low: needs_more_data (edge +0.38 R (q 0.015), +0.04R/trade, CI spans 0)
  - event_pre_holiday_pre: needs_more_data (inconclusive: excess +0.28 R, q 0.314; as a trade +0.08R after costs on 180)
- job answers: 22 new → results/jobs/<name>.md: auto-news-keltner_d1_trend-v6, auto-news-tokyo_fix_gotobi_fade-v1, auto-placebo-chandelier_exit_trend-v1 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - tokyo_fix_gotobi_fade: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 6 archived, 9 imported
- archived: 8 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-28 · **eurjpy_donchian_breakout_f** · 3Y -0.028R/tr on 410 (not above +0.02: no edge now), 10Y -26.1R (-0.02R/tr) on 138
  - 2026-10-28 · **bollinger_state_breakout_4h** · 3Y -0.017R/tr on 593 (not above +0.02: no edge now), 10Y -63.8R (-0.04R/tr) on 14
  - … 6 more
- strategies made from formations: bb_squeeze_breakout_6m_low_f → strategies/
- nothing new: version switches

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (72 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: 1 → results/ARCHIVE.md: strategy trend_filter_200dma_h4: v1: 48 trades over 10Y (under 50): un
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, trend_filter_200dma_h4

## Inventor: since its last run (2026-10-28 09:11, 3a60729)
- backfill: 5 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - tokyo_fix_gotobi_fade@v1 (new): 3Y +0.18R/tr ±0.04 on 708 · 5Y +0.17R/tr ±0.03 on 1164 · 10Y +0.09R/tr ±0.02 on 2340
  - keltner_d1_trend@v6 (new): 3Y +0.25R/tr ±0.20 on 129 · 5Y +0.12R/tr ±0.15 on 203 · 10Y +0.10R/tr ±0.13 on 375
  - gold_friday_calendar_long@v3 (new): 3Y +0.16R/tr ±0.12 on 108 · 5Y +0.11R/tr ±0.09 on 184 · 10Y +0.09R/tr ±0.06 on 358
  - … 2 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - bb_squeeze_breakout_6m_low: needs_more_data (edge +0.38 R (q 0.015), +0.04R/trade, CI spans 0)
  - event_pre_holiday_pre: needs_more_data (inconclusive: excess +0.28 R, q 0.314; as a trade +0.08R after costs on 180)
- job answers: 26 new → results/jobs/<name>.md: auto-news-gold_friday_calendar_long-v3, auto-news-keltner_d1_trend-v6, auto-news-tokyo_fix_gotobi_fade-v1 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - gold_friday_calendar_long: too_few (too few trades to check (each evolution under 100 on check))
  - tokyo_fix_gotobi_fade: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 6 archived, 9 imported
- archived: 8 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-28 · **eurjpy_donchian_breakout_f** · 3Y -0.028R/tr on 410 (not above +0.02: no edge now), 10Y -26.1R (-0.02R/tr) on 138
  - 2026-10-28 · **bollinger_state_breakout_4h** · 3Y -0.017R/tr on 593 (not above +0.02: no edge now), 10Y -63.8R (-0.04R/tr) on 14
  - … 6 more
- strategies made from formations: bb_squeeze_breakout_6m_low_f → strategies/
- nothing new: version switches

Decisions left for the Inventor:
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, trend_filter_200dma_h4

## Inbox: 8 file(s) waiting → research/inbox/free/<name>.md
- book-diversifiers-fx-rates-commodity-trend-after-costs-2: testable 3 (3 formation), files imported 3
- buy-and-forget-simple-holding-results: testable 2 (2 rule), files imported 1
- crypto-daily-bollinger-breakout-regime-evidence-2: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261028-1025: testable 2 (1 formation, 1 rule), files imported 1
- month-end-fix-equity-hedge-flow-evidence-2: testable 2 (1 formation, 1 rule), files imported 1
- repo-strategy-search-overfitting-controls-2: testable 5 (5 rule), files imported 0
- strong-year-trend-gate-time-series-momentum-evidence-2: testable 2 (2 rule), files imported 0
- tokyo-fix-usdjpy-daily-flow-evidence-beyond-gotobi: testable 3 (1 strategy, 2 rule), files imported 1
