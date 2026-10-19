# SINCE · 2026-10-19

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Executor: since its last run (2026-10-19 07:15, d003c00)
- backfill: 1 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - xauusd_h4_donchian@v8 (new): 3Y +0.51R/tr ±0.19 on 112 · 5Y +0.51R/tr ±0.18 on 117 · 10Y +0.34R/tr ±0.15 on 189
- job answers: 4 new → results/jobs/<name>.md: auto-placebo-xauusd_h4_donchian-v8, auto-regime-keltner_breakout-v12, auto-regime-xauusd_h4_donchian-v8 …
- evolver: 1 search(es) → results/EVOLVER.md: 0 kept, 1 refused, 0 error(s)
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 2
  - xauusd_h4_donchian: pin ['v8'], prune ['v1', 'v2', 'v3', 'v4', 'v5', 'v6'] (was -, ['v2', 'v3', 'v4'])
  - worked.md entry xauusd_h4_donchian v8 over v6 · 2026-10-19
- nothing new: formation verdicts, imports, archived, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (77 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1 …
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …
- worked.md entries marked why TODO: 1 (xauusd_h4_donchian v8 over v6 · 2026-10-19) → knowledge/worked.md

## Inventor: since its last run (2026-10-18 23:05, 337f8f5)
- backfill: 2 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - xauusd_h4_donchian@v8 (new): 3Y +0.51R/tr ±0.19 on 112 · 5Y +0.51R/tr ±0.18 on 117 · 10Y +0.34R/tr ±0.15 on 189
  - xauusd_h4_breakout_ema@v4 (new): 3Y +0.43R/tr ±0.17 on 129 · 5Y +0.43R/tr ±0.17 on 134 · 10Y +0.28R/tr ±0.14 on 212
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - law_fear_recovery_confirmed: needs_more_data (inconclusive: excess -0.22 R, q 0.686; as a trade -0.07R after costs on 174)
  - law_fear_recovery_confirmed_wide: needs_more_data (inconclusive: excess -0.05 R, q 1.000; as a trade +0.00R after costs on 355)
- job answers: 14 new → results/jobs/<name>.md: auto-placebo-xauusd_h4_breakout_ema-v4, auto-placebo-xauusd_h4_donchian-v8, auto-regime-index_orb-v5 …
- evolver: 3 search(es) → results/EVOLVER.md: 1 kept, 2 refused, 0 error(s)
  - index_orb: nothing (no evolution: no step better on train, at full and half steps)
- drafts from the free agents → research/intake.jsonl: 3 archived
- archived: 7 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-19 · **ger40_ma_stack_rsi_engulf_long** · 3Y +0.099R/tr on 182 works now, but 10Y -1.9R (-0.00R/tr) on 537: a new regime
  - 2026-10-19 · **gold_day_session_trend** · 3Y +0.177R/tr on 182 works now, but 10Y -28.0R (-0.03R/tr) on 870: a new regime, or lu
  - … 5 more
- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: 7
  - index_orb: pin ['v5'], prune ['v1', 'v2', 'v3'] (was ['v2'], ['v1', 'v3'])
  - supertrend_ema200_trend: pin ['v13'], prune ['v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v9'] (was ['v9'], ['v1', 'v2', 'v3', 'v4',
- nothing new: strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, concretum_donchian_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Inbox: nothing waiting
