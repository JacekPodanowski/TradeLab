# SINCE · 2026-10-26

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Executor: since its last run (2026-10-26 07:25, 10631ff)
- backfill: 1 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - eu_close_selloff_continuation_f@v4 (new): 3Y +0.08R/tr ±0.15 on 142 · 5Y +0.06R/tr ±0.10 on 329 · 10Y +0.14R/tr ±0.08 on 575
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - efficient_move_continuation: rejected (no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.11R after costs on 21590)
- job answers: 5 new → results/jobs/<name>.md: auto-placebo-eu_close_selloff_continuation_f-v4, auto-regime-eu_close_selloff_continuation_f-v4, auto-stress-eu_close_selloff_continuation_f-v4 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
- archived: 1 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-26 · **efficient_move_continuation** · rejected; 18,155 events; excess +0.01 R; as a trade -0.11R after costs on 21,590
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - ger40_four_ema_long: pin ['v2'], prune ['v1'] (was -, -)
  - worked.md entry ger40_four_ema_long v2 over v1 · 2026-10-26
- nothing new: imports, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (82 in all) → results/BACKFILL.md, results/jobs/
- routine stopped (tradelab doctor): Keeper last wrote 2026-10-21 10:50 UTC (4.9 days old, limit 25 h)
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 5 → results/ARCHIVE.md: strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy gold_treasury_regime_momentum: v1: 15 trades over 10Y (under ; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte …
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, ftse_rebalance_auction_short, gold_treasury_regime_momentum, xagusd_h1_ema_cross …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, vol_control_relever_wide
- worked.md entries marked why TODO: 1 (ger40_four_ema_long v2 over v1 · 2026-10-26) → knowledge/worked.md

## Inventor: since its last run (2026-10-25 23:07, 57564ab)
- backfill: 1 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - eu_close_selloff_continuation_f@v4 (new): 3Y +0.08R/tr ±0.15 on 142 · 5Y +0.06R/tr ±0.10 on 329 · 10Y +0.14R/tr ±0.08 on 575
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - efficient_move_continuation: rejected (no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.11R after costs on 21590)
- job answers: 5 new → results/jobs/<name>.md: auto-placebo-eu_close_selloff_continuation_f-v4, auto-regime-eu_close_selloff_continuation_f-v4, auto-stress-eu_close_selloff_continuation_f-v4 …
- evolver: 1 search(es) → results/EVOLVER.md: 1 kept, 0 refused, 0 error(s)
  - eu_close_selloff_continuation_f: nothing (no evolution holds on check: at least the base's score there, on a total above 0)
- drafts from the free agents → research/intake.jsonl: 2 archived, 2 imported
- archived: 3 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-26 · **session_reopen** · 3Y +0.015R/tr on 617 (not above +0.02: no edge now), 10Y -12.3R (-0.01R/tr) on 2065: none over
  - 2026-10-26 · **us500_lunch_effect** · 3Y -0.04R/tr ±0.02 on 1544: loses now, the interval is below 0
  - … 1 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - ger40_four_ema_long: pin ['v2'], prune ['v1'] (was -, -)
  - worked.md entry ger40_four_ema_long v2 over v1 · 2026-10-26
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, ftse_rebalance_auction_short, gold_treasury_regime_momentum, xagusd_h1_ema_cross …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, vol_control_relever_wide

## Researcher: since its last run (2026-10-26 04:04, 42e9090)
- nothing new: answers to the Researcher's tests

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): none

## Inbox: nothing waiting
