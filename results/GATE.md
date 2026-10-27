# GATE  2026-10-27 11:35 UTC
the checks a version passes before the demo trades it (research/gate.py; owner, 2026-10-26): **years** = the best year's share of the 10Y total and the positive years; **3x slip** = the 10Y at three times the model's slippage; **6 months** = the sealed holdout, opened once (pass: 10+ trades and R above 0).

| version | best year | positive years | 10Y at 3x slip | 6 months | result |
|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | 2017 28% | 8 of 11 | +9.4R 289tr | +1.0R 7tr | few |
| bb_rsi_mean_reversion_h4@v1 | 2023 543% | 6 of 11 | -6.6R 1302tr | not opened | - |
| bb_rsi_mean_reversion_h4@v2 | 2023 104% | 6 of 11 | +6.9R 1319tr | not opened | - |
| concretum_donchian_trend@v1 | 2021 87% | 5 of 10 | +110.6R 41tr | not opened | - |
| crypto_donchian_trend@v1 | 2021 35% | 6 of 10 | - | +7.2R 8tr | few |
| crypto_donchian_trend@v2 | 2021 32% | 6 of 10 | +63.5R 126tr | +5.0R 8tr | few |
| crypto_donchian_trend@v3 | 2021 89% | 5 of 10 | - | +7.7R 10tr | pass |
| crypto_donchian_trend@v4 | 2021 40% | 7 of 10 | +50.0R 163tr | +7.9R 9tr | few |
| envelope_reversion_index@v1 | 2021 63% | 6 of 10 | +8.8R 342tr | not opened | - |
| eu_close_selloff_continuation_f@v1 | 2018 42% | 7 of 11 | +52.3R 313tr | +0.2R 11tr | pass |
| eu_close_selloff_continuation_f@v2 | 2018 47% | 7 of 11 | +12.1R 881tr | -11.9R 37tr | fail |
| eu_close_selloff_continuation_f@v3 | 2018 40% | 7 of 11 | +51.8R 334tr | +2.2R 12tr | pass |
| eu_close_selloff_continuation_f@v4 | 2018 47% | 5 of 11 | +59.8R 575tr | +5.4R 21tr | pass |
| eu_close_selloff_continuation_f@v5 | 2018 36% | 7 of 11 | +49.1R 237tr | +1.6R 9tr | few |
| eu_close_selloff_continuation_f@v6 | 2018 41% | 6 of 11 | +48.8R 438tr | +6.7R 19tr | pass |
| ger40_four_ema_long@v1 | 2025 94% | 7 of 11 | -0.0R 2910tr | not opened | - |
| ger40_four_ema_long@v2 | 2025 84% | 7 of 11 | +7.6R 2910tr | not opened | - |
| ger40_h1_dual_ma_long_trend@v1 | 2020 24% | 8 of 11 | +69.9R 950tr | -9.2R 43tr | fail |
| ger40_h1_dual_ma_long_trend@v2 | 2025 31% | 9 of 11 | +40.8R 950tr | -8.1R 43tr | fail |
| ger40_h1_dual_ma_long_trend@v3 | 2020 35% | 8 of 11 | +47.8R 950tr | -8.4R 43tr | fail |
| ger40_h1_dual_ma_long_trend@v4 | 2025 31% | 7 of 11 | +25.0R 577tr | -8.2R 28tr | fail |
| ger40_h1_dual_ma_long_trend@v5 | 2024 28% | 8 of 11 | +66.7R 790tr | -7.6R 43tr | fail |
| ger40_h1_dual_ma_long_trend@v6 | 2025 28% | 8 of 11 | +85.9R 950tr | -14.0R 43tr | fail |
| ger40_h1_dual_ma_long_trend@v7 | 2025 37% | 7 of 10 | +69.2R 642tr | -14.0R 43tr | fail |
| ger40_late_lunch_long@v1 | 2025 61% | 9 of 11 | +4.8R 808tr | not opened | - |
| gold_btc_dual_mom@v1 | 2025 66% | 8 of 10 | +13.7R 409tr | not opened | - |
| gold_friday_calendar_long@v1 | 2017 28% | 9 of 11 | +24.0R 507tr | +0.1R 26tr | pass |
| gold_h4_donchian_2r@v1 | 2025 70% | 8 of 11 | +21.9R 405tr | not opened | - |
| gold_turn_of_month@v1 | 2025 37% | 8 of 11 | - | -0.7R 9tr | few |
| golden_master@v1 | 2024 105% | 6 of 11 | +7.7R 429tr | -8.5R 19tr | fail |
| golden_master@v10 | 2024 64% | 7 of 10 | +35.0R 311tr | -5.0R 12tr | fail |
| golden_master@v2 | 2024 63% | 6 of 11 | +21.7R 369tr | -0.3R 7tr | few |
| golden_master@v3 | - | 6 of 11 | - | +1.7R 12tr | pass |
| golden_master@v4 | 2024 112% | 7 of 11 | +5.1R 436tr | -6.2R 19tr | fail |
| golden_master@v5 | 2024 248% | 5 of 11 | -10.8R 437tr | -4.5R 19tr | fail |
| golden_master@v6 | - | 5 of 11 | - | -6.2R 19tr | fail |
| golden_master@v7 | 2024 80% | 6 of 11 | +17.4R 435tr | -4.2R 19tr | fail |
| golden_master@v8 | 2024 73% | 7 of 11 | - | -4.8R 19tr | fail |
| golden_master@v9 | - | 5 of 11 | - | -3.3R 24tr | fail |
| h_ichimoku_tk_cloud@v1 | 2020 66% | 7 of 11 | -93.6R 7282tr | not opened | - |
| h_turnaround_tuesday@v1 | 2022 35% | 8 of 11 | +18.1R 350tr | +0.1R 21tr | pass |
| ichimoku_gold_breakout@v1 | 2025 126% | 6 of 11 | +1.0R 1050tr | not opened | - |
| index_orb@v1 | 2018 27% | 9 of 11 | - | +0.3R 93tr | pass |
| index_orb@v2 | 2018 26% | 9 of 11 | +108.6R 1676tr | +0.3R 93tr | pass |
| index_orb@v3 | 2018 29% | 9 of 11 | +93.0R 1675tr | -1.5R 93tr | fail |
| index_orb@v4 | 2018 27% | 9 of 11 | +87.6R 1676tr | +0.9R 93tr | pass |
| index_orb@v5 | 2018 30% | 9 of 10 | +154.9R 1116tr | +0.3R 93tr | pass |
| index_orb@v6 | 2018 27% | 9 of 10 | +171.2R 706tr | -1.5R 52tr | fail |
| keltner_breakout@v1 | 2020 49% | 8 of 11 | - | +44.3R 244tr | pass |
| keltner_breakout@v10 | 2024 31% | 7 of 10 | +68.8R 3139tr | +18.8R 171tr | pass |
| keltner_breakout@v11 | 2024 27% | 8 of 10 | - | +3.8R 72tr | pass |
| keltner_breakout@v12 | 2024 26% | 7 of 10 | +177.4R 1620tr | +2.9R 93tr | pass |
| keltner_breakout@v13 | 2024 28% | 8 of 10 | - | +25.4R 79tr | pass |
| keltner_breakout@v14 | 2024 27% | 8 of 10 | - | +24.0R 79tr | pass |
| keltner_breakout@v2 | 2020 55% | 6 of 11 | -32.0R 2927tr | +40.6R 139tr | pass |
| keltner_breakout@v3 | 2020 39% | 7 of 11 | -25.6R 5209tr | +79.2R 258tr | pass |
| keltner_breakout@v4 | 2020 37% | 7 of 11 | -15.1R 5221tr | +75.2R 258tr | pass |
| keltner_breakout@v5 | 2023 42% | 7 of 11 | -81.8R 5664tr | +88.2R 286tr | pass |
| keltner_breakout@v6 | 2023 39% | 7 of 11 | +56.5R 3454tr | +49.3R 179tr | pass |
| keltner_breakout@v7 | 2023 86% | 5 of 11 | -268.5R 6809tr | +42.5R 351tr | pass |
| keltner_breakout@v8 | 2023 39% | 7 of 11 | +56.5R 3454tr | not opened | - |
| keltner_breakout@v9 | 2024 29% | 7 of 10 | +166.4R 2205tr | +13.1R 139tr | pass |
| keltner_d1_trend@v1 | 2024 47% | 6 of 11 | +38.1R 377tr | not opened | - |
| keltner_d1_trend@v2 | 2024 43% | 7 of 11 | +56.3R 539tr | not opened | - |
| keltner_d1_trend@v3 | 2024 45% | 7 of 10 | +36.6R 288tr | not opened | - |
| keltner_d1_trend@v4 | 2024 74% | 5 of 10 | +16.1R 400tr | not opened | - |
| nas100_macd_session@v1 | - | 4 of 11 | - | -13.3R 57tr | fail |
| nas100_macd_session@v2 | 2024 75% | 8 of 10 | - | -1.5R 37tr | fail |
| nas100_macd_session@v3 | 2024 44% | 7 of 10 | +23.5R 337tr | -4.5R 26tr | fail |
| nas100_macd_session@v4 | 2024 39% | 8 of 10 | - | -1.5R 37tr | fail |
| stoch_daily_breakout_xauusd_h1@v1 | 2025 162% | 7 of 11 | +4.5R 659tr | not opened | - |
| supertrend_ema200_trend@v1 | 2020 34% | 7 of 11 | - | +7.7R 116tr | pass |
| supertrend_ema200_trend@v10 | 2023 27% | 8 of 11 | +172.4R 1635tr | +8.7R 113tr | pass |
| supertrend_ema200_trend@v11 | 2023 34% | 9 of 11 | +114.8R 707tr | +12.3R 52tr | pass |
| supertrend_ema200_trend@v12 | 2020 26% | 8 of 10 | +170.6R 1114tr | +8.1R 57tr | pass |
| supertrend_ema200_trend@v13 | 2020 24% | 8 of 10 | +195.1R 815tr | +9.1R 56tr | pass |
| supertrend_ema200_trend@v14 | 2025 25% | 9 of 10 | +170.6R 717tr | +14.4R 44tr | pass |
| supertrend_ema200_trend@v15 | 2023 24% | 7 of 10 | +181.7R 440tr | +8.2R 32tr | pass |
| supertrend_ema200_trend@v2 | 2017 19% | 8 of 11 | +70.4R 1312tr | +12.2R 89tr | pass |
| supertrend_ema200_trend@v3 | 2023 37% | 7 of 11 | +0.0R 0tr | +10.5R 57tr | pass |
| supertrend_ema200_trend@v4 | 2017 18% | 10 of 11 | +177.1R 1312tr | +26.1R 89tr | pass |
| supertrend_ema200_trend@v5 | 2020 20% | 10 of 11 | +118.0R 845tr | +32.7R 58tr | pass |
| supertrend_ema200_trend@v6 | 2025 21% | 10 of 11 | +149.6R 1033tr | +12.2R 69tr | pass |
| supertrend_ema200_trend@v7 | 2017 18% | 10 of 11 | +178.6R 1312tr | +26.1R 89tr | pass |
| supertrend_ema200_trend@v8 | 2023 22% | 10 of 11 | +181.3R 1312tr | +32.6R 89tr | pass |
| supertrend_ema200_trend@v9 | 2023 22% | 11 of 11 | +170.5R 2135tr | +31.7R 135tr | pass |
| tokyo_fix_gotobi@v1 | 2025 43% | 7 of 11 | +42.5R 1629tr | +9.6R 81tr | pass |
| tokyo_fix_gotobi@v2 | 2016 53% | 7 of 11 | +164.9R 2139tr | +7.5R 108tr | pass |
| tokyo_fix_gotobi@v3 | 2025 45% | 7 of 11 | +45.0R 1755tr | +8.8R 84tr | pass |
| tokyo_fix_gotobi@v4 | 2025 48% | 6 of 11 | +22.2R 1629tr | +10.5R 81tr | pass |
| tokyo_fix_gotobi@v5 | 2025 38% | 8 of 11 | +40.5R 1629tr | +6.7R 81tr | pass |
| usdjpy_spx_selloff_rebound@v1 | 2024 38% | 8 of 11 | +31.2R 593tr | -7.1R 31tr | fail |
| volatility_regime_momentum@v1 | 2025 226% | 6 of 10 | +1.8R 689tr | not opened | - |
| vwap_trend_pullback@v1 | 2024 61% | 7 of 10 | +27.6R 1282tr | not opened | - |
| w52wh_long@v1 | 2025 36% | 6 of 10 | +18.1R 227tr | +0.5R 7tr | few |
| williams_r_trend_pullback@v1 | 2025 286% | 5 of 11 | -5.5R 962tr | not opened | - |
| xauusd_d1_regime_pullback@v1 | 2025 152% | 4 of 10 | +2.0R 526tr | not opened | - |
| xauusd_forecast_to_fill@v1 | 2025 85% | 7 of 11 | +17.8R 835tr | not opened | - |
| xauusd_h4_breakout_ema@v1 | 2025 70% | 7 of 11 | +25.7R 325tr | -0.3R 9tr | few |
| xauusd_h4_breakout_ema@v2 | 2025 55% | 7 of 10 | +38.0R 241tr | -0.3R 9tr | few |
| xauusd_h4_breakout_ema@v3 | 2025 48% | 7 of 10 | +45.5R 178tr | -0.3R 9tr | few |
| xauusd_h4_breakout_ema@v4 | 2025 40% | 7 of 10 | +58.0R 212tr | -2.8R 10tr | fail |
| xauusd_h4_donchian@v1 | 2025 55% | 6 of 11 | +34.5R 291tr | -0.2R 9tr | few |
| xauusd_h4_donchian@v2 | 2025 54% | 6 of 11 | +23.7R 218tr | -0.1R 3tr | few |
| xauusd_h4_donchian@v3 | 2025 68% | 6 of 11 | +30.0R 224tr | +0.4R 7tr | few |
| xauusd_h4_donchian@v4 | 2025 55% | 6 of 11 | +36.6R 291tr | -0.2R 9tr | few |
| xauusd_h4_donchian@v5 | 2024 46% | 8 of 11 | +42.2R 301tr | +0.8R 9tr | few |
| xauusd_h4_donchian@v6 | 2025 53% | 4 of 10 | +39.1R 215tr | -0.2R 9tr | few |
| xauusd_h4_donchian@v7 | 2025 45% | 6 of 10 | +48.2R 160tr | -0.2R 9tr | few |
| xauusd_h4_donchian@v8 | 2025 41% | 7 of 10 | +62.7R 189tr | -2.8R 10tr | fail |
| xrp_d1_adx_directional@v1 | 2024 57% | 5 of 10 | +27.0R 59tr | not opened | - |
| xrp_d1_bb_breakout@v1 | 2024 51% | 6 of 10 | +34.5R 60tr | not opened | - |
| xrp_d1_bb_breakout_wide@v1 | 2024 48% | 7 of 10 | +49.3R 235tr | not opened | - |
