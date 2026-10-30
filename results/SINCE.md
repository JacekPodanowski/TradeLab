# SINCE · 2026-10-30

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-29 10:15, 8adc1d8)
- backfill: 2 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - xauusd_ma_cross_rsi_h1@v1 (new): 3Y +0.12R/tr ±0.12 on 252 · 5Y +0.05R/tr ±0.09 on 430 · 10Y -0.05R/tr ±0.06 on 861
  - us500_overnight_gap_fade@v1 (new): 3Y -0.05R/tr ±0.15 on 1503 · 5Y -0.11R/tr ±0.11 on 2503 · 10Y -0.28R/tr ±0.07 on 4950
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - usdcad_oil_break_catchup: needs_more_data (inconclusive: excess +0.07 R, q 0.744; as a trade -0.07R after costs on 337)
  - usdcad_oil_break_catchup_wide: rejected (no edge: excess -0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.14R after costs on 7816)
- job answers: 1 new → results/jobs/<name>.md: turnaround-tuesday-new-indices
- drafts from the free agents → research/intake.jsonl: 5 archived, 5 imported
- archived: 6 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-30 · **vortex_trend** · 3Y -0.09R/tr ±0.04 on 3645: loses now, the interval is below 0
  - 2026-10-30 · **macd_zero_cross** · 3Y -0.020R/tr on 2978 (not above +0.02: no edge now), 10Y -678.8R (-0.07R/tr) on 10079: none 
  - … 4 more
- nothing new: evolver searches, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (72 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: 1 → results/ARCHIVE.md: strategy trend_filter_200dma_h4: v1: 48 trades over 10Y (under 50): un
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, trend_filter_200dma_h4

## Inventor: since its last run (2026-10-29 08:07, 0750db5)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - gold_friday_calendar_long@v4 (new): 3Y +0.08R/tr ±0.07 on 301 · 5Y +0.04R/tr ±0.05 on 502 · 10Y -0.00R/tr ±0.04 on 999
  - xauusd_ma_cross_rsi_h1@v1 (new): 3Y +0.12R/tr ±0.12 on 252 · 5Y +0.05R/tr ±0.09 on 430 · 10Y -0.05R/tr ±0.06 on 861
  - us500_overnight_gap_fade@v1 (new): 3Y -0.05R/tr ±0.15 on 1503 · 5Y -0.11R/tr ±0.11 on 2503 · 10Y -0.28R/tr ±0.07 on 4950
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - usdcad_oil_break_catchup: needs_more_data (inconclusive: excess +0.07 R, q 0.744; as a trade -0.07R after costs on 337)
  - usdcad_oil_break_catchup_wide: rejected (no edge: excess -0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.14R after costs on 7816)
- job answers: 1 new → results/jobs/<name>.md: turnaround-tuesday-new-indices
- drafts from the free agents → research/intake.jsonl: 5 archived, 5 imported
- archived: 6 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-30 · **vortex_trend** · 3Y -0.09R/tr ±0.04 on 3645: loses now, the interval is below 0
  - 2026-10-30 · **macd_zero_cross** · 3Y -0.020R/tr on 2978 (not above +0.02: no edge now), 10Y -678.8R (-0.07R/tr) on 10079: none 
  - … 4 more
- nothing new: evolver searches, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, trend_filter_200dma_h4

## Inbox: 3 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-1617: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261016-1817: testable 1 (1 formation), files imported 1
- explore-20261017-1331: testable 2 (2 strategy), files imported 2
