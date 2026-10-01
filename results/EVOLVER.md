# EVOLVER · 2026-10-01

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** no
- **searching:** S-0037 london_breakout@v1 on GBPUSD, stage candidates, since 2026-10-01T23:35, 28 backtests (0 from backfill cells), 0 queued

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T15:52 | refused | 0.69 | 98 | 7 | no finding: best -XTIUSD (symbol): d +0.07R < 0.15 p=0.00164 (11 tried in the family) |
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
| london_breakout_au | london_breakout_au@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T18:37 | refused | 0.21 | 28 | 4 | no finding: best +adx_min: d +0.06R < 0.15 p=0.026 (9 tried in the family) |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T19:16 | refused | 0.64 | 117 | 12 | no finding: best -EURUSD@M5: d +0.03R < 0.15 p=0.0123 (13 tried in the family) |
| rsi2_reversion | rsi2_reversion@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T20:06 | refused | 0.82 | 172 | 18 | no finding: best -M15 (timeframe): d +0.02R < 0.15 p=0.0329 (33 tried in the family) |
| squeeze_breakout | squeeze_breakout@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T21:44 | refused | 1.62 | 266 | 30 | no finding: best min_squeeze_bars 6→3: d +0.02R < 0.15 p=0.0479 (12 tried in the family) |
| supertrend_adx | supertrend_adx@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:22 | refused | 0.63 | 235 | 19 | no finding: best +adx_rising: d +0.13R < 0.15 p=0.0552 (31 tried in the family) |
| vwap_reversion | vwap_reversion@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T15:10 | refused | 0.39 | 48 | 8 | no finding: best -XAUUSD (symbol): d +0.11R < 0.15 p=0.00028 (15 tried in the family) |

## Last 30 events

- 2026-10-01T17:54 REFUSED intraday_momentum variant=intraday_momentum@v1 search=S-0022: no finding: best entry_time 15:30→15:00: d +0.11R < 0.15 p=0.0231 (9 tried in the family)
- 2026-10-01T17:55 SEARCH london_breakout variant=london_breakout@v1 search=S-0023: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 6 tracks
- 2026-10-01T18:23 REFUSED london_breakout variant=london_breakout@v1 search=S-0023: no finding: best +trend_h1_l: d +0.03R < 0.15 p=0.0758 (9 tried in the family)
- 2026-10-01T18:24 SEARCH london_breakout_au variant=london_breakout_au@v1 search=S-0024: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 2 tracks
- 2026-10-01T18:37 REFUSED london_breakout_au variant=london_breakout_au@v1 search=S-0024: no finding: best +adx_min: d +0.06R < 0.15 p=0.026 (9 tried in the family)
- 2026-10-01T18:38 SEARCH pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0025: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 6 tracks
- 2026-10-01T19:16 REFUSED pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0025: no finding: best -EURUSD@M5: d +0.03R < 0.15 p=0.0123 (13 tried in the family)
- 2026-10-01T19:17 SEARCH rsi2_reversion variant=rsi2_reversion@v1 search=S-0026: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 9 tracks
- 2026-10-01T20:06 REFUSED rsi2_reversion variant=rsi2_reversion@v1 search=S-0026: no finding: best -M15 (timeframe): d +0.02R < 0.15 p=0.0329 (33 tried in the family)
- 2026-10-01T20:07 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0027: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 15 tracks
- 2026-10-01T21:44 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0027: no finding: best min_squeeze_bars 6→3: d +0.02R < 0.15 p=0.0479 (12 tried in the family)
- 2026-10-01T21:45 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0028: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 12 tracks
- 2026-10-01T22:22 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0028: no finding: best +adx_rising: d +0.13R < 0.15 p=0.0552 (31 tried in the family)
- 2026-10-01T22:23 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0029 symbol=XTIUSD: specialize on XTIUSD (1137 parent trades), 2 tracks
- 2026-10-01T22:29 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0029 symbol=XTIUSD: no finding: best channel 20→10: d +0.06R < 0.15 p=0.00418 (21 tried in the family)
- 2026-10-01T22:30 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0030 symbol=BTCUSD: specialize on BTCUSD (1108 parent trades), 2 tracks
- 2026-10-01T22:37 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0030 symbol=BTCUSD: no finding: best adx_min 18→16: d +0.02R < 0.15 p=0.0975 (31 tried in the family)
- 2026-10-01T22:37 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0031 symbol=XAUUSD: specialize on XAUUSD (990 parent trades), 2 tracks
- 2026-10-01T22:44 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0031 symbol=XAUUSD: no finding: best +h4_trend_s: d +0.06R < 0.15 p=0.00262 (41 tried in the family)
- 2026-10-01T22:45 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0032 symbol=BTCUSD: specialize on BTCUSD (2020 parent trades), 3 tracks
- 2026-10-01T22:55 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0032 symbol=BTCUSD: no finding: best swing_bars 5→8: d +0.03R < 0.15 p=0.00361 (51 tried in the family)
- 2026-10-01T22:56 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0033 symbol=NAS100: specialize on NAS100 (1227 parent trades), 3 tracks
- 2026-10-01T23:05 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0033 symbol=NAS100: no finding: best swing_bars 5→8: d +0.01R < 0.15 p=0.105 (62 tried in the family)
- 2026-10-01T23:05 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0034 symbol=XTIUSD: specialize on XTIUSD (1210 parent trades), 3 tracks
- 2026-10-01T23:14 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0034 symbol=XTIUSD: no finding: best +fresh_trend: d +0.04R < 0.15 p=0.0848 (73 tried in the family)
- 2026-10-01T23:15 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0035 symbol=XAUUSD: specialize on XAUUSD (1114 parent trades), 3 tracks
- 2026-10-01T23:24 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0035 symbol=XAUUSD: no finding: best swing_bars 5→8: d +0.02R < 0.15 p=0.0789 (84 tried in the family)
- 2026-10-01T23:24 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0036 symbol=EURUSD: specialize on EURUSD (1085 parent trades), 3 tracks
- 2026-10-01T23:34 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0036 symbol=EURUSD: no finding: best +fresh_trend: d +0.07R < 0.15 p=0.00776 (97 tried in the family)
- 2026-10-01T23:35 SEARCH london_breakout variant=london_breakout@v1 search=S-0037 symbol=GBPUSD: specialize on GBPUSD (412 parent trades), 2 tracks

## Out of sample

no search has reached out of sample yet

## Candidates of the latest search (S-0037)

registry rows: screened 6; the first in order:
- X-00277 screened +adx_min: d +0.000, p 0.5
- X-00278 screened max_range_atr 1.2→1.1: d +0.000, p 1
- X-00279 screened max_range_atr 1.2→1.3: d +0.000, p 1
- X-00280 screened buffer_atr 0.1→0.15: d -0.000, p 0.51
- X-00281 screened +trend_h1_s: d -0.015, p 0.62
- X-00282 screened rr 1.5→1.25: d -0.021, p 0.78
