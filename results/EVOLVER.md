# EVOLVER · 2026-10-01

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** no
- **searching:** S-0027 squeeze_breakout@v1, stage candidates, since 2026-10-01T20:07, 236 backtests (30 from backfill cells), 30 queued

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T15:52 | refused | 0.69 | 98 | 7 | no finding: best -XTIUSD (symbol): d +0.07R < 0.15 p=0.00164 (11 tried in the family) |
| ema_pullback | ema_pullback@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T17:29 | refused | 1.59 | 348 | 30 | no finding: best -XTIUSD (symbol): d +0.02R < 0.15 p=0.0011 (38 tried in the family) |
| index_orb | index_orb@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T17:37 | refused | 0.12 | 12 | 2 | no finding: best range_minutes 5→15: d +0.07R < 0.15 p=0.219 (7 tried in the family) |
| intraday_momentum | intraday_momentum@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T17:54 | refused | 0.26 | 40 | 6 | no finding: best entry_time 15:30→15:00: d +0.11R < 0.15 p=0.0231 (9 tried in the family) |
| london_breakout | london_breakout@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T18:23 | refused | 0.47 | 84 | 12 | no finding: best +trend_h1_l: d +0.03R < 0.15 p=0.0758 (9 tried in the family) |
| london_breakout_au | london_breakout_au@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T18:37 | refused | 0.21 | 28 | 4 | no finding: best +adx_min: d +0.06R < 0.15 p=0.026 (9 tried in the family) |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T19:16 | refused | 0.64 | 117 | 12 | no finding: best -EURUSD@M5: d +0.03R < 0.15 p=0.0123 (13 tried in the family) |
| rsi2_reversion | rsi2_reversion@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T20:06 | refused | 0.82 | 172 | 18 | no finding: best -M15 (timeframe): d +0.02R < 0.15 p=0.0329 (33 tried in the family) |
| squeeze_breakout | squeeze_breakout@v1 · 2025-04-01 · costs_v2 | 2026-10-01T12:39 | refused | 0.14 | 15 | 0 | evidence (IS): parent n=656, E -0.08 ±0.11R; needs ≥100 trades and ±≤0.10R |
| supertrend_adx | supertrend_adx@v1 · 2025-04-01 · costs_v2 | 2026-10-01T13:44 | refused | 1.08 | 120 | 0 | no finding: best +adx_rising d +0.17R p=0.132 (BH cut 0 over 18 tried) |
| vwap_reversion | vwap_reversion@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T15:10 | refused | 0.39 | 48 | 8 | no finding: best -XAUUSD (symbol): d +0.11R < 0.15 p=0.00028 (15 tried in the family) |

## Last 30 events

- 2026-10-01T11:30 SEARCH london_breakout_au variant=london_breakout_au@v1 search=S-0012: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 2 tracks
- 2026-10-01T11:32 REFUSED london_breakout_au variant=london_breakout_au@v1 search=S-0012: evidence (IS): parent n=158, E +0.04 ±0.23R; needs ≥100 trades and ±≤0.10R
- 2026-10-01T11:32 SEARCH pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0013: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 6 tracks
- 2026-10-01T11:36 REFUSED pdh_pdl_sweep variant=pdh_pdl_sweep@v1 search=S-0013: evidence (IS): parent n=662, E -0.24 ±0.11R; needs ≥100 trades and ±≤0.10R
- 2026-10-01T11:36 SEARCH rsi2_reversion variant=rsi2_reversion@v1 search=S-0014: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 9 tracks
- 2026-10-01T12:30 REFUSED rsi2_reversion variant=rsi2_reversion@v1 search=S-0014: no finding: best sl_atr 2.0→2.25 d +0.01R p=0.0026 (BH cut 0.00654 over 20 tried)
- 2026-10-01T12:31 SEARCH squeeze_breakout variant=squeeze_breakout@v1 search=S-0015: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 15 tracks
- 2026-10-01T12:39 REFUSED squeeze_breakout variant=squeeze_breakout@v1 search=S-0015: evidence (IS): parent n=656, E -0.08 ±0.11R; needs ≥100 trades and ±≤0.10R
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

## Out of sample

no search has reached out of sample yet

## Candidates of the latest search (S-0027)

registry rows: screened 8; the first in order:
- X-00163 screened kc_mult 1.5→2.0: d +0.008, p 0.43
- X-00164 screened rr 2.0→1.5: d +0.004, p 0.42
- X-00165 screened rr 2.0→2.5: d +0.002, p 0.44
- X-00166 screened +mom_l: d +0.000, p 1
- X-00167 screened +mom_s: d +0.000, p 1
- X-00168 screened sl_atr 1.5→1.25: d -0.013, p 0.71
- X-00169 screened kc_mult 1.5→1.25: d -0.038, p 0.74
- X-00170 screened min_squeeze_bars 6→10: d -0.041, p 0.87
