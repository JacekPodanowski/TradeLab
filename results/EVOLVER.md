# EVOLVER · 2026-10-01

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** no
- **searching:** S-0031 donchian_trend@v1 on XAUUSD, stage screen, since 2026-10-01T22:37, 14 backtests (0 from backfill cells), 10 queued

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T15:52 | refused | 0.69 | 98 | 7 | no finding: best -XTIUSD (symbol): d +0.07R < 0.15 p=0.00164 (11 tried in the family) |
| donchian_trend>BTCUSD | donchian_trend@v1>BTCUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:37 | refused | 0.12 | 32 | 0 | no finding: best adx_min 18→16: d +0.02R < 0.15 p=0.0975 (31 tried in the family) |
| donchian_trend>XTIUSD | donchian_trend@v1>XTIUSD · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T22:29 | refused | 0.11 | 32 | 0 | no finding: best channel 20→10: d +0.06R < 0.15 p=0.00418 (21 tried in the family) |
| ema_pullback | ema_pullback@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T17:29 | refused | 1.59 | 348 | 30 | no finding: best -XTIUSD (symbol): d +0.02R < 0.15 p=0.0011 (38 tried in the family) |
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

- 2026-10-01T12:40 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0016: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 12 tracks
- 2026-10-01T13:44 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0016: no finding: best +adx_rising d +0.17R p=0.132 (BH cut 0 over 18 tried)
- 2026-10-01T13:45 SEARCH vwap_reversion variant=vwap_reversion@v1 search=S-0017: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 4 tracks
- 2026-10-01T14:46 SEARCH vwap_reversion variant=vwap_reversion@v1 search=S-0018: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 4 tracks
- 2026-10-01T15:10 REFUSED vwap_reversion variant=vwap_reversion@v1 search=S-0018: no finding: best -XAUUSD (symbol): d +0.11R < 0.15 p=0.00028 (15 tried in the family)
- 2026-10-01T15:11 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0019: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 6 tracks
- 2026-10-01T15:52 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0019: no finding: best -XTIUSD (symbol): d +0.07R < 0.15 p=0.00164 (11 tried in the family)
- 2026-10-01T15:53 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0020: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 15 tracks
- 2026-10-01T17:29 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0020: no finding: best -XTIUSD (symbol): d +0.02R < 0.15 p=0.0011 (38 tried in the family)
- 2026-10-01T17:30 SEARCH index_orb variant=index_orb@v1 search=S-0021: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 1 tracks
- 2026-10-01T17:37 REFUSED index_orb variant=index_orb@v1 search=S-0021: no finding: best range_minutes 5→15: d +0.07R < 0.15 p=0.219 (7 tried in the family)
- 2026-10-01T17:38 SEARCH intraday_momentum variant=intraday_momentum@v1 search=S-0022: IS 2023-04-01..2025-05-07, OOS ..2026-04-01, 3 tracks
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

## Out of sample

no search has reached out of sample yet

## Candidates of the latest search (S-0030)

registry rows: screened 6, candidate 4; the first in order:
- X-00198 screened +h4_trend_l: d +0.001, p 0.49
- X-00199 screened trail_atr 3.0→3.5: d -0.002, p 0.52
- X-00200 screened trail_atr 3.0→2.5: d -0.003, p 0.52
- X-00201 screened adx_min 18→20: d -0.033, p 0.83
- X-00202 screened channel 20→10: d -0.038, p 0.76
- X-00203 screened sl_atr 2.0→1.5: d -0.060, p 0.83
- X-00204 candidate +h4_trend_s: n 979, d +0.004, p 0.45
- X-00205 candidate channel 20→30: n 934, d +0.015, p 0.3
