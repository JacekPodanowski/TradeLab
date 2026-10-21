# SINCE · 2026-10-21

What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: empty: the cores are free.

## Executor: since its last run (2026-10-21 01:10, 1051017)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - stoch_oversold_gold_h4@v1 (new): 3Y +0.50R/tr ±0.37 on 60 · 5Y +0.26R/tr ±0.26 on 106 · 10Y +0.12R/tr ±0.17 on 209
  - band_ibs_daily_reversion@v1 (new): 3Y +0.06R/tr ±0.07 on 82 · 5Y +0.06R/tr ±0.04 on 159 · 10Y +0.04R/tr ±0.03 on 289
  - three_red_vol_reversion@v1 (new): 3Y +0.33R/tr ±0.24 on 39 · 5Y +0.25R/tr ±0.19 on 68 · 10Y +0.09R/tr ±0.15 on 114
  - … 6 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - eod_losers_only_bounce: rejected (no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.18R after costs on 2227)
- job answers: 2 new → results/jobs/<name>.md: law-fear-trend-regime-2, xrp-wide-band-width
- evolver: 4 search(es) → results/EVOLVER.md: 3 kept, 1 refused, 0 error(s)
  - band_ibs_daily_reversion: nothing (no evolution: no step better on train, at full and half steps)
  - btc_asia_drift_us_open: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 7 archived, 14 imported
- archived: 8 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-21 · **crypto_coin_rotation** · 3Y -0.058R/tr on 181 (not above +0.02: no edge now), 10Y -11.2R (-0.03R/tr) on 339: none
  - 2026-10-21 · **xauusd_m1_momentum** · 3Y -1.32R/tr ±0.00 on 77305: loses now, the interval is below 0
  - … 6 more
- nothing new: version switches, strategies from formations

Decisions left for the Executor:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (78 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, nas100_macd_session, bb_rsi_mean_reversion_h4 …
- 'looks broken' items: 10 → results/ARCHIVE.md: strategy crypto_xsec_momentum_2w2w: v1: 94 trades over 10Y (under 100); strategy ftse_rebalance_auction_short: v1: 40 trades over 10Y (under 1; strategy ftse_rebalance_auction_short_wide: v1: 80 trades over 10Y (un …
- archive rule lists 1 strategy family(ies), 0 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Inventor: since its last run (2026-10-20 23:09, 290a0d7)
- backfill: 9 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - stoch_oversold_gold_h4@v1 (new): 3Y +0.50R/tr ±0.37 on 60 · 5Y +0.26R/tr ±0.26 on 106 · 10Y +0.12R/tr ±0.17 on 209
  - band_ibs_daily_reversion@v1 (new): 3Y +0.06R/tr ±0.07 on 82 · 5Y +0.06R/tr ±0.04 on 159 · 10Y +0.04R/tr ±0.03 on 289
  - three_red_vol_reversion@v1 (new): 3Y +0.33R/tr ±0.24 on 39 · 5Y +0.25R/tr ±0.19 on 68 · 10Y +0.09R/tr ±0.15 on 114
  - … 6 more
- formation verdicts: 1 new or moved → results/formations/INDEX.md:
  - eod_losers_only_bounce: rejected (no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.18R after costs on 2227)
- job answers: 2 new → results/jobs/<name>.md: law-fear-trend-regime-2, xrp-wide-band-width
- evolver: 4 search(es) → results/EVOLVER.md: 3 kept, 1 refused, 0 error(s)
  - band_ibs_daily_reversion: nothing (no evolution: no step better on train, at full and half steps)
  - btc_asia_drift_us_open: too_few (too few trades to check (each evolution under 100 on check))
- drafts from the free agents → research/intake.jsonl: 9 archived, 15 imported, 1 invalid
- archived: 10 → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:
  - 2026-10-21 · **nas100_macd_us_session** · 3Y +0.036R/tr on 371 works now, but 10Y -40.8R (-0.03R/tr) on 1207: a new regime, or l
  - 2026-10-21 · **nas100_torb_t1** · 3Y -0.082R/tr on 2922 (not above +0.02: no edge now), 10Y -2025.1R (-0.21R/tr) on 9805: none o
  - … 8 more
- nothing new: version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): btc_asia_drift_us_open, crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, crypto_xsec_momentum_2w2w, ftse_rebalance_auction_short …
- formations inconclusive on all 10 years: cta_month_turn_strong_year_wide, fear_index_extreme_fear_rebound_wide, fear_index_sharp_drop_rebound_wide, law_fear_recovery_confirmed_wide, trend_crash_rebound_wide …

## Researcher: since its last run (2026-10-21 04:07, 9927c08)
- K-mass-009: job law-fear-trend-regime-2 answered → results/jobs/law-fear-trend-regime-2.md: JOB law-fear-trend-regime-2 | filter | keltner_d1_trend@v4, crypto_donchian_trend@v4, xauu

Decisions left for the Researcher:
- rules whose every test has answered (RESEARCHER.md 3): K-mass-009

## Inbox: 17 file(s) waiting → research/inbox/free/<name>.md
- crypto-cross-sectional-momentum-holding-period-after-costs: testable 3 (2 strategy, 1 rule), files imported 2
- explore-20261012-1552: testable 1 (1 rule), files imported 0
- explore-20261012-1752: testable 1 (1 strategy), files imported 0
- explore-20261012-1954: testable 1 (1 strategy), files imported 1
- explore-20261012-2155: nothing testable → read for: leads
- explore-20261013-1306: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261013-1506: testable 2 (2 strategy), files imported 2
- explore-20261013-1708: testable 4 (4 strategy), files imported 1
- explore-20261013-1909: testable 2 (1 strategy, 1 rule), files imported 1
- explore-20261013-2110: testable 1 (1 strategy), files imported 1
- explore-20261014-0420: testable 2 (1 strategy, 1 formation), files imported 2
- explore-20261014-0621: testable 2 (1 strategy, 1 rule), files imported 0
- explore-20261014-0822: testable 2 (2 strategy), files imported 1
- explore-20261014-1023: testable 2 (2 strategy), files imported 1
- explore-20261016-0340: testable 1 (1 strategy), files imported 1
- … 2 more files: the Executor's task 4 lists them
