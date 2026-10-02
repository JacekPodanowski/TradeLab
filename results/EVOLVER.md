# EVOLVER · 2026-10-02

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** no
- **searching:** S-0087 squeeze_breakout@v1 on XAUUSD, stage screen, since 2026-10-02T19:39, 3 backtests (0 from backfill cells), 33 queued

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:00 | refused | 0.29 | 98 | 0 | no finding: best -XTIUSD (symbol): d +0.07R < 0.10 p=0.00164 (52 tried in the family) |
| donchian_trend>BTCUSD | donchian_trend@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:46 | refused | 0.12 | 32 | 0 | no finding: best adx_min 18→16: d +0.02R < 0.10 p=0.0975 (72 tried in the family) |
| donchian_trend>XAUUSD | donchian_trend@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:54 | refused | 0.12 | 32 | 0 | no finding: best +h4_trend_s: d +0.06R < 0.10 p=0.00262 (82 tried in the family) |
| donchian_trend>XTIUSD | donchian_trend@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T16:39 | refused | 0.11 | 32 | 0 | no finding: best channel 20→10: d +0.06R < 0.10 p=0.00418 (62 tried in the family) |
| ema_pullback | ema_pullback@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:52 | refused | 0.85 | 348 | 0 | no finding: best -XTIUSD (symbol): d +0.02R < 0.10 p=0.0011 (113 tried in the family) |
| ema_pullback>BTCUSD | ema_pullback@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:05 | refused | 0.17 | 57 | 0 | no finding: best swing_bars 5→8: d +0.03R < 0.10 p=0.00361 (126 tried in the family) |
| ema_pullback>EURUSD | ema_pullback@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:44 | refused | 0.17 | 57 | 0 | no finding: best +fresh_trend: d +0.07R < 0.10 p=0.00776 (172 tried in the family) |
| ema_pullback>NAS100 | ema_pullback@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:14 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.01R < 0.10 p=0.105 (137 tried in the family) |
| ema_pullback>XAUUSD | ema_pullback@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:34 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.02R < 0.10 p=0.0789 (159 tried in the family) |
| ema_pullback>XTIUSD | ema_pullback@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:24 | refused | 0.15 | 51 | 0 | no finding: best +fresh_trend: d +0.04R < 0.10 p=0.0848 (148 tried in the family) |
| index_orb | index_orb@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:57 | refused | 0.07 | 12 | 0 | no finding: best range_minutes 5→15: d +0.07R < 0.10 p=0.219 (14 tried in the family) |
| intraday_momentum | intraday_momentum@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:05 | refused | 0.13 | 40 | 0 | no finding: best entry_time 15:30→15:00: p 0.0231 > level 0.000113 (LORD++ test 18, 0 earlier discoveries) (18 tried in the family) |
| london_breakout | london_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:21 | refused | 0.25 | 84 | 0 | no finding: best +trend_h1_l: d +0.03R < 0.10 p=0.0758 (36 tried in the family) |
| london_breakout>EURUSD | london_breakout@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:58 | refused | 0.11 | 28 | 0 | no finding: best +trend_h1_l: d +0.04R < 0.10 p=0.17 (54 tried in the family) |
| london_breakout>GBPUSD | london_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T17:51 | refused | 0.10 | 28 | 0 | no finding: best +trend_h1_l: d +0.07R < 0.10 p=0.0471 (45 tried in the family) |
| london_breakout_au | london_breakout_au@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:28 | refused | 0.10 | 28 | 0 | no finding: best +adx_min: d +0.06R < 0.10 p=0.026 (18 tried in the family) |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T14:48 | refused | 0.32 | 117 | 0 | no finding: best -EURUSD@M5: d +0.03R < 0.10 p=0.0123 (61 tried in the family) |
| pdh_pdl_sweep>EURUSD | pdh_pdl_sweep@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:14 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00933 (85 tried in the family) |
| pdh_pdl_sweep>GBPUSD | pdh_pdl_sweep@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:06 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00451 (73 tried in the family) |
| pdh_pdl_sweep>XAUUSD | pdh_pdl_sweep@v1>XAUUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:21 | refused | 0.11 | 34 | 0 | no finding: best +rsi_div_l: d +0.00R < 0.10 p=0.16 (96 tried in the family) |
| rsi2_reversion | rsi2_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:16 | refused | 0.45 | 172 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0329 (81 tried in the family) |
| rsi2_reversion>EURUSD | rsi2_reversion@v1>EURUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:34 | refused | 0.22 | 52 | 0 | no finding: best +not_strong_trend: d +0.02R < 0.10 p=0.0292 (93 tried in the family) |
| rsi2_reversion>GBPUSD | rsi2_reversion@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:45 | refused | 0.17 | 51 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0533 (105 tried in the family) |
| rsi2_reversion>USDJPY | rsi2_reversion@v1>USDJPY · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T18:56 | refused | 0.15 | 49 | 0 | no finding: best -M15 (timeframe): d +0.01R < 0.10 p=0.137 (116 tried in the family) |
| squeeze_breakout | squeeze_breakout@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T15:56 | refused | 0.67 | 266 | 0 | no finding: best min_squeeze_bars 6→3: d +0.02R < 0.10 p=0.0479 (76 tried in the family) |
| squeeze_breakout>BTCUSD | squeeze_breakout@v1>BTCUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:06 | refused | 0.14 | 49 | 0 | no finding: best kc_mult 1.5→2.0: d +0.07R < 0.10 p=0.0505 (87 tried in the family) |
| squeeze_breakout>GBPUSD | squeeze_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:26 | refused | 0.14 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.06R < 0.10 p=0.0564 (107 tried in the family) |
| squeeze_breakout>NAS100 | squeeze_breakout@v1>NAS100 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:16 | refused | 0.14 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.01R < 0.10 p=0.399 (97 tried in the family) |
| squeeze_breakout>XAUUSD | squeeze_breakout@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:31 | refused | 0.15 | 48 | 0 | no finding: best kc_mult 1.5→1.25: d +0.14R < 0.15 p=0.0906 (64 tried in the family) |
| squeeze_breakout>XTIUSD | squeeze_breakout@v1>XTIUSD · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T19:38 | refused | 0.17 | 49 | 0 | no finding: best -M15 (timeframe): p 0.0173 > level 1.76e-05 (LORD++ test 118, 0 earlier discoveries) (118 tried in the family) |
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

- 2026-10-02T17:24 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0072 symbol=XTIUSD: no finding: best +fresh_trend: d +0.04R < 0.10 p=0.0848 (148 tried in the family)
- 2026-10-02T17:25 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0073 symbol=XAUUSD: specialize on XAUUSD (1114 parent trades), 3 tracks
- 2026-10-02T17:34 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0073 symbol=XAUUSD: no finding: best swing_bars 5→8: d +0.02R < 0.10 p=0.0789 (159 tried in the family)
- 2026-10-02T17:34 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0074 symbol=EURUSD: specialize on EURUSD (1085 parent trades), 3 tracks
- 2026-10-02T17:44 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0074 symbol=EURUSD: no finding: best +fresh_trend: d +0.07R < 0.10 p=0.00776 (172 tried in the family)
- 2026-10-02T17:45 SEARCH london_breakout variant=london_breakout@v1 search=S-0075 symbol=GBPUSD: specialize on GBPUSD (412 parent trades), 2 tracks
- 2026-10-02T17:51 REFUSED london_breakout variant=london_breakout@v1 search=S-0075 symbol=GBPUSD: no finding: best +trend_h1_l: d +0.07R < 0.10 p=0.0471 (45 tried in the family)
- 2026-10-02T17:51 SEARCH london_breakout variant=london_breakout@v1 search=S-0076 symbol=EURUSD: specialize on EURUSD (382 parent trades), 2 tracks
- 2026-10-02T17:58 REFUSED london_breakout variant=london_breakout@v1 search=S-0076 symbol=EURUSD: no finding: best +trend_h1_l: d +0.04R < 0.10 p=0.17 (54 tried in the family)
- 2026-10-02T17:58 SEARCH pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0077 symbol=GBPUSD: specialize on GBPUSD (830 parent trades), 2 tracks
- 2026-10-02T18:06 REFUSED pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0077 symbol=GBPUSD: no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00451 (73 tried in the family)
- 2026-10-02T18:06 SEARCH pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0078 symbol=EURUSD: specialize on EURUSD (776 parent trades), 2 tracks
- 2026-10-02T18:14 REFUSED pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0078 symbol=EURUSD: no finding: best -M5 (timeframe): d +0.10R < 0.10 p=0.00933 (85 tried in the family)
- 2026-10-02T18:14 SEARCH pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0079 symbol=XAUUSD: specialize on XAUUSD (704 parent trades), 2 tracks
- 2026-10-02T18:21 REFUSED pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0079 symbol=XAUUSD: no finding: best +rsi_div_l: d +0.00R < 0.10 p=0.16 (96 tried in the family)
- 2026-10-02T18:21 SEARCH rsi2_reversion variant=rsi2_reversion@v1 search=S-0080 symbol=EURUSD: specialize on EURUSD (2340 parent trades), 3 tracks
- 2026-10-02T18:34 REFUSED rsi2_reversion variant=rsi2_reversion@v1 search=S-0080 symbol=EURUSD: no finding: best +not_strong_trend: d +0.02R < 0.10 p=0.0292 (93 tried in the family)
- 2026-10-02T18:35 SEARCH rsi2_reversion variant=rsi2_reversion@v1 search=S-0081 symbol=GBPUSD: specialize on GBPUSD (2304 parent trades), 3 tracks
- 2026-10-02T18:45 REFUSED rsi2_reversion variant=rsi2_reversion@v1 search=S-0081 symbol=GBPUSD: no finding: best -M15 (timeframe): d +0.02R < 0.10 p=0.0533 (105 tried in the family)
- 2026-10-02T18:47 SEARCH rsi2_reversion variant=rsi2_reversion@v1 search=S-0082 symbol=USDJPY: specialize on USDJPY (2258 parent trades), 3 tracks
- 2026-10-02T18:56 REFUSED rsi2_reversion variant=rsi2_reversion@v1 search=S-0082 symbol=USDJPY: no finding: best -M15 (timeframe): d +0.01R < 0.10 p=0.137 (116 tried in the family)
- 2026-10-02T18:57 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0083 symbol=BTCUSD: specialize on BTCUSD (790 parent trades), 3 tracks
- 2026-10-02T19:06 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0083 symbol=BTCUSD: no finding: best kc_mult 1.5→2.0: d +0.07R < 0.10 p=0.0505 (87 tried in the family)
- 2026-10-02T19:08 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0084 symbol=NAS100: specialize on NAS100 (389 parent trades), 3 tracks
- 2026-10-02T19:16 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0084 symbol=NAS100: no finding: best min_squeeze_bars 6→3: d +0.01R < 0.10 p=0.399 (97 tried in the family)
- 2026-10-02T19:18 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0085 symbol=GBPUSD: specialize on GBPUSD (338 parent trades), 3 tracks
- 2026-10-02T19:26 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0085 symbol=GBPUSD: no finding: best min_squeeze_bars 6→3: d +0.06R < 0.10 p=0.0564 (107 tried in the family)
- 2026-10-02T19:28 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0086 symbol=XTIUSD: specialize on XTIUSD (320 parent trades), 3 tracks
- 2026-10-02T19:38 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0086 symbol=XTIUSD: no finding: best -M15 (timeframe): p 0.0173 > level 1.76e-05 (LORD++ test 118, 0 earlier discoveries) (118 tried in the family)
- 2026-10-02T19:39 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0087 symbol=XAUUSD: specialize on XAUUSD (305 parent trades), 3 tracks

## Out of sample

no search has reached out of sample yet

## Candidates of the latest search (S-0086)

registry rows: screened 7, candidate 4; the first in order:
- X-00799 screened +mom_l: d +0.000, p 1
- X-00800 screened +mom_s: d +0.000, p 1
- X-00801 screened min_squeeze_bars 6→3: d -0.011, p 0.57
- X-00802 screened rr 2.0→1.5: d -0.027, p 0.7
- X-00803 screened kc_mult 1.5→2.0: d -0.101, p 0.8
- X-00804 screened min_squeeze_bars 6→10: d -0.121, p 0.86
- X-00805 screened kc_mult 1.5→1.25: d -0.260, p 0.93
- X-00806 candidate rr 2.0→2.5: n 320, d +0.014, p 0.27
