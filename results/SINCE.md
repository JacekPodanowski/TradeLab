# SINCE · 2026-10-28

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-27 17:12, 12cd1c4)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v2 (new): 3Y +0.31R/tr ±0.26 on 184 · 5Y +0.29R/tr ±0.20 on 280 · 10Y +0.12R/tr ±0.13 on 539
  - keltner_d1_trend@v1 (new): 3Y +0.29R/tr ±0.25 on 131 · 5Y +0.28R/tr ±0.20 on 197 · 10Y +0.12R/tr ±0.13 on 377
  - usdjpy_spx_selloff_rebound@v1 (new): 3Y +0.12R/tr ±0.16 on 179 · 5Y +0.06R/tr ±0.12 on 311 · 10Y +0.07R/tr ±0.09 on 593
  - … 5 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - liquidity_grab_fvg_mss: rejected (no edge: excess -0.01 R, 90% CI top -0.00 < 0.1; as a trade -0.20R after costs on 41250)
- job answers: 19 new → results/jobs/<name>.md: auto-news-gold_friday_calendar_long-v2, auto-news-keltner_d1_trend-v4, auto-news-usdjpy_spx_selloff_rebound-v1 …
- drafts from the free agents → research/intake.jsonl: 3 archived, 4 imported, 1 invalid
- archived: 5 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-27 · **keltner_d1_trend** · restored
  - 2026-10-27 · **usdjpy_spx_selloff_rebound** · restored
  - … 3 more
- nothing new: evolver searches, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (68 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Keeper last wrote 2026-10-21 10:50 UTC (6.6 days old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: none

## Inventor: since its last run (2026-10-27 23:11, 5b1d600)
- backfill: 8 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v2 (new): 3Y +0.31R/tr ±0.26 on 184 · 5Y +0.29R/tr ±0.20 on 280 · 10Y +0.12R/tr ±0.13 on 539
  - keltner_d1_trend@v1 (new): 3Y +0.29R/tr ±0.25 on 131 · 5Y +0.28R/tr ±0.20 on 197 · 10Y +0.12R/tr ±0.13 on 377
  - usdjpy_spx_selloff_rebound@v1 (new): 3Y +0.12R/tr ±0.16 on 179 · 5Y +0.06R/tr ±0.12 on 311 · 10Y +0.07R/tr ±0.09 on 593
  - … 5 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - liquidity_grab_fvg_mss: rejected (no edge: excess -0.01 R, 90% CI top -0.00 < 0.1; as a trade -0.20R after costs on 41250)
- job answers: 19 new → results/jobs/<name>.md: auto-news-gold_friday_calendar_long-v2, auto-news-keltner_d1_trend-v4, auto-news-usdjpy_spx_selloff_rebound-v1 …
- drafts from the free agents → research/intake.jsonl: 3 archived, 4 imported, 1 invalid
- archived: 3 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-28 · **gold_overnight_to_ny_momentum** · 3Y -0.347R/tr on 122 (not above +0.02: no edge now), 10Y -339.2R (-0.91R/tr) on
  - 2026-10-28 · **atr_breakout_scalper** · 3Y -0.30R/tr ±0.10 on 809: loses now, the interval is below 0
  - … 1 more
- nothing new: evolver searches, version switches, strategies from formations

Decisions left for the Inventor:
- nothing waiting for the Inventor in the archive rule

## Researcher: since its last run (2026-10-27 04:06, ef66cc8)
- nothing new: answers to the Researcher's tests

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): none

## Inbox: 3 file(s) waiting → research/inbox/free/<name>.md
- explore-20261027-2344: testable 3 (3 strategy), files imported 2
- explore-20261028-0021: testable 3 (2 strategy, 1 formation), files imported 2
- explore-20261028-0039: testable 1 (1 rule), files imported 0
