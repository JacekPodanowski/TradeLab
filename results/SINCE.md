# SINCE · 2026-11-03

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Executor: since its last run (2026-11-02 10:10, bfcf0da)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - aroon_levels_mr@v1 (new): 3Y -0.08R/tr ±0.02 on 5093 · 5Y -0.08R/tr ±0.02 on 8566 · 10Y running
  - aroon_trend_h1@v1 (new): 3Y -0.03R/tr ±0.08 on 370 · 5Y -0.01R/tr ±0.06 on 606 · 10Y running
  - vortex_trend_h1@v1 (new): 3Y -0.05R/tr ±0.05 on 1217 · 5Y running · 10Y running
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - initial_balance_break_continuation: rejected (no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 8353)
  - magic_hours_premarket_reversion: rejected (no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.20R after costs on 4262)
- job answers: 5 new → results/jobs/<name>.md: auto-news-mtf_confluence_trend-v1, auto-placebo-mtf_confluence_trend-v1, auto-regime-mtf_confluence_trend-v1 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eight_am_hour_reversion: gone (strategies/eight_am_hour_reversion/v1.tsf.yaml is gone (archived or removed))
- drafts from the free agents → research/intake.jsonl: 13 archived, 18 imported
- archived: 13 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-11-03 · **gold_monday_short** · 3Y -0.107R/tr on 153 (not above +0.02: no edge now), 10Y -14.9R (-0.03R/tr) on 512: none ov
  - 2026-11-03 · **bearish_comeback_eth_m15** · 3Y -0.19R/tr ±0.03 on 3902: loses now, the interval is below 0
  - … 11 more
- nothing new: version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: eu_close_selloff_continuation_f@v2 (both tests answered); eu_close_selloff_continuation_f@v4 (both tests answered); eu_close_selloff_continuation_f@v6 (both tests answered) … (76 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Developer last wrote 2026-10-31 22:00 UTC (2.3 days old, limit 49 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, ger40_h1_dual_ma_long_trend, keltner_breakout …
- 'looks broken' items: 1 → results/ARCHIVE.md: strategy trend_filter_200dma_h4: v1: 48 trades over 10Y (under 50): un
- archive rule lists 1 strategy family(ies), 2 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, elder_ray_bull_bear_power, pdh_failed_breakout_short, trend_filter_200dma_h4

## Inventor: since its last run (2026-11-02 08:14, 5edc69f)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_d1_trend@v8 (new): 3Y +0.81R/tr ±0.48 on 217 · 5Y +0.64R/tr ±0.36 on 338 · 10Y +0.33R/tr ±0.22 on 651
  - aroon_levels_mr@v1 (new): 3Y -0.08R/tr ±0.02 on 5093 · 5Y -0.08R/tr ±0.02 on 8566 · 10Y running
  - aroon_trend_h1@v1 (new): 3Y -0.03R/tr ±0.08 on 370 · 5Y -0.01R/tr ±0.06 on 606 · 10Y running
  - … 1 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - initial_balance_break_continuation: rejected (no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 8353)
  - magic_hours_premarket_reversion: rejected (no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.20R after costs on 4262)
- job answers: 11 new → results/jobs/<name>.md: auto-news-keltner_d1_trend-v8, auto-news-mtf_confluence_trend-v1, auto-placebo-golden_master-v10 …
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - eight_am_hour_reversion: gone (strategies/eight_am_hour_reversion/v1.tsf.yaml is gone (archived or removed))
  - keltner_d1_trend: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 13 archived, 18 imported
- archived: 13 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-11-03 · **gold_monday_short** · 3Y -0.107R/tr on 153 (not above +0.02: no edge now), 10Y -14.9R (-0.03R/tr) on 512: none ov
  - 2026-11-03 · **bearish_comeback_eth_m15** · 3Y -0.19R/tr ±0.03 on 3902: loses now, the interval is below 0
  - … 11 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): bb_squeeze_breakout_6m_low_f, elder_ray_bull_bear_power, pdh_failed_breakout_short, trend_filter_200dma_h4

## Inbox: 10 file(s) waiting → research/inbox/free/<name>.md
- explore-20261016-0541: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261018-0854: testable 2 (2 strategy), files imported 2
- explore-20261019-0136: testable 1 (1 formation), files imported 1
- explore-20261024-0825: testable 2 (1 strategy, 1 formation), files imported 1
- explore-20261024-0906: testable 2 (1 strategy, 1 rule), files imported 0
- explore-20261024-0947: testable 2 (2 strategy), files imported 2
- explore-20261024-1028: testable 4 (3 strategy, 1 formation), files imported 4
- explore-20261024-1109: testable 5 (3 strategy, 2 formation), files imported 5
- gold-day-of-week-drift-evidence: testable 2 (1 strategy, 1 rule), files imported 1
- index-200dma-regime-gate-h4-evidence: testable 3 (1 strategy, 2 rule), files imported 0
