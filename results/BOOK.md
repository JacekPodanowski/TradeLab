# BOOK · 2026-10-25 07:20 UTC · book v3

The book's map (PLAN.md direction 11 parts 1-3 and 5; research/book.py; managed by the Researcher): every trading version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = the members' R summed. **marginal** = the marginal test's gain in standard errors (below). Information only: nothing is chosen or sized here.

## The members: 28 (7 on the demo, 21 other candidates)

| version | role | 10Y R | days | score | drawdown | under water | marginal |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | demo | +220.5 | 3229 | +3.94 | 24.0 | 347 | +2.55 ✓ |
| keltner_breakout@v13 | demo | +319.0 | 3230 | +3.87 | 16.5 | 592 | +1.66 ✓ |
| tokyo_fix_gotobi@v5 | demo | +95.4 | 3121 | +3.79 | 36.4 | 1544 | +2.36 ✓ |
| xauusd_h4_donchian@v8 | demo | +64.7 | 3107 | +3.74 | 30.0 | 1317 | -0.43 |
| xauusd_h4_breakout_ema@v4 | demo | +60.1 | 3107 | +3.37 | 32.4 | 1303 | -0.82 |
| index_orb@v5 | demo | +247.6 | 3103 | +3.21 | 21.1 | 402 | +1.73 ✓ |
| ger40_h1_dual_ma_long_trend@v6 | demo | +119.5 | 3036 | +3.01 | 27.3 | 889 | +1.44 ✓ |
| xrp_d1_bb_breakout_wide@v1 | candidate | +57.7 | 3305 | +1.97 | 28.3 | 931 | +1.24 |
| gold_friday_calendar_long@v1 | candidate | +29.5 | 3107 | +1.88 | 27.6 | 581 | -0.24 |
| nas100_macd_session@v3 | candidate | +31.3 | 3103 | +1.75 | 42.5 | 968 | -0.08 |
| ger40_four_ema_long@v2 | candidate | +24.3 | 3036 | +1.71 | 42.7 | 2649 | +0.14 |
| golden_master@v10 | candidate | +55.4 | 3107 | +1.68 | 61.0 | 2245 | -0.57 |
| usdjpy_spx_selloff_rebound@v1 | candidate | +42.8 | 3121 | +1.36 | 46.5 | 2115 | +0.53 |
| gold_h4_donchian_2r@v1 | candidate | +26.5 | 3107 | +1.34 | 77.4 | 2953 | -2.19 |
| eu_close_selloff_continuation_f@v2 | candidate | +53.4 | 3103 | +1.19 | 30.0 | 959 | -0.35 |
| gold_btc_dual_mom@v1 | candidate | +17.3 | 3230 | +1.16 | 54.8 | 1398 | -0.74 |
| ger40_late_lunch_long@v1 | candidate | +29.0 | 3036 | +1.08 | 41.5 | 1590 | -0.83 |
| h_ichimoku_tk_cloud@v1 | candidate | +146.5 | 3232 | +1.05 | 59.5 | 894 | -0.82 |
| vwap_trend_pullback@v1 | candidate | +93.0 | 2852 | +1.03 | 64.9 | 1671 | -0.27 |
| xauusd_forecast_to_fill@v1 | candidate | +32.0 | 3107 | +0.97 | 60.0 | 3189 | -1.13 |
| ichimoku_gold_breakout@v1 | candidate | +40.6 | 3107 | +0.92 | 71.5 | 1475 | -1.64 |
| envelope_reversion_index@v1 | candidate | +10.8 | 3103 | +0.76 | 46.9 | 1205 | -0.60 |
| keltner_d1_trend@v4 | candidate | +21.5 | 3231 | +0.73 | 52.5 | 2569 | -0.47 |
| xauusd_d1_regime_pullback@v1 | candidate | +3.7 | 3107 | +0.68 | 72.3 | 2905 | -0.87 |
| stoch_daily_breakout_xauusd_h1@v1 | candidate | +10.1 | 3107 | +0.55 | 69.2 | 3292 | -1.71 |
| bb_rsi_mean_reversion_h4@v2 | candidate | +16.6 | 2648 | +0.48 | 33.4 | 1779 | -0.73 |
| volatility_regime_momentum@v1 | candidate | +3.9 | 3121 | +0.30 | 78.4 | 2802 | -1.26 |
| williams_r_trend_pullback@v1 | candidate | +11.8 | 3231 | +0.26 | 62.1 | 2889 | -1.27 |

## The marginal test (10Y)

Each candidate against the demo book (7 members, score +8.09), each demo member against the other demo members (leave one out): the book's swing score without → with it, every member at equal swing; **gain** = the paired daily gain of the book with it at equal swing in standard errors, **years** = the share of years it did at least as well. decide.book_marginal: a gain ≥ 1.3 se on ≥ 100 trades. **BH** = still a discovery by Benjamini-Hochberg at q 0.1 over all 28 tested together. Information for the Researcher: nothing joins or leaves the demo here.

**Raise the demo book by ≥ 1.3 se:** none (0 of 21 candidates).

| # | version | role | book without → with | gain (se) | years | gate | BH |
|---|---|---|---|---|---|---|---|
| 1 | supertrend_ema200_trend@v13 | demo | +7.24 → +8.09 | +2.55 | 64% | pass | no |
| 2 | tokyo_fix_gotobi@v5 | demo | +7.32 → +8.09 | +2.36 | 64% | pass | no |
| 3 | index_orb@v5 | demo | +7.52 → +8.09 | +1.73 | 45% | pass | no |
| 4 | keltner_breakout@v13 | demo | +7.54 → +8.09 | +1.66 | 64% | pass | no |
| 5 | ger40_h1_dual_ma_long_trend@v6 | demo | +7.63 → +8.09 | +1.44 | 64% | pass | no |
| 6 | xrp_d1_bb_breakout_wide@v1 | candidate | +8.09 → +8.28 | +1.24 | 55% | fail | no |
| 7 | usdjpy_spx_selloff_rebound@v1 | candidate | +8.09 → +8.26 | +0.53 | 64% | fail | no |
| 8 | ger40_four_ema_long@v2 | candidate | +8.09 → +8.13 | +0.14 | 55% | fail | no |
| 9 | nas100_macd_session@v3 | candidate | +8.09 → +8.07 | -0.08 | 45% | fail | no |
| 10 | gold_friday_calendar_long@v1 | candidate | +8.09 → +8.02 | -0.24 | 55% | fail | no |
| 11 | vwap_trend_pullback@v1 | candidate | +8.09 → +8.01 | -0.27 | 45% | fail | no |
| 12 | eu_close_selloff_continuation_f@v2 | candidate | +8.09 → +7.98 | -0.35 | 45% | fail | no |
| 13 | xauusd_h4_donchian@v8 | demo | +8.22 → +8.09 | -0.43 | 36% | fail | no |
| 14 | keltner_d1_trend@v4 | candidate | +8.09 → +7.94 | -0.47 | 45% | fail | no |
| 15 | golden_master@v10 | candidate | +8.09 → +7.92 | -0.57 | 36% | fail | no |
| 16 | envelope_reversion_index@v1 | candidate | +8.09 → +7.91 | -0.60 | 45% | fail | no |
| 17 | bb_rsi_mean_reversion_h4@v2 | candidate | +8.09 → +7.88 | -0.73 | 36% | fail | no |
| 18 | gold_btc_dual_mom@v1 | candidate | +8.09 → +7.86 | -0.74 | 45% | fail | no |
| 19 | h_ichimoku_tk_cloud@v1 | candidate | +8.09 → +7.84 | -0.82 | 45% | fail | no |
| 20 | xauusd_h4_breakout_ema@v4 | demo | +8.34 → +8.09 | -0.82 | 36% | fail | no |
| 21 | ger40_late_lunch_long@v1 | candidate | +8.09 → +7.84 | -0.83 | 45% | fail | no |
| 22 | xauusd_d1_regime_pullback@v1 | candidate | +8.09 → +7.82 | -0.87 | 36% | fail | no |
| 23 | xauusd_forecast_to_fill@v1 | candidate | +8.09 → +7.75 | -1.13 | 27% | fail | no |
| 24 | volatility_regime_momentum@v1 | candidate | +8.09 → +7.70 | -1.26 | 45% | fail | no |
| 25 | williams_r_trend_pullback@v1 | candidate | +8.09 → +7.69 | -1.27 | 27% | fail | no |
| 26 | ichimoku_gold_breakout@v1 | candidate | +8.09 → +7.61 | -1.64 | 36% | fail | no |
| 27 | stoch_daily_breakout_xauusd_h1@v1 | candidate | +8.09 → +7.58 | -1.71 | 27% | fail | no |
| 28 | gold_h4_donchian_2r@v1 | candidate | +8.09 → +7.49 | -2.19 | 27% | fail | no |

## The book's exam (10Y)

Each book at equal swing and with the risk book's **hrp** weights (full sample, research/risk.py). **Placebo**: every member's daily R given a random sign day by day, 1000 books: the real swing score must beat 95% of them (q95 = the placebo's line). **Worst drawdown**: the deepest fall in the book's own daily sd, from its high to the day it made a new one (days). **The years the trend fell** (2018, 2020, 2021, 2022): the book's swing score in each and in all together. The Researcher decides from it whether hrp replaces equal swing; nothing is sized here.

**The demo book** (7 members):

- Placebo: equal_swing +8.09 vs q95 +1.96, beats 100.0%, p 0.001, **pass**; hrp +7.44 vs q95 +1.77, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 22.4 sd, 2019-08-25 → 2020-02-20, **179 days** (longest under water 288); hrp 16.3 sd, 2023-05-19 → 2023-10-19, **153 days** (longest under water 332).
- The years the trend fell: equal_swing 2018 +1.03, 2020 +2.81, 2021 +2.02, 2022 +1.23, all **+3.72**; hrp 2018 +0.64, 2020 +2.42, 2021 +2.13, 2022 +1.79, all **+3.49**.

**The wide book** (28 members):

- Placebo: equal_swing +7.05 vs q95 +1.61, beats 100.0%, p 0.001, **pass**; hrp +5.36 vs q95 +1.51, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 62.5 sd, 2018-01-15 → 2020-08-10, **938 days** (longest under water 937); hrp 30.2 sd, 2018-05-01 → 2020-02-19, **659 days** (longest under water 658).
- The years the trend fell: equal_swing 2018 -1.43, 2020 +2.10, 2021 +1.46, 2022 +0.85, all **+1.70**; hrp 2018 +0.29, 2020 +1.36, 2021 +1.00, 2022 +1.39, all **+2.03**.

## 10Y

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 7 | +8.09 | +3.56 | +2.27 | 22.4 | 288 | +1126.6 |
| the wide book | 28 | +7.05 | +1.71 | +4.13 | 62.5 | 937 | +1884.2 |

**Clusters** (weekly R ≥ 0.30 or quarterly ≥ 0.40, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | gold_h4_donchian_2r@v1, h_ichimoku_tk_cloud@v1, xauusd_forecast_to_fill@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +3.49 | +2.09 | +1.66 | 51.2 | 1341 | +329.7 |
| C2 | ger40_four_ema_long@v2, ichimoku_gold_breakout@v1, tokyo_fix_gotobi@v5, williams_r_trend_pullback@v1 | +3.26 | +1.67 | +1.95 | 49.9 | 2464 | +172.1 |
| C3 | envelope_reversion_index@v1, volatility_regime_momentum@v1 | +0.70 | +0.53 | +1.32 | 81.2 | 2787 | +14.7 |
| C4 | gold_btc_dual_mom@v1, supertrend_ema200_trend@v13 | +3.52 | +2.55 | +1.38 | 50.6 | 600 | +237.7 |
| C5 | keltner_breakout@v13, xrp_d1_bb_breakout_wide@v1 | +4.11 | +2.92 | +1.41 | 21.8 | 751 | +376.6 |
| C6 | stoch_daily_breakout_xauusd_h1@v1, xauusd_d1_regime_pullback@v1 | +0.86 | +0.61 | +1.40 | 88.3 | 3227 | +13.8 |
| bb_rsi_mean_reversion_h4@v2 | 1 | +0.48 | +0.48 | +1.00 | 33.4 | 1779 | +16.6 |
| eu_close_selloff_continuation_f@v2 | 1 | +1.19 | +1.19 | +1.00 | 30.0 | 959 | +53.4 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +3.01 | +3.01 | +1.00 | 27.3 | 889 | +119.5 |
| ger40_late_lunch_long@v1 | 1 | +1.08 | +1.08 | +1.00 | 41.5 | 1590 | +29.0 |
| gold_friday_calendar_long@v1 | 1 | +1.88 | +1.88 | +1.00 | 27.6 | 581 | +29.5 |
| golden_master@v10 | 1 | +1.68 | +1.68 | +1.00 | 61.0 | 2245 | +55.4 |
| index_orb@v5 | 1 | +3.21 | +3.21 | +1.00 | 21.1 | 402 | +247.6 |
| keltner_d1_trend@v4 | 1 | +0.73 | +0.73 | +1.00 | 52.5 | 2569 | +21.5 |
| nas100_macd_session@v3 | 1 | +1.75 | +1.75 | +1.00 | 42.5 | 968 | +31.3 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +1.36 | +1.36 | +1.00 | 46.5 | 2115 | +42.8 |
| vwap_trend_pullback@v1 | 1 | +1.03 | +1.03 | +1.00 | 64.9 | 1671 | +93.0 |

**The demo's weekly correlation over 10Y** (quarterly in brackets):

| | ger40_h1_dual_ma_long_trend | index_orb | keltner_breakout | supertrend_ema200_trend | tokyo_fix_gotobi | xauusd_h4_breakout_ema | xauusd_h4_donchian |
|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.02 (+0.01) | +0.28 (+0.39) | +0.09 (+0.12) | +0.09 (+0.35) | +0.01 (+0.16) | +0.00 (+0.19) |
| index_orb@v5 | +0.02 (+0.01) | 1 | +0.04 (-0.12) | +0.01 (-0.04) | -0.02 (-0.06) | +0.04 (+0.12) | +0.03 (+0.14) |
| keltner_breakout@v13 | +0.28 (+0.39) | +0.04 (-0.12) | 1 | +0.14 (+0.41) | +0.04 (+0.40) | +0.24 (+0.40) | +0.25 (+0.31) |
| supertrend_ema200_trend@v13 | +0.09 (+0.12) | +0.01 (-0.04) | +0.14 (+0.41) | 1 | -0.01 (+0.24) | +0.15 (+0.41) | +0.18 (+0.37) |
| tokyo_fix_gotobi@v5 | +0.09 (+0.35) | -0.02 (-0.06) | +0.04 (+0.40) | -0.01 (+0.24) | 1 | +0.03 (+0.28) | +0.03 (+0.27) |
| xauusd_h4_breakout_ema@v4 | +0.01 (+0.16) | +0.04 (+0.12) | +0.24 (+0.40) | +0.15 (+0.41) | +0.03 (+0.28) | 1 | +0.89 (+0.97) |
| xauusd_h4_donchian@v8 | +0.00 (+0.19) | +0.03 (+0.14) | +0.25 (+0.31) | +0.18 (+0.37) | +0.03 (+0.27) | +0.89 (+0.97) | 1 |

## gold fall 2020-08..2022-09

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 7 | +1.48 | +0.47 | +3.13 | 18.3 | 250 | +147.1 |
| the wide book | 28 | +0.98 | +0.12 | +8.51 | 21.3 | 278 | +261.8 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | xauusd_d1_regime_pullback@v1, xauusd_forecast_to_fill@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | -1.08 | -0.95 | - | 50.0 | 781 | -29.6 |
| C2 | ger40_four_ema_long@v2, ger40_late_lunch_long@v1 | -0.04 | +0.02 | -2.35 | 23.2 | 269 | +2.7 |
| C3 | gold_btc_dual_mom@v1, volatility_regime_momentum@v1 | +1.17 | +0.85 | +1.38 | 16.4 | 157 | +10.8 |
| C4 | vwap_trend_pullback@v1, xrp_d1_bb_breakout_wide@v1 | +2.59 | +1.90 | +1.36 | 11.6 | 109 | +108.7 |
| bb_rsi_mean_reversion_h4@v2 | 1 | -0.01 | -0.01 | - | 24.6 | 477 | -0.2 |
| envelope_reversion_index@v1 | 1 | +0.72 | +0.72 | +1.00 | 30.2 | 376 | +4.8 |
| eu_close_selloff_continuation_f@v2 | 1 | +0.43 | +0.43 | +1.00 | 26.2 | 530 | +10.1 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.06 | +0.06 | +1.00 | 20.4 | 286 | +1.1 |
| gold_friday_calendar_long@v1 | 1 | -0.80 | -0.80 | - | 26.5 | 455 | -4.9 |
| gold_h4_donchian_2r@v1 | 1 | -2.93 | -2.93 | - | 75.6 | 773 | -21.9 |
| golden_master@v10 | 1 | -0.87 | -0.87 | - | 36.0 | 782 | -8.6 |
| h_ichimoku_tk_cloud@v1 | 1 | +0.70 | +0.70 | +1.00 | 18.8 | 356 | +47.5 |
| ichimoku_gold_breakout@v1 | 1 | -0.89 | -0.89 | - | 45.1 | 500 | -16.7 |
| index_orb@v5 | 1 | +1.75 | +1.75 | +1.00 | 16.2 | 269 | +66.9 |
| keltner_breakout@v13 | 1 | +0.88 | +0.88 | +1.00 | 14.0 | 256 | +32.9 |
| keltner_d1_trend@v4 | 1 | +1.04 | +1.04 | +1.00 | 12.8 | 217 | +17.6 |
| nas100_macd_session@v3 | 1 | -0.34 | -0.34 | - | 36.6 | 714 | -3.2 |
| stoch_daily_breakout_xauusd_h1@v1 | 1 | -0.61 | -0.61 | - | 25.7 | 485 | -4.9 |
| supertrend_ema200_trend@v13 | 1 | +1.79 | +1.79 | +1.00 | 9.0 | 224 | +48.3 |
| tokyo_fix_gotobi@v5 | 1 | +1.25 | +1.25 | +1.00 | 18.2 | 442 | +11.9 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.01 | +0.01 | +1.00 | 32.1 | 644 | +0.2 |
| williams_r_trend_pullback@v1 | 1 | -0.68 | -0.68 | - | 38.3 | 498 | -11.7 |

**One bet only here** (not over 10Y): ger40_four_ema_long@v2 + ger40_h1_dual_ma_long_trend@v6; ger40_four_ema_long@v2 + ger40_late_lunch_long@v1; supertrend_ema200_trend@v13 + vwap_trend_pullback@v1.

**Who lost here:** gold_h4_donchian_2r@v1 -21.9, xauusd_forecast_to_fill@v1 -17.1, ichimoku_gold_breakout@v1 -16.7, williams_r_trend_pullback@v1 -11.7, golden_master@v10 -8.6, xauusd_h4_breakout_ema@v4 -7.0, xauusd_h4_donchian@v8 -7.0, gold_friday_calendar_long@v1 -4.9, stoch_daily_breakout_xauusd_h1@v1 -4.9, ger40_four_ema_long@v2 -4.0, nas100_macd_session@v3 -3.2, bb_rsi_mean_reversion_h4@v2 -0.2.

## bear 2022

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 7 | +1.23 | +0.36 | +3.43 | 11.9 | 145 | +21.6 |
| the wide book | 28 | +0.85 | +0.03 | +30.38 | 17.9 | 215 | +77.6 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | supertrend_ema200_trend@v13, xauusd_d1_regime_pullback@v1, xauusd_forecast_to_fill@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +1.05 | +0.55 | +1.91 | 12.6 | 296 | +12.3 |
| C2 | bb_rsi_mean_reversion_h4@v2, gold_btc_dual_mom@v1 | -0.59 | -0.40 | - | 26.5 | 250 | -9.6 |
| C3 | ger40_four_ema_long@v2, ger40_h1_dual_ma_long_trend@v6 | -0.31 | -0.20 | - | 16.8 | 324 | -2.7 |
| C4 | golden_master@v10, keltner_breakout@v13 | +0.03 | -0.42 | - | 29.0 | 299 | -10.0 |
| C5 | h_ichimoku_tk_cloud@v1, xrp_d1_bb_breakout_wide@v1 | +0.06 | -1.13 | - | 24.3 | 199 | +28.2 |
| C6 | index_orb@v5, nas100_macd_session@v3 | +1.16 | +0.92 | +1.25 | 11.7 | 281 | +21.3 |
| C7 | usdjpy_spx_selloff_rebound@v1, volatility_regime_momentum@v1 | +0.84 | +0.60 | +1.40 | 13.9 | 102 | +9.1 |
| envelope_reversion_index@v1 | 1 | -1.43 | -1.43 | - | 25.9 | 355 | -5.0 |
| eu_close_selloff_continuation_f@v2 | 1 | +1.13 | +1.13 | +1.00 | 11.4 | 132 | +21.9 |
| ger40_late_lunch_long@v1 | 1 | +0.50 | +0.50 | +1.00 | 15.6 | 259 | +4.3 |
| gold_friday_calendar_long@v1 | 1 | -0.53 | -0.53 | - | 29.5 | 295 | -2.4 |
| gold_h4_donchian_2r@v1 | 1 | -1.00 | -1.00 | - | 23.8 | 297 | -5.6 |
| ichimoku_gold_breakout@v1 | 1 | -0.85 | -0.85 | - | 25.2 | 345 | -9.8 |
| keltner_d1_trend@v4 | 1 | +0.47 | +0.47 | +1.00 | 9.9 | 120 | +5.6 |
| stoch_daily_breakout_xauusd_h1@v1 | 1 | -0.25 | -0.25 | - | 14.4 | 176 | -1.4 |
| tokyo_fix_gotobi@v5 | 1 | +1.67 | +1.67 | +1.00 | 9.6 | 97 | +14.1 |
| vwap_trend_pullback@v1 | 1 | +0.76 | +0.76 | +1.00 | 13.6 | 178 | +18.1 |
| williams_r_trend_pullback@v1 | 1 | -1.17 | -1.17 | - | 29.6 | 361 | -10.6 |

**One bet only here** (not over 10Y): bb_rsi_mean_reversion_h4@v2 + gold_btc_dual_mom@v1; ger40_four_ema_long@v2 + ger40_h1_dual_ma_long_trend@v6; ger40_four_ema_long@v2 + ger40_late_lunch_long@v1; ger40_four_ema_long@v2 + h_ichimoku_tk_cloud@v1; gold_btc_dual_mom@v1 + nas100_macd_session@v3; gold_btc_dual_mom@v1 + xauusd_d1_regime_pullback@v1; golden_master@v10 + keltner_breakout@v13; h_ichimoku_tk_cloud@v1 + usdjpy_spx_selloff_rebound@v1; h_ichimoku_tk_cloud@v1 + xrp_d1_bb_breakout_wide@v1; index_orb@v5 + nas100_macd_session@v3; supertrend_ema200_trend@v13 + xauusd_d1_regime_pullback@v1; supertrend_ema200_trend@v13 + xauusd_h4_donchian@v8; usdjpy_spx_selloff_rebound@v1 + volatility_regime_momentum@v1; williams_r_trend_pullback@v1 + xauusd_d1_regime_pullback@v1.

**Who lost here:** keltner_breakout@v13 -17.2, williams_r_trend_pullback@v1 -10.6, ichimoku_gold_breakout@v1 -9.8, bb_rsi_mean_reversion_h4@v2 -9.4, xrp_d1_bb_breakout_wide@v1 -6.6, gold_h4_donchian_2r@v1 -5.6, envelope_reversion_index@v1 -5.0, ger40_four_ema_long@v2 -2.4, gold_friday_calendar_long@v1 -2.4, stoch_daily_breakout_xauusd_h1@v1 -1.4, ger40_h1_dual_ma_long_trend@v6 -0.3, gold_btc_dual_mom@v1 -0.3.
