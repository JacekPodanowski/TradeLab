# EVOLVER · 2026-10-01

Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).
R per trade; d = the variant minus its parent on the same trades.

- **waits:** no
- **searching:** S-0020 ema_pullback@v1, stage candidates, since 2026-10-01T15:53, 323 backtests (30 from backfill cells), 25 queued

## Last search per family

| family | key | at | outcome | hours | backtests | from cells | why |
|---|---|---|---|---|---|---|---|
| donchian_trend | donchian_trend@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T15:52 | refused | 0.69 | 98 | 7 | no finding: best -XTIUSD (symbol): d +0.07R < 0.15 p=0.00164 (11 tried in the family) |
| ema_pullback | ema_pullback@v1 · 2025-04-01 · costs_v2 | 2026-10-01T11:21 | refused | 1.89 | 180 | 0 | no finding: best sl_pad_atr 0.2→0.3 d +0.02R p=0.0279 (BH cut 0 over 22 tried) |
| index_orb | index_orb@v1 · 2025-04-01 · costs_v2 | 2026-10-01T11:23 | refused | 0.02 | 1 | 0 | evidence (IS): parent n=121, E +0.06 ±0.37R; needs ≥100 trades and ±≤0.10R |
| intraday_momentum | intraday_momentum@v1 · 2025-04-01 · costs_v2 | 2026-10-01T11:25 | refused | 0.03 | 3 | 0 | evidence (IS): parent n=389, E -0.09 ±0.14R; needs ≥100 trades and ±≤0.10R |
| london_breakout | london_breakout@v1 · 2025-04-01 · costs_v2 | 2026-10-01T11:30 | refused | 0.07 | 6 | 0 | evidence (IS): parent n=398, E -0.12 ±0.13R; needs ≥100 trades and ±≤0.10R |
| london_breakout_au | london_breakout_au@v1 · 2025-04-01 · costs_v2 | 2026-10-01T11:32 | refused | 0.03 | 2 | 0 | evidence (IS): parent n=158, E +0.04 ±0.23R; needs ≥100 trades and ±≤0.10R |
| pdh_pdl_sweep | pdh_pdl_sweep@v1 · 2025-04-01 · costs_v2 | 2026-10-01T11:36 | refused | 0.06 | 6 | 0 | evidence (IS): parent n=662, E -0.24 ±0.11R; needs ≥100 trades and ±≤0.10R |
| rsi2_reversion | rsi2_reversion@v1 · 2025-04-01 · costs_v2 | 2026-10-01T12:30 | refused | 0.90 | 99 | 0 | no finding: best sl_atr 2.0→2.25 d +0.01R p=0.0026 (BH cut 0.00654 over 20 tried) |
| squeeze_breakout | squeeze_breakout@v1 · 2025-04-01 · costs_v2 | 2026-10-01T12:39 | refused | 0.14 | 15 | 0 | evidence (IS): parent n=656, E -0.08 ±0.11R; needs ≥100 trades and ±≤0.10R |
| supertrend_adx | supertrend_adx@v1 · 2025-04-01 · costs_v2 | 2026-10-01T13:44 | refused | 1.08 | 120 | 0 | no finding: best +adx_rising d +0.17R p=0.132 (BH cut 0 over 18 tried) |
| vwap_reversion | vwap_reversion@v1 · 2023-04-01 · costs_v2 · ev1 | 2026-10-01T15:10 | refused | 0.39 | 48 | 8 | no finding: best -XAUUSD (symbol): d +0.11R < 0.15 p=0.00028 (15 tried in the family) |

## Last 30 events

- 2026-09-30T20:27 SEARCH supertrend_adx variant=supertrend_adx@v1 search=S-0005: IS 2025-03-01..2025-11-11, OOS ..2026-03-01, 12 tracks
- 2026-09-30T22:30 REFUSED supertrend_adx variant=supertrend_adx@v1 search=S-0005: no finding: best +adx_rising d +0.28R p=0.0491 (BH cut 0 over 9 tried)
- 2026-09-30T22:31 SEARCH vwap_reversion variant=vwap_reversion@v1 search=S-0006: IS 2025-03-01..2025-11-11, OOS ..2026-03-01, 4 tracks
- 2026-10-01T09:08 REFUSED vwap_reversion variant=vwap_reversion@v1 search=S-0006: no finding: best +h1_flat d +0.11R p=0.000356 (BH cut 0.000356 over 7 tried)
- 2026-10-01T09:10 SEARCH donchian_trend variant=donchian_trend@v1 search=S-0007: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 6 tracks
- 2026-10-01T09:25 REFUSED donchian_trend variant=donchian_trend@v1 search=S-0007: evidence (IS): parent n=1131, E -0.03 ±0.11R; needs ≥100 trades and ±≤0.10R
- 2026-10-01T09:28 SEARCH ema_pullback variant=ema_pullback@v1 search=S-0008: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 15 tracks
- 2026-10-01T11:21 REFUSED ema_pullback variant=ema_pullback@v1 search=S-0008: no finding: best sl_pad_atr 0.2→0.3 d +0.02R p=0.0279 (BH cut 0 over 22 tried)
- 2026-10-01T11:22 SEARCH index_orb variant=index_orb@v1 search=S-0009: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 1 tracks
- 2026-10-01T11:23 REFUSED index_orb variant=index_orb@v1 search=S-0009: evidence (IS): parent n=121, E +0.06 ±0.37R; needs ≥100 trades and ±≤0.10R
- 2026-10-01T11:23 SEARCH intraday_momentum variant=intraday_momentum@v1 search=S-0010: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 3 tracks
- 2026-10-01T11:25 REFUSED intraday_momentum variant=intraday_momentum@v1 search=S-0010: evidence (IS): parent n=389, E -0.09 ±0.14R; needs ≥100 trades and ±≤0.10R
- 2026-10-01T11:26 SEARCH london_breakout variant=london_breakout@v1 search=S-0011: IS 2025-04-01..2025-12-12, OOS ..2026-04-01, 6 tracks
- 2026-10-01T11:30 REFUSED london_breakout variant=london_breakout@v1 search=S-0011: evidence (IS): parent n=398, E -0.12 ±0.13R; needs ≥100 trades and ±≤0.10R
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

## Out of sample

no search has reached out of sample yet

## Candidates of the latest search (S-0020)

registry rows: screened 10; the first in order:
- X-00087 screened adx_min 20→21: d +0.001, p 0.45
- X-00088 screened +rsi_confirm_s: d +0.001, p 0.23
- X-00089 screened sl_pad_atr 0.2→0.3: d +0.001, p 0.48
- X-00090 screened -EURUSD@M15: d +0.000, p 0.5
- X-00091 screened +rsi_confirm_l: d -0.003, p 0.97
- X-00092 screened -EURUSD@M30: d -0.003, p 0.71
- X-00093 screened adx_min 20→19: d -0.004, p 0.72
- X-00094 screened sl_pad_atr 0.2→0.1: d -0.007, p 0.78
