# GATE  2026-11-12 21:12 UTC
the checks a version passes before the demo trades it (research/gate.py; owner, 2026-10-26): **years** = the best year's share of the 10Y total and the positive years; **3x slip** = the 10Y at three times the model's slippage; **6 months** = the sealed holdout, opened once (pass: 10+ trades and R above 0; fail: its 90% interval wholly below 0; weak: at or below 0 but inside the noise); **6 months result** is that check alone, **the Lab does** is the whole rule (archive.judge: years, 3x slippage, 6 months, the periods).

| version | best year | positive years | 10Y at 3x slip | 6 months | 6 months result | the Lab does |
|---|---|---|---|---|---|---|
| adx_di_trend@v1 | - | 2 of 11 | - | -327.7R 2199tr | fail | - |
| adx_trend_initiation@v1 | - | 1 of 11 | - | -21.4R 357tr | weak | - |
| aroon_bb_dip_scalp@v1 | 2021 7441% | 6 of 10 | - | -7.3R 35tr | weak | - |
| aroon_crossover@v1 | - | 2 of 11 | - | -17.7R 569tr | weak | - |
| aroon_crossover_trend@v1 | - | 2 of 11 | - | -123.6R 1033tr | fail | - |
| aroon_levels_mr@v1 | - | 0 of 11 | - | -4.1R 913tr | weak | - |
| aroon_trend_h1@v1 | - | 3 of 11 | - | -11.5R 43tr | fail | - |
| asian_range_sweep_reversal_xauusd_m5@v1 | - | 0 of 11 | - | -27.2R 178tr | fail | - |
| atr_breakout_scalper@v1 | - | 0 of 11 | - | -33.7R 110tr | fail | - |
| band_ibs_daily_reversion@v1 | 2017 28% | 8 of 11 | +9.4R 289tr | +1.0R 7tr | few | keep: 3Y +0.063R/tr on 82, 10Y +10.8R (+0.04R/tr) on 289 |
| bb_rsi_mean_reversion_h4@v1 | 2023 543% | 6 of 11 | -6.6R 1302tr | not opened | - | - |
| bb_rsi_mean_reversion_h4@v2 | 2023 104% | 6 of 11 | +6.9R 1319tr | not opened | - | - |
| bb_rsi_reversal_long_eurusd_m5@v1 | - | 0 of 11 | - | -54.8R 319tr | fail | - |
| bb_rsi_reversal_short_eurusd_m5@v1 | - | 0 of 11 | - | -37.8R 303tr | fail | - |
| bb_squeeze_breakout_6m_low_f@v1 | - | 5 of 10 | - | -0.5R 23tr | weak | - |
| bbands_rsi_meanrev_eurusd_m5@v1 | - | 0 of 11 | - | -51.5R 288tr | fail | - |
| bearish_comeback_eth_m15@v1 | - | 0 of 10 | - | -143.4R 637tr | fail | - |
| bernstein_inside_day_breakout@v1 | - | 1 of 11 | - | +3.0R 32tr | pass | - |
| bernstein_sma18_reversal_m30@v1 | - | 4 of 11 | - | -7.3R 208tr | weak | - |
| bhatti_vwap_regime_xauusd@v1 | - | 1 of 11 | - | +31.0R 426tr | pass | - |
| bhatti_vwap_regime_xauusd_m15@v1 | - | 0 of 11 | - | +10.4R 443tr | pass | - |
| bollinger_adx_fade@v1 | - | 0 of 11 | - | -39.1R 685tr | fail | - |
| bollinger_state_breakout_4h@v1 | - | 5 of 10 | - | +0.1R 100tr | pass | - |
| breakout_follow_trend_xauusd@v1 | - | 0 of 11 | - | -28.6R 501tr | weak | - |
| brent_hour11_minus_hour17@v1 | - | 0 of 10 | - | -4.0R 262tr | weak | - |
| btc_h1_macd_d1_trend@v1 | - | 5 of 10 | - | +6.2R 61tr | pass | - |
| btc_large_move_reversal@v1 | - | 0 of 10 | - | -14.8R 392tr | weak | - |
| btc_monday_hour_drift@v1 | - | 2 of 10 | - | -10.6R 52tr | weak | - |
| btc_option_expiry_reversal@v1 | - | 0 of 10 | - | -23.2R 183tr | fail | - |
| btc_peak_hours_21utc@v1 | 2025 104% | 4 of 7 | - | -4.0R 74tr | weak | - |
| btc_turn_of_month@v1 | - | 4 of 10 | - | -0.4R 6tr | few | - |
| chop_macd_trend@v1 | - | 5 of 11 | - | -1.4R 173tr | weak | - |
| compression_expansion@v1 | - | 0 of 11 | - | -98.9R 1648tr | fail | - |
| concretum_donchian_trend@v1 | 2021 87% | 5 of 10 | +110.6R 41tr | not opened | - | - |
| cp1_candlestick_pattern_eurjpy_m1@v1 | - | 0 of 11 | - | -1936.4R 2249tr | fail | - |
| crude_oil_ma_reversion@v1 | - | 5 of 9 | - | -0.8R 8tr | few | inventor: 5Y +0.116R/tr on 70 works now, but 10Y -2.2R (-0.02R/tr) on 119: a new |
| crypto_donchian_trend@v1 | 2021 35% | 6 of 10 | +69.5R 119tr | +7.2R 8tr | few | keep: 5Y +0.741R/tr on 69, 10Y +73.7R (+0.62R/tr) on 119 |
| crypto_donchian_trend@v2 | 2021 32% | 6 of 10 | +63.5R 126tr | +5.0R 8tr | few | keep: 3Y +0.534R/tr on 50, 10Y +67.8R (+0.54R/tr) on 126 |
| crypto_donchian_trend@v3 | 2021 89% | 5 of 10 | - | +7.7R 10tr | pass | archive: 10Y: only 5 of 10 years positive (under 60%) |
| crypto_donchian_trend@v4 | 2021 40% | 7 of 10 | +50.0R 163tr | +7.9R 9tr | few | keep: 3Y +0.537R/tr on 57, 10Y +55.0R (+0.34R/tr) on 163 |
| crypto_tea_time_peak_long@v1 | - | 0 of 10 | - | -0.6R 368tr | weak | - |
| daily_gap_fade@v1 | - | 5 of 11 | - | -9.3R 77tr | fail | - |
| daily_gap_fade_us500@v1 | 2022 65% | 5 of 10 | - | -0.5R 3tr | few | - |
| eight_am_hour_reversion@v1 | 2022 83% | 5 of 9 | - | -17.8R 116tr | weak | - |
| elder_ray_bull_bear_power@v1 | - | 4 of 11 | - | -5.2R 57tr | weak | - |
| elder_ray_power@v1 | - | 2 of 11 | - | +5.8R 820tr | pass | - |
| ema9_21_rsi_session_scalp@v1 | - | 0 of 11 | - | -9.7R 184tr | weak | - |
| envelope_reversion_index@v1 | 2021 63% | 6 of 10 | +8.8R 342tr | not opened | - | - |
| eod_reversal_last_half_hour@v1 | - | 0 of 11 | - | -4.5R 254tr | weak | - |
| eth_ema_pullback_reclaim@v1 | - | 0 of 10 | - | -72.7R 362tr | fail | - |
| eu_close_selloff_continuation_f@v1 | 2018 42% | 7 of 11 | +52.3R 313tr | +0.2R 11tr | pass | keep: 3Y +0.169R/tr on 85, 10Y +64.5R (+0.21R/tr) on 313 |
| eu_close_selloff_continuation_f@v2 | 2018 47% | 7 of 11 | +12.1R 881tr | -11.9R 37tr | weak | archive: 10Y at 3x slippage +12.1R (+0.014R/tr) on 881: under the +0.03R a trad |
| eu_close_selloff_continuation_f@v3 | 2018 40% | 7 of 11 | +51.8R 334tr | +2.2R 12tr | pass | keep: 3Y +0.190R/tr on 87, 10Y +64.5R (+0.19R/tr) on 334 |
| eu_close_selloff_continuation_f@v4 | 2018 47% | 5 of 11 | +59.8R 575tr | +5.4R 21tr | pass | archive: 10Y: only 5 of 11 years positive (under 60%) |
| eu_close_selloff_continuation_f@v5 | 2018 36% | 7 of 11 | +49.1R 237tr | +1.6R 9tr | few | keep: 3Y +0.248R/tr on 62, 10Y +59.3R (+0.25R/tr) on 237 |
| eu_close_selloff_continuation_f@v6 | 2018 41% | 6 of 11 | +48.8R 438tr | +6.7R 19tr | pass | keep: 3Y +0.103R/tr on 108, 10Y +67.9R (+0.15R/tr) on 438 |
| eurjpy_donchian_breakout_f@v1 | - | 5 of 11 | - | -11.9R 66tr | weak | - |
| european_open_index_long@v1 | - | 0 of 11 | - | -11.2R 129tr | fail | - |
| eurusd_bb_rsi_mr_m5@v1 | - | 2 of 11 | - | +5.5R 79tr | pass | - |
| eurusd_bizday_cycle@v1 | - | 2 of 11 | - | -13.5R 262tr | weak | - |
| eurusd_h1_bb_band_fade@v1 | - | 1 of 11 | - | -5.3R 172tr | weak | - |
| fibo_correction@v1 | - | 3 of 11 | - | -14.8R 207tr | weak | - |
| first_15m_candle_direction@v1 | - | 6 of 11 | - | -6.0R 262tr | weak | inventor: 3Y +0.029R/tr on 1543 works now, but 10Y -79.8R (-0.02R/tr) on 5130: a |
| first_hour_range_continuation@v1 | 2017 46% | 7 of 11 | +46.1R 100tr | -1.0R 1tr | few | keep: 10Y +0.606R/tr on 100, 10Y +60.6R (+0.61R/tr) on 100 |
| ftse_event_day_auction_short@v1 | 2018 45% | 8 of 11 | +13.4R 78tr | +0.1R 3tr | few | keep: 10Y +0.283R/tr on 78, 10Y +22.1R (+0.28R/tr) on 78 |
| fusion_sniper_momentum@v1 | - | 2 of 11 | - | +19.6R 145tr | pass | - |
| fx_fix_pre_ecb_short@v1 | - | 3 of 11 | - | -83.3R 262tr | fail | - |
| fx_invoice_effect_eu@v1 | - | 5 of 11 | - | +7.2R 131tr | pass | - |
| fx_invoice_effect_us@v1 | - | 1 of 11 | - | -25.4R 131tr | fail | - |
| gap_and_go_us_index@v1 | - | 2 of 11 | - | -3.8R 46tr | weak | - |
| gap_down_continuation_ny_open@v1 | - | 2 of 11 | - | -21.3R 74tr | weak | inventor: 3Y +0.057R/tr on 371 works now, but 10Y -149.8R (-0.12R/tr) on 1293: a |
| gbpjpy_monday_seasonal_long@v1 | 2023 129% | 7 of 11 | - | -0.5R 26tr | weak | - |
| ger40_four_ema_long@v1 | 2025 94% | 7 of 11 | -0.0R 2910tr | not opened | - | - |
| ger40_four_ema_long@v2 | 2025 84% | 7 of 11 | +7.6R 2910tr | not opened | - | - |
| ger40_h1_dual_ma_long_trend@v1 | 2020 24% | 8 of 11 | +69.9R 950tr | -9.2R 43tr | weak | keep: 3Y +0.256R/tr on 283, 10Y +102.2R (+0.11R/tr) on 950 |
| ger40_h1_dual_ma_long_trend@v2 | 2025 31% | 9 of 11 | +40.8R 950tr | -8.1R 43tr | weak | keep: 3Y +0.248R/tr on 283, 10Y +76.6R (+0.08R/tr) on 950 |
| ger40_h1_dual_ma_long_trend@v3 | 2020 35% | 8 of 11 | +47.8R 950tr | -8.4R 43tr | weak | keep: 3Y +0.173R/tr on 283, 10Y +80.6R (+0.08R/tr) on 950 |
| ger40_h1_dual_ma_long_trend@v4 | 2025 31% | 7 of 11 | +25.0R 577tr | -8.2R 28tr | weak | keep: 3Y +0.186R/tr on 173, 10Y +44.4R (+0.08R/tr) on 577 |
| ger40_h1_dual_ma_long_trend@v5 | 2024 28% | 8 of 11 | +66.7R 790tr | -7.6R 43tr | weak | keep: 3Y +0.317R/tr on 241, 10Y +92.6R (+0.12R/tr) on 790 |
| ger40_h1_dual_ma_long_trend@v6 | 2025 28% | 8 of 11 | +85.9R 950tr | -14.0R 43tr | weak | keep: 3Y +0.312R/tr on 283, 10Y +119.5R (+0.13R/tr) on 950 |
| ger40_h1_dual_ma_long_trend@v7 | 2025 37% | 7 of 10 | +69.2R 642tr | -14.0R 43tr | weak | keep: 3Y +0.312R/tr on 283, 10Y +92.1R (+0.14R/tr) on 642 |
| ger40_late_lunch_long@v1 | 2025 61% | 9 of 11 | +4.8R 808tr | not opened | - | - |
| gold_btc_dual_mom@v1 | 2025 66% | 8 of 10 | +13.7R 409tr | not opened | - | - |
| gold_friday_calendar_long@v1 | 2017 28% | 9 of 11 | +24.0R 507tr | +0.1R 26tr | pass | keep: 3Y +0.085R/tr on 151, 10Y +29.5R (+0.06R/tr) on 507 |
| gold_friday_calendar_long@v2 | 2024 47% | 7 of 10 | +11.7R 234tr | -0.9R 20tr | weak | keep: 3Y +0.097R/tr on 130, 10Y +13.6R (+0.06R/tr) on 234 |
| gold_friday_calendar_long@v3 | 2017 32% | 9 of 11 | +26.8R 358tr | -0.7R 22tr | weak | keep: 3Y +0.160R/tr on 108, 10Y +31.0R (+0.09R/tr) on 358 |
| gold_friday_calendar_long@v4 | - | 6 of 11 | - | -5.8R 58tr | weak | - |
| gold_h1_bb_newhigh_breakout@v1 | 2025 471% | 5 of 11 | - | -0.4R 19tr | weak | - |
| gold_h4_donchian_2r@v1 | 2025 70% | 8 of 11 | +21.9R 405tr | not opened | - | - |
| gold_london_range_breakout_xauusd@v1 | - | 5 of 11 | - | -3.5R 7tr | few | inventor: 3Y +0.074R/tr on 61 works now, but 10Y -5.2R (-0.03R/tr) on 158: a new |
| gold_monday_short@v1 | - | 5 of 11 | - | +7.7R 26tr | pass | - |
| gold_morning_short_sma@v1 | - | 5 of 11 | - | -10.1R 78tr | fail | - |
| gold_offcalendar_shock_absorption@v1 | - | - | - | +0.0R 0tr | few | wait: its periods are not finished |
| gold_overnight_ny_momentum@v1 | - | 2 of 11 | - | -57.3R 105tr | weak | - |
| gold_overnight_to_ny_momentum@v1 | - | 1 of 11 | - | -32.3R 26tr | weak | - |
| gold_overnight_z_us_session@v1 | - | 0 of 11 | - | -1.6R 48tr | weak | - |
| gold_propfirm_nyam_trend@v1 | - | 4 of 11 | - | -1.3R 3tr | few | - |
| gold_propfirm_pm_mr@v1 | - | 2 of 11 | - | -2.8R 31tr | weak | inventor: 3Y +0.034R/tr on 203 works now, but 10Y -87.5R (-0.13R/tr) on 667: a n |
| gold_propfirm_session_mr@v1 | - | 2 of 11 | - | +2.3R 33tr | pass | - |
| gold_propfirm_session_regime@v1 | - | 1 of 11 | - | +13.0R 88tr | pass | - |
| gold_seasonal_donchian@v1 | 2025 149% | 5 of 11 | - | +3.2R 7tr | few | - |
| gold_session_momentum@v1 | - | 1 of 11 | - | -17.5R 132tr | fail | - |
| gold_turn_of_month@v1 | 2025 37% | 8 of 11 | +19.1R 150tr | -0.7R 9tr | few | keep: 5Y +0.200R/tr on 75, 10Y +21.3R (+0.14R/tr) on 150 |
| gold_zone_rejection@v1 | - | 2 of 11 | - | +13.6R 352tr | pass | - |
| golden_master@v1 | 2024 105% | 6 of 11 | +7.7R 429tr | -8.5R 19tr | weak | archive: 10Y: 2024 is 105% of the total and the other years earn -0.003R/tr (th |
| golden_master@v10 | 2024 64% | 7 of 10 | +35.0R 311tr | -5.0R 12tr | weak | keep: 3Y +0.429R/tr on 141, 10Y +55.4R (+0.18R/tr) on 311 |
| golden_master@v2 | 2024 63% | 6 of 11 | +21.7R 369tr | -0.3R 7tr | few | keep: 3Y +0.274R/tr on 133, 10Y +38.1R (+0.10R/tr) on 369 |
| golden_master@v3 | - | 6 of 11 | - | +1.7R 12tr | pass | inventor: 3Y +0.239R/tr on 85 works now, but 10Y -1.8R (-0.01R/tr) on 286: a new |
| golden_master@v4 | 2024 112% | 7 of 11 | +5.1R 436tr | -6.2R 19tr | weak | archive: 10Y: 2024 is 112% of the total and the other years earn -0.007R/tr (th |
| golden_master@v5 | 2024 248% | 5 of 11 | -10.8R 437tr | -4.5R 19tr | weak | archive: 10Y: only 5 of 11 years positive (under 60%) |
| golden_master@v6 | - | 5 of 11 | - | -6.2R 19tr | weak | inventor: 3Y +0.372R/tr on 87 works now, but 10Y -1.2R (-0.00R/tr) on 303: a new |
| golden_master@v7 | 2024 80% | 6 of 11 | +17.4R 435tr | -4.2R 19tr | weak | archive: 10Y: 2024 is 80% of the total and the other years earn +0.020R/tr (the |
| golden_master@v8 | 2024 73% | 7 of 11 | +35.0R 431tr | -4.8R 19tr | weak | keep: 3Y +0.432R/tr on 138, 10Y +58.7R (+0.14R/tr) on 430 |
| golden_master@v9 | - | 5 of 11 | - | -3.3R 24tr | weak | inventor: 3Y +0.055R/tr on 152 works now, but 10Y -14.8R (-0.03R/tr) on 471: a n |
| h4_zone_rejection_gold@v1 | - | 3 of 11 | - | +3.0R 5tr | few | - |
| h_asia_expansion_reversal@v1 | - | 0 of 11 | - | -365.2R 842tr | fail | - |
| h_bhatti_vwap_regime_xauusd_m15@v1 | - | 1 of 11 | - | +33.4R 394tr | pass | - |
| h_gold_offcalendar_shock_absorption@v1 | - | 3 of 11 | - | -3.2R 3tr | few | - |
| h_ichimoku_tk_cloud@v1 | 2020 66% | 7 of 11 | -93.6R 7282tr | not opened | - | - |
| h_intraday_overextension_fade@v1 | - | 5 of 10 | - | -0.4R 9tr | few | - |
| h_macd_4h_rhythm@v1 | 2022 56% | 7 of 11 | - | -20.0R 66tr | fail | - |
| h_opex_week_long@v1 | - | - | - | +0.0R 0tr | few | wait: its periods are not finished |
| h_td_sequential_reversal@v1 | - | 0 of 11 | - | -85.2R 746tr | fail | - |
| h_td_sequential_setup@v1 | - | 3 of 11 | - | -44.2R 689tr | fail | - |
| h_turnaround_tuesday@v1 | 2022 35% | 8 of 11 | +18.1R 350tr | +0.1R 21tr | pass | keep: 3Y +0.066R/tr on 85, 10Y +23.1R (+0.07R/tr) on 350 |
| h_usdjpy_london_open_momentum@v1 | - | 4 of 11 | - | -41.9R 393tr | weak | - |
| h_usdjpy_london_open_momentum_2@v1 | 2025 95203% | 5 of 11 | - | -18.6R 128tr | weak | - |
| ichimoku_gold_breakout@v1 | 2025 126% | 6 of 11 | +1.0R 1050tr | not opened | - | - |
| index_orb@v1 | 2018 27% | 9 of 11 | - | +0.3R 93tr | pass | wait: its periods are not finished |
| index_orb@v2 | 2018 26% | 9 of 11 | +108.6R 1676tr | +0.3R 93tr | pass | wait: its periods are not finished |
| index_orb@v3 | 2018 29% | 9 of 11 | +93.0R 1675tr | -1.5R 93tr | weak | keep: 3Y +0.131R/tr on 508, 10Y +238.1R (+0.14R/tr) on 1675 |
| index_orb@v4 | 2018 27% | 9 of 11 | +87.6R 1676tr | +0.9R 93tr | pass | keep: 3Y +0.112R/tr on 508, 10Y +256.6R (+0.15R/tr) on 1676 |
| index_orb@v5 | 2018 30% | 9 of 10 | +154.9R 1116tr | +0.3R 93tr | pass | keep: 3Y +0.155R/tr on 428, 10Y +247.6R (+0.22R/tr) on 1116 |
| index_orb@v6 | 2018 27% | 9 of 10 | +171.2R 706tr | -1.5R 52tr | weak | keep: 3Y +0.349R/tr on 257, 10Y +229.2R (+0.32R/tr) on 706 |
| index_orb@v7 | 2024 25% | 9 of 10 | +172.6R 464tr | +2.6R 26tr | pass | keep: 3Y +0.686R/tr on 160, 10Y +212.7R (+0.46R/tr) on 464 |
| index_overnight_tuesday_nas100@v1 | 2020 32% | 9 of 11 | - | +0.4R 26tr | pass | - |
| inrange_open_prior_close_long@v1 | - | 2 of 11 | - | +6.4R 79tr | pass | - |
| inrange_open_prior_close_short@v1 | - | - | - | -18.4R 107tr | fail | - |
| intraday_overextension@v1 | - | 3 of 10 | - | +1.2R 7tr | few | - |
| intraday_overextension_fade@v1 | - | 4 of 10 | - | +1.1R 9tr | few | - |
| intraday_prior_day_level_breakout@v1 | - | 0 of 11 | - | -43.6R 448tr | fail | - |
| jp225_msci_review_close_short@v1 | - | 2 of 11 | - | -2.1R 2tr | few | inventor: 10Y done with 39 trades: too few to ever conclude (more symbols?) |
| jp225_pre_holiday_long@v1 | - | - | - | -1.3R 4tr | few | - |
| jp225_spx_prevday_first30_reversal@v1 | - | 1 of 11 | - | +29.9R 67tr | pass | - |
| jp225_spx_prevday_last30_momentum@v1 | - | 0 of 11 | - | -16.0R 65tr | fail | - |
| jpn225_quiet_drift@v1 | - | 2 of 11 | - | -1.3R 4tr | few | - |
| jpn225_quiet_drift_long@v1 | - | 2 of 11 | - | -1.3R 4tr | few | - |
| kairos_bb_mr_long_m5@v1 | - | 0 of 11 | - | -31.8R 186tr | fail | - |
| kairos_bb_mr_short_m5@v1 | - | 1 of 11 | - | +0.6R 158tr | pass | - |
| kama_cross_trend@v1 | - | 1 of 11 | - | -2.3R 522tr | weak | - |
| kama_er_sma_trend@v1 | - | 4 of 11 | - | -1.8R 30tr | weak | - |
| kama_er_trend@v1 | - | - | - | -290.6R 2259tr | fail | - |
| keltner_breakout@v1 | 2020 49% | 8 of 11 | - | +44.3R 244tr | pass | archive: 10Y: 2020 is 49% of the total and the other years earn +0.014R/tr (the |
| keltner_breakout@v10 | 2024 31% | 7 of 10 | +68.8R 3139tr | +18.8R 171tr | pass | keep: 3Y +0.181R/tr on 1129, 10Y +232.9R (+0.07R/tr) on 3139 |
| keltner_breakout@v11 | 2024 27% | 8 of 10 | +191.9R 1145tr | +3.8R 72tr | pass | keep: 5Y +0.276R/tr on 617, 10Y +248.0R (+0.22R/tr) on 1145 |
| keltner_breakout@v12 | 2024 26% | 7 of 10 | +177.4R 1620tr | +2.9R 93tr | pass | keep: 3Y +0.277R/tr on 711, 10Y +252.5R (+0.16R/tr) on 1620 |
| keltner_breakout@v13 | 2024 28% | 8 of 10 | - | +25.4R 79tr | pass | keep: 3Y +0.225R/tr on 837, 10Y +319.0R (+0.19R/tr) on 1721 |
| keltner_breakout@v14 | 2024 27% | 8 of 10 | +249.0R 1695tr | +24.0R 79tr | pass | keep: 3Y +0.233R/tr on 824, 10Y +328.5R (+0.19R/tr) on 1695 |
| keltner_breakout@v2 | 2020 55% | 6 of 11 | -32.0R 2927tr | +40.6R 139tr | pass | archive: 10Y: 2020 is 55% of the total and the other years earn +0.010R/tr (the |
| keltner_breakout@v3 | 2020 39% | 7 of 11 | -25.6R 5209tr | +79.2R 258tr | pass | archive: 10Y at 3x slippage -25.6R: the edge is eaten by costs |
| keltner_breakout@v4 | 2020 37% | 7 of 11 | -15.1R 5221tr | +75.2R 258tr | pass | archive: 10Y at 3x slippage -15.1R: the edge is eaten by costs |
| keltner_breakout@v5 | 2023 42% | 7 of 11 | -81.8R 5664tr | +88.2R 286tr | pass | archive: 10Y at 3x slippage -81.8R: the edge is eaten by costs |
| keltner_breakout@v6 | 2023 39% | 7 of 11 | +56.5R 3454tr | +49.3R 179tr | pass | keep: 3Y +0.141R/tr on 1180, 10Y +251.0R (+0.07R/tr) on 3454 |
| keltner_breakout@v7 | 2023 86% | 5 of 11 | -268.5R 6809tr | +42.5R 351tr | pass | archive: 10Y: only 5 of 11 years positive (under 60%) |
| keltner_breakout@v8 | 2023 39% | 7 of 11 | +56.5R 3454tr | not opened | - | - |
| keltner_breakout@v9 | 2024 29% | 7 of 10 | +166.4R 2205tr | +13.1R 139tr | pass | keep: 3Y +0.205R/tr on 981, 10Y +268.7R (+0.12R/tr) on 2205 |
| keltner_d1_trend@v1 | 2024 47% | 6 of 11 | +38.1R 377tr | +2.6R 20tr | pass | keep: 3Y +0.295R/tr on 131, 10Y +43.4R (+0.12R/tr) on 377 |
| keltner_d1_trend@v2 | 2024 43% | 7 of 11 | +56.3R 539tr | +3.9R 27tr | pass | keep: 3Y +0.309R/tr on 184, 10Y +65.5R (+0.12R/tr) on 539 |
| keltner_d1_trend@v3 | 2024 45% | 7 of 10 | +36.6R 288tr | -0.5R 14tr | weak | keep: 3Y +0.341R/tr on 115, 10Y +40.1R (+0.14R/tr) on 288 |
| keltner_d1_trend@v4 | 2024 74% | 5 of 10 | +16.1R 400tr | +0.2R 18tr | pass | archive: 10Y: only 5 of 10 years positive (under 60%) |
| keltner_d1_trend@v5 | 2021 34% | 7 of 10 | +52.6R 299tr | +4.3R 14tr | pass | keep: 3Y +0.312R/tr on 141, 10Y +56.7R (+0.19R/tr) on 299 |
| keltner_d1_trend@v6 | 2024 54% | 7 of 11 | +33.3R 375tr | +5.0R 18tr | pass | keep: 3Y +0.253R/tr on 129, 10Y +36.9R (+0.10R/tr) on 375 |
| keltner_d1_trend@v7 | 2024 38% | 7 of 11 | +135.9R 602tr | +13.2R 29tr | pass | keep: 3Y +0.586R/tr on 207, 10Y +156.0R (+0.26R/tr) on 602 |
| keltner_d1_trend@v8 | 2024 36% | 8 of 11 | +187.0R 651tr | -1.3R 31tr | weak | keep: 3Y +0.811R/tr on 217, 10Y +214.2R (+0.33R/tr) on 651 |
| keltner_ema_scalper@v1 | - | 0 of 11 | - | -27.7R 589tr | weak | - |
| keltner_mean_reversion@v1 | - | 0 of 10 | - | -330.0R 714tr | fail | - |
| large_candle_body_continuation@v1 | - | 2 of 8 | - | -7376.6R 16332tr | fail | - |
| larry_oops_gap_reversal@v1 | - | 2 of 11 | - | -0.4R 46tr | weak | - |
| liquidity_sweep_meanrev_xauusd@v1 | - | 0 of 11 | - | -46.9R 150tr | fail | - |
| london_gold_asian_range_breakout@v1 | - | 3 of 11 | - | +27.8R 100tr | pass | - |
| macd_4h_rhythm@v1 | 2025 60% | 7 of 11 | - | -9.2R 38tr | weak | - |
| macd_zero_cross@v1 | - | 4 of 11 | - | -7.3R 493tr | weak | - |
| magic_hours_mean_reversion@v1 | - | 0 of 11 | - | -64.8R 602tr | fail | - |
| manipulation_candle_trap@v1 | - | 0 of 11 | - | -65.4R 1323tr | fail | - |
| midnight_open_retrace_us@v1 | - | 1 of 11 | - | -12.0R 54tr | weak | - |
| midweek_nas100_overnight_drift@v1 | 2020 32% | 9 of 11 | - | +0.4R 26tr | pass | - |
| momentum_breakout_vol_expansion@v1 | - | 1 of 11 | - | +122.6R 500tr | pass | - |
| monday_antiusd_drift_fx@v1 | - | 5 of 11 | - | -5.4R 25tr | fail | - |
| mtf_confluence_trend@v1 | 2026 321% | 5 of 11 | - | -0.6R 16tr | weak | - |
| narrow_body_candle_breakout@v1 | - | 0 of 11 | - | -164.3R 1507tr | fail | - |
| nas100_floor_pivot_bounce@v1 | - | 3 of 11 | - | -83.2R 406tr | fail | - |
| nas100_friday_orb_followthrough@v1 | 2025 117% | 5 of 11 | - | -17.0R 21tr | weak | - |
| nas100_ib_retest_fade@v1 | - | 3 of 11 | - | +1.4R 21tr | pass | - |
| nas100_london_breakout_ny@v1 | - | 3 of 11 | - | -54.9R 262tr | fail | - |
| nas100_macd_session@v1 | - | 4 of 11 | - | -13.3R 57tr | fail | - |
| nas100_macd_session@v2 | 2024 75% | 8 of 10 | - | -1.5R 37tr | weak | - |
| nas100_macd_session@v3 | 2024 44% | 7 of 10 | +23.5R 337tr | -4.5R 26tr | weak | - |
| nas100_macd_session@v4 | 2024 39% | 8 of 10 | - | -1.5R 37tr | weak | - |
| nas100_midnight_open_retrace@v1 | - | - | - | -47.6R 262tr | fail | - |
| nas100_tiny_gap_fade@v1 | - | 3 of 11 | - | -0.7R 30tr | weak | - |
| nas100_vxn_band_reversion@v1 | - | 1 of 6 | - | +0.0R 0tr | few | - |
| nas100_witching_day_short@v1 | 2018 60% | 7 of 11 | - | -0.1R 2tr | few | inventor: 10Y done with 40 trades: too few to ever conclude (more symbols?) |
| nextday_intraday_asymmetry@v1 | - | 4 of 11 | - | -13.6R 262tr | fail | - |
| ng_eia_announcement_short@v1 | - | 0 of 10 | - | -20.8R 52tr | fail | - |
| ng_short_rsi_mr@v1 | - | 3 of 10 | - | +0.4R 4tr | few | - |
| nikkei_quiet_volume_long@v1 | - | 2 of 11 | - | -1.3R 4tr | few | - |
| noise_area_breakout_long_nas100@v1 | - | - | - | -7.3R 145tr | weak | - |
| noise_area_breakout_short_nas100@v1 | - | 3 of 11 | - | -64.4R 144tr | fail | - |
| nr7_range_contraction_breakout@v1 | - | 2 of 11 | - | -22.4R 415tr | weak | - |
| oil_first30_last30@v1 | - | 0 of 10 | - | +2.6R 131tr | pass | - |
| oil_first_half_hour_momentum@v1 | - | 0 of 10 | - | -25.9R 131tr | weak | - |
| oil_intraday_momentum@v1 | - | 0 of 10 | - | -8.3R 127tr | fail | - |
| oil_thursday_drift@v1 | - | 4 of 10 | - | +1.6R 26tr | pass | - |
| open_drive_displacement@v1 | - | 1 of 11 | - | -13.0R 388tr | weak | - |
| opening_closing_time_v2_gold@v1 | - | 3 of 11 | - | -23.7R 131tr | fail | - |
| opentime_gold_nightly_short@v1 | - | 1 of 11 | - | +2.4R 127tr | pass | - |
| opex_third_friday_overnight_long@v1 | - | 3 of 11 | - | -7.1R 12tr | weak | - |
| opex_third_friday_reversal@v1 | 2025 85% | 5 of 11 | - | +41.1R 12tr | pass | - |
| opex_week_drift@v1 | - | - | - | +0.0R 0tr | few | wait: its periods are not finished |
| opex_week_mon_fri_long@v1 | 2019 408% | 4 of 11 | - | -13.4R 18tr | fail | - |
| option_expiry_week_long@v1 | - | 3 of 11 | - | -12.2R 12tr | fail | - |
| overnight_dip_buy_nas100@v1 | - | 1 of 11 | - | -1.4R 38tr | weak | - |
| overnight_gap_first30_fade@v1 | - | 1 of 11 | - | -58.5R 262tr | fail | - |
| overnight_gap_reversal@v1 | - | 4 of 11 | - | -50.4R 255tr | fail | - |
| overnight_index_drift_long@v1 | - | 1 of 11 | - | -1.4R 254tr | fail | - |
| overnight_intraday_reversal@v1 | 2024 128% | 6 of 11 | - | -30.9R 104tr | weak | - |
| overnight_nasdaq_3down@v1 | - | - | - | +0.0R 0tr | few | wait: its periods are not finished |
| pattern_rotation_vol_filter@v1 | - | 0 of 11 | - | -13.2R 300tr | weak | - |
| pdh_failed_breakout_short@v1 | - | 4 of 11 | - | +12.5R 102tr | pass | - |
| premarket_move_fade_us_index@v1 | - | 5 of 11 | - | +2.3R 34tr | pass | inventor: 3Y +0.048R/tr on 176 works now, but 10Y -1.7R (-0.00R/tr) on 576: a ne |
| prev_close_range_breakout@v1 | - | 3 of 11 | - | +40.2R 599tr | pass | - |
| prior_day_breakout_long_gold@v1 | 2025 635% | 6 of 11 | - | -2.3R 43tr | weak | - |
| pullback_reversion_ma@v1 | - | 4 of 11 | - | -4.5R 188tr | weak | - |
| range_midpoint_reversion@v1 | - | 0 of 11 | - | -32.8R 1673tr | weak | - |
| rsi14_200ema_xauusd_m5@v1 | - | 0 of 11 | - | -117.5R 148tr | fail | - |
| rsi2_us_index_dip@v1 | 2024 18124% | 6 of 10 | - | +0.2R 17tr | pass | - |
| rsi_breakout_above_70@v1 | - | 6 of 11 | - | -2.9R 163tr | weak | inventor: 3Y +0.041R/tr on 1148 works now, but 10Y -55.3R (-0.01R/tr) on 3774: a |
| schaff_tc_cycle@v1 | - | 1 of 11 | - | -466.0R 4345tr | fail | - |
| silver_lead_gold_h1@v1 | - | 2 of 11 | - | -7.8R 343tr | weak | - |
| sma200_pullback_xauusd_m15@v1 | - | 1 of 11 | - | -29.4R 379tr | fail | - |
| stagge_dax_turnaround@v1 | 2020 24% | 10 of 11 | +21.4R 182tr | +1.0R 8tr | few | keep: 5Y +0.146R/tr on 89, 10Y +23.7R (+0.13R/tr) on 182 |
| stoch_daily_breakout_xauusd_h1@v1 | 2025 162% | 7 of 11 | +4.5R 659tr | not opened | - | - |
| stoch_pullback_continuation_xauusd_m15_long@v1 | - | 2 of 11 | - | +11.5R 81tr | pass | - |
| stoch_pullback_continuation_xauusd_m15_short@v1 | - | 0 of 11 | - | -3.2R 96tr | weak | - |
| stoch_pullback_xauusd@v1 | - | 1 of 11 | - | +8.1R 63tr | pass | - |
| structure_break_continuation@v1 | - | 1 of 10 | - | -36.6R 314tr | fail | - |
| supertrend_ema200_trend@v1 | 2020 34% | 7 of 11 | - | +7.7R 116tr | pass | wait: its periods are not finished |
| supertrend_ema200_trend@v10 | 2023 27% | 8 of 11 | +172.4R 1635tr | +8.7R 113tr | pass | keep: 3Y +0.256R/tr on 579, 10Y +224.1R (+0.14R/tr) on 1635 |
| supertrend_ema200_trend@v11 | 2023 34% | 9 of 11 | +114.8R 707tr | +12.3R 52tr | pass | keep: 3Y +0.317R/tr on 247, 10Y +143.6R (+0.20R/tr) on 707 |
| supertrend_ema200_trend@v12 | 2020 26% | 8 of 10 | +170.6R 1114tr | +8.1R 57tr | pass | keep: 3Y +0.247R/tr on 468, 10Y +202.4R (+0.18R/tr) on 1114 |
| supertrend_ema200_trend@v13 | 2020 24% | 8 of 10 | +195.1R 815tr | +9.1R 56tr | pass | keep: 3Y +0.298R/tr on 436, 10Y +220.5R (+0.27R/tr) on 815 |
| supertrend_ema200_trend@v14 | 2025 25% | 9 of 10 | +170.6R 717tr | +14.4R 44tr | pass | keep: 3Y +0.295R/tr on 398, 10Y +191.2R (+0.27R/tr) on 717 |
| supertrend_ema200_trend@v15 | 2023 24% | 7 of 10 | +181.7R 440tr | +8.2R 32tr | pass | keep: 3Y +0.513R/tr on 231, 10Y +199.3R (+0.45R/tr) on 440 |
| supertrend_ema200_trend@v2 | 2017 19% | 8 of 11 | +70.4R 1312tr | +12.2R 89tr | pass | wait: its periods are not finished |
| supertrend_ema200_trend@v3 | 2023 37% | 7 of 11 | +0.0R 0tr | +10.5R 57tr | pass | wait: its periods are not finished |
| supertrend_ema200_trend@v4 | 2017 18% | 10 of 11 | +177.1R 1312tr | +26.1R 89tr | pass | keep: 3Y +0.210R/tr on 471, 10Y +223.3R (+0.17R/tr) on 1312 |
| supertrend_ema200_trend@v5 | 2020 20% | 10 of 11 | +118.0R 845tr | +32.7R 58tr | pass | keep: 3Y +0.197R/tr on 274, 10Y +148.9R (+0.18R/tr) on 845 |
| supertrend_ema200_trend@v6 | 2025 21% | 10 of 11 | +149.6R 1033tr | +12.2R 69tr | pass | keep: 3Y +0.264R/tr on 368, 10Y +187.0R (+0.18R/tr) on 1033 |
| supertrend_ema200_trend@v7 | 2017 18% | 10 of 11 | +178.6R 1312tr | +26.1R 89tr | pass | keep: 3Y +0.211R/tr on 471, 10Y +224.7R (+0.17R/tr) on 1312 |
| supertrend_ema200_trend@v8 | 2023 22% | 10 of 11 | +181.3R 1312tr | +32.6R 89tr | pass | keep: 3Y +0.242R/tr on 471, 10Y +238.8R (+0.18R/tr) on 1312 |
| supertrend_ema200_trend@v9 | 2023 22% | 11 of 11 | +170.5R 2135tr | +31.7R 135tr | pass | keep: 3Y +0.174R/tr on 765, 10Y +234.9R (+0.11R/tr) on 2135 |
| td_sequential_reversal@v1 | - | 6 of 11 | - | -17.4R 263tr | weak | - |
| tokyo_fix_gotobi@v1 | 2025 43% | 7 of 11 | +42.5R 1629tr | +9.6R 81tr | pass | keep: 3Y +0.179R/tr on 492, 10Y +126.4R (+0.08R/tr) on 1629 |
| tokyo_fix_gotobi@v2 | 2016 53% | 7 of 11 | +164.9R 2139tr | +7.5R 108tr | pass | keep: 3Y +0.132R/tr on 639, 10Y +293.9R (+0.14R/tr) on 2139 |
| tokyo_fix_gotobi@v3 | 2025 45% | 7 of 11 | +45.0R 1755tr | +8.8R 84tr | pass | keep: 3Y +0.177R/tr on 531, 10Y +135.3R (+0.08R/tr) on 1755 |
| tokyo_fix_gotobi@v4 | 2025 48% | 6 of 11 | +22.2R 1629tr | +10.5R 81tr | pass | archive: 10Y at 3x slippage +22.2R (+0.014R/tr) on 1629: under the +0.03R a tra |
| tokyo_fix_gotobi@v5 | 2025 38% | 8 of 11 | +40.5R 1629tr | +6.7R 81tr | pass | keep: 3Y +0.130R/tr on 492, 10Y +95.4R (+0.06R/tr) on 1629 |
| tokyo_fix_gotobi_fade@v1 | 2025 37% | 8 of 11 | +128.0R 2340tr | +11.0R 112tr | pass | keep: 3Y +0.177R/tr on 708, 10Y +213.8R (+0.09R/tr) on 2340 |
| tokyo_range_fade_long@v1 | - | - | - | -77.0R 158tr | fail | - |
| tokyo_range_fade_short@v1 | - | 0 of 10 | - | -78.8R 182tr | fail | - |
| trend_filter_200dma_h4@v1 | 2019 812% | 3 of 7 | - | +0.5R 1tr | few | inventor: 10Y done with 48 trades: too few to ever conclude (more symbols?) |
| trend_safety_switch@v1 | - | 4 of 11 | - | -0.8R 4tr | few | - |
| tsmom_blend_gold_h4@v1 | 2025 57% | 7 of 11 | - | -0.6R 8tr | few | - |
| turnaround_tuesday_atr_filter@v1 | 2020 64% | 7 of 11 | - | +1.9R 8tr | few | - |
| turnaround_tuesday_us500@v1 | - | - | - | +0.0R 0tr | few | wait: its periods are not finished |
| us500_overnight_gap_fade@v1 | - | 1 of 11 | - | -119.1R 256tr | fail | - |
| us_index_930_color_continuation_breakout@v1 | - | 5 of 11 | - | -3.0R 46tr | weak | - |
| us_index_overnight_gap_reversal@v1 | - | 1 of 11 | - | -58.5R 262tr | fail | - |
| us_index_post_holiday_long@v1 | - | 0 of 11 | - | +3.9R 8tr | few | - |
| us_index_preopen_high_opening_drive@v1 | 2024 31% | 8 of 11 | +39.1R 1032tr | +1.4R 49tr | pass | keep: 3Y +0.218R/tr on 281, 10Y +77.5R (+0.08R/tr) on 1032 |
| usdjpy_h1_donchian_engine@v1 | 2022 34% | 8 of 11 | +169.1R 638tr | -11.0R 48tr | weak | keep: 3Y +0.310R/tr on 197, 10Y +187.9R (+0.29R/tr) on 638 |
| usdjpy_spx_selloff_rebound@v1 | 2024 38% | 8 of 11 | +31.2R 593tr | -7.1R 31tr | weak | keep: 3Y +0.125R/tr on 179, 10Y +42.8R (+0.07R/tr) on 593 |
| volatility_regime_momentum@v1 | 2025 226% | 6 of 10 | +1.8R 689tr | not opened | - | - |
| vortex_emergence_chop@v1 | - | 2 of 11 | - | -13.6R 80tr | weak | - |
| vortex_pure_cross@v1 | - | 1 of 11 | - | -245.1R 4714tr | fail | - |
| vortex_trend@v1 | - | - | - | -34.4R 601tr | weak | - |
| vortex_trend_h1@v1 | - | 1 of 11 | - | -28.3R 165tr | fail | - |
| vwap_band_reversion_adx@v1 | - | 0 of 11 | - | -7.8R 214tr | weak | - |
| vwap_deviation_mr@v1 | - | 0 of 11 | - | -71.8R 1033tr | fail | - |
| vwap_trend_pullback@v1 | 2024 61% | 7 of 10 | +27.6R 1282tr | not opened | - | - |
| vwap_zscore_mr_us_indices@v1 | - | 0 of 11 | - | +1.9R 427tr | pass | - |
| w52wh_long@v1 | 2025 36% | 6 of 10 | +18.1R 227tr | +0.5R 7tr | few | wait: its periods are not finished |
| wednesday_jpy_drift@v1 | 2024 40% | 8 of 11 | - | -3.3R 26tr | weak | - |
| williams_r_reversion@v1 | - | - | - | -393.3R 3251tr | fail | - |
| williams_r_trend_pullback@v1 | 2025 286% | 5 of 11 | -5.5R 962tr | not opened | - | - |
| williams_r_zone_scalper@v1 | - | 1 of 10 | - | -3.5R 17tr | weak | - |
| williams_vix_fix_panic_buy@v1 | - | 6 of 11 | - | -1.2R 33tr | weak | - |
| xagusd_intraday_mom_r12@v1 | - | 0 of 11 | - | -16.2R 127tr | fail | - |
| xauusd_asia_europe_session_long@v1 | - | 2 of 11 | - | -18.4R 260tr | weak | - |
| xauusd_asia_up_europe_long@v1 | - | 2 of 11 | - | +7.9R 121tr | pass | - |
| xauusd_bhatti_vwap_ema_m15@v1 | - | 3 of 11 | - | +6.0R 103tr | pass | - |
| xauusd_brussels_firstbreak@v1 | - | 0 of 11 | - | -22.9R 131tr | fail | - |
| xauusd_d1_regime_pullback@v1 | 2025 152% | 4 of 10 | +2.0R 526tr | not opened | - | - |
| xauusd_daily_swing_breakout_managed@v1 | - | 3 of 11 | - | -0.8R 28tr | weak | - |
| xauusd_forecast_to_fill@v1 | 2025 85% | 7 of 11 | +17.8R 835tr | not opened | - | - |
| xauusd_friday_drift_long@v1 | 2023 36% | 6 of 11 | +24.6R 507tr | -4.8R 26tr | weak | keep: 3Y +0.232R/tr on 152, 10Y +60.1R (+0.12R/tr) on 507 |
| xauusd_h4_breakout_ema@v1 | 2025 70% | 7 of 11 | +25.7R 325tr | -0.3R 9tr | few | wait: its periods are not finished |
| xauusd_h4_breakout_ema@v2 | 2025 55% | 7 of 10 | +38.0R 241tr | -0.3R 9tr | few | keep: 3Y +0.381R/tr on 114, 10Y +40.9R (+0.17R/tr) on 241 |
| xauusd_h4_breakout_ema@v3 | 2025 48% | 7 of 10 | +45.5R 178tr | -0.3R 9tr | few | keep: 3Y +0.457R/tr on 106, 10Y +47.5R (+0.27R/tr) on 178 |
| xauusd_h4_breakout_ema@v4 | 2025 40% | 7 of 10 | +58.0R 212tr | -2.8R 10tr | weak | keep: 3Y +0.428R/tr on 129, 10Y +60.1R (+0.28R/tr) on 212 |
| xauusd_h4_donchian@v1 | 2025 55% | 6 of 11 | +34.5R 291tr | -0.2R 9tr | few | wait: its periods are not finished |
| xauusd_h4_donchian@v2 | 2025 54% | 6 of 11 | +23.7R 218tr | -0.1R 3tr | few | keep: 3Y +0.406R/tr on 77, 10Y +26.7R (+0.12R/tr) on 218 |
| xauusd_h4_donchian@v3 | 2025 68% | 6 of 11 | +30.0R 224tr | +0.4R 7tr | few | keep: 3Y +0.508R/tr on 72, 10Y +33.6R (+0.15R/tr) on 224 |
| xauusd_h4_donchian@v4 | 2025 55% | 6 of 11 | +36.6R 291tr | -0.2R 9tr | few | keep: 3Y +0.508R/tr on 103, 10Y +40.7R (+0.14R/tr) on 291 |
| xauusd_h4_donchian@v5 | 2024 46% | 8 of 11 | +42.2R 301tr | +0.8R 9tr | few | keep: 3Y +0.503R/tr on 105, 10Y +45.4R (+0.15R/tr) on 301 |
| xauusd_h4_donchian@v6 | 2025 53% | 4 of 10 | +39.1R 215tr | -0.2R 9tr | few | archive: 10Y: only 4 of 10 years positive (under 60%) |
| xauusd_h4_donchian@v7 | 2025 45% | 6 of 10 | +48.2R 160tr | -0.2R 9tr | few | keep: 3Y +0.577R/tr on 95, 10Y +49.9R (+0.31R/tr) on 160 |
| xauusd_h4_donchian@v8 | 2025 41% | 7 of 10 | +62.7R 189tr | -2.8R 10tr | weak | keep: 3Y +0.507R/tr on 112, 10Y +64.7R (+0.34R/tr) on 189 |
| xauusd_h4_donchian_ema200@v1 | 2025 116% | 5 of 11 | - | +0.1R 10tr | pass | - |
| xauusd_horizon_coil_breakout@v1 | 2020 70% | 6 of 11 | - | +0.0R 0tr | few | inventor: 10Y done with 31 trades: too few to ever conclude (more symbols?) |
| xauusd_intraday_mom_r5@v1 | - | 1 of 11 | - | -3.8R 127tr | weak | - |
| xauusd_m5_rsi_ema_phamtam@v1 | - | 0 of 11 | - | -335.3R 820tr | fail | - |
| xauusd_ma_cross_rsi_h1@v1 | - | 5 of 11 | - | -17.9R 47tr | fail | - |
| xauusd_rsi14_mr_50ema@v1 | - | 0 of 11 | - | +2.2R 321tr | pass | - |
| xauusd_stoch_bb_daily_breakout@v1 | - | 3 of 11 | - | -3.5R 13tr | weak | - |
| xauusd_trend_pullback_m5@v1 | 2024 72% | 6 of 11 | - | +3.5R 10tr | pass | - |
| xauusd_vol_band_breakout@v1 | - | 4 of 11 | - | +4.5R 116tr | pass | inventor: 3Y +0.029R/tr on 772 works now, but 10Y -32.4R (-0.01R/tr) on 2543: a  |
| xngusd_thursday_bounce_short@v1 | - | 1 of 10 | - | -2.3R 7tr | few | - |
| xrp_d1_adx_directional@v1 | 2024 57% | 5 of 10 | +27.0R 59tr | not opened | - | - |
| xrp_d1_bb_breakout@v1 | 2024 51% | 6 of 10 | +34.5R 60tr | not opened | - | - |
| xrp_d1_bb_breakout_wide@v1 | 2024 48% | 7 of 10 | +49.3R 235tr | +3.0R 24tr | pass | keep: 3Y +0.292R/tr on 111, 10Y +57.7R (+0.25R/tr) on 235 |
| xrp_d1_bb_breakout_wide@v2 | 2024 58% | 6 of 10 | +126.6R 249tr | +4.0R 25tr | pass | keep: 3Y +1.013R/tr on 115, 10Y +169.0R (+0.68R/tr) on 249 |
| xtiusd_first_halfhour_momentum@v1 | - | 2 of 10 | - | -21.4R 131tr | weak | - |
| xtiusd_intraday_mom_r1@v1 | - | 0 of 10 | - | -8.3R 127tr | fail | - |
| xtiusd_last30_overnight_gap@v1 | - | 0 of 10 | - | -25.7R 127tr | fail | - |
| zscore_h4_reversion@v1 | - | - | - | -4.4R 51tr | weak | - |
| zscore_mean_reversion@v1 | - | 0 of 11 | - | -202.3R 1752tr | fail | - |
| zscore_meanrev_asian_fx@v1 | - | 5 of 11 | - | +8.4R 24tr | pass | - |
