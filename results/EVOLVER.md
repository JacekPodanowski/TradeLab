# EVOLVER · 2026-10-02

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** no
- **searching:** S-0058 ema_pullback@v1, stage screen, since 2026-10-02T13:01, 227 backtests (0 from backfill cells), 36 queued

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:00 | refused | 0.29 | 98 | 0 | no finding: best -XTIUSD (symbol): d +0.07R < 0.10 p=0.00164 (52 tried in the family) |
| donchian_trend>BTCUSD | donchian_trend@v1>BTCUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:37 | refused | 0.12 | 32 | 0 | no finding: best adx_min 18→16: d +0.02R < 0.15 p=0.0975 (31 tried in the family) |
| donchian_trend>XAUUSD | donchian_trend@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:44 | refused | 0.12 | 32 | 0 | no finding: best +h4_trend_s: d +0.06R < 0.15 p=0.00262 (41 tried in the family) |
| donchian_trend>XTIUSD | donchian_trend@v1>XTIUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:29 | refused | 0.11 | 32 | 0 | no finding: best channel 20→10: d +0.06R < 0.15 p=0.00418 (21 tried in the family) |
| ema_pullback | ema_pullback@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T17:29 | refused | 1.59 | 348 | 30 | no finding: best -XTIUSD (symbol): d +0.02R < 0.15 p=0.0011 (38 tried in the family) |
| ema_pullback>BTCUSD | ema_pullback@v1>BTCUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:55 | refused | 0.17 | 57 | 0 | no finding: best swing_bars 5→8: d +0.03R < 0.15 p=0.00361 (51 tried in the family) |
| ema_pullback>EURUSD | ema_pullback@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:34 | refused | 0.17 | 57 | 0 | no finding: best +fresh_trend: d +0.07R < 0.15 p=0.00776 (97 tried in the family) |
| ema_pullback>NAS100 | ema_pullback@v1>NAS100 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:05 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.01R < 0.15 p=0.105 (62 tried in the family) |
| ema_pullback>XAUUSD | ema_pullback@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:24 | refused | 0.15 | 51 | 0 | no finding: best swing_bars 5→8: d +0.02R < 0.15 p=0.0789 (84 tried in the family) |
| ema_pullback>XTIUSD | ema_pullback@v1>XTIUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:14 | refused | 0.15 | 51 | 0 | no finding: best +fresh_trend: d +0.04R < 0.15 p=0.0848 (73 tried in the family) |
| index_orb | index_orb@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T17:37 | refused | 0.12 | 12 | 2 | no finding: best range_minutes 5→15: d +0.07R < 0.15 p=0.219 (7 tried in the family) |
| intraday_momentum | intraday_momentum@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T17:54 | refused | 0.26 | 40 | 6 | no finding: best entry_time 15:30→15:00: d +0.11R < 0.15 p=0.0231 (9 tried in the family) |
| london_breakout | london_breakout@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T18:23 | refused | 0.47 | 84 | 12 | no finding: best +trend_h1_l: d +0.03R < 0.15 p=0.0758 (9 tried in the family) |
| london_breakout>EURUSD | london_breakout@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:49 | refused | 0.11 | 28 | 0 | no finding: best +trend_h1_l: d +0.04R < 0.15 p=0.17 (27 tried in the family) |
| london_breakout>GBPUSD | london_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:41 | refused | 0.11 | 28 | 0 | no finding: best +trend_h1_l: d +0.07R < 0.15 p=0.0471 (18 tried in the family) |
| london_breakout_au | london_breakout_au@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T18:37 | refused | 0.21 | 28 | 4 | no finding: best +adx_min: d +0.06R < 0.15 p=0.026 (9 tried in the family) |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T19:16 | refused | 0.64 | 117 | 12 | no finding: best -EURUSD@M5: d +0.03R < 0.15 p=0.0123 (13 tried in the family) |
| pdh_pdl_sweep>EURUSD | pdh_pdl_sweep@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:05 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.15 p=0.00933 (37 tried in the family) |
| pdh_pdl_sweep>GBPUSD | pdh_pdl_sweep@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T23:57 | refused | 0.12 | 34 | 0 | no finding: best -M5 (timeframe): d +0.10R < 0.15 p=0.00451 (25 tried in the family) |
| pdh_pdl_sweep>XAUUSD | pdh_pdl_sweep@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:13 | refused | 0.12 | 34 | 0 | no finding: best +rsi_div_l: d +0.00R < 0.15 p=0.16 (48 tried in the family) |
| rsi2_reversion | rsi2_reversion@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T20:06 | refused | 0.82 | 172 | 18 | no finding: best -M15 (timeframe): d +0.02R < 0.15 p=0.0329 (33 tried in the family) |
| rsi2_reversion>EURUSD | rsi2_reversion@v1>EURUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:23 | refused | 0.16 | 52 | 0 | no finding: best +not_strong_trend: d +0.02R < 0.15 p=0.0292 (45 tried in the family) |
| rsi2_reversion>GBPUSD | rsi2_reversion@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:34 | refused | 0.16 | 51 | 0 | no finding: best -M15 (timeframe): d +0.02R < 0.15 p=0.0533 (57 tried in the family) |
| rsi2_reversion>USDJPY | rsi2_reversion@v1>USDJPY · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:43 | refused | 0.14 | 49 | 0 | no finding: best -M15 (timeframe): d +0.01R < 0.15 p=0.137 (68 tried in the family) |
| squeeze_breakout | squeeze_breakout@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T21:44 | refused | 1.62 | 266 | 30 | no finding: best min_squeeze_bars 6→3: d +0.02R < 0.15 p=0.0479 (12 tried in the family) |
| squeeze_breakout>BTCUSD | squeeze_breakout@v1>BTCUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T00:52 | refused | 0.14 | 49 | 0 | no finding: best kc_mult 1.5→2.0: d +0.07R < 0.15 p=0.0505 (23 tried in the family) |
| squeeze_breakout>GBPUSD | squeeze_breakout@v1>GBPUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:11 | refused | 0.15 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.06R < 0.15 p=0.0564 (43 tried in the family) |
| squeeze_breakout>NAS100 | squeeze_breakout@v1>NAS100 · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:02 | refused | 0.15 | 48 | 0 | no finding: best min_squeeze_bars 6→3: d +0.01R < 0.15 p=0.399 (33 tried in the family) |
| squeeze_breakout>XAUUSD | squeeze_breakout@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:31 | refused | 0.15 | 48 | 0 | no finding: best kc_mult 1.5→1.25: d +0.14R < 0.15 p=0.0906 (64 tried in the family) |
| squeeze_breakout>XTIUSD | squeeze_breakout@v1>XTIUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:21 | refused | 0.15 | 49 | 0 | no finding: best -M15 (timeframe): d +0.12R < 0.15 p=0.0173 (54 tried in the family) |
| supertrend_adx | supertrend_adx@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:22 | refused | 0.63 | 235 | 19 | no finding: best +adx_rising: d +0.13R < 0.15 p=0.0552 (31 tried in the family) |
| supertrend_adx>BTCUSD | supertrend_adx@v1>BTCUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:49 | refused | 0.14 | 47 | 0 | no finding: best +adx_rising: d +0.09R < 0.15 p=0.225 (52 tried in the family) |
| supertrend_adx>NAS100 | supertrend_adx@v1>NAS100 · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T02:07 | refused | 0.14 | 42 | 0 | no finding: best +h4_trend_l: d +0.03R < 0.15 p=0.0134 (71 tried in the family) |
| supertrend_adx>XAUUSD | supertrend_adx@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:58 | refused | 0.14 | 47 | 0 | no finding: best +adx_rising: d +0.13R < 0.15 p=0.182 (62 tried in the family) |
| supertrend_adx>XTIUSD | supertrend_adx@v1>XTIUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T01:40 | refused | 0.15 | 48 | 0 | no finding: best +adx_rising: trades 52 of 1095 < 60% (42 tried in the family) |
| vwap_reversion | vwap_reversion@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T12:42 | refused | 1.96 | 48 | 0 | no finding: best -XAUUSD (symbol): trades 552 of 1625 < 60% (37 tried in the family) |
| vwap_reversion>NAS100 | vwap_reversion@v1>NAS100 · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T02:20 | refused | 0.10 | 24 | 0 | no finding: best time_exit 2h→1h: d +0.01R < 0.15 p=0.268 (29 tried in the family) |
| vwap_reversion>XAUUSD | vwap_reversion@v1>XAUUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-02T02:13 | refused | 0.09 | 24 | 0 | no finding: best +h1_flat: d +0.03R < 0.15 p=0.0619 (22 tried in the family) |
| zz_pending_check | zz_pending_check@v1 · 2023-04-01 · costs_v2 · ev2 | 2026-10-02T13:01 | refused | 0.00 | 0 | 0 | evidence (backfill IS): parent n=1, E +0.08 ±-R; needs ≥100 trades |

## Last 30 events

- 2026-10-02T00:34 SEARCH rsi2_reversion variant=rsi2_reversion@v1 search=S-0044 symbol=USDJPY: specialize on USDJPY (2258 parent trades), 3 tracks
- 2026-10-02T00:43 REFUSED rsi2_reversion variant=rsi2_reversion@v1 search=S-0044 symbol=USDJPY: no finding: best -M15 (timeframe): d +0.01R < 0.15 p=0.137 (68 tried in the family)
- 2026-10-02T00:44 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0045 symbol=BTCUSD: specialize on BTCUSD (790 parent trades), 3 tracks
- 2026-10-02T00:52 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0045 symbol=BTCUSD: no finding: best kc_mult 1.5→2.0: d +0.07R < 0.15 p=0.0505 (23 tried in the family)
- 2026-10-02T00:53 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0046 symbol=NAS100: specialize on NAS100 (389 parent trades), 3 tracks
- 2026-10-02T01:02 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0046 symbol=NAS100: no finding: best min_squeeze_bars 6→3: d +0.01R < 0.15 p=0.399 (33 tried in the family)
- 2026-10-02T01:02 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0047 symbol=GBPUSD: specialize on GBPUSD (338 parent trades), 3 tracks
- 2026-10-02T01:11 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0047 symbol=GBPUSD: no finding: best min_squeeze_bars 6→3: d +0.06R < 0.15 p=0.0564 (43 tried in the family)
- 2026-10-02T01:12 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0048 symbol=XTIUSD: specialize on XTIUSD (320 parent trades), 3 tracks
- 2026-10-02T01:21 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0048 symbol=XTIUSD: no finding: best -M15 (timeframe): d +0.12R < 0.15 p=0.0173 (54 tried in the family)
- 2026-10-02T01:22 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0049 symbol=XAUUSD: specialize on XAUUSD (305 parent trades), 3 tracks
- 2026-10-02T01:31 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0049 symbol=XAUUSD: no finding: best kc_mult 1.5→1.25: d +0.14R < 0.15 p=0.0906 (64 tried in the family)
- 2026-10-02T01:31 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0050 symbol=XTIUSD: specialize on XTIUSD (1095 parent trades), 3 tracks
- 2026-10-02T01:40 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0050 symbol=XTIUSD: no finding: best +adx_rising: trades 52 of 1095 < 60% (42 tried in the family)
- 2026-10-02T01:41 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0051 symbol=BTCUSD: specialize on BTCUSD (1031 parent trades), 3 tracks
- 2026-10-02T01:49 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0051 symbol=BTCUSD: no finding: best +adx_rising: d +0.09R < 0.15 p=0.225 (52 tried in the family)
- 2026-10-02T01:50 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0052 symbol=XAUUSD: specialize on XAUUSD (901 parent trades), 3 tracks
- 2026-10-02T01:58 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0052 symbol=XAUUSD: no finding: best +adx_rising: d +0.13R < 0.15 p=0.182 (62 tried in the family)
- 2026-10-02T01:59 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0053 symbol=NAS100: specialize on NAS100 (583 parent trades), 3 tracks
- 2026-10-02T02:07 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0053 symbol=NAS100: no finding: best +h4_trend_l: d +0.03R < 0.15 p=0.0134 (71 tried in the family)
- 2026-10-02T02:08 SEARCH vwap_reversion variant=vwap_reversion@v1 search=S-0054 symbol=XAUUSD: specialize on XAUUSD (1073 parent trades), 2 tracks
- 2026-10-02T02:13 REFUSED vwap_reversion variant=vwap_reversion@v1 search=S-0054 symbol=XAUUSD: no finding: best +h1_flat: d +0.03R < 0.15 p=0.0619 (22 tried in the family)
- 2026-10-02T02:14 SEARCH vwap_reversion variant=vwap_reversion@v1 search=S-0055 symbol=NAS100: specialize on NAS100 (552 parent trades), 2 tracks
- 2026-10-02T02:20 REFUSED vwap_reversion variant=vwap_reversion@v1 search=S-0055 symbol=NAS100: no finding: best time_exit 2h→1h: d +0.01R < 0.15 p=0.268 (29 tried in the family)
- 2026-10-02T10:45 SEARCH vwap_reversion variant=vwap_reversion@v1 search=S-0056: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 4 tracks
- 2026-10-02T12:42 REFUSED vwap_reversion variant=vwap_reversion@v1 search=S-0056: no finding: best -XAUUSD (symbol): trades 552 of 1625 < 60% (37 tried in the family)
- 2026-10-02T12:43 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0057: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 6 tracks
- 2026-10-02T13:00 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0057: no finding: best -XTIUSD (symbol): d +0.07R < 0.10 p=0.00164 (52 tried in the family)
- 2026-10-02T13:01 REFUSED zz_pending_check variant=zz_pending_check@v1: evidence (backfill IS): parent n=1, E +0.08 ±-R; needs ≥100 trades
- 2026-10-02T13:01 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0058: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 15 tracks

## Out of sample

no search has reached out of sample yet

## Candidates of the latest search (S-0057)

registry rows: screened 7, candidate 4; the first in order:
- X-00479 screened trail_atr 3.0→3.5: d +0.002, p 0.46
- X-00480 screened adx_min 18→16: d -0.002, p 0.55
- X-00481 screened channel 20→10: d -0.004, p 0.57
- X-00482 screened adx_min 18→20: d -0.005, p 0.6
- X-00483 screened trail_atr 3.0→2.5: d -0.012, p 0.68
- X-00484 screened +h4_trend_l: d -0.025, p 0.88
- X-00485 screened sl_atr 2.0→1.5: d -0.028, p 0.88
- X-00486 candidate +h4_trend_s: n 2834, d +0.019, p 0.089
