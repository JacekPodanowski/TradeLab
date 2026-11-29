# EVOLVER · 2026-11-12

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md). The chains themselves, round by round: results/EVOLUTIONS.md.

- **waits:** no
- **climbing:** nothing

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| apex_180d_breakout_wide | apex_180d_breakout_wide@v1 · costs_v3 · climb4 | 2026-10-18T11:38 | nothing | 0.91 | 556 | 24 | no evolution holds on check: at least the base's score there, on a total above 0 |
| aroon_bb_dip_scalp | aroon_bb_dip_scalp@v1 · costs_v3 · climb4 | 2026-11-05T04:55 | nothing | 0.10 | 308 | 8 | no evolution holds on check: at least the base's score there, on a total above 0 |
| band_ibs_daily_reversion | band_ibs_daily_reversion@v1 · costs_v3 · climb4 | 2026-10-21T02:46 | nothing | 0.04 | 88 | 2 | no evolution: no step better on train, at full and half steps |
| bb_rsi_mean_reversion_h4 | bb_rsi_mean_reversion_h4@v2 · costs_v3 · climb4 | 2026-10-15T04:37 | noise | 0.51 | 1095 | 1 | the climb finds as much on shuffled prices: gain +2.141R a trade; 2 of 4 shuffled paths at least as good (best +3.925), p ≥ 0.030 > 0.02 |
| bernstein_sma18_reversal_m30 | bernstein_sma18_reversal_m30@v1 · costs_v3 · climb4 | 2026-11-11T00:36 | nothing | 0.03 | 54 | 1 | no evolution: no step better on train, at full and half steps |
| btc_asia_drift_us_open | btc_asia_drift_us_open@v1 · costs_v3 · climb4 | 2026-10-21T05:17 | too_few | 0.03 | 113 | 2 | too few trades to check (each evolution under 100 on check) |
| btc_h1_macd_d1_trend | btc_h1_macd_d1_trend@v1 · costs_v3 · climb4 | 2026-11-04T05:54 | too_few | 0.05 | 192 | 2 | too few trades to check (each evolution under 100 on check) |
| chandelier_exit_trend | chandelier_exit_trend@v1 · costs_v3 · climb4 | 2026-10-15T04:06 | too_few | 0.05 | 148 | 2 | too few trades to check (each evolution under 100 on check) |
| concretum_donchian_trend_wide | concretum_donchian_trend_wide@v1 · costs_v3 · climb4 | 2026-10-18T10:44 | nothing | 0.08 | 218 | 7 | no evolution: no step better on train, at full and half steps |
| crypto_donchian_sma_trail_h4 | crypto_donchian_sma_trail_h4@v1 · costs_v3 · climb4 | 2026-10-20T17:17 | nothing | 0.02 | 76 | 0 | no evolution: no step better on train, at full and half steps |
| crypto_donchian_trend | crypto_donchian_trend@v2 · costs_v3 · climb4 | 2026-10-15T03:35 | refused | 0.00 | 2 | 0 | the base on train: 77 trades < 100 |
| crypto_ma_momentum_d1 | crypto_ma_momentum_d1@v1 · costs_v3 · climb4 | 2026-10-14T13:46 | refused | 0.00 | 2 | 0 | the base on train: 79 trades < 100 |
| crypto_multi_lookback_trend | crypto_multi_lookback_trend@v1 · costs_v3 · climb4 | 2026-10-20T17:15 | too_few | 0.09 | 136 | 0 | too few trades to check (each evolution under 100 on check) |
| crypto_weekend_monday_continuation_f | crypto_weekend_monday_continuation_f@v1 · costs_v3 · climb4 | 2026-10-16T11:52 | nothing | 0.13 | 74 | 2 | no evolution: no step better on train, at full and half steps |
| cta_month_turn_strong_year_f | cta_month_turn_strong_year_f@v1 · costs_v3 · climb4 | 2026-10-18T09:54 | nothing | 0.62 | 603 | 28 | no evolution holds on check: at least the base's score there, on a total above 0 |
| d1_breakout_55_h4 | d1_breakout_55_h4@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-07T12:32 | error | 0.01 | 9 | 0 | TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited |
| disc_nas100_h1_252699_up06_f | disc_nas100_h1_252699_up06_f@v1 · costs_v3 · climb4 | 2026-10-15T04:43 | too_few | 0.03 | 101 | 0 | too few trades to check (each evolution under 100 on check) |
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:00 | refused | 0.29 | 98 | 0 | no finding: best -XTIUSD (symbol): d +0.07R < 0.10 p=0.00164 (52 tried in the family) |
| donchian_trend>BTCUSD | donchian_trend@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:46 | refused | 0.12 | 32 | 0 | no finding: best adx_min 18→16: d +0.02R < 0.10 p=0.0975 (72 tried in the family) |
| donchian_trend>XAUUSD | donchian_trend@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:54 | refused | 0.12 | 32 | 0 | no finding: best +h4_trend_s: d +0.06R < 0.10 p=0.00262 (82 tried in the family) |
| donchian_trend>XTIUSD | donchian_trend@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:39 | refused | 0.11 | 32 | 0 | no finding: best channel 20→10: d +0.06R < 0.10 p=0.00418 (62 tried in the family) |
| eight_am_hour_reversion | eight_am_hour_reversion@v1 · costs_v3 · climb4 | 2026-11-03T04:13 | gone | 0.13 | 285 | 2 | strategies/eight_am_hour_reversion/v1.tsf.yaml is gone (archived or removed) |
| ema200_adx_gold_cross | ema200_adx_gold_cross@v1 · costs_v3 · climb4 | 2026-10-15T06:19 | nothing | 0.03 | 106 | 0 | no evolution: no step better on train, at full and half steps |
| ema_pullback | ema_pullback@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:52 | refused | 0.85 | 348 | 0 | no finding: best -XTIUSD (symbol): d +0.02R < 0.10 p=0.0011 (113 tried in the family) |
| ema_pullback>BTCUSD | ema_pullback@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:05 | refused | 0.17 | 57 | 0 | no finding: best swing_bars 5→8: d +0.03R < 0.10 p=0.00361 (126 tried in the family) |
| ema_pullback>EURUSD | ema_pullback@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:44 | refused | 0.17 | 57 | 0 | no finding: best +fresh_trend: d +0.07R < 0.10 p=0.00776 (172 tried in the family) |
| ema_pullback>NAS100 | ema_pullback@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:14 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.01R < 0.10 p=0.105 (137 tried in the family) |
| ema_pullback>XAUUSD | ema_pullback@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:34 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.02R < 0.10 p=0.0789 (159 tried in the family) |
| ema_pullback>XTIUSD | ema_pullback@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:24 | refused | 0.15 | 51 | 0 | no finding: best +fresh_trend: d +0.04R < 0.10 p=0.0848 (148 tried in the family) |
| envelope_reversion_index | envelope_reversion_index@v1 · costs_v3 · climb4 | 2026-10-15T04:41 | nothing | 0.01 | 116 | 0 | no evolution: no step better on train, at full and half steps |
| eu_close_selloff_continuation_f | eu_close_selloff_continuation_f@v5 · costs_v3 · climb4 | 2026-10-26T17:21 | nothing | 0.07 | 76 | 2 | no evolution: no step better on train, at full and half steps |
| first_15m_candle_direction | first_15m_candle_direction@v1 · costs_v3 · climb4 | 2026-11-10T03:07 | nothing | 0.03 | 68 | 2 | no evolution: no step better on train, at full and half steps |
| first_hour_range_continuation | first_hour_range_continuation@v1 · costs_v3 · climb4 | 2026-11-04T02:48 | refused | 0.00 | 2 | 2 | the base on train: 73 trades < 100 |
| fx_carry_calm | fx_carry_calm@v1 · costs_v3 · climb4 | 2026-10-16T07:30 | too_few | 0.16 | 252 | 8 | too few trades to check (each evolution under 100 on check) |
| fx_ema_cross_daily_trend | fx_ema_cross_daily_trend@v1 · costs_v3 · climb4 | 2026-10-15T06:53 | nothing | 0.15 | 223 | 2 | no evolution holds on check: at least the base's score there, on a total above 0 |
| gap_down_continuation_ny_open | gap_down_continuation_ny_open@v1 · costs_v3 · climb4 | 2026-11-09T02:59 | too_few | 0.17 | 288 | 6 | too few trades to check (each evolution under 100 on check) |
| ger40_four_ema_long | ger40_four_ema_long@v2 · costs_v3 · climb4 | 2026-10-14T14:01 | nothing | 0.02 | 115 | 0 | no evolution: no step better on train, at full and half steps |
| ger40_h1_dual_ma_long_trend | ger40_h1_dual_ma_long_trend@v6 · costs_v3 · climb4 | 2026-10-14T13:46 | nothing | 0.00 | 54 | 0 | no evolution: no step better on train, at full and half steps |
| ger40_late_lunch_long | ger40_late_lunch_long@v1 · costs_v3 · climb4 | 2026-10-14T13:56 | too_few | 0.04 | 153 | 1 | too few trades to check (each evolution under 100 on check) |
| ger40_ma_stack_rsi_engulf_long | ger40_ma_stack_rsi_engulf_long@v1 · costs_v3 · climb4 | 2026-10-15T06:44 | nothing | 0.01 | 59 | 0 | no evolution: no step better on train, at full and half steps |
| ger40_orb | ger40_orb@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:14 | refused | 0.00 | 20 | 0 | no finding: best min_bar_atr 0.05→0.15: trades 147 of 533 < 60% (28 tried in the family) |
| gold_btc_dual_mom | gold_btc_dual_mom@v1 · costs_v3 · climb4 | 2026-10-20T16:46 | nothing | 0.03 | 68 | 1 | no evolution: no step better on train, at full and half steps |
| gold_day_session_trend | gold_day_session_trend@v1 · costs_v3 · climb4 | 2026-10-15T06:56 | nothing | 0.01 | 59 | 0 | no evolution: no step better on train, at full and half steps |
| gold_friday_calendar_long | gold_friday_calendar_long@v3 · costs_v3 · climb4 | 2026-10-28T09:55 | too_few | 0.53 | 96 | 2 | too few trades to check (each evolution under 100 on check) |
| gold_friday_reversal | gold_friday_reversal@v1 · costs_v3 · climb4 | 2026-10-14T13:58 | nothing | 0.04 | 192 | 0 | no evolution holds on check: at least the base's score there, on a total above 0 |
| gold_h1_bb_newhigh_breakout | gold_h1_bb_newhigh_breakout@v1 · costs_v3 · climb4 | 2026-11-04T04:12 | gone | 0.04 | 39 | 1 | strategies/gold_h1_bb_newhigh_breakout/v1.tsf.yaml is gone (archived or removed) |
| gold_h4_donchian_2r | gold_h4_donchian_2r@v1 · costs_v3 · climb4 | 2026-10-14T14:00 | too_few | 0.02 | 100 | 0 | too few trades to check (each evolution under 100 on check) |
| gold_seasonal_donchian | gold_seasonal_donchian@v1 · costs_v3 · climb4 | 2026-11-11T04:42 | nothing | 0.02 | 56 | 1 | no evolution: no step better on train, at full and half steps |
| gold_turn_of_month | gold_turn_of_month@v1 · costs_v3 · climb4 | 2026-10-14T14:01 | nothing | 0.00 | 48 | 0 | no evolution: no step better on train, at full and half steps |
| golden_cross_h1_gold | golden_cross_h1_gold@v1 · costs_v3 · climb4 | 2026-10-15T04:45 | nothing | 0.02 | 51 | 0 | no evolution: no step better on train, at full and half steps |
| golden_master | golden_master@v10 · costs_v3 · climb4 | 2026-10-16T01:07 | nothing | 0.52 | 157 | 0 | no evolution holds on check: at least the base's score there, on a total above 0 |
| h_ichimoku_tk_cloud | h_ichimoku_tk_cloud@v1 · costs_v3 · climb4 | 2026-10-17T16:13 | noise | 13.67 | 21243 | 14 | the climb finds as much on shuffled prices: gain +1.430R a trade; 2 of 77 shuffled paths at least as good (best +5.318), p ≥ 0.030 > 0.02 |
| h_macd_4h_rhythm | h_macd_4h_rhythm@v1 · costs_v3 · climb4 | 2026-11-08T01:48 | gone | 0.06 | 163 | 3 | strategies/h_macd_4h_rhythm/v1.tsf.yaml is gone (archived or removed) |
| h_turnaround_tuesday | h_turnaround_tuesday@v1 · costs_v3 · climb4 | 2026-10-14T14:01 | nothing | 0.00 | 64 | 0 | no evolution: no step better on train, at full and half steps |
| ichimoku_dax_kumo | ichimoku_dax_kumo@v1 · costs_v3 · climb4 | 2026-10-15T07:04 | too_few | 0.05 | 297 | 2 | too few trades to check (each evolution under 100 on check) |
| ichimoku_gold_breakout | ichimoku_gold_breakout@v1 · costs_v3 · climb4 | 2026-10-14T13:50 | too_few | 0.06 | 199 | 1 | too few trades to check (each evolution under 100 on check) |
| ichimoku_intraday | ichimoku_intraday@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T14:48 | refused | 0.02 | 58 | 7 | no finding: best -XAUUSD@M15: d +0.03R < 0.10 p=0.00568 (10 tried in the family) |
| ichimoku_silver_h1 | ichimoku_silver_h1@v1 · costs_v3 · climb4 | 2026-10-14T14:00 | refused | 0.00 | 1 | 0 | the base on train: 93 trades < 100 |
| index_orb | index_orb@v5 · costs_v3 · climb4 | 2026-10-19T01:42 | nothing | 0.33 | 49 | 1 | no evolution: no step better on train, at full and half steps |
| index_sma200_timing | index_sma200_timing@v1 · costs_v3 · climb4 | 2026-10-15T04:40 | too_few | 0.05 | 172 | 0 | too few trades to check (each evolution under 100 on check) |
| index_tiny_gap_fade | index_tiny_gap_fade@v1 · costs_v3 · climb4 | 2026-10-16T03:37 | nothing | 0.03 | 80 | 2 | no evolution: no step better on train, at full and half steps |
| index_tom_quarter_end | index_tom_quarter_end@v1 · costs_v3 · climb4 | 2026-10-15T04:37 | refused | 0.00 | 3 | 0 | the base on train: 99 trades < 100 |
| index_trend_hold | index_trend_hold@v1 · costs_v3 · climb4 | 2026-10-15T07:01 | nothing | 0.01 | 121 | 0 | no evolution: no step better on train, at full and half steps |
| intraday_momentum | intraday_momentum@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:05 | refused | 0.13 | 40 | 0 | no finding: best entry_time 15:30→15:00: p 0.0231 > level 0.000113 (LORD++ test 18, 0 earlier discoveries) (18 tried in the family) |
| keltner_breakout | keltner_breakout@v6 · costs_v3 · climb4 | 2026-10-16T23:24 | nothing | 0.00 | 317 | 0 | no evolution: no step better on train, at full and half steps |
| keltner_d1_trend | keltner_d1_trend@v8 · costs_v3 · climb4 | 2026-11-02T09:02 | nothing | 0.55 | 185 | 5 | no evolution: no step better on train, at full and half steps |
| keltner_first_pullback | keltner_first_pullback@v1 · costs_v3 · climb4 | 2026-10-15T07:00 | nothing | 0.07 | 280 | 8 | no evolution: no step better on train, at full and half steps |
| london_breakout | london_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:21 | refused | 0.25 | 84 | 0 | no finding: best +trend_h1_l: d +0.03R < 0.10 p=0.0758 (36 tried in the family) |
| london_breakout>EURUSD | london_breakout@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:58 | refused | 0.11 | 28 | 0 | no finding: best +trend_h1_l: d +0.04R < 0.10 p=0.17 (54 tried in the family) |
| london_breakout>GBPUSD | london_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:51 | refused | 0.10 | 28 | 0 | no finding: best +trend_h1_l: d +0.07R < 0.10 p=0.0471 (45 tried in the family) |
| london_breakout_au | london_breakout_au@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-06T17:25 | refused | 0.00 | 58 | 0 | no finding: best +adx_min: d +0.05R < 0.10 p=0.0251 (67 tried in the family) |
| macd_4h_rhythm | macd_4h_rhythm@v1 · costs_v3 · climb4 | 2026-11-03T05:12 | too_few | 0.04 | 142 | 4 | too few trades to check (each evolution under 100 on check) |
| nas100_floor_pivot_bounce | nas100_floor_pivot_bounce@v1 · costs_v3 · climb4 | 2026-11-06T00:45 | nothing | 0.07 | 150 | 3 | no evolution: no step better on train, at full and half steps |
| nas100_macd_session | nas100_macd_session@v4 · costs_v3 · climb4 | 2026-10-18T08:57 | noise | 2.30 | 654 | 2 | the climb finds as much on shuffled prices: gain +2.232R a trade; 2 of 2 shuffled paths at least as good (best +3.316), p ≥ 0.030 > 0.02 |
| nas100_macd_us_session | nas100_macd_us_session@v1 · costs_v3 · climb4 | 2026-10-15T06:39 | too_few | 0.03 | 191 | 0 | too few trades to check (each evolution under 100 on check) |
| nas100_midday_long | nas100_midday_long@v1 · costs_v3 · climb4 | 2026-10-15T06:24 | nothing | 0.05 | 194 | 0 | no evolution holds on check: at least the base's score there, on a total above 0 |
| nas100_monday_ny_long | nas100_monday_ny_long@v1 · costs_v3 · climb4 | 2026-10-15T04:53 | nothing | 0.03 | 94 | 0 | no evolution: no step better on train, at full and half steps |
| nas100_orb30_break | nas100_orb30_break@v1 · costs_v3 · climb4 | 2026-10-15T06:17 | noise | 1.28 | 1670 | 0 | the climb finds as much on shuffled prices: gain +3.479R a trade; 2 of 12 shuffled paths at least as good (best +4.618), p ≥ 0.030 > 0.02 |
| nas100_orb_retrace | nas100_orb_retrace@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-06T17:25 | refused | 0.00 | 22 | 0 | no finding: best break_frac 0.25→0.0: p 0.136 > level 6.92e-05 (LORD++ test 30, 0 earlier discoveries) (30 tried in the family) |
| nas100_overnight_drift | nas100_overnight_drift@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-06T17:25 | refused | 0.00 | 10 | 0 | no finding: best sl_atr 1.0→0.5: d +0.00R < 0.10 p=0.395 (12 tried in the family) |
| noise_area_breakout_short_nas100 | noise_area_breakout_short_nas100@v1 · costs_v3 · climb4 | 2026-11-07T03:37 | nothing | 0.02 | 68 | 2 | no evolution: no step better on train, at full and half steps |
| opening_range_breakout | opening_range_breakout@v1 · costs_v3 · climb4 | 2026-10-15T04:51 | nothing | 0.06 | 72 | 2 | no evolution: no step better on train, at full and half steps |
| opex_third_friday_reversal | opex_third_friday_reversal@v1 · costs_v3 · climb4 | 2026-11-05T01:31 | gone | 0.05 | 32 | 2 | strategies/opex_third_friday_reversal/v1.tsf.yaml is gone (archived or removed) |
| opex_week_mon_fri_long | opex_week_mon_fri_long@v1 · costs_v3 · climb4 | 2026-11-01T01:37 | nothing | 0.02 | 68 | 2 | no evolution: no step better on train, at full and half steps |
| orb_dynamic_range | orb_dynamic_range@v1 · costs_v3 · climb4 | 2026-10-15T05:00 | nothing | 0.11 | 72 | 2 | no evolution: no step better on train, at full and half steps |
| pdh_failed_breakout_short | pdh_failed_breakout_short@v1 · costs_v3 · climb4 | 2026-10-30T03:13 | nothing | 0.02 | 68 | 2 | no evolution: no step better on train, at full and half steps |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:48 | refused | 0.32 | 117 | 0 | no finding: best -EURUSD@M5: d +0.03R < 0.10 p=0.0123 (61 tried in the family) |
| pdh_pdl_sweep>EURUSD | pdh_pdl_sweep@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:14 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00933 (85 tried in the family) |
| pdh_pdl_sweep>GBPUSD | pdh_pdl_sweep@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:06 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00451 (73 tried in the family) |
| pdh_pdl_sweep>XAUUSD | pdh_pdl_sweep@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:21 | refused | 0.11 | 34 | 0 | no finding: best +rsi_div_l: d +0.00R < 0.10 p=0.16 (96 tried in the family) |
| pension_rebalance_month_end | pension_rebalance_month_end@v1 · costs_v3 · climb4 | 2026-10-15T14:11 | too_few | 0.06 | 267 | 10 | too few trades to check (each evolution under 100 on check) |
| pgo_breakout_f | pgo_breakout_f@v1 · costs_v3 · climb4 | 2026-10-16T02:35 | noise | 0.32 | 937 | 10 | the climb finds as much on shuffled prices: gain +0.806R a trade; 2 of 2 shuffled paths at least as good (best +4.010), p ≥ 0.030 > 0.02 |
| pgo_exact_f | pgo_exact_f@v1 · costs_v3 · climb4 | 2026-10-25T07:49 | noise | 0.43 | 779 | 10 | the climb finds as much on shuffled prices: gain +1.343R a trade; 2 of 2 shuffled paths at least as good (best +4.867), p ≥ 0.030 > 0.02 |
| premarket_move_fade_us_index | premarket_move_fade_us_index@v1 · costs_v3 · climb4 | 2026-11-08T01:00 | too_few | 0.27 | 220 | 4 | too few trades to check (each evolution under 100 on check) |
| pwh_pwl_sweep_reversal_eurusd_wide_f | pwh_pwl_sweep_reversal_eurusd_wide_f@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-09T12:58 | refused | 0.01 | 30 | 4 | no finding: best tp_atr 1.5→1.95: d +0.02R < 0.10 p=0.205 (10 tried in the family) |
| rsi2_index_cfd_dip | rsi2_index_cfd_dip@v1 · costs_v3 · climb4 | 2026-10-15T04:43 | nothing | 0.01 | 74 | 0 | no evolution: no step better on train, at full and half steps |
| rsi2_reversion | rsi2_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:16 | refused | 0.45 | 172 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0329 (81 tried in the family) |
| rsi2_reversion>EURUSD | rsi2_reversion@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:34 | refused | 0.22 | 52 | 0 | no finding: best +not_strong_trend: d +0.02R < 0.10 p=0.0292 (93 tried in the family) |
| rsi2_reversion>GBPUSD | rsi2_reversion@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:45 | refused | 0.17 | 51 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0533 (105 tried in the family) |
| rsi2_reversion>USDJPY | rsi2_reversion@v1>USDJPY · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:56 | refused | 0.15 | 49 | 0 | no finding: best -M15 (timeframe): d +0.01R < 0.10 p=0.137 (116 tried in the family) |
| rsi2_us_index_dip | rsi2_us_index_dip@v1 · costs_v3 · climb4 | 2026-11-05T03:19 | nothing | 0.05 | 52 | 2 | no evolution: nothing left to change |
| rsi_breakout_above_70 | rsi_breakout_above_70@v1 · costs_v3 · climb4 | 2026-11-10T03:05 | nothing | 0.08 | 80 | 2 | no evolution: no step better on train, at full and half steps |
| rsi_trend_pullback | rsi_trend_pullback@v1 · costs_v3 · climb4 | 2026-10-15T06:37 | nothing | 0.21 | 708 | 8 | no evolution holds on check: at least the base's score there, on a total above 0 |
| sqpertrend_ema200_trend | supertrend_ema200_trend@v2 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-07T12:23 | refused | 0.01 | 20 | 1 | no finding: best st_len 10→20: d +0.05R < 0.10 p=0.0424 (16 tried in the family) |
| squeeze_breakout | squeeze_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:56 | refused | 0.67 | 266 | 0 | no finding: best min_squeeze_bars 6→3: d +0.02R < 0.10 p=0.0479 (76 tried in the family) |
| squeeze_breakout>BTCUSD | squeeze_breakout@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:06 | refused | 0.14 | 49 | 0 | no finding: best kc_mult 1.5→2.0: d +0.07R < 0.10 p=0.0505 (87 tried in the family) |
| squeeze_breakout>GBPUSD | squeeze_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:26 | refused | 0.14 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.06R < 0.10 p=0.0564 (107 tried in the family) |
| squeeze_breakout>NAS100 | squeeze_breakout@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:16 | refused | 0.14 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.01R < 0.10 p=0.399 (97 tried in the family) |
| squeeze_breakout>XAUUSD | squeeze_breakout@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:48 | refused | 0.15 | 48 | 0 | no finding: best kc_mult 1.5→1.25: trades 132 of 305 < 60% (128 tried in the family) |
| squeeze_breakout>XTIUSD | squeeze_breakout@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:38 | refused | 0.17 | 49 | 0 | no finding: best -M15 (timeframe): p 0.0173 > level 1.76e-05 (LORD++ test 118, 0 earlier discoveries) (118 tried in the family) |
| stagge_dax_turnaround | stagge_dax_turnaround@v1 · costs_v3 · climb4 | 2026-11-05T00:56 | too_few | 0.11 | 97 | 2 | too few trades to check (each evolution under 100 on check) |
| stoch_daily_breakout_xauusd_h1 | stoch_daily_breakout_xauusd_h1@v1 · costs_v3 · climb4 | 2026-10-15T04:41 | nothing | 0.01 | 59 | 0 | no evolution: no step better on train, at full and half steps |
| stoch_oversold_gold_h4 | stoch_oversold_gold_h4@v1 · costs_v3 · climb4 | 2026-10-21T03:10 | nothing | 0.02 | 51 | 0 | no evolution: no step better on train, at full and half steps |
| supertrend_adx | supertrend_adx@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:32 | refused | 0.59 | 235 | 0 | no finding: best +adx_rising: trades 251 of 3610 < 60% (84 tried in the family) |
| supertrend_adx>BTCUSD | supertrend_adx@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:06 | refused | 0.13 | 47 | 0 | no finding: best +adx_rising: d +0.09R < 0.10 p=0.225 (105 tried in the family) |
| supertrend_adx>NAS100 | supertrend_adx@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:25 | refused | 0.14 | 42 | 0 | no finding: best +h4_trend_l: d +0.03R < 0.10 p=0.0134 (124 tried in the family) |
| supertrend_adx>XAUUSD | supertrend_adx@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:15 | refused | 0.14 | 47 | 0 | no finding: best +adx_rising: trades 74 of 901 < 60% (115 tried in the family) |
| supertrend_adx>XTIUSD | supertrend_adx@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:57 | refused | 0.14 | 48 | 0 | no finding: best +adx_rising: trades 52 of 1095 < 60% (95 tried in the family) |
| supertrend_ema200_trend | supertrend_ema200_trend@v2 · costs_v3 · climb1 | 2026-10-09T19:55 | new | 0.09 | 148 | 6 | supertrend_ema200_trend@v4: sl_atr 5.0→3.0 |
| supertrend_ema200_trend>BTCUSD | supertrend_ema200_trend@v2>BTCUSD · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:16 | refused | 0.00 | 30 | 0 | no finding: best st_len 10→20: d +0.06R < 0.10 p=0.125 (48 tried in the family) |
| supertrend_ema200_trend>XAUUSD | supertrend_ema200_trend@v2>XAUUSD · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:16 | refused | 0.00 | 30 | 0 | no finding: best st_mult 3.0→5.0: d +0.04R < 0.10 p=0.361 (58 tried in the family) |
| supertrend_h1_siblings | supertrend_h1_siblings@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-07T12:35 | error | 0.01 | 1 | 1 | TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited |
| three_down_close_50sma | three_down_close_50sma@v1 · costs_v3 · climb4 | 2026-10-15T04:45 | refused | 0.00 | 2 | 0 | the base on train: 95 trades < 100 |
| three_red_vol_reversion | three_red_vol_reversion@v1 · costs_v3 · climb4 | 2026-10-21T05:57 | refused | 0.00 | 2 | 2 | the base on train: 75 trades < 100 |
| tokyo_fix_gotobi | tokyo_fix_gotobi@v1 · costs_v3 · climb4 | 2026-10-14T13:46 | nothing | 0.00 | 93 | 0 | no evolution: no step better on train, at full and half steps |
| tokyo_fix_gotobi_fade | tokyo_fix_gotobi_fade@v1 · costs_v3 · climb4 | 2026-10-28T14:04 | nothing | 0.06 | 128 | 4 | no evolution: no step better on train, at full and half steps |
| tsmom_12m | tsmom_12m@v1 · costs_v3 · climb4 | 2026-10-15T06:43 | too_few | 0.08 | 492 | 7 | too few trades to check (each evolution under 100 on check) |
| tsmom_sign_12m_monthly | tsmom_sign_12m_monthly@v1 · costs_v3 · climb4 | 2026-10-15T11:07 | nothing | 0.10 | 176 | 0 | no evolution: no step better on train, at full and half steps |
| turnaround_tuesday_atr_filter | turnaround_tuesday_atr_filter@v1 · costs_v3 · climb4 | 2026-11-10T04:03 | gone | 0.07 | 201 | 6 | strategies/turnaround_tuesday_atr_filter/v1.tsf.yaml is gone (archived or removed) |
| turtle_fixed_bracket | turtle_fixed_bracket@v2 · costs_v3 · climb4 | 2026-10-15T06:53 | nothing | 0.01 | 66 | 0 | no evolution: no step better on train, at full and half steps |
| us_index_preopen_high_opening_drive | us_index_preopen_high_opening_drive@v1 · costs_v3 · climb4 | 2026-11-12T21:09 | nothing | 0.33 | 261 | 2 | no evolution holds on check: at least the base's score there, on a total above 0 |
| usd_month_end_hedge_flow | usd_month_end_hedge_flow@v1 · costs_v3 · climb4 | 2026-10-16T02:45 | too_few | 0.13 | 664 | 4 | too few trades to check (each evolution under 100 on check) |
| usdjpy_h1_donchian_engine | usdjpy_h1_donchian_engine@v1 · costs_v3 · climb4 | 2026-11-04T00:33 | nothing | 0.21 | 110 | 0 | no evolution holds on check: at least the base's score there, on a total above 0 |
| usdjpy_spx_selloff_rebound | usdjpy_spx_selloff_rebound@v1 · costs_v3 · climb4 | 2026-10-15T04:02 | too_few | 0.03 | 98 | 2 | too few trades to check (each evolution under 100 on check) |
| vol_regime_momentum_d1 | vol_regime_momentum_d1@v1 · costs_v3 · climb2 | 2026-10-13T13:31 | gone | 1.57 | 111 | 6 | strategies/vol_regime_momentum_d1/v1.tsf.yaml is gone (archived or removed) |
| volatility_regime_momentum | volatility_regime_momentum@v1 · costs_v3 · climb4 | 2026-10-15T04:47 | nothing | 0.03 | 228 | 0 | no evolution: no step better on train, at full and half steps |
| vwap_reversion | vwap_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T12:42 | refused | 1.96 | 48 | 0 | no finding: best -XAUUSD (symbol): trades 552 of 1625 < 60% (37 tried in the family) |
| vwap_reversion>NAS100 | vwap_reversion@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:37 | refused | 0.09 | 24 | 0 | no finding: best time_exit 2h→1h: d +0.01R < 0.10 p=0.268 (51 tried in the family) |
| vwap_reversion>XAUUSD | vwap_reversion@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:31 | refused | 0.10 | 24 | 0 | no finding: best +h1_flat: d +0.03R < 0.10 p=0.0619 (44 tried in the family) |
| vwap_trend_pullback | vwap_trend_pullback@v1 · costs_v3 · climb4 | 2026-10-14T13:46 | nothing | 0.00 | 140 | 0 | no evolution holds on check: at least the base's score there, on a total above 0 |
| w52wh_long | w52wh_long@v1 · costs_v3 · climb4 | 2026-10-15T03:33 | noise | 13.53 | 3917 | 1 | the climb finds as much on shuffled prices: gain +1.416R a trade; 2 of 64 shuffled paths at least as good (best +1.591), p ≥ 0.030 > 0.02 |
| wednesday_jpy_drift | wednesday_jpy_drift@v1 · costs_v3 · climb4 | 2026-11-07T00:26 | gone | 0.04 | 33 | 1 | strategies/wednesday_jpy_drift/v1.tsf.yaml is gone (archived or removed) |
| williams_r_trend_pullback | williams_r_trend_pullback@v1 · costs_v3 · climb4 | 2026-10-16T02:50 | too_few | 0.09 | 294 | 0 | too few trades to check (each evolution under 100 on check) |
| xauusd_asia_drift | xauusd_asia_drift@v1 · costs_v3 · climb4 | 2026-10-15T06:55 | nothing | 0.04 | 48 | 0 | no evolution: no step better on train, at full and half steps |
| xauusd_d1_regime_pullback | xauusd_d1_regime_pullback@v1 · costs_v3 · climb4 | 2026-10-15T04:48 | nothing | 0.01 | 60 | 0 | no evolution: no step better on train, at full and half steps |
| xauusd_forecast_to_fill | xauusd_forecast_to_fill@v1 · costs_v3 · climb4 | 2026-10-23T01:25 | noise | 0.96 | 1216 | 2 | the climb finds as much on shuffled prices: gain +2.489R a trade; 2 of 9 shuffled paths at least as good (best +4.140), p ≥ 0.030 > 0.02 |
| xauusd_friday_drift_long | xauusd_friday_drift_long@v1 · costs_v3 · climb4 | 2026-11-08T04:13 | noise | 0.46 | 557 | 2 | the climb finds as much on shuffled prices: gain +1.178R a trade; 2 of 7 shuffled paths at least as good (best +1.720), p ≥ 0.030 > 0.02 |
| xauusd_h4_breakout_ema | xauusd_h4_breakout_ema@v4 · costs_v3 · climb4 | 2026-10-19T01:42 | refused | 0.00 | 1 | 1 | the base on train: 83 trades < 100 |
| xauusd_h4_donchian | xauusd_h4_donchian@v8 · costs_v3 · climb4 | 2026-10-19T07:24 | refused | 0.00 | 1 | 1 | the base on train: 77 trades < 100 |
| xauusd_h4_donchian_ema200 | xauusd_h4_donchian_ema200@v1 · costs_v3 · climb4 | 2026-11-04T06:36 | nothing | 0.02 | 53 | 1 | no evolution: no step better on train, at full and half steps |
| xauusd_vol_band_breakout | xauusd_vol_band_breakout@v1 · costs_v3 · climb4 | 2026-11-10T04:21 | nothing | 0.02 | 53 | 1 | no evolution: no step better on train, at full and half steps |
| xrp_d1_adx_directional_wide | xrp_d1_adx_directional_wide@v1 · costs_v3 · climb4 | 2026-10-18T11:42 | too_few | 0.04 | 292 | 8 | too few trades to check (each evolution under 100 on check) |
| xrp_d1_bb_breakout_wide | xrp_d1_bb_breakout_wide@v1 · costs_v3 · climb4 | 2026-10-18T11:40 | nothing | 0.02 | 136 | 4 | no evolution: no step better on train, at full and half steps |
| zz_pending_check | zz_pending_check@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:01 | refused | 0.00 | 0 | 0 | evidence (backfill IS): parent n=1, E +0.08 ±-R; needs ≥100 trades |

## Last 30 events

- 2026-11-05T01:30 SEARCH opex_third_friday_reversal variant=opex_third_friday_reversal@v1 search=C-0343: climb (10Y +217.7R on 233): train 2016-05-01..2023-05-01, check ..2026-05-01, 2 tracks
- 2026-11-05T03:13 SEARCH rsi2_us_index_dip variant=rsi2_us_index_dip@v1 search=C-0344: climb (10Y +0.0R on 198): train 2016-05-01..2023-05-01, check ..2026-05-01, 2 tracks
- 2026-11-05T03:19 REFUSED rsi2_us_index_dip variant=rsi2_us_index_dip@v1 search=C-0344: no evolution: nothing left to change
- 2026-11-05T04:49 SEARCH aroon_bb_dip_scalp variant=aroon_bb_dip_scalp@v1 search=C-0345: climb (10Y +0.3R on 692): train 2016-05-01..2023-05-01, check ..2026-05-01, 4 tracks
- 2026-11-05T04:55 REFUSED aroon_bb_dip_scalp variant=aroon_bb_dip_scalp@v1 search=C-0345: no evolution holds on check: at least the base's score there, on a total above 0
- 2026-11-06T00:41 SEARCH nas100_floor_pivot_bounce variant=nas100_floor_pivot_bounce@v1 search=C-0346: climb (3Y +140.6R on 2084, 5Y +122.7R on 3480): train 2016-05-01..2023-05-01, check ..2026-05-01, 3 tracks
- 2026-11-06T00:45 REFUSED nas100_floor_pivot_bounce variant=nas100_floor_pivot_bounce@v1 search=C-0346: no evolution: no step better on train, at full and half steps
- 2026-11-07T00:25 SEARCH wednesday_jpy_drift variant=wednesday_jpy_drift@v1 search=C-0347: climb (10Y +13.1R on 518): train 2016-05-01..2023-05-01, check ..2026-05-01, 1 tracks
- 2026-11-07T03:35 SEARCH noise_area_breakout_short_nas100 variant=noise_area_breakout_short_nas100@v1 search=C-0348: climb (3Y +11.8R on 771, 5Y +27.6R on 1348): train 2016-05-01..2023-05-01, check ..2026-05-01, 2 tracks
- 2026-11-07T03:37 REFUSED noise_area_breakout_short_nas100 variant=noise_area_breakout_short_nas100@v1 search=C-0348: no evolution: no step better on train, at full and half steps
- 2026-11-08T00:44 SEARCH premarket_move_fade_us_index variant=premarket_move_fade_us_index@v1 search=C-0349: climb (3Y +8.5R on 176, 5Y +12.5R on 393): train 2016-05-01..2023-05-01, check ..2026-05-01, 2 tracks
- 2026-11-08T01:00 REFUSED premarket_move_fade_us_index variant=premarket_move_fade_us_index@v1 search=C-0349: too few trades to check (each evolution under 100 on check)
- 2026-11-08T01:47 SEARCH h_macd_4h_rhythm variant=h_macd_4h_rhythm@v1 search=C-0350: climb (10Y +41.8R on 1304): train 2016-05-01..2023-05-01, check ..2026-05-01, 3 tracks
- 2026-11-08T03:45 SEARCH xauusd_friday_drift_long variant=xauusd_friday_drift_long@v1 search=C-0351: climb (10Y +60.1R on 507): train 2016-05-01..2023-05-01, check ..2026-05-01, 1 tracks
- 2026-11-08T04:13 REFUSED xauusd_friday_drift_long variant=xauusd_friday_drift_long@v1 search=C-0351: the climb finds as much on shuffled prices: gain +1.178R a trade; 2 of 7 shuffled paths at least as good (best +1.720), p ≥ 0.030 > 0.02
- 2026-11-09T02:49 SEARCH gap_down_continuation_ny_open variant=gap_down_continuation_ny_open@v1 search=C-0352: climb (3Y +21.3R on 371, 5Y +36.3R on 722): train 2016-05-01..2023-05-01, check ..2026-05-01, 3 tracks
- 2026-11-09T02:59 REFUSED gap_down_continuation_ny_open variant=gap_down_continuation_ny_open@v1 search=C-0352: too few trades to check (each evolution under 100 on check)
- 2026-11-10T03:00 SEARCH rsi_breakout_above_70 variant=rsi_breakout_above_70@v1 search=C-0353: climb (3Y +46.9R on 1148, 5Y +120.8R on 1914): train 2016-05-01..2023-05-01, check ..2026-05-01, 2 tracks
- 2026-11-10T03:05 REFUSED rsi_breakout_above_70 variant=rsi_breakout_above_70@v1 search=C-0353: no evolution: no step better on train, at full and half steps
- 2026-11-10T03:05 SEARCH first_15m_candle_direction variant=first_15m_candle_direction@v1 search=C-0354: climb (3Y +45.1R on 1543, 5Y +83.7R on 2572): train 2016-05-01..2023-05-01, check ..2026-05-01, 2 tracks
- 2026-11-10T03:07 REFUSED first_15m_candle_direction variant=first_15m_candle_direction@v1 search=C-0354: no evolution: no step better on train, at full and half steps
- 2026-11-10T04:00 SEARCH turnaround_tuesday_atr_filter variant=turnaround_tuesday_atr_filter@v1 search=C-0355: climb (10Y +16.2R on 251): train 2016-05-01..2023-05-01, check ..2026-05-01, 6 tracks
- 2026-11-10T04:20 SEARCH xauusd_vol_band_breakout variant=xauusd_vol_band_breakout@v1 search=C-0356: climb (3Y +22.2R on 772, 5Y +0.3R on 1299): train 2016-05-01..2023-05-01, check ..2026-05-01, 1 tracks
- 2026-11-10T04:21 REFUSED xauusd_vol_band_breakout variant=xauusd_vol_band_breakout@v1 search=C-0356: no evolution: no step better on train, at full and half steps
- 2026-11-11T00:34 SEARCH bernstein_sma18_reversal_m30 variant=bernstein_sma18_reversal_m30@v1 search=C-0357: climb (3Y +2.9R on 1307, 5Y +15.2R on 2202): train 2016-05-01..2023-05-01, check ..2026-05-01, 1 tracks
- 2026-11-11T00:36 REFUSED bernstein_sma18_reversal_m30 variant=bernstein_sma18_reversal_m30@v1 search=C-0357: no evolution: no step better on train, at full and half steps
- 2026-11-11T04:40 SEARCH gold_seasonal_donchian variant=gold_seasonal_donchian@v1 search=C-0358: climb (10Y +8.5R on 200): train 2016-05-01..2023-05-01, check ..2026-05-01, 1 tracks
- 2026-11-11T04:42 REFUSED gold_seasonal_donchian variant=gold_seasonal_donchian@v1 search=C-0358: no evolution: no step better on train, at full and half steps
- 2026-11-12T20:49 SEARCH us_index_preopen_high_opening_drive variant=us_index_preopen_high_opening_drive@v1 search=C-0359: climb (10Y +77.5R on 1032): train 2016-05-01..2023-05-01, check ..2026-05-01, 1 tracks
- 2026-11-12T21:09 REFUSED us_index_preopen_high_opening_drive variant=us_index_preopen_high_opening_drive@v1 search=C-0359: no evolution holds on check: at least the base's score there, on a total above 0
