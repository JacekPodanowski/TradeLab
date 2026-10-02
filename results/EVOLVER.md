# EVOLVER · 2026-10-02

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** no
- **searching:** S-0074 ema_pullback@v1 on EURUSD, stage screen, since 2026-10-02T17:34, 23 backtests (0 from backfill cells), 20 queued

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:00 | refused | 0.29 | 98 | 0 | no finding: best -XTIUSD (symbol): d +0.07R < 0.10 p=0.00164 (52 tried in the family) |
| donchian_trend>BTCUSD | donchian_trend@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:46 | refused | 0.12 | 32 | 0 | no finding: best adx_min 18→16: d +0.02R < 0.10 p=0.0975 (72 tried in the family) |
| donchian_trend>XAUUSD | donchian_trend@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:54 | refused | 0.12 | 32 | 0 | no finding: best +h4_trend_s: d +0.06R < 0.10 p=0.00262 (82 tried in the family) |
| donchian_trend>XTIUSD | donchian_trend@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:39 | refused | 0.11 | 32 | 0 | no finding: best channel 20→10: d +0.06R < 0.10 p=0.00418 (62 tried in the family) |
| ema_pullback | ema_pullback@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:52 | refused | 0.85 | 348 | 0 | no finding: best -XTIUSD (symbol): d +0.02R < 0.10 p=0.0011 (113 tried in the family) |
| ema_pullback>BTCUSD | ema_pullback@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:05 | refused | 0.17 | 57 | 0 | no finding: best swing_bars 5→8: d +0.03R < 0.10 p=0.00361 (126 tried in the family) |
| ema_pullback>EURUSD | ema_pullback@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:34 | refused | 0.17 | 57 | 0 | no finding: best +fresh_trend: d +0.07R < 0.15 p=0.00776 (97 tried in the family) |
| ema_pullback>NAS100 | ema_pullback@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:14 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.01R < 0.10 p=0.105 (137 tried in the family) |
| ema_pullback>XAUUSD | ema_pullback@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:34 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.02R < 0.10 p=0.0789 (159 tried in the family) |
| ema_pullback>XTIUSD | ema_pullback@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:24 | refused | 0.15 | 51 | 0 | no finding: best +fresh_trend: d +0.04R < 0.10 p=0.0848 (148 tried in the family) |
| index_orb | index_orb@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:57 | refused | 0.07 | 12 | 0 | no finding: best range_minutes 5→15: d +0.07R < 0.10 p=0.219 (14 tried in the family) |
| intraday_momentum | intraday_momentum@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:05 | refused | 0.13 | 40 | 0 | no finding: best entry_time 15:30→15:00: p 0.0231 > level 0.000113 (LORD++ test 18, 0 earlier discoveries) (18 tried in the family) |
| london_breakout | london_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:21 | refused | 0.25 | 84 | 0 | no finding: best +trend_h1_l: d +0.03R < 0.10 p=0.0758 (36 tried in the family) |
| london_breakout>EURUSD | london_breakout@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:49 | refused | 0.11 | 28 | 0 | no finding: best +trend_h1_l: d +0.04R < 0.15 p=0.17 (27 tried in the family) |
| london_breakout>GBPUSD | london_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:41 | refused | 0.11 | 28 | 0 | no finding: best +trend_h1_l: d +0.07R < 0.15 p=0.0471 (18 tried in the family) |
| london_breakout_au | london_breakout_au@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:28 | refused | 0.10 | 28 | 0 | no finding: best +adx_min: d +0.06R < 0.10 p=0.026 (18 tried in the family) |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:48 | refused | 0.32 | 117 | 0 | no finding: best -EURUSD@M5: d +0.03R < 0.10 p=0.0123 (61 tried in the family) |
| pdh_pdl_sweep>EURUSD | pdh_pdl_sweep@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:05 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.15 p=0.00933 (37 tried in the family) |
| pdh_pdl_sweep>GBPUSD | pdh_pdl_sweep@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:57 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.15 p=0.00451 (25 tried in the family) |
| pdh_pdl_sweep>XAUUSD | pdh_pdl_sweep@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:13 | refused | 0.12 | 34 | 0 | no finding: best +rsi_div_l: d +0.00R < 0.15 p=0.16 (48 tried in the family) |
| rsi2_reversion | rsi2_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:16 | refused | 0.45 | 172 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0329 (81 tried in the family) |
| rsi2_reversion>EURUSD | rsi2_reversion@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:23 | refused | 0.16 | 52 | 0 | no finding: best +not_strong_trend: d +0.02R < 0.15 p=0.0292 (45 tried in the family) |
| rsi2_reversion>GBPUSD | rsi2_reversion@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:34 | refused | 0.16 | 51 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.15 p=0.0533 (57 tried in the family) |
| rsi2_reversion>USDJPY | rsi2_reversion@v1>USDJPY · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:43 | refused | 0.14 | 49 | 0 | no finding: best -M15 (timeframe): d +0.01R < 0.15 p=0.137 (68 tried in the family) |
| squeeze_breakout | squeeze_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:56 | refused | 0.67 | 266 | 0 | no finding: best min_squeeze_bars 6→3: d +0.02R < 0.10 p=0.0479 (76 tried in the family) |
| squeeze_breakout>BTCUSD | squeeze_breakout@v1>BTCUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:52 | refused | 0.14 | 49 | 0 | no finding: best kc_mult 1.5→2.0: d +0.07R < 0.15 p=0.0505 (23 tried in the family) |
| squeeze_breakout>GBPUSD | squeeze_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:11 | refused | 0.15 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.06R < 0.15 p=0.0564 (43 tried in the family) |
| squeeze_breakout>NAS100 | squeeze_breakout@v1>NAS100 · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:02 | refused | 0.15 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.01R < 0.15 p=0.399 (33 tried in the family) |
| squeeze_breakout>XAUUSD | squeeze_breakout@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:31 | refused | 0.15 | 48 | 0 | no finding: best kc_mult 1.5→1.25: d +0.14R < 0.15 p=0.0906 (64 tried in the family) |
| squeeze_breakout>XTIUSD | squeeze_breakout@v1>XTIUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:21 | refused | 0.15 | 49 | 0 | no finding: best -M15 (timeframe): d +0.12R < 0.15 p=0.0173 (54 tried in the family) |
| supertrend_adx | supertrend_adx@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:32 | refused | 0.59 | 235 | 0 | no finding: best +adx_rising: trades 251 of 3610 < 60% (84 tried in the family) |
| supertrend_adx>BTCUSD | supertrend_adx@v1>BTCUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:49 | refused | 0.14 | 47 | 0 | no finding: best +adx_rising: d +0.09R < 0.15 p=0.225 (52 tried in the family) |
| supertrend_adx>NAS100 | supertrend_adx@v1>NAS100 · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T02:07 | refused | 0.14 | 42 | 0 | no finding: best +h4_trend_l: d +0.03R < 0.15 p=0.0134 (71 tried in the family) |
| supertrend_adx>XAUUSD | supertrend_adx@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:58 | refused | 0.14 | 47 | 0 | no finding: best +adx_rising: d +0.13R < 0.15 p=0.182 (62 tried in the family) |
| supertrend_adx>XTIUSD | supertrend_adx@v1>XTIUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:40 | refused | 0.15 | 48 | 0 | no finding: best +adx_rising: trades 52 of 1095 < 60% (42 tried in the family) |
| vwap_reversion | vwap_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T12:42 | refused | 1.96 | 48 | 0 | no finding: best -XAUUSD (symbol): trades 552 of 1625 < 60% (37 tried in the family) |
| vwap_reversion>NAS100 | vwap_reversion@v1>NAS100 · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T02:20 | refused | 0.10 | 24 | 0 | no finding: best time_exit 2h→1h: d +0.01R < 0.15 p=0.268 (29 tried in the family) |
| vwap_reversion>XAUUSD | vwap_reversion@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T02:13 | refused | 0.09 | 24 | 0 | no finding: best +h1_flat: d +0.03R < 0.15 p=0.0619 (22 tried in the family) |
| zz_pending_check | zz_pending_check@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:01 | refused | 0.00 | 0 | 0 | evidence (backfill IS): parent n=1, E +0.08 ±-R; needs ≥100 trades |

## Last 30 events

- 2026-10-02T13:57 REFUSED index_orb variant=index_orb@v1 search=S-0059: no finding: best range_minutes 5→15: d +0.07R < 0.10 p=0.219 (14 tried in the family)
- 2026-10-02T13:58 SEARCH intraday_momentum variant=intraday_momentum@v1 search=S-0060: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 3 tracks
- 2026-10-02T14:05 REFUSED intraday_momentum variant=intraday_momentum@v1 search=S-0060: no finding: best entry_time 15:30→15:00: p 0.0231 > level 0.000113 (LORD++ test 18, 0 earlier discoveries) (18 tried in the family)
- 2026-10-02T14:06 SEARCH london_breakout variant=london_breakout@v1 search=S-0061: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 6 tracks
- 2026-10-02T14:21 REFUSED london_breakout variant=london_breakout@v1 search=S-0061: no finding: best +trend_h1_l: d +0.03R < 0.10 p=0.0758 (36 tried in the family)
- 2026-10-02T14:22 SEARCH london_breakout_au variant=london_breakout_au@v1 search=S-0062: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 2 tracks
- 2026-10-02T14:28 REFUSED london_breakout_au variant=london_breakout_au@v1 search=S-0062: no finding: best +adx_min: d +0.06R < 0.10 p=0.026 (18 tried in the family)
- 2026-10-02T14:29 SEARCH pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0063: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 6 tracks
- 2026-10-02T14:48 REFUSED pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0063: no finding: best -EURUSD@M5: d +0.03R < 0.10 p=0.0123 (61 tried in the family)
- 2026-10-02T14:48 SEARCH rsi2_reversion variant=rsi2_reversion@v1 search=S-0064: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 9 tracks
- 2026-10-02T15:16 REFUSED rsi2_reversion variant=rsi2_reversion@v1 search=S-0064: no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0329 (81 tried in the family)
- 2026-10-02T15:16 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0065: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 15 tracks
- 2026-10-02T15:56 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0065: no finding: best min_squeeze_bars 6→3: d +0.02R < 0.10 p=0.0479 (76 tried in the family)
- 2026-10-02T15:57 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0066: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 12 tracks
- 2026-10-02T16:32 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0066: no finding: best +adx_rising: trades 251 of 3610 < 60% (84 tried in the family)
- 2026-10-02T16:32 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0067 symbol=XTIUSD: specialize on XTIUSD (1137 parent trades), 2 tracks
- 2026-10-02T16:39 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0067 symbol=XTIUSD: no finding: best channel 20→10: d +0.06R < 0.10 p=0.00418 (62 tried in the family)
- 2026-10-02T16:39 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0068 symbol=BTCUSD: specialize on BTCUSD (1108 parent trades), 2 tracks
- 2026-10-02T16:46 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0068 symbol=BTCUSD: no finding: best adx_min 18→16: d +0.02R < 0.10 p=0.0975 (72 tried in the family)
- 2026-10-02T16:47 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0069 symbol=XAUUSD: specialize on XAUUSD (990 parent trades), 2 tracks
- 2026-10-02T16:54 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0069 symbol=XAUUSD: no finding: best +h4_trend_s: d +0.06R < 0.10 p=0.00262 (82 tried in the family)
- 2026-10-02T16:55 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0070 symbol=BTCUSD: specialize on BTCUSD (2020 parent trades), 3 tracks
- 2026-10-02T17:05 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0070 symbol=BTCUSD: no finding: best swing_bars 5→8: d +0.03R < 0.10 p=0.00361 (126 tried in the family)
- 2026-10-02T17:05 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0071 symbol=NAS100: specialize on NAS100 (1227 parent trades), 3 tracks
- 2026-10-02T17:14 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0071 symbol=NAS100: no finding: best swing_bars 5→8: d +0.01R < 0.10 p=0.105 (137 tried in the family)
- 2026-10-02T17:15 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0072 symbol=XTIUSD: specialize on XTIUSD (1210 parent trades), 3 tracks
- 2026-10-02T17:24 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0072 symbol=XTIUSD: no finding: best +fresh_trend: d +0.04R < 0.10 p=0.0848 (148 tried in the family)
- 2026-10-02T17:25 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0073 symbol=XAUUSD: specialize on XAUUSD (1114 parent trades), 3 tracks
- 2026-10-02T17:34 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0073 symbol=XAUUSD: no finding: best swing_bars 5→8: d +0.02R < 0.10 p=0.0789 (159 tried in the family)
- 2026-10-02T17:34 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0074 symbol=EURUSD: specialize on EURUSD (1085 parent trades), 3 tracks

## Out of sample

no search has reached out of sample yet

## Candidates of the latest search (S-0073)

registry rows: screened 7, candidate 4; the first in order:
- X-00656 screened adx_min 20→21: d -0.006, p 0.62
- X-00657 screened adx_min 20→19: d -0.008, p 0.67
- X-00658 screened rr 2.0→1.75: d -0.008, p 0.64
- X-00659 screened rr 2.0→2.25: d -0.028, p 0.9
- X-00660 screened swing_bars 5→3: d -0.031, p 0.96
- X-00661 screened sl_pad_atr 0.2→0.1: d -0.035, p 0.93
- X-00662 screened +fresh_trend: d -0.055, p 0.84
- X-00663 candidate +rsi_confirm_l: n 1108, d -0.001, p 0.65
