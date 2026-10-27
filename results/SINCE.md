# SINCE · 2026-10-27

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-26 17:11, d5dd5a9)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v14 (new): 3Y +0.23R/tr ±0.10 on 824 · 5Y +0.21R/tr ±0.09 on 1009 · 10Y +0.19R/tr ±0.07 on 1695
  - index_orb@v6 (new): 3Y +0.35R/tr ±0.23 on 257 · 5Y +0.32R/tr ±0.18 on 400 · 10Y +0.32R/tr ±0.15 on 706
  - eu_close_selloff_continuation_f@v5 (new): 3Y +0.25R/tr ±0.25 on 62 · 5Y +0.22R/tr ±0.17 on 140 · 10Y +0.25R/tr ±0.13 on 237
- job answers: 41 new → results/jobs/<name>.md: auto-placebo-band_ibs_daily_reversion-v1, auto-placebo-chandelier_exit_trend-v1, auto-placebo-crypto_donchian_trend-v2 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 21 archived
- archived: 52 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-26 · **btc_asia_drift_us_open** · owner cleanup 2026-10-26: best version 10Y -5.8R on 481 trades, under the +10R bar (or
  - 2026-10-26 · **crypto_donchian_sma_trail_h4** · owner cleanup 2026-10-26: best version 10Y +11.0R on 244 trades, under the +10R 
  - … 50 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 3
  - supertrend_ema200_trend: pin ['v13'], prune ['v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10', 'v11', 'v12'] (was ['v13
  - golden_master: pin -, prune ['v2', 'v3', 'v5', 'v6', 'v9'] (was -, ['v2', 'v3'])
- nothing new: formation verdicts, strategies from formations

Decisions left for the Executor:
- survivors to check: band_ibs_daily_reversion@v1 (both tests answered); crypto_donchian_trend@v2 (both tests answered); crypto_donchian_trend@v4 (both tests answered) … (72 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Keeper last wrote 2026-10-21 10:50 UTC (5.7 days old, limit 25 h); Executor last wrote 2026-10-26 14:07 UTC (13.9 h old, limit 13 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): w52wh_long, xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, crypto_donchian_trend …
- 'looks broken' items: none
- trading on the demo, the rule would archive (for the owner): ger40_h1_dual_ma_long_trend, xauusd_h4_breakout_ema, xauusd_h4_donchian
- with the Inventor (7 days): golden_master
- worked.md entries marked why TODO: 1 (ger40_four_ema_long v2 over v1 · 2026-10-26) → knowledge/worked.md

## Inventor: since its last run (2026-10-26 23:07, f67ab1d)
- job answers: 13 new → results/jobs/<name>.md: auto-placebo-chandelier_exit_trend-v1, auto-placebo-crypto_ma_momentum_d1-v1, auto-placebo-crypto_multi_lookback_trend-v1 …
- nothing new: backfill, formation verdicts, evolver searches, imports, archived, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): golden_master

## Researcher: since its last run (2026-10-26 04:04, 42e9090)
- nothing new: answers to the Researcher's tests

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): none

## Inbox: 2 file(s) waiting → research/inbox/free/<name>.md
- explore-20261026-2341: testable 1 (1 rule), files imported 0
- explore-20261027-0020: nothing testable → read for: costs
