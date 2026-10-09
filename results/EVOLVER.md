# EVOLVER · 2026-10-09

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** waits for 126 1Y/3Y backfill cells to run under the current cost model
- **searching:** nothing

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| d1_breakout_55_h4 | d1_breakout_55_h4@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-07T12:32 | error | 0.01 | 9 | 0 | TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited |
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:00 | refused | 0.29 | 98 | 0 | no finding: best -XTIUSD (symbol): d +0.07R < 0.10 p=0.00164 (52 tried in the family) |
| donchian_trend>BTCUSD | donchian_trend@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:46 | refused | 0.12 | 32 | 0 | no finding: best adx_min 18→16: d +0.02R < 0.10 p=0.0975 (72 tried in the family) |
| donchian_trend>XAUUSD | donchian_trend@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:54 | refused | 0.12 | 32 | 0 | no finding: best +h4_trend_s: d +0.06R < 0.10 p=0.00262 (82 tried in the family) |
| donchian_trend>XTIUSD | donchian_trend@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:39 | refused | 0.11 | 32 | 0 | no finding: best channel 20→10: d +0.06R < 0.10 p=0.00418 (62 tried in the family) |
| ema200_adx_gold_cross | ema200_adx_gold_cross@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T16:04 | refused | 0.07 | 74 | 2 | no finding: best sl_atr 1.25→1.05: d +0.05R < 0.10 p=0.0228 (28 tried in the family) |
| ema_pullback | ema_pullback@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:52 | refused | 0.85 | 348 | 0 | no finding: best -XTIUSD (symbol): d +0.02R < 0.10 p=0.0011 (113 tried in the family) |
| ema_pullback>BTCUSD | ema_pullback@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:05 | refused | 0.17 | 57 | 0 | no finding: best swing_bars 5→8: d +0.03R < 0.10 p=0.00361 (126 tried in the family) |
| ema_pullback>EURUSD | ema_pullback@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:44 | refused | 0.17 | 57 | 0 | no finding: best +fresh_trend: d +0.07R < 0.10 p=0.00776 (172 tried in the family) |
| ema_pullback>NAS100 | ema_pullback@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:14 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.01R < 0.10 p=0.105 (137 tried in the family) |
| ema_pullback>XAUUSD | ema_pullback@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:34 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.02R < 0.10 p=0.0789 (159 tried in the family) |
| ema_pullback>XTIUSD | ema_pullback@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:24 | refused | 0.15 | 51 | 0 | no finding: best +fresh_trend: d +0.04R < 0.10 p=0.0848 (148 tried in the family) |
| fx_ema_cross_daily_trend | fx_ema_cross_daily_trend@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:14 | refused | 0.00 | 28 | 0 | no finding: best tp_atr 3.0→2.0: d +0.01R < 0.10 p=0.444 (27 tried in the family) |
| ger40_orb | ger40_orb@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:14 | refused | 0.00 | 20 | 0 | no finding: best min_bar_atr 0.05→0.15: trades 147 of 533 < 60% (28 tried in the family) |
| ichimoku_intraday | ichimoku_intraday@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T14:48 | refused | 0.02 | 58 | 7 | no finding: best -XAUUSD@M15: d +0.03R < 0.10 p=0.00568 (10 tried in the family) |
| index_orb | index_orb@v2 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:16 | refused | 0.00 | 22 | 0 | no finding: best min_bar_atr 0.05→0.2: d +0.08R < 0.10 p=0.354 (81 tried in the family) |
| intraday_momentum | intraday_momentum@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:05 | refused | 0.13 | 40 | 0 | no finding: best entry_time 15:30→15:00: p 0.0231 > level 0.000113 (LORD++ test 18, 0 earlier discoveries) (18 tried in the family) |
| london_breakout | london_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:21 | refused | 0.25 | 84 | 0 | no finding: best +trend_h1_l: d +0.03R < 0.10 p=0.0758 (36 tried in the family) |
| london_breakout>EURUSD | london_breakout@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:58 | refused | 0.11 | 28 | 0 | no finding: best +trend_h1_l: d +0.04R < 0.10 p=0.17 (54 tried in the family) |
| london_breakout>GBPUSD | london_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:51 | refused | 0.10 | 28 | 0 | no finding: best +trend_h1_l: d +0.07R < 0.10 p=0.0471 (45 tried in the family) |
| london_breakout_au | london_breakout_au@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-06T17:25 | refused | 0.00 | 58 | 0 | no finding: best +adx_min: d +0.05R < 0.10 p=0.0251 (67 tried in the family) |
| nas100_midday_long | nas100_midday_long@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T14:48 | refused | 0.00 | 20 | 4 | no finding: best sl_atr 3.0→4.0: d +0.00R < 0.10 p=0.33 (6 tried in the family) |
| nas100_orb30_break | nas100_orb30_break@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:14 | refused | 0.00 | 19 | 0 | no finding: best min_range_atr 0.15→0.4: d +0.10R < 0.10 p=0.0804 (39 tried in the family) |
| nas100_orb_retrace | nas100_orb_retrace@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-06T17:25 | refused | 0.00 | 22 | 0 | no finding: best break_frac 0.25→0.0: p 0.136 > level 6.92e-05 (LORD++ test 30, 0 earlier discoveries) (30 tried in the family) |
| nas100_overnight_drift | nas100_overnight_drift@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-06T17:25 | refused | 0.00 | 10 | 0 | no finding: best sl_atr 1.0→0.5: d +0.00R < 0.10 p=0.395 (12 tried in the family) |
| opening_range_breakout | opening_range_breakout@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T14:48 | refused | 0.01 | 32 | 4 | no finding: best target_r 0.5→1.5: d +0.00R < 0.10 p=1 (11 tried in the family) |
| orb_dynamic_range | orb_dynamic_range@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T14:42 | refused | 0.02 | 32 | 4 | no finding: best rr 2.0→4.0: d +0.04R < 0.10 p=0.0507 (11 tried in the family) |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:48 | refused | 0.32 | 117 | 0 | no finding: best -EURUSD@M5: d +0.03R < 0.10 p=0.0123 (61 tried in the family) |
| pdh_pdl_sweep>EURUSD | pdh_pdl_sweep@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:14 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00933 (85 tried in the family) |
| pdh_pdl_sweep>GBPUSD | pdh_pdl_sweep@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:06 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00451 (73 tried in the family) |
| pdh_pdl_sweep>XAUUSD | pdh_pdl_sweep@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:21 | refused | 0.11 | 34 | 0 | no finding: best +rsi_div_l: d +0.00R < 0.10 p=0.16 (96 tried in the family) |
| pwh_pwl_sweep_reversal_eurusd_wide_f | pwh_pwl_sweep_reversal_eurusd_wide_f@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-09T12:58 | refused | 0.01 | 30 | 4 | no finding: best tp_atr 1.5→1.95: d +0.02R < 0.10 p=0.205 (10 tried in the family) |
| rsi2_reversion | rsi2_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:16 | refused | 0.45 | 172 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0329 (81 tried in the family) |
| rsi2_reversion>EURUSD | rsi2_reversion@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:34 | refused | 0.22 | 52 | 0 | no finding: best +not_strong_trend: d +0.02R < 0.10 p=0.0292 (93 tried in the family) |
| rsi2_reversion>GBPUSD | rsi2_reversion@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:45 | refused | 0.17 | 51 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0533 (105 tried in the family) |
| rsi2_reversion>USDJPY | rsi2_reversion@v1>USDJPY · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:56 | refused | 0.15 | 49 | 0 | no finding: best -M15 (timeframe): d +0.01R < 0.10 p=0.137 (116 tried in the family) |
| sqpertrend_ema200_trend | supertrend_ema200_trend@v2 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-07T12:23 | refused | 0.01 | 20 | 1 | no finding: best st_len 10→20: d +0.05R < 0.10 p=0.0424 (16 tried in the family) |
| squeeze_breakout | squeeze_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:56 | refused | 0.67 | 266 | 0 | no finding: best min_squeeze_bars 6→3: d +0.02R < 0.10 p=0.0479 (76 tried in the family) |
| squeeze_breakout>BTCUSD | squeeze_breakout@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:06 | refused | 0.14 | 49 | 0 | no finding: best kc_mult 1.5→2.0: d +0.07R < 0.10 p=0.0505 (87 tried in the family) |
| squeeze_breakout>GBPUSD | squeeze_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:26 | refused | 0.14 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.06R < 0.10 p=0.0564 (107 tried in the family) |
| squeeze_breakout>NAS100 | squeeze_breakout@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:16 | refused | 0.14 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.01R < 0.10 p=0.399 (97 tried in the family) |
| squeeze_breakout>XAUUSD | squeeze_breakout@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:48 | refused | 0.15 | 48 | 0 | no finding: best kc_mult 1.5→1.25: trades 132 of 305 < 60% (128 tried in the family) |
| squeeze_breakout>XTIUSD | squeeze_breakout@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:38 | refused | 0.17 | 49 | 0 | no finding: best -M15 (timeframe): p 0.0173 > level 1.76e-05 (LORD++ test 118, 0 earlier discoveries) (118 tried in the family) |
| supertrend_adx | supertrend_adx@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:32 | refused | 0.59 | 235 | 0 | no finding: best +adx_rising: trades 251 of 3610 < 60% (84 tried in the family) |
| supertrend_adx>BTCUSD | supertrend_adx@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:06 | refused | 0.13 | 47 | 0 | no finding: best +adx_rising: d +0.09R < 0.10 p=0.225 (105 tried in the family) |
| supertrend_adx>NAS100 | supertrend_adx@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:25 | refused | 0.14 | 42 | 0 | no finding: best +h4_trend_l: d +0.03R < 0.10 p=0.0134 (124 tried in the family) |
| supertrend_adx>XAUUSD | supertrend_adx@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:15 | refused | 0.14 | 47 | 0 | no finding: best +adx_rising: trades 74 of 901 < 60% (115 tried in the family) |
| supertrend_adx>XTIUSD | supertrend_adx@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:57 | refused | 0.14 | 48 | 0 | no finding: best +adx_rising: trades 52 of 1095 < 60% (95 tried in the family) |
| supertrend_ema200_trend | supertrend_ema200_trend@v2 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:16 | refused | 0.02 | 60 | 1 | no finding: best st_len 10→20: d +0.05R < 0.10 p=0.0424 (38 tried in the family) |
| supertrend_ema200_trend>BTCUSD | supertrend_ema200_trend@v2>BTCUSD · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:16 | refused | 0.00 | 30 | 0 | no finding: best st_len 10→20: d +0.06R < 0.10 p=0.125 (48 tried in the family) |
| supertrend_ema200_trend>XAUUSD | supertrend_ema200_trend@v2>XAUUSD · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:16 | refused | 0.00 | 30 | 0 | no finding: best st_mult 3.0→5.0: d +0.04R < 0.10 p=0.361 (58 tried in the family) |
| supertrend_h1_siblings | supertrend_h1_siblings@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 | 2026-10-07T12:35 | error | 0.01 | 1 | 1 | TraderError: HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited |
| tsmom_12m | tsmom_12m@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:14 | refused | 0.00 | 77 | 0 | no finding: best sl_atr 3.0→2.0: d -0.02R < 0.10 p=0.62 (21 tried in the family) |
| vwap_reversion | vwap_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T12:42 | refused | 1.96 | 48 | 0 | no finding: best -XAUUSD (symbol): trades 552 of 1625 < 60% (37 tried in the family) |
| vwap_reversion>NAS100 | vwap_reversion@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:37 | refused | 0.09 | 24 | 0 | no finding: best time_exit 2h→1h: d +0.01R < 0.10 p=0.268 (51 tried in the family) |
| vwap_reversion>XAUUSD | vwap_reversion@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T20:31 | refused | 0.10 | 24 | 0 | no finding: best +h1_flat: d +0.03R < 0.10 p=0.0619 (44 tried in the family) |
| xauusd_asia_drift | xauusd_asia_drift@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T13:14 | refused | 0.00 | 9 | 0 | no finding: best sl_atr 3.0→4.0: d +0.02R < 0.10 p=0.124 (15 tried in the family) |
| xauusd_h4_breakout_ema | xauusd_h4_breakout_ema@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T17:12 | refused | 0.00 | 21 | 2 | no finding: best sl_atr 2.0→1.75: d +0.01R < 0.10 p=0.457 (15 tried in the family) |
| xauusd_h4_donchian | xauusd_h4_donchian@v1 · 2021-04-01 · costs_v2 · ev2 · g5 · cpcv6 · tune2 | 2026-10-09T16:14 | refused | 0.00 | 19 | 2 | no finding: best sl_atr 2.0→2.5: d +0.08R < 0.10 p=0.28 (13 tried in the family) |
| zz_pending_check | zz_pending_check@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:01 | refused | 0.00 | 0 | 0 | evidence (backfill IS): parent n=1, E +0.08 ±-R; needs ≥100 trades |

## Last 30 events

- 2026-10-09T13:14 SEARCH nas100_orb30_break variant=nas100_orb30_break@v1 search=S-0125: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 1 tracks
- 2026-10-09T13:14 REFUSED nas100_orb30_break variant=nas100_orb30_break@v1 search=S-0125: no finding: best min_range_atr 0.15→0.4: d +0.10R < 0.10 p=0.0804 (39 tried in the family)
- 2026-10-09T13:14 SEARCH tsmom_12m variant=tsmom_12m@v1 search=S-0126: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 7 tracks
- 2026-10-09T13:14 REFUSED tsmom_12m variant=tsmom_12m@v1 search=S-0126: no finding: best sl_atr 3.0→2.0: d -0.02R < 0.10 p=0.62 (21 tried in the family)
- 2026-10-09T13:14 SEARCH xauusd_asia_drift variant=xauusd_asia_drift@v1 search=S-0127: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 1 tracks
- 2026-10-09T13:14 REFUSED xauusd_asia_drift variant=xauusd_asia_drift@v1 search=S-0127: no finding: best sl_atr 3.0→4.0: d +0.02R < 0.10 p=0.124 (15 tried in the family)
- 2026-10-09T13:14 SEARCH ger40_orb variant=ger40_orb@v1 search=S-0128: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 1 tracks
- 2026-10-09T13:14 REFUSED ger40_orb variant=ger40_orb@v1 search=S-0128: no finding: best min_bar_atr 0.05→0.15: trades 147 of 533 < 60% (28 tried in the family)
- 2026-10-09T13:14 SEARCH supertrend_ema200_trend variant=supertrend_ema200_trend@v2 search=S-0129: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 4 tracks
- 2026-10-09T13:16 REFUSED supertrend_ema200_trend variant=supertrend_ema200_trend@v2 search=S-0129: no finding: best st_len 10→20: d +0.05R < 0.10 p=0.0424 (38 tried in the family)
- 2026-10-09T13:16 SEARCH index_orb variant=index_orb@v2 search=S-0130: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 1 tracks
- 2026-10-09T13:16 REFUSED index_orb variant=index_orb@v2 search=S-0130: no finding: best min_bar_atr 0.05→0.2: d +0.08R < 0.10 p=0.354 (81 tried in the family)
- 2026-10-09T13:16 SEARCH supertrend_ema200_trend variant=supertrend_ema200_trend@v2 search=S-0131 symbol=BTCUSD: specialize on BTCUSD (254 parent trades), 2 tracks
- 2026-10-09T13:16 REFUSED supertrend_ema200_trend variant=supertrend_ema200_trend@v2 search=S-0131 symbol=BTCUSD: no finding: best st_len 10→20: d +0.06R < 0.10 p=0.125 (48 tried in the family)
- 2026-10-09T13:16 SEARCH supertrend_ema200_trend variant=supertrend_ema200_trend@v2 search=S-0132 symbol=XAUUSD: specialize on XAUUSD (251 parent trades), 2 tracks
- 2026-10-09T13:16 REFUSED supertrend_ema200_trend variant=supertrend_ema200_trend@v2 search=S-0132 symbol=XAUUSD: no finding: best st_mult 3.0→5.0: d +0.04R < 0.10 p=0.361 (58 tried in the family)
- 2026-10-09T14:41 SEARCH orb_dynamic_range variant=orb_dynamic_range@v1 search=S-0133: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 2 tracks
- 2026-10-09T14:42 REFUSED orb_dynamic_range variant=orb_dynamic_range@v1 search=S-0133: no finding: best rr 2.0→4.0: d +0.04R < 0.10 p=0.0507 (11 tried in the family)
- 2026-10-09T14:47 SEARCH ichimoku_intraday variant=ichimoku_intraday@v1 search=S-0134: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 4 tracks
- 2026-10-09T14:48 REFUSED ichimoku_intraday variant=ichimoku_intraday@v1 search=S-0134: no finding: best -XAUUSD@M15: d +0.03R < 0.10 p=0.00568 (10 tried in the family)
- 2026-10-09T14:48 SEARCH nas100_midday_long variant=nas100_midday_long@v1 search=S-0135: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 2 tracks
- 2026-10-09T14:48 REFUSED nas100_midday_long variant=nas100_midday_long@v1 search=S-0135: no finding: best sl_atr 3.0→4.0: d +0.00R < 0.10 p=0.33 (6 tried in the family)
- 2026-10-09T14:48 SEARCH opening_range_breakout variant=opening_range_breakout@v1 search=S-0136: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 2 tracks
- 2026-10-09T14:48 REFUSED opening_range_breakout variant=opening_range_breakout@v1 search=S-0136: no finding: best target_r 0.5→1.5: d +0.00R < 0.10 p=1 (11 tried in the family)
- 2026-10-09T16:00 SEARCH ema200_adx_gold_cross variant=ema200_adx_gold_cross@v1 search=S-0137: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 2 tracks
- 2026-10-09T16:04 REFUSED ema200_adx_gold_cross variant=ema200_adx_gold_cross@v1 search=S-0137: no finding: best sl_atr 1.25→1.05: d +0.05R < 0.10 p=0.0228 (28 tried in the family)
- 2026-10-09T16:14 SEARCH xauusd_h4_donchian variant=xauusd_h4_donchian@v1 search=S-0138: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 1 tracks
- 2026-10-09T16:14 REFUSED xauusd_h4_donchian variant=xauusd_h4_donchian@v1 search=S-0138: no finding: best sl_atr 2.0→2.5: d +0.08R < 0.10 p=0.28 (13 tried in the family)
- 2026-10-09T17:12 SEARCH xauusd_h4_breakout_ema variant=xauusd_h4_breakout_ema@v1 search=S-0139: IS 2021-04-01..2024-09-30, OOS ..2026-04-01, 1 tracks
- 2026-10-09T17:12 REFUSED xauusd_h4_breakout_ema variant=xauusd_h4_breakout_ema@v1 search=S-0139: no finding: best sl_atr 2.0→1.75: d +0.01R < 0.10 p=0.457 (15 tried in the family)

## Out of sample

no search has reached out of sample yet

## Finalists: plateau or spike (tools audit A-27)

score = the mean E of the finalist's grid neighbours / its own E (>= 0.7 = a plateau, kept); ranks = Spearman of IS vs OOS E over the parent, the finalist and its neighbours (>= 0.5: the ranking holds).

no finalist with a tuned value yet

## CPCV: does the selection hold on purged paths? (tools audit A-28)

The search's choice redone on every split of the window into N groups with K test groups (purged, embargoed); paths = C(N-1, K-1) out-of-sample paths; kept when the pick beats the parent on enough of them.

no search has reached CPCV yet

## Candidates of the latest search (S-0139)

registry rows: screened 11, candidate 4; the first in order:
- X-01309 screened sl_atr 2.0→3.0: d -0.069, p 0.61
- X-01310 screened sl_atr 2.0→1.0: d -0.097, p 0.66
- X-01311 screened tp_r 2.0→1.0: d -0.098, p 0.7
- X-01312 screened tp_r 2.0→3.0: d -0.110, p 0.67
- X-01313 screened channel 20→10: d -0.126, p 0.75
- X-01314 screened channel 20→55: d -0.156, p 0.85
- X-01315 screened sl_atr 2.0→1.5: d -0.164, p 0.75
- X-01316 screened sl_atr 2.0→2.25: d -0.173, p 0.86
