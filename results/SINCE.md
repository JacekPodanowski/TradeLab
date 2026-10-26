# SINCE · 2026-10-26

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-26 17:11, d5dd5a9)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v14 (new): 3Y +0.23R/tr ±0.10 on 824 · 5Y +0.21R/tr ±0.09 on 1009 · 10Y +0.19R/tr ±0.07 on 1695
  - index_orb@v6 (new): 3Y +0.35R/tr ±0.23 on 257 · 5Y +0.32R/tr ±0.18 on 400 · 10Y +0.32R/tr ±0.15 on 706
  - eu_close_selloff_continuation_f@v5 (new): 3Y +0.25R/tr ±0.25 on 62 · 5Y +0.22R/tr ±0.17 on 140 · 10Y +0.25R/tr ±0.13 on 237
- job answers: 2 new → results/jobs/<name>.md: auto-placebo-index_orb-v6, auto-stress-index_orb-v6
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: nothing (no evolution: no step better on train, at full and half steps)
- nothing new: formation verdicts, imports, archived, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (83 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Keeper last wrote 2026-10-21 10:50 UTC (5.3 days old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 5 → results/ARCHIVE.md: strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy gold_treasury_regime_momentum: v1: 15 trades over 10Y (under ; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte …
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, ftse_rebalance_auction_short, gold_treasury_regime_momentum, xagusd_h1_ema_cross …
- worked.md entries marked why TODO: 1 (ger40_four_ema_long v2 over v1 · 2026-10-26) → knowledge/worked.md

## Inventor: since its last run (2026-10-25 23:07, 57564ab)
- backfill: 4 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - keltner_breakout@v14 (new): 3Y +0.23R/tr ±0.10 on 824 · 5Y +0.21R/tr ±0.09 on 1009 · 10Y +0.19R/tr ±0.07 on 1695
  - index_orb@v6 (new): 3Y +0.35R/tr ±0.23 on 257 · 5Y +0.32R/tr ±0.18 on 400 · 10Y +0.32R/tr ±0.15 on 706
  - eu_close_selloff_continuation_f@v4 (new): 3Y +0.08R/tr ±0.15 on 142 · 5Y +0.06R/tr ±0.10 on 329 · 10Y +0.14R/tr ±0.08 on 575
  - … 1 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - efficient_move_continuation: rejected (no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.11R after costs on 21590)
- job answers: 9 new → results/jobs/<name>.md: auto-placebo-eu_close_selloff_continuation_f-v4, auto-placebo-index_orb-v6, auto-regime-eu_close_selloff_continuation_f-v4 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 2 archived, 2 imported
- archived: 6 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-26 · **session_reopen** · 3Y +0.015R/tr on 617 (not above +0.02: no edge now), 10Y -12.3R (-0.01R/tr) on 2065: none over
  - 2026-10-26 · **us500_lunch_effect** · 3Y -0.04R/tr ±0.02 on 1544: loses now, the interval is below 0
  - … 4 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - ger40_four_ema_long: pin ['v2'], prune ['v1'] (was -, -)
  - worked.md entry ger40_four_ema_long v2 over v1 · 2026-10-26
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, ftse_rebalance_auction_short, gold_treasury_regime_momentum, xagusd_h1_ema_cross …

## Researcher: since its last run (2026-10-26 04:04, 42e9090)
- nothing new: answers to the Researcher's tests

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): none

## Inbox: nothing waiting
