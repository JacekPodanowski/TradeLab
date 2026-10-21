# SINCE · 2026-10-21

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-20 17:13, 617e86a)
- backfill: 3 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - crypto_multi_lookback_trend@v1 (new): 3Y +0.14R/tr ±0.24 on 65 · 5Y +0.02R/tr ±0.15 on 106 · 10Y +0.07R/tr ±0.14 on 171
  - crypto_donchian_sma_trail_h4@v1 (new): 3Y -0.00R/tr ±0.21 on 98 · 5Y +0.06R/tr ±0.17 on 152 · 10Y +0.05R/tr ±0.15 on 244
  - nas100_torb_t1@v1 (new): 3Y -0.08R/tr ±0.10 on 2922 · 5Y -0.08R/tr ±0.08 on 4890 · 10Y -0.21R/tr ±0.05 on 9805
- evolver: 2 search(es) → results/EVOLVER.md: 2 kept, 0 refused, 0 error(s)
  - crypto_donchian_sma_trail_h4: nothing (no evolution: no step better on train, at full and half steps)
  - crypto_multi_lookback_trend: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 2 archived, 1 imported, 1 invalid
- archived: 2 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-21 · **nas100_macd_us_session** · 3Y +0.036R/tr on 371 works now, but 10Y -40.8R (-0.03R/tr) on 1207: a new regime, or l
  - 2026-10-21 · **nas100_torb_t1** · 3Y -0.082R/tr on 2922 (not above +0.02: no edge now), 10Y -2025.1R (-0.21R/tr) on 9805: none o
- nothing new: formation verdicts, job answers, version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (78 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 9 → results/ARCHIVE.md: strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy ftse_rebalance_auction_short_wide: v1: 80 trades over 10Y (un; strategy gold_treasury_regime_momentum: v1: 15 trades over 10Y (under  …
- with the Inventor (7 days): crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide, fx_carry_calm …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Inventor: since its last run (2026-10-20 23:09, 290a0d7)
- backfill: 1 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - nas100_torb_t1@v1 (new): 3Y -0.08R/tr ±0.10 on 2922 · 5Y -0.08R/tr ±0.08 on 4890 · 10Y -0.21R/tr ±0.05 on 9805
- drafts from the free agents → research/intake.jsonl: 2 archived, 1 imported, 1 invalid
- archived: 2 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-21 · **nas100_macd_us_session** · 3Y +0.036R/tr on 371 works now, but 10Y -40.8R (-0.03R/tr) on 1207: a new regime, or l
  - 2026-10-21 · **nas100_torb_t1** · 3Y -0.082R/tr on 2922 (not above +0.02: no edge now), 10Y -2025.1R (-0.21R/tr) on 9805: none o
- nothing new: formation verdicts, job answers, evolver searches, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short, ftse_rebalance_auction_short_wide, fx_carry_calm …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Researcher: since its last run (2026-10-20 04:05, 0dbc979)
- K-mass-009: job law-fear-trend-regime answered → results/jobs/law-fear-trend-regime.md: JOB law-fear-trend-regime | filter | supertrend_ema200_trend@v13, keltner_breakout@v13, in

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): K-mass-009

## Inbox: 5 file(s) waiting → research/inbox/free/<name>.md
- crypto-btc-eth-h4-d1-published-trend-rules-b: nothing testable → read for: costs
- explore-20261012-1552: testable 1 (1 rule), files imported 0
- explore-20261012-1752: testable 1 (1 strategy), files imported 0
- why-intraday-index-edges-vanish-after-costs-b: testable 1 (1 rule), files imported 0
- why-intraday-index-edges-vanish-after-costs: testable 2 (1 formation, 1 rule), files imported 1
