# BOOK · 2026-10-19 01:23 UTC · book v1

The book's map (PLAN.md direction 11 parts 1-2; research/book.py; managed by the Researcher): every trading version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = the members' R summed. Information only: nothing is chosen or sized here.

## The members: 25 (5 on the demo, 20 other candidates)

| version | role | 10Y R | days | score | drawdown | under water |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | demo | +220.5 | 3229 | +3.94 | 24.0 | 347 |
| tokyo_fix_gotobi@v1 | demo | +126.4 | 3121 | +3.35 | 38.0 | 1544 |
| index_orb@v5 | demo | +247.6 | 3103 | +3.21 | 21.1 | 402 |
| ger40_h1_dual_ma_long_trend@v6 | demo | +119.5 | 3036 | +3.01 | 27.3 | 889 |
| keltner_breakout@v6 | demo | +251.0 | 3230 | +2.20 | 34.9 | 858 |
| xauusd_h4_breakout_ema@v3 | candidate | +47.5 | 3107 | +2.51 | 40.2 | 1332 |
| xauusd_h4_donchian@v6 | candidate | +41.8 | 3107 | +2.00 | 38.3 | 2566 |
| xrp_d1_bb_breakout_wide@v1 | candidate | +57.7 | 3305 | +1.97 | 28.3 | 931 |
| gold_friday_calendar_long@v1 | candidate | +29.5 | 3107 | +1.88 | 27.6 | 581 |
| nas100_macd_session@v3 | candidate | +31.3 | 3103 | +1.75 | 42.5 | 968 |
| ger40_four_ema_long@v2 | candidate | +24.3 | 3036 | +1.71 | 42.7 | 2649 |
| golden_master@v10 | candidate | +55.4 | 3107 | +1.68 | 61.0 | 2245 |
| usdjpy_spx_selloff_rebound@v1 | candidate | +42.8 | 3121 | +1.36 | 46.5 | 2115 |
| gold_h4_donchian_2r@v1 | candidate | +26.5 | 3107 | +1.34 | 77.4 | 2953 |
| ger40_late_lunch_long@v1 | candidate | +29.0 | 3036 | +1.08 | 41.5 | 1590 |
| h_ichimoku_tk_cloud@v1 | candidate | +146.5 | 3232 | +1.05 | 59.5 | 894 |
| vwap_trend_pullback@v1 | candidate | +93.0 | 2852 | +1.03 | 64.9 | 1671 |
| ichimoku_gold_breakout@v1 | candidate | +40.6 | 3107 | +0.92 | 71.5 | 1475 |
| envelope_reversion_index@v1 | candidate | +10.8 | 3103 | +0.76 | 46.9 | 1205 |
| keltner_d1_trend@v4 | candidate | +21.5 | 3231 | +0.73 | 52.5 | 2569 |
| xauusd_d1_regime_pullback@v1 | candidate | +3.7 | 3107 | +0.68 | 72.3 | 2905 |
| stoch_daily_breakout_xauusd_h1@v1 | candidate | +10.1 | 3107 | +0.55 | 69.2 | 3292 |
| bb_rsi_mean_reversion_h4@v2 | candidate | +16.6 | 2648 | +0.48 | 33.4 | 1779 |
| volatility_regime_momentum@v1 | candidate | +3.9 | 3121 | +0.30 | 78.4 | 2802 |
| williams_r_trend_pullback@v1 | candidate | +11.8 | 3231 | +0.26 | 62.1 | 2889 |

## 10Y

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 5 | +6.74 | +3.14 | +2.14 | 14.3 | 526 | +965.0 |
| the wide book | 25 | +6.27 | +1.59 | +3.94 | 67.7 | 1503 | +1709.2 |

**Clusters** (weekly R ≥ 0.30 or quarterly ≥ 0.40, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | gold_h4_donchian_2r@v1, h_ichimoku_tk_cloud@v1, xauusd_h4_breakout_ema@v3, xauusd_h4_donchian@v6 | +2.60 | +1.72 | +1.51 | 52.2 | 1337 | +262.2 |
| C2 | ichimoku_gold_breakout@v1, supertrend_ema200_trend@v13, williams_r_trend_pullback@v1 | +2.91 | +1.71 | +1.70 | 69.4 | 1324 | +272.9 |
| C3 | envelope_reversion_index@v1, volatility_regime_momentum@v1 | +0.70 | +0.53 | +1.32 | 81.2 | 2787 | +14.7 |
| C4 | ger40_four_ema_long@v2, tokyo_fix_gotobi@v1 | +3.56 | +2.53 | +1.41 | 39.6 | 1652 | +150.8 |
| C5 | ger40_h1_dual_ma_long_trend@v6, keltner_breakout@v6 | +3.56 | +2.61 | +1.36 | 36.1 | 750 | +370.5 |
| C6 | stoch_daily_breakout_xauusd_h1@v1, xauusd_d1_regime_pullback@v1 | +0.86 | +0.61 | +1.40 | 88.3 | 3227 | +13.8 |
| C7 | vwap_trend_pullback@v1, xrp_d1_bb_breakout_wide@v1 | +2.12 | +1.50 | +1.41 | 67.4 | 1425 | +150.6 |
| bb_rsi_mean_reversion_h4@v2 | 1 | +0.48 | +0.48 | +1.00 | 33.4 | 1779 | +16.6 |
| ger40_late_lunch_long@v1 | 1 | +1.08 | +1.08 | +1.00 | 41.5 | 1590 | +29.0 |
| gold_friday_calendar_long@v1 | 1 | +1.88 | +1.88 | +1.00 | 27.6 | 581 | +29.5 |
| golden_master@v10 | 1 | +1.68 | +1.68 | +1.00 | 61.0 | 2245 | +55.4 |
| index_orb@v5 | 1 | +3.21 | +3.21 | +1.00 | 21.1 | 402 | +247.6 |
| keltner_d1_trend@v4 | 1 | +0.73 | +0.73 | +1.00 | 52.5 | 2569 | +21.5 |
| nas100_macd_session@v3 | 1 | +1.75 | +1.75 | +1.00 | 42.5 | 968 | +31.3 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +1.36 | +1.36 | +1.00 | 46.5 | 2115 | +42.8 |

**The demo's weekly correlation over 10Y** (quarterly in brackets):

| | ger40_h1_dual_ma_long_trend | index_orb | keltner_breakout | supertrend_ema200_trend | tokyo_fix_gotobi |
|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.02 (+0.01) | +0.36 (+0.36) | +0.09 (+0.12) | +0.08 (+0.33) |
| index_orb@v5 | +0.02 (+0.01) | 1 | +0.00 (-0.26) | +0.01 (-0.04) | -0.02 (-0.05) |
| keltner_breakout@v6 | +0.36 (+0.36) | +0.00 (-0.26) | 1 | +0.10 (+0.23) | +0.05 (+0.42) |
| supertrend_ema200_trend@v13 | +0.09 (+0.12) | +0.01 (-0.04) | +0.10 (+0.23) | 1 | -0.02 (+0.26) |
| tokyo_fix_gotobi@v1 | +0.08 (+0.33) | -0.02 (-0.05) | +0.05 (+0.42) | -0.02 (+0.26) | 1 |

## gold fall 2020-08..2022-09

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 5 | +2.06 | +0.93 | +2.21 | 9.8 | 124 | +122.0 |
| the wide book | 25 | +0.81 | +0.09 | +9.25 | 24.1 | 263 | +222.1 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | gold_h4_donchian_2r@v1, xauusd_h4_breakout_ema@v3, xauusd_h4_donchian@v6 | -2.44 | -1.88 | - | 64.0 | 773 | -36.2 |
| C2 | ger40_four_ema_long@v2, ger40_late_lunch_long@v1 | -0.04 | +0.02 | -2.35 | 23.2 | 269 | +2.7 |
| C3 | ger40_h1_dual_ma_long_trend@v6, keltner_breakout@v6 | -0.14 | -0.11 | - | 18.6 | 241 | -11.4 |
| C4 | vwap_trend_pullback@v1, xrp_d1_bb_breakout_wide@v1 | +2.59 | +1.90 | +1.36 | 11.6 | 109 | +108.7 |
| bb_rsi_mean_reversion_h4@v2 | 1 | -0.01 | -0.01 | - | 24.6 | 477 | -0.2 |
| envelope_reversion_index@v1 | 1 | +0.72 | +0.72 | +1.00 | 30.2 | 376 | +4.8 |
| gold_friday_calendar_long@v1 | 1 | -0.80 | -0.80 | - | 26.5 | 455 | -4.9 |
| golden_master@v10 | 1 | -0.87 | -0.87 | - | 36.0 | 782 | -8.6 |
| h_ichimoku_tk_cloud@v1 | 1 | +0.70 | +0.70 | +1.00 | 18.8 | 356 | +47.5 |
| ichimoku_gold_breakout@v1 | 1 | -0.89 | -0.89 | - | 45.1 | 500 | -16.7 |
| index_orb@v5 | 1 | +1.75 | +1.75 | +1.00 | 16.2 | 269 | +66.9 |
| keltner_d1_trend@v4 | 1 | +1.04 | +1.04 | +1.00 | 12.8 | 217 | +17.6 |
| nas100_macd_session@v3 | 1 | -0.34 | -0.34 | - | 36.6 | 714 | -3.2 |
| stoch_daily_breakout_xauusd_h1@v1 | 1 | -0.61 | -0.61 | - | 25.7 | 485 | -4.9 |
| supertrend_ema200_trend@v13 | 1 | +1.79 | +1.79 | +1.00 | 9.0 | 224 | +48.3 |
| tokyo_fix_gotobi@v1 | 1 | +1.33 | +1.33 | +1.00 | 19.1 | 442 | +18.2 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.01 | +0.01 | +1.00 | 32.1 | 644 | +0.2 |
| volatility_regime_momentum@v1 | 1 | +0.62 | +0.62 | +1.00 | 16.5 | 362 | +3.6 |
| williams_r_trend_pullback@v1 | 1 | -0.68 | -0.68 | - | 38.3 | 498 | -11.7 |
| xauusd_d1_regime_pullback@v1 | 1 | +0.45 | +0.45 | +1.00 | 11.0 | 532 | +1.4 |

**One bet only here** (not over 10Y): ger40_four_ema_long@v2 + ger40_h1_dual_ma_long_trend@v6; ger40_four_ema_long@v2 + ger40_late_lunch_long@v1; supertrend_ema200_trend@v13 + vwap_trend_pullback@v1.

**Who lost here:** gold_h4_donchian_2r@v1 -21.9, ichimoku_gold_breakout@v1 -16.7, keltner_breakout@v6 -12.5, williams_r_trend_pullback@v1 -11.7, xauusd_h4_breakout_ema@v3 -10.9, golden_master@v10 -8.6, gold_friday_calendar_long@v1 -4.9, stoch_daily_breakout_xauusd_h1@v1 -4.9, ger40_four_ema_long@v2 -4.0, xauusd_h4_donchian@v6 -3.4, nas100_macd_session@v3 -3.2, bb_rsi_mean_reversion_h4@v2 -0.2.

## bear 2022

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 5 | +1.11 | +0.48 | +2.31 | 11.4 | 145 | +22.3 |
| the wide book | 25 | +0.55 | -0.02 | - | 18.6 | 215 | +57.0 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | ger40_four_ema_long@v2, ger40_h1_dual_ma_long_trend@v6 | -0.31 | -0.20 | - | 16.8 | 324 | -2.7 |
| C2 | gold_h4_donchian_2r@v1, keltner_breakout@v6 | -1.20 | -0.83 | - | 32.0 | 299 | -25.4 |
| C3 | h_ichimoku_tk_cloud@v1, xrp_d1_bb_breakout_wide@v1 | +0.06 | -1.13 | - | 24.3 | 199 | +28.2 |
| C4 | index_orb@v5, nas100_macd_session@v3 | +1.16 | +0.92 | +1.25 | 11.7 | 281 | +21.3 |
| C5 | usdjpy_spx_selloff_rebound@v1, volatility_regime_momentum@v1 | +0.84 | +0.60 | +1.40 | 13.9 | 102 | +9.1 |
| C6 | xauusd_d1_regime_pullback@v1, xauusd_h4_breakout_ema@v3 | +0.69 | +0.07 | +9.26 | 7.6 | 295 | +0.6 |
| bb_rsi_mean_reversion_h4@v2 | 1 | -0.73 | -0.73 | - | 17.8 | 252 | -9.4 |
| envelope_reversion_index@v1 | 1 | -1.43 | -1.43 | - | 25.9 | 355 | -5.0 |
| ger40_late_lunch_long@v1 | 1 | +0.50 | +0.50 | +1.00 | 15.6 | 259 | +4.3 |
| gold_friday_calendar_long@v1 | 1 | -0.53 | -0.53 | - | 29.5 | 295 | -2.4 |
| golden_master@v10 | 1 | +0.85 | +0.85 | +1.00 | 16.9 | 296 | +7.3 |
| ichimoku_gold_breakout@v1 | 1 | -0.85 | -0.85 | - | 25.2 | 345 | -9.8 |
| keltner_d1_trend@v4 | 1 | +0.47 | +0.47 | +1.00 | 9.9 | 120 | +5.6 |
| stoch_daily_breakout_xauusd_h1@v1 | 1 | -0.25 | -0.25 | - | 14.4 | 176 | -1.4 |
| supertrend_ema200_trend@v13 | 1 | +0.29 | +0.29 | +1.00 | 10.7 | 278 | +3.0 |
| tokyo_fix_gotobi@v1 | 1 | +1.83 | +1.83 | +1.00 | 7.7 | 66 | +21.9 |
| vwap_trend_pullback@v1 | 1 | +0.76 | +0.76 | +1.00 | 13.6 | 178 | +18.1 |
| williams_r_trend_pullback@v1 | 1 | -1.17 | -1.17 | - | 29.6 | 361 | -10.6 |
| xauusd_h4_donchian@v6 | 1 | +0.95 | +0.95 | +1.00 | 8.0 | 153 | +4.4 |

**One bet only here** (not over 10Y): ger40_four_ema_long@v2 + ger40_h1_dual_ma_long_trend@v6; ger40_four_ema_long@v2 + ger40_late_lunch_long@v1; ger40_four_ema_long@v2 + h_ichimoku_tk_cloud@v1; ger40_four_ema_long@v2 + keltner_breakout@v6; gold_h4_donchian_2r@v1 + keltner_breakout@v6; h_ichimoku_tk_cloud@v1 + usdjpy_spx_selloff_rebound@v1; h_ichimoku_tk_cloud@v1 + xrp_d1_bb_breakout_wide@v1; index_orb@v5 + nas100_macd_session@v3; supertrend_ema200_trend@v13 + xauusd_d1_regime_pullback@v1; usdjpy_spx_selloff_rebound@v1 + volatility_regime_momentum@v1; williams_r_trend_pullback@v1 + xauusd_d1_regime_pullback@v1; xauusd_d1_regime_pullback@v1 + xauusd_h4_breakout_ema@v3.

**Who lost here:** keltner_breakout@v6 -19.7, williams_r_trend_pullback@v1 -10.6, ichimoku_gold_breakout@v1 -9.8, bb_rsi_mean_reversion_h4@v2 -9.4, xrp_d1_bb_breakout_wide@v1 -6.6, gold_h4_donchian_2r@v1 -5.6, envelope_reversion_index@v1 -5.0, ger40_four_ema_long@v2 -2.4, gold_friday_calendar_long@v1 -2.4, xauusd_h4_breakout_ema@v3 -2.2, stoch_daily_breakout_xauusd_h1@v1 -1.4, ger40_h1_dual_ma_long_trend@v6 -0.3.
