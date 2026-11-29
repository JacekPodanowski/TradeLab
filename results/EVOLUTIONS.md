# EVOLUTIONS · 2026-11-12

The evolver's climb (T-69, docs/EVOLUTION.md §4): from a family's best version, every round tries each tune param one step down and up and each optional filter on or off on **train** (and, T-144, up to 3 invented filters: cuts of the trades' own features, judged at 1.5 standard errors), keeps the steps better than the current best (total and R a trade higher, 80-125% of its trades, the gain >= 1 standard error, >= 60% of the years), combines them, and the round's best is evolution e<k>. **Check** (the last 36 months before the holdout) is read once, after the chain: the pick is the latest evolution at least the base's total and R a trade there, on >= 100 trades. Hints = how far the round's starting trades went (MFE, from the backtest's own record): the why of a change, never its judge.

## us_index_preopen_high_opening_drive: C-0359 from us_index_preopen_high_opening_drive@v1 · 2026-11-12 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +77.5R on 1032; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 261 backtests (2 from backfill cells), 0.33 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_min [invented: range100 >= 0.914]; +inv_range20_min [invented: range20 >= 0.858] | +16.3R (+0.022R/tr, 751, score 0.52) | +58.6R (+0.209R/tr, 280, score 2.90) | 23 (invented: range100 >= 0.914, vol <= 0.915, range20 >= 0.858; 65 cuts made) | 2 | losers at +1R first 12%, winners' MFE 1.13R, TP 7%, stops back +1R 20% | yes |
| 2 | e2 | time_exit_bars 29→28 | +58.6R (+0.209R/tr, 280, score 2.90) | +61.1R (+0.218R/tr, 280, score 3.01) | 22 | 1 | losers at +1R first 10%, winners' MFE 1.30R, TP 10%, stops back +1R 20% | yes |
| 3 | e3 | time_exit_bars 28→27 | +61.1R (+0.218R/tr, 280, score 3.01) | +70.3R (+0.251R/tr, 280, score 3.44) | 22 | 1 | losers at +1R first 10%, winners' MFE 1.28R, TP 10%, stops back +1R 20% | yes |
| 4 | e4 | time_exit_bars 27→26 | +70.3R (+0.251R/tr, 280, score 3.44) | +72.1R (+0.258R/tr, 280, score 3.54) | 22 | 1 | losers at +1R first 11%, winners' MFE 1.14R, TP 10%, stops back +1R 20% | yes |
| 5 | e5 | - | +72.1R (+0.258R/tr, 280, score 3.54) | - | 22 | 0 | losers at +1R first 11%, winners' MFE 1.07R, TP 10%, stops back +1R 20% | no |
| 6 (½ step) | e5 | - | +72.1R (+0.258R/tr, 280, score 3.54) | - | 4 | 0 | losers at +1R first 11%, winners' MFE 1.07R, TP 10%, stops back +1R 20% | no |

Check (base: +61.2R (+0.218R/tr, 281, score 2.21)):

- e1 (+inv_range100_min [invented: range100 >= 0.914]; +inv_range20_min [invented: range20 >= 0.858]): train +58.6R (+0.209R/tr, 280, score 2.90), check +6.8R (+0.060R/tr, 113, score 0.43): check score +2.21→+0.43, total +61.2→+6.8R: below the base
- e2 (+inv_range100_min [invented: range100 >= 0.914]; +inv_range20_min [invented: range20 >= 0.858]; time_exit_bars 29→28): train +61.1R (+0.218R/tr, 280, score 3.01), check +7.4R (+0.065R/tr, 113, score 0.46): check score +2.21→+0.46, total +61.2→+7.4R: below the base
- e3 (+inv_range100_min [invented: range100 >= 0.914]; +inv_range20_min [invented: range20 >= 0.858]; time_exit_bars 29→27): train +70.3R (+0.251R/tr, 280, score 3.44), check +6.5R (+0.058R/tr, 113, score 0.41): check score +2.21→+0.41, total +61.2→+6.5R: below the base
- e4 (+inv_range100_min [invented: range100 >= 0.914]; +inv_range20_min [invented: range20 >= 0.858]; time_exit_bars 29→26): train +72.1R (+0.258R/tr, 280, score 3.54), check +4.6R (+0.041R/tr, 113, score 0.29): check score +2.21→+0.29, total +61.2→+4.6R: below the base

## gold_seasonal_donchian: C-0358 from gold_seasonal_donchian@v1 · 2026-11-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +8.5R on 200; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 56 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -12.0R (-0.092R/tr, 131, score -0.79) | - | 22 (invented: trend_d1 >= 2.663, trend >= 2.173, trend_h4 >= 2.294; 17 cuts made) | 0 | losers at +1R first 19%, winners' MFE 1.88R, TP 4%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | -12.0R (-0.092R/tr, 131, score -0.79) | - | 6 | 0 | losers at +1R first 19%, winners' MFE 1.88R, TP 4%, stops back +1R 18% | no |

## bernstein_sma18_reversal_m30: C-0357 from bernstein_sma18_reversal_m30@v1 · 2026-11-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +2.9R on 1307, 5Y +15.2R on 2202; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 54 backtests (1 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -62.7R (-0.019R/tr, 3240, score -3.04) | - | 21 (invented: body >= 1.114, range20 >= 0.584, hour <= 10; 173 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.45R, TP 5%, stops back +1R 0% | no |
| 2 (½ step) | e1 | - | -62.7R (-0.019R/tr, 3240, score -3.04) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.45R, TP 5%, stops back +1R 0% | no |

## xauusd_vol_band_breakout: C-0356 from xauusd_vol_band_breakout@v1 · 2026-11-10 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +22.2R on 772, 5Y +0.3R on 1299; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 53 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -54.6R (-0.031R/tr, 1771, score -1.02) | - | 20 (invented: body >= 1.379, vol >= 1.133, trend >= 2.558; 174 cuts made) | 0 | losers at +1R first 14%, winners' MFE 1.93R, TP 0%, stops back +1R 21% | no |
| 2 (½ step) | e1 | - | -54.6R (-0.031R/tr, 1771, score -1.02) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.93R, TP 0%, stops back +1R 21% | no |

## first_15m_candle_direction: C-0354 from first_15m_candle_direction@v1 · 2026-11-10 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +45.1R on 1543, 5Y +83.7R on 2572; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 68 backtests (2 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -124.8R (-0.035R/tr, 3587, score -1.72) | - | 16 (invented: range20 >= 0.864, body >= 1.662, range100 >= 0.881; 156 cuts made) | 0 | losers at +1R first 6%, winners' MFE 1.12R, TP 0%, stops back +1R 10% | no |
| 2 (½ step) | e1 | - | -124.8R (-0.035R/tr, 3587, score -1.72) | - | 2 | 0 | losers at +1R first 6%, winners' MFE 1.12R, TP 0%, stops back +1R 10% | no |

## rsi_breakout_above_70: C-0353 from rsi_breakout_above_70@v1 · 2026-11-10 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +46.9R on 1148, 5Y +120.8R on 1914; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 80 backtests (2 from backfill cells), 0.08 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -102.1R (-0.039R/tr, 2626, score -1.37) | - | 22 (invented: trend >= 4.008, body >= 0.712, range100 >= 0.973; 170 cuts made) | 0 | losers at +1R first 11%, winners' MFE 1.53R, TP 0%, stops back +1R 12% | no |
| 2 (½ step) | e1 | - | -102.1R (-0.039R/tr, 2626, score -1.37) | - | 2 | 0 | losers at +1R first 11%, winners' MFE 1.53R, TP 0%, stops back +1R 12% | no |

## gap_down_continuation_ny_open: C-0352 from gap_down_continuation_ny_open@v1 · 2026-11-09 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +21.3R on 371, 5Y +36.3R on 722; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 288 backtests (6 from backfill cells), 0.17 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_max [invented: trend <= -3.56] | -171.0R (-0.185R/tr, 922, score -2.64) | +29.2R (+0.158R/tr, 185, score 0.79) | 18 (invented: trend <= -3.56, range100 <= 0.171, trend_d1 <= -13.871; 63 cuts made) | 1 | losers at +1R first 20%, winners' MFE 2.70R, TP 0%, stops back +1R 27% | yes |
| 2 | e2 | +inv_trend_d1_max [invented: trend_d1 <= -4.009]; gap_min 0.005→0.006 | +29.2R (+0.158R/tr, 185, score 0.79) | +56.8R (+0.551R/tr, 103, score 1.78) | 19 (invented: trend_d1 <= -4.009, vol <= 1.444, range100 <= 0.162; 27 cuts made) | 3 | losers at +1R first 23%, winners' MFE 2.74R, TP 0%, stops back +1R 28% | yes |
| 3 | e3 | - | +56.8R (+0.551R/tr, 103, score 1.78) | - | 17 | 0 | losers at +1R first 18%, winners' MFE 2.75R, TP 0%, stops back +1R 30% | no |
| 4 (½ step) | e3 | - | +56.8R (+0.551R/tr, 103, score 1.78) | - | 4 | 0 | losers at +1R first 18%, winners' MFE 2.75R, TP 0%, stops back +1R 30% | no |

Check (base: +21.3R (+0.057R/tr, 371, score 0.50)):

- e1 (+inv_trend_max [invented: trend <= -3.56]): train +29.2R (+0.158R/tr, 185, score 0.79), check +0.8R (+0.008R/tr, 90): 90 trades < 100
- e2 (+inv_trend_max [invented: trend <= -3.56]; +inv_trend_d1_max [invented: trend_d1 <= -4.009]; gap_min 0.005→0.006): train +56.8R (+0.551R/tr, 103, score 1.78), check -13.2R (-0.307R/tr, 43): 43 trades < 100

## xauusd_friday_drift_long: C-0351 from xauusd_friday_drift_long@v1 · 2026-11-08 · **noise**

the climb finds as much on shuffled prices: gain +1.178R a trade; 2 of 7 shuffled paths at least as good (best +1.720), p ≥ 0.030 > 0.02. Qualified by 10Y +60.1R on 507; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 557 backtests (2 from backfill cells), 0.46 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_min [invented: range100 >= 0.191]; sl_atr 1.0→1.5 | +24.9R (+0.070R/tr, 355, score 0.56) | +56.9R (+0.200R/tr, 285, score 1.74) | 16 (invented: range100 >= 0.191, range20 >= 0.619, trend >= -0.631; 42 cuts made) | 2 | losers at +1R first 27%, winners' MFE 3.99R, TP 0%, stops back +1R 43% | yes |
| 2 | e2 | - | +56.9R (+0.200R/tr, 285, score 1.74) | - | 17 (invented: trend <= 1.436, range20 <= 0.839, body <= 0.106; 36 cuts made) | 0 | losers at +1R first 24%, winners' MFE 2.70R, TP 0%, stops back +1R 38% | no |
| 3 (½ step) | e2 | - | +56.9R (+0.200R/tr, 285, score 1.74) | - | 2 | 0 | losers at +1R first 24%, winners' MFE 2.70R, TP 0%, stops back +1R 38% | no |

Check (base: +35.2R (+0.232R/tr, 152, score 1.14)):

- e1 (+inv_range100_min [invented: range100 >= 0.191]; sl_atr 1.0→1.5): train +56.9R (+0.200R/tr, 285, score 1.74), check +26.6R (+0.200R/tr, 133, score 1.18): 133 trades; check score +1.14→+1.18, total +35.2→+26.6R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +1.178 in score; 2 of 7 paths at least as good (their best +1.720), p 0.0297, needs ≤ 0.02 on 100; 461 backtests on noise.

## premarket_move_fade_us_index: C-0349 from premarket_move_fade_us_index@v1 · 2026-11-08 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +8.5R on 176, 5Y +12.5R on 393; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 220 backtests (4 from backfill cells), 0.27 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_vol_short_max [invented: vol <= 1.071 (short)]; +inv_weekday_short_max [invented: weekday <= 1 (short)] | -10.3R (-0.026R/tr, 400, score -0.46) | +23.0R (+0.092R/tr, 250, score 1.30) | 19 (invented: vol <= 1.071 (short), trend_h4 <= -26.766 (short), weekday <= 1 (short); 140 cuts made) | 3 | losers at +1R first 5%, winners' MFE 1.14R, TP 0%, stops back +1R 9% | yes |
| 2 | e2 | sl_atr 10.0→9.0; move_pct 0.004→0.0045; hold_bars 44→49 | +23.0R (+0.092R/tr, 250, score 1.30) | +41.5R (+0.206R/tr, 202, score 2.33) | 18 | 3 | losers at +1R first 4%, winners' MFE 1.14R, TP 0%, stops back +1R 8% | yes |
| 3 | e3 | - | +41.5R (+0.206R/tr, 202, score 2.33) | - | 17 | 0 | losers at +1R first 11%, winners' MFE 1.24R, TP 0%, stops back +1R 7% | no |
| 4 (½ step) | e3 | - | +41.5R (+0.206R/tr, 202, score 2.33) | - | 5 | 0 | losers at +1R first 11%, winners' MFE 1.24R, TP 0%, stops back +1R 7% | no |

Check (base: +8.5R (+0.048R/tr, 176, score 0.55)):

- e1 (+inv_vol_short_max [invented: vol <= 1.071 (short)]; +inv_weekday_short_max [invented: weekday <= 1 (short)]): train +23.0R (+0.092R/tr, 250, score 1.30), check +3.4R (+0.037R/tr, 91): 91 trades < 100
- e2 (+inv_vol_short_max [invented: vol <= 1.071 (short)]; +inv_weekday_short_max [invented: weekday <= 1 (short)]; sl_atr 10.0→9.0; move_pct 0.004→0.0045; hold_bars 44→49): train +41.5R (+0.206R/tr, 202, score 2.33), check +3.6R (+0.054R/tr, 67): 67 trades < 100

## noise_area_breakout_short_nas100: C-0348 from noise_area_breakout_short_nas100@v1 · 2026-11-07 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +11.8R on 771, 5Y +27.6R on 1348; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 68 backtests (2 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -297.4R (-0.168R/tr, 1769, score -2.49) | - | 16 (invented: range20 <= 0.081, body <= -0.972, trend <= -3.428; 63 cuts made) | 0 | losers at +1R first 29%, winners' MFE 2.56R, TP 15%, stops back +1R 38% | no |
| 2 (½ step) | e1 | - | -297.4R (-0.168R/tr, 1769, score -2.49) | - | 2 | 0 | losers at +1R first 29%, winners' MFE 2.56R, TP 15%, stops back +1R 38% | no |

## nas100_floor_pivot_bounce: C-0346 from nas100_floor_pivot_bounce@v1 · 2026-11-06 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +140.6R on 2084, 5Y +122.7R on 3480; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 150 backtests (3 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -852.4R (-0.169R/tr, 5045, score -3.95) | - | 20 (invented: trend_h4 <= -4.149, trend_d1 <= -5.361, range100 <= 0.181; 176 cuts made) | 0 | losers at +1R first 24%, winners' MFE 2.58R, TP 0%, stops back +1R 38% | no |
| 2 (½ step) | e1 | - | -852.4R (-0.169R/tr, 5045, score -3.95) | - | 2 | 0 | losers at +1R first 24%, winners' MFE 2.58R, TP 0%, stops back +1R 38% | no |

## aroon_bb_dip_scalp: C-0345 from aroon_bb_dip_scalp@v1 · 2026-11-05 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +0.3R on 692; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 308 backtests (8 from backfill cells), 0.1 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_min [invented: trend_d1 >= 4.452] | +9.6R (+0.022R/tr, 433, score 0.34) | +26.9R (+0.099R/tr, 272, score 1.08) | 22 (invented: hour <= 4, body >= -0.889, trend_d1 >= 4.452; 56 cuts made) | 1 | losers at +1R first 7%, winners' MFE 0.99R, TP 0%, stops back +1R 19% | yes |
| 2 | e2 | - | +26.9R (+0.099R/tr, 272, score 1.08) | - | 23 (invented: trend <= 1.742, trend_h4 <= 6.064, range100 <= 0.787; 47 cuts made) | 0 | losers at +1R first 10%, winners' MFE 1.34R, TP 0%, stops back +1R 24% | no |
| 3 (½ step) | e2 | - | +26.9R (+0.099R/tr, 272, score 1.08) | - | 2 | 0 | losers at +1R first 10%, winners' MFE 1.34R, TP 0%, stops back +1R 24% | no |

Check (base: -9.3R (-0.036R/tr, 259, score -0.44)):

- e1 (+inv_trend_d1_min [invented: trend_d1 >= 4.452]): train +26.9R (+0.099R/tr, 272, score 1.08), check -3.2R (-0.019R/tr, 164, score -0.18): check score -0.44→-0.18, total -9.3→-3.2R: below the base

## rsi2_us_index_dip: C-0344 from rsi2_us_index_dip@v1 · 2026-11-05 · **nothing**

no evolution: nothing left to change. Qualified by 10Y +0.0R on 198; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: nothing left to change; 52 backtests (2 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -7.5R (-0.063R/tr, 120, score -1.27) | - | 11 (invented: none; 0 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.20R, TP 0%, stops back +1R 7% | no |
| 2 (½ step) | e1 | - | -7.5R (-0.063R/tr, 120, score -1.27) | - | 0 | 0 | losers at +1R first 0%, winners' MFE 0.20R, TP 0%, stops back +1R 7% | no |

## stagge_dax_turnaround: C-0342 from stagge_dax_turnaround@v1 · 2026-11-05 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +23.7R on 182; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 97 backtests (2 from backfill cells), 0.11 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_h4_min [invented: trend_h4 >= -17.121] | +17.1R (+0.126R/tr, 136, score 1.54) | +23.4R (+0.215R/tr, 109, score 2.34) | 19 (invented: trend_h4 >= -17.121, body >= -0.413, trend >= -2.505; 14 cuts made) | 1 | losers at +1R first 4%, winners' MFE 0.85R, TP 0%, stops back +1R 22% | yes |
| 2 | e2 | - | +23.4R (+0.215R/tr, 109, score 2.34) | - | 17 (invented: none; 0 cuts made) | 0 | losers at +1R first 5%, winners' MFE 0.84R, TP 0%, stops back +1R 26% | no |
| 3 (½ step) | e2 | - | +23.4R (+0.215R/tr, 109, score 2.34) | - | 2 | 0 | losers at +1R first 5%, winners' MFE 0.84R, TP 0%, stops back +1R 26% | no |

Check (base: +6.6R (+0.144R/tr, 46, score 0.97)):

- e1 (+inv_trend_h4_min [invented: trend_h4 >= -17.121]): train +23.4R (+0.215R/tr, 109, score 2.34), check +5.3R (+0.127R/tr, 42): 42 trades < 100

## xauusd_h4_donchian_ema200: C-0341 from xauusd_h4_donchian_ema200@v1 · 2026-11-04 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +9.8R on 476; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 53 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -17.6R (-0.059R/tr, 298, score -1.15) | - | 21 (invented: weekday >= 3, vol <= 0.975, trend_d1 >= 5.16; 54 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 39%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | -17.6R (-0.059R/tr, 298, score -1.15) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 39%, stops back +1R 18% | no |

## btc_h1_macd_d1_trend: C-0340 from btc_h1_macd_d1_trend@v1 · 2026-11-04 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +5.3R on 450, 5Y +4.8R on 709; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 192 backtests (2 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_h4_min [invented: trend_h4 >= 7.224] | -45.6R (-0.065R/tr, 701, score -1.09) | +24.4R (+0.174R/tr, 140, score 1.08) | 19 (invented: body >= 0.631, trend >= 2.83, trend_h4 >= 7.224; 70 cuts made) | 1 | losers at +1R first 10%, winners' MFE 2.01R, TP 0%, stops back +1R 28% | yes |
| 2 | e2 | sl_atr 2.0→1.5 | +24.4R (+0.174R/tr, 140, score 1.08) | +33.9R (+0.242R/tr, 140, score 1.21) | 20 (invented: trend <= 5.466, body >= 0.29, trend_d1 >= 9.833; 15 cuts made) | 1 | losers at +1R first 9%, winners' MFE 1.99R, TP 0%, stops back +1R 36% | yes |
| 3 | e3 | +inv_trend_max [invented: trend <= 5.466] | +33.9R (+0.242R/tr, 140, score 1.21) | +42.6R (+0.384R/tr, 111, score 1.55) | 19 (invented: trend <= 5.466, body >= 0.29, trend_d1 >= 9.833; 15 cuts made) | 1 | losers at +1R first 16%, winners' MFE 2.63R, TP 0%, stops back +1R 25% | yes |
| 4 | e4 | - | +42.6R (+0.384R/tr, 111, score 1.55) | - | 17 | 0 | losers at +1R first 16%, winners' MFE 2.89R, TP 0%, stops back +1R 28% | no |
| 5 (½ step) | e4 | - | +42.6R (+0.384R/tr, 111, score 1.55) | - | 1 | 0 | losers at +1R first 16%, winners' MFE 2.89R, TP 0%, stops back +1R 28% | no |

Check (base: +5.3R (+0.012R/tr, 450, score 0.19)):

- e1 (+inv_trend_h4_min [invented: trend_h4 >= 7.224]): train +24.4R (+0.174R/tr, 140, score 1.08), check +5.2R (+0.064R/tr, 81): 81 trades < 100
- e2 (+inv_trend_h4_min [invented: trend_h4 >= 7.224]; sl_atr 2.0→1.5): train +33.9R (+0.242R/tr, 140, score 1.21), check +8.4R (+0.104R/tr, 81): 81 trades < 100
- e3 (+inv_trend_h4_min [invented: trend_h4 >= 7.224]; sl_atr 2.0→1.5; +inv_trend_max [invented: trend <= 5.466]): train +42.6R (+0.384R/tr, 111, score 1.55), check -0.9R (-0.013R/tr, 68): 68 trades < 100

## first_hour_range_continuation: C-0338 from first_hour_range_continuation@v1 · 2026-11-04 · **refused**

the base on train: 73 trades < 100. Qualified by 10Y +60.6R on 100; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: -; 2 backtests (2 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## usdjpy_h1_donchian_engine: C-0337 from usdjpy_h1_donchian_engine@v1 · 2026-11-04 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +187.9R on 638; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 110 backtests (0 from backfill cells), 0.21 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | trail_atr 8.0→7.0 | +126.1R (+0.285R/tr, 442, score 2.76) | +128.4R (+0.290R/tr, 442, score 2.81) | 23 (invented: trend >= 2.581, body >= 0.706, range100 >= 0.582; 55 cuts made) | 1 | losers at +1R first 35%, winners' MFE 3.20R, TP 0%, stops back +1R 36% | yes |
| 2 | e2 | - | +128.4R (+0.290R/tr, 442, score 2.81) | - | 23 (invented: trend >= 2.581, body >= 0.706, range100 >= 0.582; 55 cuts made) | 0 | losers at +1R first 34%, winners' MFE 3.20R, TP 0%, stops back +1R 35% | no |
| 3 (½ step) | e2 | - | +128.4R (+0.290R/tr, 442, score 2.81) | - | 6 | 0 | losers at +1R first 34%, winners' MFE 3.20R, TP 0%, stops back +1R 35% | no |

Check (base: +61.0R (+0.310R/tr, 197, score 2.15)):

- e1 (trail_atr 8.0→7.0): train +128.4R (+0.290R/tr, 442, score 2.81), check +56.0R (+0.284R/tr, 197, score 2.05): check score +2.15→+2.05, total +61.0→+56.0R: below the base

## macd_4h_rhythm: C-0336 from macd_4h_rhythm@v1 · 2026-11-03 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +15.1R on 826; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 142 backtests (4 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_body_max [invented: body <= 0.68]; +inv_range20_short_min [invented: range20 >= 0.377 (short)] | +17.9R (+0.031R/tr, 586, score 0.53) | +74.2R (+0.326R/tr, 228, score 3.28) | 20 (invented: range20 >= 0.377 (short), body <= 0.68, trend_d1 >= 1.31; 170 cuts made) | 2 | losers at +1R first 22%, winners' MFE 2.00R, TP 28%, stops back +1R 29% | yes |
| 2 | e2 | - | +74.2R (+0.326R/tr, 228, score 3.28) | - | 19 | 0 | losers at +1R first 25%, winners' MFE 2.00R, TP 37%, stops back +1R 29% | no |
| 3 (½ step) | e2 | - | +74.2R (+0.326R/tr, 228, score 3.28) | - | 2 | 0 | losers at +1R first 25%, winners' MFE 2.00R, TP 37%, stops back +1R 29% | no |

Check (base: -2.8R (-0.012R/tr, 240, score -0.13)):

- e1 (+inv_body_max [invented: body <= 0.68]; +inv_range20_short_min [invented: range20 >= 0.377 (short)]): train +74.2R (+0.326R/tr, 228, score 3.28), check -9.8R (-0.118R/tr, 83): 83 trades < 100

## keltner_d1_trend: C-0334 from keltner_d1_trend@v8 · 2026-11-02 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +176.0R on 217, 5Y +216.6R on 338; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 185 backtests (5 from backfill cells), 0.55 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +39.4R (+0.090R/tr, 436, score 0.62) | - | 15 (invented: trend_h4 >= 3.805, weekday <= 2, body >= 1.276; 54 cuts made) | 0 | losers at +1R first 41%, winners' MFE 6.23R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | +39.4R (+0.090R/tr, 436, score 0.62) | - | 3 | 0 | losers at +1R first 41%, winners' MFE 6.23R, TP 0%, stops back +1R 36% | no |

## opex_week_mon_fri_long: C-0333 from opex_week_mon_fri_long@v1 · 2026-11-01 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +7.2R on 311; train 2016-05-01..2023-05-01, check 2023-05-01..2026-05-01; ended: no step better on train, at full and half steps; 68 backtests (2 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -25.2R (-0.117R/tr, 215, score -0.83) | - | 16 (invented: body >= -0.127, range100 <= 0.756, trend >= -2.04; 29 cuts made) | 0 | losers at +1R first 31%, winners' MFE 2.64R, TP 0%, stops back +1R 37% | no |
| 2 (½ step) | e1 | - | -25.2R (-0.117R/tr, 215, score -0.83) | - | 2 | 0 | losers at +1R first 31%, winners' MFE 2.64R, TP 0%, stops back +1R 37% | no |

## keltner_d1_trend: C-0332 from keltner_d1_trend@v7 · 2026-10-31 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +156.0R on 602; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 185 backtests (1 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +30.2R (+0.075R/tr, 401, score 0.56) | - | 15 (invented: trend_h4 >= 3.908, trend >= 4.334, weekday <= 2; 54 cuts made) | 0 | losers at +1R first 38%, winners' MFE 5.06R, TP 0%, stops back +1R 28% | no |
| 2 (½ step) | e1 | - | +30.2R (+0.075R/tr, 401, score 0.56) | - | 3 | 0 | losers at +1R first 38%, winners' MFE 5.06R, TP 0%, stops back +1R 28% | no |

## pdh_failed_breakout_short: C-0331 from pdh_failed_breakout_short@v1 · 2026-10-30 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +27.8R on 575, 5Y +7.7R on 915; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 68 backtests (2 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -219.3R (-0.167R/tr, 1316, score -2.87) | - | 16 (invented: range20 <= 0.286, body <= -0.841, hour <= 9.5; 69 cuts made) | 0 | losers at +1R first 19%, winners' MFE 2.79R, TP 0%, stops back +1R 25% | no |
| 2 (½ step) | e1 | - | -219.3R (-0.167R/tr, 1316, score -2.87) | - | 2 | 0 | losers at +1R first 19%, winners' MFE 2.79R, TP 0%, stops back +1R 25% | no |

## tokyo_fix_gotobi_fade: C-0330 from tokyo_fix_gotobi_fade@v1 · 2026-10-28 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +213.8R on 2340; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 128 backtests (4 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +88.3R (+0.054R/tr, 1632, score 2.32) | - | 17 (invented: vol >= 1.462, weekday >= 2, body >= -0.98; 63 cuts made) | 0 | losers at +1R first 1%, winners' MFE 0.56R, TP 0%, stops back +1R 9% | no |
| 2 (½ step) | e1 | - | +88.3R (+0.054R/tr, 1632, score 2.32) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.56R, TP 0%, stops back +1R 9% | no |

## gold_friday_calendar_long: C-0329 from gold_friday_calendar_long@v3 · 2026-10-28 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +31.0R on 358; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 96 backtests (2 from backfill cells), 0.53 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_max [invented: range100 <= 0.65] | +13.8R (+0.055R/tr, 250, score 1.26) | +21.3R (+0.139R/tr, 154, score 2.49) | 16 (invented: trend_h4 <= 1.645, range100 <= 0.65, vol >= 0.966; 38 cuts made) | 3 | losers at +1R first 2%, winners' MFE 0.65R, TP 0%, stops back +1R 12% | yes |
| 2 | e2 | - | +21.3R (+0.139R/tr, 154, score 2.49) | - | 17 (invented: range20 <= 0.646, body <= 0.237, trend <= 0.193; 13 cuts made) | 0 | losers at +1R first 2%, winners' MFE 0.65R, TP 0%, stops back +1R 17% | no |
| 3 (½ step) | e2 | - | +21.3R (+0.139R/tr, 154, score 2.49) | - | 2 | 0 | losers at +1R first 2%, winners' MFE 0.65R, TP 0%, stops back +1R 17% | no |

Check (base: +17.3R (+0.160R/tr, 108, score 2.11)):

- e1 (+inv_range100_max [invented: range100 <= 0.65]): train +21.3R (+0.139R/tr, 154, score 2.49), check +3.0R (+0.048R/tr, 63): 63 trades < 100

## keltner_d1_trend: C-0328 from keltner_d1_trend@v5 · 2026-10-28 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +56.7R on 299; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 153 backtests (8 from backfill cells), 0.17 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +12.7R (+0.080R/tr, 158, score 0.63) | - | 13 (invented: weekday <= 2, trend >= 1.999, trend_h4 >= 2.464; 20 cuts made) | 0 | losers at +1R first 30%, winners' MFE 3.20R, TP 0%, stops back +1R 11% | no |
| 2 (½ step) | e1 | - | +12.7R (+0.080R/tr, 158, score 0.63) | - | 1 | 0 | losers at +1R first 30%, winners' MFE 3.20R, TP 0%, stops back +1R 11% | no |

## eu_close_selloff_continuation_f: C-0327 from eu_close_selloff_continuation_f@v5 · 2026-10-26 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +59.3R on 237; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 76 backtests (2 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +44.0R (+0.251R/tr, 175, score 2.29) | - | 18 (invented: range100 <= 0.226, trend_h4 >= -10.334, trend <= -4.079; 32 cuts made) | 0 | losers at +1R first 17%, winners' MFE 1.96R, TP 25%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +44.0R (+0.251R/tr, 175, score 2.29) | - | 4 | 0 | losers at +1R first 17%, winners' MFE 1.96R, TP 25%, stops back +1R 18% | no |

## eu_close_selloff_continuation_f: C-0326 from eu_close_selloff_continuation_f@v4 · 2026-10-26 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +82.5R on 575; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 214 backtests (4 from backfill cells), 0.39 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +group jpy: USDJPY,EURJPY,GBPJPY (symbol) | +71.6R (+0.166R/tr, 433, score 2.47) | +79.6R (+0.171R/tr, 465, score 2.69) | 18 (invented: trend <= -3.524 (short), body <= 0.509 (long), vol <= 1.378 (long); 138 cuts made) | 1 | losers at +1R first 14%, winners' MFE 1.62R, TP 18%, stops back +1R 19% | yes |
| 2 | e2 | - | +79.6R (+0.171R/tr, 465, score 2.69) | - | 17 (invented: trend <= -4.487 (short), body <= 0.518 (long), range20 <= 0.92 (long); 140 cuts made) | 0 | losers at +1R first 14%, winners' MFE 1.57R, TP 18%, stops back +1R 19% | no |
| 3 (½ step) | e2 | - | +79.6R (+0.171R/tr, 465, score 2.69) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.57R, TP 18%, stops back +1R 19% | no |

Check (base: +10.8R (+0.076R/tr, 142, score 0.71)):

- e1 (+group jpy: USDJPY,EURJPY,GBPJPY (symbol)): train +79.6R (+0.171R/tr, 465, score 2.69), check +8.0R (+0.054R/tr, 149, score 0.51): check score +0.71→+0.51, total +10.8→+8.0R: below the base

## pgo_exact_f: C-0325 from pgo_exact_f@v1 · 2026-10-25 · **noise**

the climb finds as much on shuffled prices: gain +1.343R a trade; 2 of 2 shuffled paths at least as good (best +4.867), p ≥ 0.030 > 0.02. Qualified by 10Y +71.2R on 1077; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 779 backtests (10 from backfill cells), 0.43 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_short_min [invented: trend_d1 >= -3.877 (short)]; +inv_range20_short_max [invented: range20 <= 0.017 (short)] | +54.0R (+0.074R/tr, 727, score 1.38) | +80.1R (+0.198R/tr, 404, score 2.72) | 17 (invented: range20 <= 0.017 (short), trend_d1 >= -3.877 (short), trend_h4 >= -3.652 (short); 171 cuts made) | 3 | losers at +1R first 26%, winners' MFE 1.99R, TP 36%, stops back +1R 34% | yes |
| 2 | e2 | - | +80.1R (+0.198R/tr, 404, score 2.72) | - | 16 | 0 | losers at +1R first 26%, winners' MFE 1.97R, TP 41%, stops back +1R 35% | no |
| 3 (½ step) | e2 | - | +80.1R (+0.198R/tr, 404, score 2.72) | - | 4 | 0 | losers at +1R first 26%, winners' MFE 1.97R, TP 41%, stops back +1R 35% | no |

Check (base: +17.2R (+0.049R/tr, 350, score 0.68)):

- e1 (+inv_trend_d1_short_min [invented: trend_d1 >= -3.877 (short)]; +inv_range20_short_max [invented: range20 <= 0.017 (short)]): train +80.1R (+0.198R/tr, 404, score 2.72), check +23.4R (+0.113R/tr, 207, score 1.20): 207 trades; check score +0.68→+1.20, total +17.2→+23.4R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +1.343 in score; 2 of 2 paths at least as good (their best +4.867), p 0.0297, needs ≤ 0.02 on 100; 516 backtests on noise.

## xauusd_forecast_to_fill: C-0324 from xauusd_forecast_to_fill@v1 · 2026-10-23 · **noise**

the climb finds as much on shuffled prices: gain +2.489R a trade; 2 of 9 shuffled paths at least as good (best +4.140), p ≥ 0.030 > 0.02. Qualified by 10Y +32.0R on 835; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 1216 backtests (2 from backfill cells), 0.96 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_hour_max [invented: hour <= 5]; +inv_weekday_min [invented: weekday >= 3] | -12.2R (-0.024R/tr, 517, score -0.49) | +42.8R (+0.175R/tr, 245, score 2.00) | 29 (invented: hour <= 5, vol <= 0.898, weekday >= 3; 70 cuts made) | 3 | losers at +1R first 3%, winners' MFE 1.75R, TP 0%, stops back +1R 17% | yes |
| 2 | e2 | - | +42.8R (+0.175R/tr, 245, score 2.00) | - | 28 | 0 | losers at +1R first 2%, winners' MFE 1.82R, TP 0%, stops back +1R 8% | no |
| 3 (½ step) | e2 | - | +42.8R (+0.175R/tr, 245, score 2.00) | - | 8 | 0 | losers at +1R first 2%, winners' MFE 1.82R, TP 0%, stops back +1R 8% | no |

Check (base: +44.2R (+0.139R/tr, 318, score 2.06)):

- e1 (+inv_hour_max [invented: hour <= 5]; +inv_weekday_min [invented: weekday >= 3]): train +42.8R (+0.175R/tr, 245, score 2.00), check +36.7R (+0.248R/tr, 148, score 2.07): 148 trades; check score +2.06→+2.07, total +44.2→+36.7R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +2.489 in score; 2 of 9 paths at least as good (their best +4.140), p 0.0297, needs ≤ 0.02 on 100; 1093 backtests on noise.

## eu_close_selloff_continuation_f: C-0323 from eu_close_selloff_continuation_f@v1 · 2026-10-22 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +64.5R on 313; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 212 backtests (4 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | sl_atr 2.0→2.5 | +50.0R (+0.219R/tr, 228, score 2.23) | +49.6R (+0.218R/tr, 228, score 2.65) | 18 (invented: trend_h4 >= -10.334, trend <= -3.524, trend_d1 >= -13.411; 31 cuts made) | 1 | losers at +1R first 19%, winners' MFE 1.96R, TP 25%, stops back +1R 24% | yes |
| 2 | e2 | sl_atr 2.5→3.0 | +49.6R (+0.218R/tr, 228, score 2.65) | +47.5R (+0.208R/tr, 228, score 3.00) | 18 (invented: trend_h4 >= -10.334, trend <= -3.524, trend_d1 >= -13.411; 31 cuts made) | 1 | losers at +1R first 15%, winners' MFE 1.51R, TP 25%, stops back +1R 20% | yes |
| 3 | e3 | - | +47.5R (+0.208R/tr, 228, score 3.00) | - | 17 (invented: trend <= -3.524, trend_h4 >= -10.334, trend_d1 >= -13.411; 31 cuts made) | 0 | losers at +1R first 9%, winners' MFE 1.26R, TP 26%, stops back +1R 14% | no |
| 4 (½ step) | e3 | - | +47.5R (+0.208R/tr, 228, score 3.00) | - | 3 | 0 | losers at +1R first 9%, winners' MFE 1.26R, TP 26%, stops back +1R 14% | no |

Check (base: +14.4R (+0.170R/tr, 85, score 1.11)):

- e1 (sl_atr 2.0→2.5): train +49.6R (+0.218R/tr, 228, score 2.65), check +9.5R (+0.112R/tr, 85): 85 trades < 100
- e2 (sl_atr 2.0→3.0): train +47.5R (+0.208R/tr, 228, score 3.00), check +4.0R (+0.046R/tr, 85): 85 trades < 100

## three_red_vol_reversion: C-0322 from three_red_vol_reversion@v1 · 2026-10-21 · **refused**

the base on train: 75 trades < 100. Qualified by 10Y +10.4R on 114; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (2 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## btc_asia_drift_us_open: C-0321 from btc_asia_drift_us_open@v1 · 2026-10-21 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +8.7R on 199, 5Y +7.2R on 285; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 113 backtests (2 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_min [invented: range100 >= 0.848] | -14.5R (-0.051R/tr, 282, score -1.22) | +13.1R (+0.116R/tr, 113, score 1.59) | 25 (invented: range100 >= 0.848, trend_d1 >= 5.492, trend_h4 >= 4.057; 48 cuts made) | 1 | losers at +1R first 0%, winners' MFE 0.71R, TP 15%, stops back +1R 11% | yes |
| 2 | e2 | - | +13.1R (+0.116R/tr, 113, score 1.59) | - | 23 (invented: none; 0 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.83R, TP 22%, stops back +1R 13% | no |
| 3 (½ step) | e2 | - | +13.1R (+0.116R/tr, 113, score 1.59) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 0.83R, TP 22%, stops back +1R 13% | no |

Check (base: +8.7R (+0.044R/tr, 199, score 0.88)):

- e1 (+inv_range100_min [invented: range100 >= 0.848]): train +13.1R (+0.116R/tr, 113, score 1.59), check +10.4R (+0.133R/tr, 78): 78 trades < 100

## stoch_oversold_gold_h4: C-0320 from stoch_oversold_gold_h4@v1 · 2026-10-21 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +25.4R on 209; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 51 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -4.4R (-0.029R/tr, 149, score -0.25) | - | 19 (invented: range100 <= 0.694, weekday <= 3, trend_d1 <= 2.036; 19 cuts made) | 0 | losers at +1R first 20%, winners' MFE 1.99R, TP 7%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | -4.4R (-0.029R/tr, 149, score -0.25) | - | 4 | 0 | losers at +1R first 20%, winners' MFE 1.99R, TP 7%, stops back +1R 26% | no |

## band_ibs_daily_reversion: C-0319 from band_ibs_daily_reversion@v1 · 2026-10-21 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +10.8R on 289; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 88 backtests (2 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +5.7R (+0.027R/tr, 207, score 1.02) | - | 23 (invented: trend <= -2.424, trend_d1 <= -2.676, trend_h4 <= -2.198; 33 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.22R, TP 0%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +5.7R (+0.027R/tr, 207, score 1.02) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 0.22R, TP 0%, stops back +1R 18% | no |

## crypto_donchian_sma_trail_h4: C-0318 from crypto_donchian_sma_trail_h4@v1 · 2026-10-20 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +11.0R on 244; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 76 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +11.2R (+0.076R/tr, 147, score 0.51) | - | 19 (invented: trend <= -2.426 (short), range100 <= 0.309 (short), trend_h4 <= -2.585 (short); 72 cuts made) | 0 | losers at +1R first 12%, winners' MFE 2.49R, TP 0%, stops back +1R 25% | no |
| 2 (½ step) | e1 | - | +11.2R (+0.076R/tr, 147, score 0.51) | - | 3 | 0 | losers at +1R first 12%, winners' MFE 2.49R, TP 0%, stops back +1R 25% | no |

## crypto_multi_lookback_trend: C-0317 from crypto_multi_lookback_trend@v1 · 2026-10-20 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +11.8R on 171; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 136 backtests (0 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | sl_atr 10.0→9.0 | +2.5R (+0.023R/tr, 107, score 0.21) | +3.6R (+0.034R/tr, 107, score 0.28) | 17 (invented: none; 0 cuts made) | 1 | losers at +1R first 6%, winners' MFE 1.65R, TP 0%, stops back +1R 12% | yes |
| 2 | e2 | - | +3.6R (+0.034R/tr, 107, score 0.28) | - | 17 (invented: none; 0 cuts made) | 0 | losers at +1R first 6%, winners' MFE 1.83R, TP 0%, stops back +1R 12% | no |
| 3 (½ step) | e2 | - | +3.6R (+0.034R/tr, 107, score 0.28) | - | 2 | 0 | losers at +1R first 6%, winners' MFE 1.83R, TP 0%, stops back +1R 12% | no |

Check (base: +9.1R (+0.141R/tr, 65, score 0.98)):

- e1 (sl_atr 10.0→9.0): train +3.6R (+0.034R/tr, 107, score 0.28), check +10.1R (+0.153R/tr, 66): 66 trades < 100

## gold_btc_dual_mom: C-0316 from gold_btc_dual_mom@v1 · 2026-10-20 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +17.3R on 409; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 68 backtests (1 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +1.6R (+0.006R/tr, 247, score 0.13) | - | 17 (invented: body <= 0.086, trend_d1 >= -0.554, range100 >= 0.638; 35 cuts made) | 0 | losers at +1R first 2%, winners' MFE 0.82R, TP 0%, stops back +1R 11% | no |
| 2 (½ step) | e1 | - | +1.6R (+0.006R/tr, 247, score 0.13) | - | 2 | 0 | losers at +1R first 2%, winners' MFE 0.82R, TP 0%, stops back +1R 11% | no |

## xauusd_h4_donchian: C-0315 from xauusd_h4_donchian@v8 · 2026-10-19 · **refused**

the base on train: 77 trades < 100. Qualified by 10Y +64.7R on 189; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 1 backtests (1 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## xauusd_h4_breakout_ema: C-0314 from xauusd_h4_breakout_ema@v4 · 2026-10-19 · **refused**

the base on train: 83 trades < 100. Qualified by 10Y +60.1R on 212; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 1 backtests (1 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## index_orb: C-0313 from index_orb@v5 · 2026-10-19 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +247.6R on 1116; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 49 backtests (1 from backfill cells), 0.33 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +181.2R (+0.263R/tr, 688, score 2.87) | - | 21 (invented: trend_h4 <= 8.683 (short), vol <= 1.523, trend_d1 <= 5.947 (short); 155 cuts made) | 0 | losers at +1R first 31%, winners' MFE 3.81R, TP 2%, stops back +1R 29% | no |
| 2 (½ step) | e1 | - | +181.2R (+0.263R/tr, 688, score 2.87) | - | 2 | 0 | losers at +1R first 31%, winners' MFE 3.81R, TP 2%, stops back +1R 29% | no |

## xrp_d1_adx_directional_wide: C-0312 from xrp_d1_adx_directional_wide@v1 · 2026-10-18 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +38.9R on 220; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 292 backtests (8 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +19.8R (+0.159R/tr, 125, score 1.48) | - | 17 (invented: weekday <= 4, vol >= 0.854, trend >= 1.459; 9 cuts made) | 0 | losers at +1R first 4%, winners' MFE 1.19R, TP 0%, stops back +1R 17% | no |
| 2 (½ step) | e1 | sl_atr 4.0→3.75 | +19.8R (+0.159R/tr, 125, score 1.48) | +21.4R (+0.171R/tr, 125, score 1.51) | 4 | 1 | losers at +1R first 4%, winners' MFE 1.19R, TP 0%, stops back +1R 17% | yes |
| 3 | e2 | - | +21.4R (+0.171R/tr, 125, score 1.51) | - | 17 (invented: weekday <= 4, vol >= 0.854, trend >= 1.459; 9 cuts made) | 0 | losers at +1R first 4%, winners' MFE 1.27R, TP 0%, stops back +1R 17% | no |
| 4 (½ step) | e2 | - | +21.4R (+0.171R/tr, 125, score 1.51) | - | 4 | 0 | losers at +1R first 4%, winners' MFE 1.27R, TP 0%, stops back +1R 17% | no |

Check (base: +19.1R (+0.199R/tr, 96, score 0.90)):

- e1 (sl_atr 4.0→3.75): train +21.4R (+0.171R/tr, 125, score 1.51), check +20.3R (+0.211R/tr, 96): 96 trades < 100

## xrp_d1_bb_breakout_wide: C-0311 from xrp_d1_bb_breakout_wide@v1 · 2026-10-18 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +57.7R on 235; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 136 backtests (4 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +25.8R (+0.208R/tr, 124, score 1.46) | - | 18 (invented: hour <= 0, body >= -0.269; 4 cuts made) | 0 | losers at +1R first 5%, winners' MFE 1.75R, TP 0%, stops back +1R 0% | no |
| 2 (½ step) | e1 | - | +25.8R (+0.208R/tr, 124, score 1.46) | - | 2 | 0 | losers at +1R first 5%, winners' MFE 1.75R, TP 0%, stops back +1R 0% | no |

## apex_180d_breakout_wide: C-0310 from apex_180d_breakout_wide@v1 · 2026-10-18 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +91.3R on 348; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 556 backtests (24 from backfill cells), 0.91 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_vol_min [invented: vol >= 0.932] | -34.5R (-0.174R/tr, 198, score -0.72) | +11.6R (+0.081R/tr, 143, score 0.25) | 16 (invented: weekday <= 2, vol >= 0.932, range100 <= 0.986; 35 cuts made) | 1 | losers at +1R first 47%, winners' MFE 9.47R, TP 0%, stops back +1R 49% | yes |
| 2 | e2 | - | +11.6R (+0.081R/tr, 143, score 0.25) | - | 17 (invented: range100 <= 0.991, range20 <= 0.981, trend_h4 >= 2.879; 15 cuts made) | 0 | losers at +1R first 41%, winners' MFE 10.31R, TP 0%, stops back +1R 43% | no |
| 3 (½ step) | e2 | - | +11.6R (+0.081R/tr, 143, score 0.25) | - | 4 | 0 | losers at +1R first 41%, winners' MFE 10.31R, TP 0%, stops back +1R 43% | no |

Check (base: +125.8R (+0.839R/tr, 150, score 2.13)):

- e1 (+inv_vol_min [invented: vol >= 0.932]): train +11.6R (+0.081R/tr, 143, score 0.25), check +115.8R (+0.912R/tr, 127, score 2.06): check score +2.13→+2.06, total +125.8→+115.8R: below the base

## concretum_donchian_trend_wide: C-0309 from concretum_donchian_trend_wide@v1 · 2026-10-18 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +95.1R on 316; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 218 backtests (7 from backfill cells), 0.08 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -38.6R (-0.185R/tr, 209, score -0.49) | - | 12 (invented: weekday >= 2, hour <= 21, vol >= 0.912; 34 cuts made) | 0 | losers at +1R first 45%, winners' MFE 8.46R, TP 0%, stops back +1R 46% | no |
| 2 (½ step) | e1 | - | -38.6R (-0.185R/tr, 209, score -0.49) | - | 2 | 0 | losers at +1R first 45%, winners' MFE 8.46R, TP 0%, stops back +1R 46% | no |

## cta_month_turn_strong_year_f: C-0308 from cta_month_turn_strong_year_f@v1 · 2026-10-18 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +12.0R on 635; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 603 backtests (28 from backfill cells), 0.62 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_vol_short_max [invented: vol <= 0.994 (short)]; +inv_weekday_short_max [invented: weekday <= 1 (short)] | +30.6R (+0.080R/tr, 385, score 1.74) | +38.7R (+0.133R/tr, 290, score 2.90) | 13 (invented: weekday <= 1 (short), vol <= 0.994 (short), range20 <= 0.165 (short); 123 cuts made) | 3 | losers at +1R first 0%, winners' MFE 0.49R, TP 63%, stops back +1R 22% | yes |
| 2 | e2 | - | +38.7R (+0.133R/tr, 290, score 2.90) | - | 12 | 0 | losers at +1R first 0%, winners' MFE 0.48R, TP 70%, stops back +1R 31% | no |
| 3 (½ step) | e2 | - | +38.7R (+0.133R/tr, 290, score 2.90) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.48R, TP 70%, stops back +1R 31% | no |

Check (base: -16.6R (-0.067R/tr, 248, score -0.99)):

- e1 (+inv_vol_short_max [invented: vol <= 0.994 (short)]; +inv_weekday_short_max [invented: weekday <= 1 (short)]): train +38.7R (+0.133R/tr, 290, score 2.90), check -14.2R (-0.068R/tr, 210, score -0.99): check score -0.99→-0.99, total -16.6→-14.2R: below the base

## nas100_macd_session: C-0307 from nas100_macd_session@v4 · 2026-10-18 · **noise**

the climb finds as much on shuffled prices: gain +2.232R a trade; 2 of 2 shuffled paths at least as good (best +3.316), p ≥ 0.030 > 0.02. Qualified by 10Y +39.6R on 485; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 654 backtests (2 from backfill cells), 2.3 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_long_min [invented: range100 >= 0.409 (long)] | +26.7R (+0.089R/tr, 300, score 1.61) | +34.9R (+0.142R/tr, 245, score 2.32) | 25 (invented: range20 >= 0.884 (long), range100 >= 0.409 (long), trend >= 2.174 (long); 107 cuts made) | 1 | losers at +1R first 4%, winners' MFE 1.16R, TP 43%, stops back +1R 19% | yes |
| 2 | e2 | macd_slow 26→34 | +34.9R (+0.142R/tr, 245, score 2.32) | +46.2R (+0.194R/tr, 239, score 3.08) | 26 (invented: trend_d1 <= 15.407 (long), range20 >= 0.919 (long), vol >= 0.861; 84 cuts made) | 1 | losers at +1R first 3%, winners' MFE 1.16R, TP 46%, stops back +1R 20% | yes |
| 3 | e3 | +inv_vol_long_min [invented: vol >= 0.857 (long)] | +46.2R (+0.194R/tr, 239, score 3.08) | +51.6R (+0.266R/tr, 194, score 3.84) | 25 (invented: vol >= 0.857 (long), trend_d1 <= 15.887 (long), trend_h4 <= 9.008 (long); 78 cuts made) | 1 | losers at +1R first 1%, winners' MFE 1.16R, TP 49%, stops back +1R 20% | yes |
| 4 | e4 | - | +51.6R (+0.266R/tr, 194, score 3.84) | - | 23 | 0 | losers at +1R first 1%, winners' MFE 1.16R, TP 51%, stops back +1R 14% | no |
| 5 (½ step) | e4 | - | +51.6R (+0.266R/tr, 194, score 3.84) | - | 6 | 0 | losers at +1R first 1%, winners' MFE 1.16R, TP 51%, stops back +1R 14% | no |

Check (base: +12.9R (+0.070R/tr, 185, score 0.93)):

- e1 (+inv_range100_long_min [invented: range100 >= 0.409 (long)]): train +34.9R (+0.142R/tr, 245, score 2.32), check +14.0R (+0.095R/tr, 147, score 1.13): 147 trades; check score +0.93→+1.13, total +12.9→+14.0R
- e2 (+inv_range100_long_min [invented: range100 >= 0.409 (long)]; macd_slow 26→34): train +46.2R (+0.194R/tr, 239, score 3.08), check +18.0R (+0.132R/tr, 136, score 1.55): 136 trades; check score +0.93→+1.55, total +12.9→+18.0R
- e3 (+inv_range100_long_min [invented: range100 >= 0.409 (long)]; macd_slow 26→34; +inv_vol_long_min [invented: vol >= 0.857 (long)]): train +51.6R (+0.266R/tr, 194, score 3.84), check +12.1R (+0.109R/tr, 111, score 1.16): 111 trades; check score +0.93→+1.16, total +12.9→+12.1R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +2.232 in score; 2 of 2 paths at least as good (their best +3.316), p 0.0297, needs ≤ 0.02 on 100; 433 backtests on noise.

## xauusd_h4_breakout_ema: C-0306 from xauusd_h4_breakout_ema@v3 · 2026-10-18 · **refused**

the base on train: 72 trades < 100. Qualified by 10Y +47.5R on 178; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 1 backtests (1 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## xauusd_h4_donchian: C-0305 from xauusd_h4_donchian@v7 · 2026-10-18 · **refused**

the base on train: 65 trades < 100. Qualified by 10Y +49.9R on 160; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 1 backtests (1 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## nas100_macd_session: C-0304 from nas100_macd_session@v3 · 2026-10-18 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +31.3R on 337; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 61 backtests (1 from backfill cells), 0.24 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +16.7R (+0.075R/tr, 224, score 1.16) | - | 25 (invented: trend_d1 >= 6.409 (long), range100 >= 0.677, trend_h4 >= 5.809 (long); 88 cuts made) | 0 | losers at +1R first 4%, winners' MFE 1.16R, TP 42%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +16.7R (+0.075R/tr, 224, score 1.16) | - | 6 | 0 | losers at +1R first 4%, winners' MFE 1.16R, TP 42%, stops back +1R 18% | no |

## nas100_macd_session: C-0303 from nas100_macd_session@v2 · 2026-10-17 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +20.6R on 648; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 116 backtests (2 from backfill cells), 0.12 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_min [invented: range100 >= 0.561]; +inv_range20_long_min [invented: range20 >= 0.882 (long)]; +inv_trend_long_min [invented: trend >= 2.052 (long)] | +5.9R (+0.014R/tr, 423, score 0.29) | +26.3R (+0.204R/tr, 129, score 2.37) | 25 (invented: range100 >= 0.561, range20 >= 0.882 (long), trend >= 2.052 (long); 125 cuts made) | 3 | losers at +1R first 3%, winners' MFE 1.17R, TP 40%, stops back +1R 22% | yes |
| 2 | e2 | - | +26.3R (+0.204R/tr, 129, score 2.37) | - | 25 | 0 | losers at +1R first 0%, winners' MFE 1.16R, TP 49%, stops back +1R 23% | no |
| 3 (½ step) | e2 | - | +26.3R (+0.204R/tr, 129, score 2.37) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 1.16R, TP 49%, stops back +1R 23% | no |

Check (base: +14.7R (+0.065R/tr, 225, score 0.97)):

- e1 (+inv_range100_min [invented: range100 >= 0.561]; +inv_range20_long_min [invented: range20 >= 0.882 (long)]; +inv_trend_long_min [invented: trend >= 2.052 (long)]): train +26.3R (+0.204R/tr, 129, score 2.37), check +23.6R (+0.319R/tr, 74): 74 trades < 100

## h_ichimoku_tk_cloud: C-0302 from h_ichimoku_tk_cloud@v1 · 2026-10-17 · **noise**

the climb finds as much on shuffled prices: gain +1.430R a trade; 2 of 77 shuffled paths at least as good (best +5.318), p ≥ 0.030 > 0.02. Qualified by 10Y +146.5R on 7282; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 21243 backtests (14 from backfill cells), 13.67 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range20_min [invented: range20 >= 0.707] | +55.9R (+0.011R/tr, 4989, score 0.47) | +152.0R (+0.075R/tr, 2015, score 1.90) | 18 (invented: range20 >= 0.707, trend >= 1.088, hour >= 13 (short); 174 cuts made) | 1 | losers at +1R first 18%, winners' MFE 2.60R, TP 0%, stops back +1R 29% | yes |
| 2 | e2 | - | +152.0R (+0.075R/tr, 2015, score 1.90) | - | 19 (invented: vol <= 0.836, hour >= 8, trend_d1 <= 9.728 (long); 120 cuts made) | 0 | losers at +1R first 20%, winners' MFE 2.66R, TP 0%, stops back +1R 28% | no |
| 3 (½ step) | e2 | - | +152.0R (+0.075R/tr, 2015, score 1.90) | - | 2 | 0 | losers at +1R first 20%, winners' MFE 2.66R, TP 0%, stops back +1R 28% | no |

Check (base: +93.4R (+0.041R/tr, 2293, score 1.26)):

- e1 (+inv_range20_min [invented: range20 >= 0.707]): train +152.0R (+0.075R/tr, 2015, score 1.90), check +196.3R (+0.204R/tr, 964, score 3.49): 964 trades; check score +1.26→+3.49, total +93.4→+196.3R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +1.430 in score; 2 of 77 paths at least as good (their best +5.318), p 0.0297, needs ≤ 0.02 on 100; 20717 backtests on noise.

## keltner_breakout: C-0301 from keltner_breakout@v6 · 2026-10-16 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +251.0R on 3454; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 317 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +85.2R (+0.037R/tr, 2273, score 0.93) | - | 20 (invented: vol <= 1.053, weekday >= 3, trend >= 4.251; 71 cuts made) | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | +85.2R (+0.037R/tr, 2273, score 0.93) | - | 5 | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 26% | no |

## keltner_breakout: C-0300 from keltner_breakout@v8 · 2026-10-16 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +194.9R on 1004, 5Y +229.8R on 1577; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 290 backtests (2 from backfill cells), 0.3 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +132.2R (+0.067R/tr, 1962, score 1.53) | - | 20 (invented: vol <= 1.049, weekday >= 3, hour <= 15; 71 cuts made) | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 25% | no |
| 2 (½ step) | e1 | - | +132.2R (+0.067R/tr, 1962, score 1.53) | - | 5 | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 25% | no |

## crypto_weekend_monday_continuation_f: C-0299 from crypto_weekend_monday_continuation_f@v1 · 2026-10-16 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +12.3R on 175, 5Y +21.7R on 314; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 74 backtests (2 from backfill cells), 0.13 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -49.6R (-0.124R/tr, 399, score -2.23) | - | 18 (invented: trend >= 4.957 (long), trend_h4 >= 4.423 (long), range100 >= 0.961 (long); 126 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 45%, stops back +1R 20% | no |
| 2 (½ step) | e1 | - | -49.6R (-0.124R/tr, 399, score -2.23) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 45%, stops back +1R 20% | no |

## fx_carry_calm: C-0298 from fx_carry_calm@v1 · 2026-10-16 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +2.0R on 225; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 252 backtests (8 from backfill cells), 0.16 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range20_max [invented: range20 <= 0.933] | +0.2R (+0.002R/tr, 141, score 0.02) | +4.2R (+0.037R/tr, 115, score 0.43) | 21 (invented: range100 >= 0.32, range20 <= 0.933, trend_h4 <= 2.12; 17 cuts made) | 1 | losers at +1R first 5%, winners' MFE 2.58R, TP 0%, stops back +1R 33% | yes |
| 2 | e2 | - | +4.2R (+0.037R/tr, 115, score 0.43) | - | 19 (invented: none; 0 cuts made) | 0 | losers at +1R first 4%, winners' MFE 2.58R, TP 0%, stops back +1R 0% | no |
| 3 (½ step) | e2 | - | +4.2R (+0.037R/tr, 115, score 0.43) | - | 6 | 0 | losers at +1R first 4%, winners' MFE 2.58R, TP 0%, stops back +1R 0% | no |

Check (base: +1.7R (+0.020R/tr, 84, score 0.31)):

- e1 (+inv_range20_max [invented: range20 <= 0.933]): train +4.2R (+0.037R/tr, 115, score 0.43), check +1.6R (+0.023R/tr, 70): 70 trades < 100

## index_tiny_gap_fade: C-0297 from index_tiny_gap_fade@v1 · 2026-10-16 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +59.6R on 189, 5Y +96.0R on 336; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 80 backtests (2 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -125.9R (-0.307R/tr, 410, score -2.08) | - | 19 (invented: trend_d1 <= -11.232 (short), trend_h4 <= -8.9 (short), weekday >= 4 (short); 150 cuts made) | 0 | losers at +1R first 28%, winners' MFE 5.79R, TP 0%, stops back +1R 42% | no |
| 2 (½ step) | e1 | - | -125.9R (-0.307R/tr, 410, score -2.08) | - | 5 | 0 | losers at +1R first 28%, winners' MFE 5.79R, TP 0%, stops back +1R 42% | no |

## williams_r_trend_pullback: C-0296 from williams_r_trend_pullback@v1 · 2026-10-16 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +11.8R on 962; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 294 backtests (0 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_max [invented: trend <= -0.4]; +inv_trend_h4_max [invented: trend_h4 <= 0.085] | -14.8R (-0.025R/tr, 599, score -0.44) | +19.7R (+0.184R/tr, 107, score 1.33) | 20 (invented: vol <= 0.89, trend_h4 <= 0.085, trend <= -0.4; 70 cuts made) | 2 | losers at +1R first 14%, winners' MFE 1.90R, TP 0%, stops back +1R 28% | yes |
| 2 | e2 | - | +19.7R (+0.184R/tr, 107, score 1.33) | - | 19 | 0 | losers at +1R first 18%, winners' MFE 2.02R, TP 0%, stops back +1R 30% | no |
| 3 (½ step) | e2 | sl_atr 2.0→1.75 | +19.7R (+0.184R/tr, 107, score 1.33) | +25.2R (+0.234R/tr, 108, score 1.53) | 4 | 1 | losers at +1R first 18%, winners' MFE 2.02R, TP 0%, stops back +1R 30% | yes |
| 4 | e3 | - | +25.2R (+0.234R/tr, 108, score 1.53) | - | 19 | 0 | losers at +1R first 25%, winners' MFE 2.30R, TP 0%, stops back +1R 27% | no |
| 5 (½ step) | e3 | - | +25.2R (+0.234R/tr, 108, score 1.53) | - | 4 | 0 | losers at +1R first 25%, winners' MFE 2.30R, TP 0%, stops back +1R 27% | no |

Check (base: +28.4R (+0.078R/tr, 363, score 0.95)):

- e1 (+inv_trend_max [invented: trend <= -0.4]; +inv_trend_h4_max [invented: trend_h4 <= 0.085]): train +19.7R (+0.184R/tr, 107, score 1.33), check +9.8R (+0.114R/tr, 86): 86 trades < 100
- e2 (+inv_trend_max [invented: trend <= -0.4]; +inv_trend_h4_max [invented: trend_h4 <= 0.085]; sl_atr 2.0→1.75): train +25.2R (+0.234R/tr, 108, score 1.53), check +11.5R (+0.130R/tr, 89): 89 trades < 100

## usd_month_end_hedge_flow: C-0295 from usd_month_end_hedge_flow@v1 · 2026-10-16 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +14.4R on 452; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 664 backtests (4 from backfill cells), 0.13 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_short_min [invented: trend >= 1.731 (short)]; +inv_range20_min [invented: range20 >= 0.6] | -6.2R (-0.020R/tr, 312, score -0.32) | +15.1R (+0.133R/tr, 114, score 1.31) | 18 (invented: range20 >= 0.6, trend >= 1.731 (short), range100 >= 0.732 (short); 123 cuts made) | 3 | losers at +1R first 0%, winners' MFE 0.63R, TP 0%, stops back +1R 9% | yes |
| 2 | e2 | +group jpy: USDJPY,EURJPY,GBPJPY (symbol) | +15.1R (+0.133R/tr, 114, score 1.31) | +37.9R (+0.181R/tr, 209, score 2.20) | 17 | 1 | losers at +1R first 0%, winners' MFE 0.74R, TP 0%, stops back +1R 8% | yes |
| 3 | e3 | - | +37.9R (+0.181R/tr, 209, score 2.20) | - | 15 | 0 | losers at +1R first 0%, winners' MFE 0.75R, TP 0%, stops back +1R 5% | no |
| 4 (½ step) | e3 | sl_atr 0.6→0.5 | +37.9R (+0.181R/tr, 209, score 2.20) | +48.9R (+0.234R/tr, 209, score 2.46) | 2 | 1 | losers at +1R first 0%, winners' MFE 0.75R, TP 0%, stops back +1R 5% | yes |
| 5 | e4 | - | +48.9R (+0.234R/tr, 209, score 2.46) | - | 14 | 0 | losers at +1R first 2%, winners' MFE 0.90R, TP 0%, stops back +1R 7% | no |
| 6 (½ step) | e4 | sl_atr 0.5→0.4 | +48.9R (+0.234R/tr, 209, score 2.46) | +64.4R (+0.308R/tr, 209, score 2.68) | 2 | 1 | losers at +1R first 2%, winners' MFE 0.90R, TP 0%, stops back +1R 7% | yes |
| 7 | e5 | - | +64.4R (+0.308R/tr, 209, score 2.68) | - | 14 | 0 | losers at +1R first 4%, winners' MFE 1.13R, TP 0%, stops back +1R 5% | no |
| 8 (½ step) | e5 | - | +64.4R (+0.308R/tr, 209, score 2.68) | - | 1 | 0 | losers at +1R first 4%, winners' MFE 1.13R, TP 0%, stops back +1R 5% | no |

Check (base: +20.5R (+0.147R/tr, 140, score 1.61)):

- e1 (+inv_trend_short_min [invented: trend >= 1.731 (short)]; +inv_range20_min [invented: range20 >= 0.6]): train +15.1R (+0.133R/tr, 114, score 1.31), check -1.8R (-0.054R/tr, 33): 33 trades < 100
- e2 (+inv_trend_short_min [invented: trend >= 1.731 (short)]; +inv_range20_min [invented: range20 >= 0.6]; +group jpy: USDJPY,EURJPY,GBPJPY (symbol)): train +37.9R (+0.181R/tr, 209, score 2.20), check -3.6R (-0.043R/tr, 84): 84 trades < 100
- e3 (+inv_trend_short_min [invented: trend >= 1.731 (short)]; +inv_range20_min [invented: range20 >= 0.6]; +group jpy: USDJPY,EURJPY,GBPJPY (symbol); sl_atr 0.6→0.5): train +48.9R (+0.234R/tr, 209, score 2.46), check -1.4R (-0.017R/tr, 84): 84 trades < 100
- e4 (+inv_trend_short_min [invented: trend >= 1.731 (short)]; +inv_range20_min [invented: range20 >= 0.6]; +group jpy: USDJPY,EURJPY,GBPJPY (symbol); sl_atr 0.6→0.4): train +64.4R (+0.308R/tr, 209, score 2.68), check +0.0R (+0.000R/tr, 84): 84 trades < 100

## keltner_d1_trend: C-0294 from keltner_d1_trend@v2 · 2026-10-16 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +65.5R on 539; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 153 backtests (1 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +6.7R (+0.019R/tr, 360, score 0.21) | - | 13 (invented: trend >= 4.483, trend_d1 <= 4.695, weekday <= 2; 53 cuts made) | 0 | losers at +1R first 23%, winners' MFE 3.01R, TP 0%, stops back +1R 8% | no |
| 2 (½ step) | e1 | - | +6.7R (+0.019R/tr, 360, score 0.21) | - | 1 | 0 | losers at +1R first 23%, winners' MFE 3.01R, TP 0%, stops back +1R 8% | no |

## pgo_breakout_f: C-0293 from pgo_breakout_f@v1 · 2026-10-16 · **noise**

the climb finds as much on shuffled prices: gain +0.806R a trade; 2 of 2 shuffled paths at least as good (best +4.010), p ≥ 0.030 > 0.02. Qualified by 10Y +80.7R on 831; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 937 backtests (10 from backfill cells), 0.32 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_hour_short_max [invented: hour <= 13 (short)] | +69.9R (+0.126R/tr, 555, score 2.01) | +86.7R (+0.206R/tr, 420, score 2.82) | 17 (invented: range20 <= 0.015 (short), hour <= 13 (short), trend_d1 >= -2.979 (short); 174 cuts made) | 1 | losers at +1R first 28%, winners' MFE 1.99R, TP 38%, stops back +1R 35% | yes |
| 2 | e2 | - | +86.7R (+0.206R/tr, 420, score 2.82) | - | 18 (invented: range100 <= 0.985, trend_d1 >= -3.203, weekday >= 4 (short); 126 cuts made) | 0 | losers at +1R first 24%, winners' MFE 1.98R, TP 41%, stops back +1R 33% | no |
| 3 (½ step) | e2 | - | +86.7R (+0.206R/tr, 420, score 2.82) | - | 4 | 0 | losers at +1R first 24%, winners' MFE 1.98R, TP 41%, stops back +1R 33% | no |

Check (base: +10.8R (+0.039R/tr, 276, score 0.46)):

- e1 (+inv_hour_short_max [invented: hour <= 13 (short)]): train +86.7R (+0.206R/tr, 420, score 2.82), check +17.4R (+0.077R/tr, 227, score 0.83): 227 trades; check score +0.46→+0.83, total +10.8→+17.4R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +0.806 in score; 2 of 2 paths at least as good (their best +4.010), p 0.0297, needs ≤ 0.02 on 100; 669 backtests on noise.

## xauusd_h4_breakout_ema: C-0292 from xauusd_h4_breakout_ema@v2 · 2026-10-16 · **noise**

the climb finds as much on shuffled prices: gain +0.997R a trade; 2 of 9 shuffled paths at least as good (best +3.477), p ≥ 0.030 > 0.02. Qualified by 10Y +40.9R on 241; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 834 backtests (0 from backfill cells), 1.15 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_min [invented: trend >= 1.729]; +inv_trend_d1_min [invented: trend_d1 >= 1.79] | -1.8R (-0.014R/tr, 127, score -0.12) | +11.6R (+0.112R/tr, 104, score 0.88) | 20 (invented: trend >= 1.729, range100 >= 0.661, trend_d1 >= 1.79; 16 cuts made) | 2 | losers at +1R first 22%, winners' MFE 1.97R, TP 33%, stops back +1R 16% | yes |
| 2 | e2 | - | +11.6R (+0.112R/tr, 104, score 0.88) | - | 19 | 0 | losers at +1R first 25%, winners' MFE 1.98R, TP 36%, stops back +1R 16% | no |
| 3 (½ step) | e2 | - | +11.6R (+0.112R/tr, 104, score 0.88) | - | 4 | 0 | losers at +1R first 25%, winners' MFE 1.98R, TP 36%, stops back +1R 16% | no |

Check (base: +43.4R (+0.381R/tr, 114, score 2.76)):

- e1 (+inv_trend_min [invented: trend >= 1.729]; +inv_trend_d1_min [invented: trend_d1 >= 1.79]): train +11.6R (+0.112R/tr, 104, score 0.88), check +42.6R (+0.422R/tr, 101, score 2.82): 101 trades; check score +2.76→+2.82, total +43.4→+42.6R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +0.997 in score; 2 of 9 paths at least as good (their best +3.477), p 0.0297, needs ≤ 0.02 on 100; 734 backtests on noise.

## golden_master: C-0291 from golden_master@v10 · 2026-10-16 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +55.4R on 311; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 157 backtests (0 from backfill cells), 0.52 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_hour_max [invented: hour <= 13] | -4.2R (-0.025R/tr, 170, score -0.19) | +17.1R (+0.153R/tr, 112, score 0.88) | 22 (invented: hour <= 13, body <= 1.003, range100 <= 0.606; 35 cuts made) | 1 | losers at +1R first 31%, winners' MFE 3.71R, TP 15%, stops back +1R 35% | yes |
| 2 | e2 | ema_len 200→175 | +17.1R (+0.153R/tr, 112, score 0.88) | +19.6R (+0.180R/tr, 109, score 1.01) | 20 (invented: none; 0 cuts made) | 1 | losers at +1R first 38%, winners' MFE 3.75R, TP 20%, stops back +1R 47% | yes |
| 3 | e3 | - | +19.6R (+0.180R/tr, 109, score 1.01) | - | 20 (invented: none; 0 cuts made) | 0 | losers at +1R first 38%, winners' MFE 3.75R, TP 20%, stops back +1R 48% | no |
| 4 (½ step) | e3 | - | +19.6R (+0.180R/tr, 109, score 1.01) | - | 6 | 0 | losers at +1R first 38%, winners' MFE 3.75R, TP 20%, stops back +1R 48% | no |

Check (base: +60.5R (+0.429R/tr, 141, score 2.54)):

- e1 (+inv_hour_max [invented: hour <= 13]): train +17.1R (+0.153R/tr, 112, score 0.88), check +41.4R (+0.413R/tr, 100, score 1.96): check score +2.54→+1.96, total +60.5→+41.4R: below the base
- e2 (+inv_hour_max [invented: hour <= 13]; ema_len 200→175): train +19.6R (+0.180R/tr, 109, score 1.01), check +45.5R (+0.474R/tr, 96): 96 trades < 100

## pension_rebalance_month_end: C-0290 from pension_rebalance_month_end@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +0.3R on 425; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 267 backtests (10 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_min [invented: trend >= -0.189] | +5.2R (+0.018R/tr, 295, score 0.31) | +17.1R (+0.097R/tr, 177, score 1.50) | 16 (invented: body >= 0.242, trend >= -0.189, trend_d1 >= 1.176; 120 cuts made) | 2 | losers at +1R first 0%, winners' MFE 0.69R, TP 0%, stops back +1R 5% | yes |
| 2 | e2 | - | +17.1R (+0.097R/tr, 177, score 1.50) | - | 17 (invented: range20 <= 0.865, body >= 0.506 (long), vol <= 1.145; 78 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.67R, TP 0%, stops back +1R 0% | no |
| 3 (½ step) | e2 | - | +17.1R (+0.097R/tr, 177, score 1.50) | - | 2 | 0 | losers at +1R first 0%, winners' MFE 0.67R, TP 0%, stops back +1R 0% | no |

Check (base: -4.9R (-0.037R/tr, 130, score -0.54)):

- e1 (+inv_trend_min [invented: trend >= -0.189]): train +17.1R (+0.097R/tr, 177, score 1.50), check -5.3R (-0.072R/tr, 74): 74 trades < 100

## tsmom_sign_12m_monthly: C-0289 from tsmom_sign_12m_monthly@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +11.7R on 206, 5Y +9.6R on 321; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 176 backtests (0 from backfill cells), 0.1 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -27.8R (-0.060R/tr, 465, score -1.88) | - | 15 (invented: body >= 0.133, trend_h4 >= 1.041, trend >= 1.086; 148 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.56R, TP 0%, stops back +1R 4% | no |
| 2 (½ step) | e1 | - | -27.8R (-0.060R/tr, 465, score -1.88) | - | 2 | 0 | losers at +1R first 0%, winners' MFE 0.56R, TP 0%, stops back +1R 4% | no |

## ichimoku_dax_kumo: C-0288 from ichimoku_dax_kumo@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +4.9R on 124, 5Y +0.3R on 234; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 297 backtests (2 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_max [invented: trend_d1 <= 2.481] | -22.4R (-0.065R/tr, 346, score -0.99) | +17.7R (+0.085R/tr, 209, score 1.05) | 20 (invented: trend_d1 <= 2.481, weekday >= 3, body <= -0.629; 154 cuts made) | 3 | losers at +1R first 9%, winners' MFE 1.54R, TP 0%, stops back +1R 13% | yes |
| 2 | e2 | +inv_weekday_short_min [invented: weekday >= 3 (short)] | +17.7R (+0.085R/tr, 209, score 1.05) | +30.8R (+0.217R/tr, 142, score 2.10) | 21 (invented: weekday >= 3 (short), hour >= 13 (short), trend_h4 >= -0.718 (short); 117 cuts made) | 1 | losers at +1R first 11%, winners' MFE 1.56R, TP 0%, stops back +1R 20% | yes |
| 3 | e3 | - | +30.8R (+0.217R/tr, 142, score 2.10) | - | 19 | 0 | losers at +1R first 11%, winners' MFE 1.48R, TP 0%, stops back +1R 25% | no |
| 4 (½ step) | e3 | - | +30.8R (+0.217R/tr, 142, score 2.10) | - | 4 | 0 | losers at +1R first 11%, winners' MFE 1.48R, TP 0%, stops back +1R 25% | no |

Check (base: +4.9R (+0.039R/tr, 124, score 0.36)):

- e1 (+inv_trend_d1_max [invented: trend_d1 <= 2.481]): train +17.7R (+0.085R/tr, 209, score 1.05), check -5.6R (-0.076R/tr, 74): 74 trades < 100
- e2 (+inv_trend_d1_max [invented: trend_d1 <= 2.481]; +inv_weekday_short_min [invented: weekday >= 3 (short)]): train +30.8R (+0.217R/tr, 142, score 2.10), check -10.4R (-0.218R/tr, 48): 48 trades < 100

## index_trend_hold: C-0287 from index_trend_hold@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +15.7R on 362, 5Y +2.6R on 625; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 121 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -48.8R (-0.057R/tr, 857, score -3.25) | - | 15 (invented: vol >= 1.207, range20 <= 0.374, body >= 1.261; 70 cuts made) | 0 | losers at +1R first 2%, winners' MFE 1.51R, TP 0%, stops back +1R 17% | no |
| 2 (½ step) | e1 | - | -48.8R (-0.057R/tr, 857, score -3.25) | - | 2 | 0 | losers at +1R first 2%, winners' MFE 1.51R, TP 0%, stops back +1R 17% | no |

## keltner_first_pullback: C-0286 from keltner_first_pullback@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +8.4R on 415, 5Y +2.7R on 675; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 280 backtests (8 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -90.4R (-0.104R/tr, 866, score -2.06) | - | 21 (invented: vol >= 1.163, range20 >= 0.764, trend_h4 <= 1.687; 71 cuts made) | 0 | losers at +1R first 23%, winners' MFE 2.62R, TP 18%, stops back +1R 33% | no |
| 2 (½ step) | e1 | - | -90.4R (-0.104R/tr, 866, score -2.06) | - | 6 | 0 | losers at +1R first 23%, winners' MFE 2.62R, TP 18%, stops back +1R 33% | no |

## gold_day_session_trend: C-0285 from gold_day_session_trend@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +32.2R on 182, 5Y +4.5R on 379; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 59 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -31.8R (-0.061R/tr, 523, score -1.67) | - | 24 (invented: weekday >= 3, range20 >= 0.952, range100 <= 0.418; 136 cuts made) | 0 | losers at +1R first 2%, winners' MFE 0.94R, TP 0%, stops back +1R 15% | no |
| 2 (½ step) | e1 | - | -31.8R (-0.061R/tr, 523, score -1.67) | - | 6 | 0 | losers at +1R first 2%, winners' MFE 0.94R, TP 0%, stops back +1R 15% | no |

## xauusd_asia_drift: C-0284 from xauusd_asia_drift@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +34.1R on 771, 5Y +6.6R on 1286; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 48 backtests (0 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -139.9R (-0.077R/tr, 1805, score -3.02) | - | 17 (invented: range20 >= 0.808, trend <= -1.978, range100 <= 0.226; 62 cuts made) | 0 | - | no |
| 2 (½ step) | e1 | - | -139.9R (-0.077R/tr, 1805, score -3.02) | - | 2 | 0 | - | no |

## turtle_fixed_bracket: C-0283 from turtle_fixed_bracket@v2 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +40.4R on 266, 5Y +15.2R on 459; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 66 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -50.8R (-0.077R/tr, 660, score -1.02) | - | 16 (invented: trend >= 2.172, weekday >= 4, trend_h4 >= 2.063; 172 cuts made) | 0 | losers at +1R first 22%, winners' MFE 3.05R, TP 0%, stops back +1R 29% | no |
| 2 (½ step) | e1 | - | -50.8R (-0.077R/tr, 660, score -1.02) | - | 2 | 0 | losers at +1R first 22%, winners' MFE 3.05R, TP 0%, stops back +1R 29% | no |

## fx_ema_cross_daily_trend: C-0282 from fx_ema_cross_daily_trend@v1 · 2026-10-15 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 3Y +13.0R on 319, 5Y +20.3R on 446; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 223 backtests (2 from backfill cells), 0.15 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_body_min [invented: body >= 0.502] | -31.5R (-0.048R/tr, 662, score -0.86) | +13.5R (+0.101R/tr, 133, score 0.79) | 20 (invented: body >= 0.502, vol >= 1.126, trend >= -0.893 (short); 173 cuts made) | 1 | - | yes |
| 2 | e2 | +inv_range100_long_min [invented: range100 >= 0.527 (long)]; +clear_of_daily | +13.5R (+0.101R/tr, 133, score 0.79) | +25.4R (+0.242R/tr, 105, score 1.65) | 21 (invented: hour <= 14, range100 >= 0.527 (long), vol <= 0.872 (short); 33 cuts made) | 2 | losers at +1R first 24%, winners' MFE 2.02R, TP 37%, stops back +1R 33% | yes |
| 3 | e3 | - | +25.4R (+0.242R/tr, 105, score 1.65) | - | 19 | 0 | losers at +1R first 24%, winners' MFE 2.02R, TP 41%, stops back +1R 27% | no |
| 4 (½ step) | e3 | - | +25.4R (+0.242R/tr, 105, score 1.65) | - | 4 | 0 | losers at +1R first 24%, winners' MFE 2.02R, TP 41%, stops back +1R 27% | no |

Check (base: +13.0R (+0.041R/tr, 319, score 0.44)):

- e1 (+inv_body_min [invented: body >= 0.502]): train +13.5R (+0.101R/tr, 133, score 0.79), check -23.9R (-0.214R/tr, 112, score -1.83): check score +0.44→-1.83, total +13.0→-23.9R: below the base
- e2 (+inv_body_min [invented: body >= 0.502]; +inv_range100_long_min [invented: range100 >= 0.527 (long)]; +clear_of_daily): train +25.4R (+0.242R/tr, 105, score 1.65), check -19.5R (-0.226R/tr, 86): 86 trades < 100

## ger40_ma_stack_rsi_engulf_long: C-0281 from ger40_ma_stack_rsi_engulf_long@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +18.0R on 182, 5Y +25.0R on 285; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 59 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -19.7R (-0.056R/tr, 355, score -1.12) | - | 24 (invented: trend_d1 <= 6.725, range100 >= 0.932, weekday >= 3; 54 cuts made) | 0 | losers at +1R first 4%, winners' MFE 1.12R, TP 33%, stops back +1R 21% | no |
| 2 (½ step) | e1 | - | -19.7R (-0.056R/tr, 355, score -1.12) | - | 6 | 0 | losers at +1R first 4%, winners' MFE 1.12R, TP 33%, stops back +1R 21% | no |

## tsmom_12m: C-0280 from tsmom_12m@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +13.1R on 207, 5Y +27.2R on 348; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 492 backtests (7 from backfill cells), 0.08 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_vol_max [invented: vol <= 0.956] | -22.8R (-0.049R/tr, 464, score -0.90) | +15.8R (+0.085R/tr, 186, score 0.97) | 16 (invented: vol <= 0.956, range20 <= 0.44, trend_d1 >= 0.242 (short); 139 cuts made) | 2 | - | yes |
| 2 | e2 | +inv_trend_short_min [invented: trend >= 1.813 (short)] | +15.8R (+0.085R/tr, 186, score 0.97) | +28.5R (+0.248R/tr, 115, score 2.18) | 17 (invented: trend >= 1.813 (short), trend_h4 >= 1.795 (short), range100 >= 0.838 (short); 107 cuts made) | 3 | losers at +1R first 6%, winners' MFE 1.12R, TP 0%, stops back +1R 10% | yes |
| 3 | e3 | - | +28.5R (+0.248R/tr, 115, score 2.18) | - | 15 | 0 | losers at +1R first 5%, winners' MFE 1.11R, TP 0%, stops back +1R 11% | no |
| 4 (½ step) | e3 | - | +28.5R (+0.248R/tr, 115, score 2.18) | - | 2 | 0 | losers at +1R first 5%, winners' MFE 1.11R, TP 0%, stops back +1R 11% | no |

Check (base: +14.9R (+0.070R/tr, 213, score 0.85)):

- e1 (+inv_vol_max [invented: vol <= 0.956]): train +15.8R (+0.085R/tr, 186, score 0.97), check +5.2R (+0.068R/tr, 76): 76 trades < 100
- e2 (+inv_vol_max [invented: vol <= 0.956]; +inv_trend_short_min [invented: trend >= 1.813 (short)]): train +28.5R (+0.248R/tr, 115, score 2.18), check +11.9R (+0.216R/tr, 55): 55 trades < 100

## nas100_macd_us_session: C-0279 from nas100_macd_us_session@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +13.5R on 371, 5Y +35.5R on 613; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 191 backtests (0 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range20_min [invented: range20 >= 0.9]; +inv_trend_min [invented: trend >= 2.878] | -54.3R (-0.065R/tr, 836, score -2.03) | +18.2R (+0.155R/tr, 118, score 1.88) | 19 (invented: trend >= 2.878, range20 >= 0.9, range100 >= 0.93; 171 cuts made) | 2 | losers at +1R first 0%, winners' MFE 1.00R, TP 43%, stops back +1R 25% | yes |
| 2 | e2 | +group euidx: GER40,UK100 (symbol) | +18.2R (+0.155R/tr, 118, score 1.88) | +34.5R (+0.189R/tr, 182, score 2.84) | 18 | 1 | losers at +1R first 0%, winners' MFE 0.95R, TP 57%, stops back +1R 14% | yes |
| 3 | e3 | - | +34.5R (+0.189R/tr, 182, score 2.84) | - | 17 | 0 | losers at +1R first 0%, winners' MFE 0.95R, TP 56%, stops back +1R 17% | no |
| 4 (½ step) | e3 | - | +34.5R (+0.189R/tr, 182, score 2.84) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.95R, TP 56%, stops back +1R 17% | no |

Check (base: +13.5R (+0.036R/tr, 371, score 0.77)):

- e1 (+inv_range20_min [invented: range20 >= 0.9]; +inv_trend_min [invented: trend >= 2.878]): train +18.2R (+0.155R/tr, 118, score 1.88), check +20.2R (+0.381R/tr, 53): 53 trades < 100
- e2 (+inv_range20_min [invented: range20 >= 0.9]; +inv_trend_min [invented: trend >= 2.878]; +group euidx: GER40,UK100 (symbol)): train +34.5R (+0.189R/tr, 182, score 2.84), check +19.9R (+0.229R/tr, 87): 87 trades < 100

## rsi_trend_pullback: C-0278 from rsi_trend_pullback@v1 · 2026-10-15 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 3Y +64.0R on 1517, 5Y +45.5R on 2386; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 708 backtests (8 from backfill cells), 0.21 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_body_min [invented: body >= 1.332] | -221.7R (-0.069R/tr, 3198, score -1.76) | +64.4R (+0.072R/tr, 897, score 1.02) | 20 (invented: body >= 1.332, trend_d1 <= 2.21, trend_h4 <= 0.744; 71 cuts made) | 1 | losers at +1R first 26%, winners' MFE 2.94R, TP 0%, stops back +1R 36% | yes |
| 2 | e2 | - | +64.4R (+0.072R/tr, 897, score 1.02) | - | 21 (invented: trend_d1 <= 4.839, vol >= 1.205, range20 >= 0.738; 60 cuts made) | 0 | losers at +1R first 31%, winners' MFE 3.10R, TP 0%, stops back +1R 35% | no |
| 3 (½ step) | e2 | - | +64.4R (+0.072R/tr, 897, score 1.02) | - | 6 | 0 | losers at +1R first 31%, winners' MFE 3.10R, TP 0%, stops back +1R 35% | no |

Check (base: +64.0R (+0.042R/tr, 1517, score 0.64)):

- e1 (+inv_body_min [invented: body >= 1.332]): train +64.4R (+0.072R/tr, 897, score 1.02), check -13.8R (-0.031R/tr, 452, score -0.31): check score +0.64→-0.31, total +64.0→-13.8R: below the base

## nas100_midday_long: C-0277 from nas100_midday_long@v1 · 2026-10-15 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 3Y +51.7R on 1541, 5Y +45.8R on 2574; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 194 backtests (0 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range20_min [invented: range20 >= 0.872] | -70.0R (-0.019R/tr, 3603, score -1.25) | +37.3R (+0.051R/tr, 727, score 1.77) | 18 (invented: range20 >= 0.872, range100 >= 0.896, trend >= 2.886; 62 cuts made) | 1 | losers at +1R first 1%, winners' MFE 0.62R, TP 0%, stops back +1R 10% | yes |
| 2 | e2 | - | +37.3R (+0.051R/tr, 727, score 1.77) | - | 19 (invented: body >= 1.037, range100 >= 0.91, trend >= 3.971; 55 cuts made) | 0 | losers at +1R first 1%, winners' MFE 0.57R, TP 0%, stops back +1R 10% | no |
| 3 (½ step) | e2 | - | +37.3R (+0.051R/tr, 727, score 1.77) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.57R, TP 0%, stops back +1R 10% | no |

Check (base: +51.7R (+0.034R/tr, 1541, score 1.41)):

- e1 (+inv_range20_min [invented: range20 >= 0.872]): train +37.3R (+0.051R/tr, 727, score 1.77), check +18.5R (+0.059R/tr, 313, score 1.26): check score +1.41→+1.26, total +51.7→+18.5R: below the base

## nas100_macd_session: C-0276 from nas100_macd_session@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 3Y +17.9R on 361, 5Y +46.3R on 599; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 227 backtests (0 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range20_min [invented: range20 >= 0.898]; +inv_trend_min [invented: trend >= 2.878] | -51.7R (-0.063R/tr, 819, score -1.83) | +22.1R (+0.189R/tr, 117, score 2.05) | 25 (invented: range20 >= 0.898, trend >= 2.878, range100 >= 0.93; 171 cuts made) | 2 | losers at +1R first 4%, winners' MFE 1.19R, TP 37%, stops back +1R 25% | yes |
| 2 | e2 | +group euidx: GER40,UK100 (symbol) | +22.1R (+0.189R/tr, 117, score 2.05) | +38.5R (+0.212R/tr, 181, score 2.88) | 24 | 1 | losers at +1R first 0%, winners' MFE 1.14R, TP 50%, stops back +1R 12% | yes |
| 3 | e3 | - | +38.5R (+0.212R/tr, 181, score 2.88) | - | 23 | 0 | losers at +1R first 3%, winners' MFE 1.14R, TP 48%, stops back +1R 15% | no |
| 4 (½ step) | e3 | - | +38.5R (+0.212R/tr, 181, score 2.88) | - | 6 | 0 | losers at +1R first 3%, winners' MFE 1.14R, TP 48%, stops back +1R 15% | no |

Check (base: +17.9R (+0.050R/tr, 361, score 0.92)):

- e1 (+inv_range20_min [invented: range20 >= 0.898]; +inv_trend_min [invented: trend >= 2.878]): train +22.1R (+0.189R/tr, 117, score 2.05), check +20.5R (+0.387R/tr, 53): 53 trades < 100
- e2 (+inv_range20_min [invented: range20 >= 0.898]; +inv_trend_min [invented: trend >= 2.878]; +group euidx: GER40,UK100 (symbol)): train +38.5R (+0.212R/tr, 181, score 2.88), check +21.4R (+0.243R/tr, 88): 88 trades < 100

## ema200_adx_gold_cross: C-0275 from ema200_adx_gold_cross@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +100.5R on 782, 5Y +62.2R on 1259; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 106 backtests (0 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -252.8R (-0.146R/tr, 1732, score -3.22) | - | 29 (invented: trend_h4 <= 1.203, range20 >= 0.855, trend_d1 <= 2.585; 71 cuts made) | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |
| 2 (½ step) | e1 | - | -252.8R (-0.146R/tr, 1732, score -3.22) | - | 8 | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |

## nas100_orb30_break: C-0274 from nas100_orb30_break@v1 · 2026-10-15 · **noise**

the climb finds as much on shuffled prices: gain +3.479R a trade; 2 of 12 shuffled paths at least as good (best +4.618), p ≥ 0.030 > 0.02. Qualified by 3Y +35.3R on 694, 5Y +71.5R on 1155; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 1670 backtests (0 from backfill cells), 1.28 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_min [invented: range100 >= 0.964] | -97.6R (-0.062R/tr, 1582, score -2.00) | +33.3R (+0.090R/tr, 370, score 1.48) | 24 (invented: range100 >= 0.964, trend >= 3.363, vol <= 1.704; 173 cuts made) | 1 | - | yes |
| 2 | e2 | +inv_body_max [invented: body <= 1.227]; rr 2→3 | +33.3R (+0.090R/tr, 370, score 1.48) | +59.5R (+0.266R/tr, 224, score 2.89) | 25 (invented: body <= 1.227, hour <= 10.5, trend_h4 <= 11.776; 45 cuts made) | 2 | losers at +1R first 14%, winners' MFE 1.57R, TP 21%, stops back +1R 26% | yes |
| 3 | e3 | min_range_atr 0.15→0.2 | +59.5R (+0.266R/tr, 224, score 2.89) | +68.4R (+0.335R/tr, 204, score 3.47) | 23 | 1 | losers at +1R first 14%, winners' MFE 1.84R, TP 10%, stops back +1R 28% | yes |
| 4 | e4 | rr 3→4 | +68.4R (+0.335R/tr, 204, score 3.47) | +75.6R (+0.370R/tr, 204, score 3.62) | 23 | 1 | losers at +1R first 14%, winners' MFE 1.84R, TP 10%, stops back +1R 28% | yes |
| 5 | e5 | - | +75.6R (+0.370R/tr, 204, score 3.62) | - | 22 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 3%, stops back +1R 28% | no |
| 6 (½ step) | e5 | min_range_atr 0.2→0.225 | +75.6R (+0.370R/tr, 204, score 3.62) | +80.6R (+0.424R/tr, 190, score 3.94) | 2 | 1 | losers at +1R first 14%, winners' MFE 1.84R, TP 3%, stops back +1R 28% | yes |
| 7 | e6 | - | +80.6R (+0.424R/tr, 190, score 3.94) | - | 22 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 4%, stops back +1R 27% | no |
| 8 (½ step) | e6 | - | +80.6R (+0.424R/tr, 190, score 3.94) | - | 2 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 4%, stops back +1R 27% | no |

Check (base: +35.3R (+0.051R/tr, 694, score 1.06)):

- e1 (+inv_range100_min [invented: range100 >= 0.964]): train +33.3R (+0.090R/tr, 370, score 1.48), check +28.6R (+0.177R/tr, 162, score 1.81): 162 trades; check score +1.06→+1.81, total +35.3→+28.6R ← **the pick**
- e2 (+inv_range100_min [invented: range100 >= 0.964]; +inv_body_max [invented: body <= 1.227]; rr 2→3): train +59.5R (+0.266R/tr, 224, score 2.89), check +4.5R (+0.038R/tr, 117, score 0.33): check score +1.06→+0.33, total +35.3→+4.5R: below the base
- e3 (+inv_range100_min [invented: range100 >= 0.964]; +inv_body_max [invented: body <= 1.227]; rr 2→3; min_range_atr 0.15→0.2): train +68.4R (+0.335R/tr, 204, score 3.47), check +0.3R (+0.003R/tr, 109, score 0.02): check score +1.06→+0.02, total +35.3→+0.3R: below the base
- e4 (+inv_range100_min [invented: range100 >= 0.964]; +inv_body_max [invented: body <= 1.227]; rr 2→4; min_range_atr 0.15→0.2): train +75.6R (+0.370R/tr, 204, score 3.62), check +0.4R (+0.004R/tr, 109, score 0.03): check score +1.06→+0.03, total +35.3→+0.4R: below the base
- e5 (+inv_range100_min [invented: range100 >= 0.964]; +inv_body_max [invented: body <= 1.227]; rr 2→4; min_range_atr 0.15→0.225): train +80.6R (+0.424R/tr, 190, score 3.94), check +0.8R (+0.007R/tr, 105, score 0.06): check score +1.06→+0.06, total +35.3→+0.8R: below the base

Noise test (the same climb on shuffled prices): **failed**: gain +3.479 in score; 2 of 12 paths at least as good (their best +4.618), p 0.0297, needs ≤ 0.02 on 100; 1352 backtests on noise.

## orb_dynamic_range: C-0273 from orb_dynamic_range@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +60.0R on 1525, 5Y +122.8R on 2543; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 72 backtests (2 from backfill cells), 0.11 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -287.2R (-0.082R/tr, 3522, score -3.17) | - | 17 (invented: trend >= 3.482, range100 >= 0.976, vol >= 1.868; 176 cuts made) | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |
| 2 (½ step) | e1 | - | -287.2R (-0.082R/tr, 3522, score -3.17) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |

## nas100_monday_ny_long: C-0272 from nas100_monday_ny_long@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +89.6R on 310, 5Y +134.2R on 514; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 94 backtests (0 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -168.3R (-0.236R/tr, 712, score -1.71) | - | 17 (invented: range100 >= 0.867, vol <= 0.716, body >= 0.18; 56 cuts made) | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | -168.3R (-0.236R/tr, 712, score -1.71) | - | 2 | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |

## opening_range_breakout: C-0271 from opening_range_breakout@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +94.2R on 4594, 5Y +530.1R on 7651; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 72 backtests (2 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -822.4R (-0.077R/tr, 10685, score -2.09) | - | 17 (invented: trend >= 3.232, range100 >= 0.944, hour <= 10; 173 cuts made) | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |
| 2 (½ step) | e1 | - | -822.4R (-0.077R/tr, 10685, score -2.09) | - | 3 | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |

## xauusd_d1_regime_pullback: C-0270 from xauusd_d1_regime_pullback@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +3.7R on 526; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 60 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -4.8R (-0.014R/tr, 341, score -1.34) | - | 23 (invented: range20 >= 0.419, trend >= -1.761, trend_h4 >= -0.779; 51 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.05R, TP 0% | no |
| 2 (½ step) | e1 | - | -4.8R (-0.014R/tr, 341, score -1.34) | - | 8 | 0 | losers at +1R first 0%, winners' MFE 0.05R, TP 0% | no |

## volatility_regime_momentum: C-0269 from volatility_regime_momentum@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +3.9R on 689; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 228 backtests (0 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.6R (-0.025R/tr, 422, score -1.06) | - | 24 (invented: weekday <= 0, body <= 0.067, vol <= 1.07; 52 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.44R, TP 10%, stops back +1R 8% | no |
| 2 (½ step) | e1 | - | -10.6R (-0.025R/tr, 422, score -1.06) | - | 8 | 0 | losers at +1R first 0%, winners' MFE 0.44R, TP 10%, stops back +1R 8% | no |

## three_down_close_50sma: C-0268 from three_down_close_50sma@v1 · 2026-10-15 · **refused**

the base on train: 95 trades < 100. Qualified by 10Y +5.9R on 136; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## golden_cross_h1_gold: C-0267 from golden_cross_h1_gold@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +6.0R on 178; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 51 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -2.9R (-0.023R/tr, 122, score -0.29) | - | 18 (invented: weekday <= 3; 1 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 46%, stops back +1R 13% | no |
| 2 (½ step) | e1 | - | -2.9R (-0.023R/tr, 122, score -0.29) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 46%, stops back +1R 13% | no |

## rsi2_index_cfd_dip: C-0266 from rsi2_index_cfd_dip@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +8.0R on 212; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 74 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -3.6R (-0.029R/tr, 123, score -0.29) | - | 18 (invented: weekday <= 3; 1 cuts made) | 0 | losers at +1R first 4%, winners' MFE 0.83R, TP 0%, stops back +1R 31% | no |
| 2 (½ step) | e1 | - | -3.6R (-0.029R/tr, 123, score -0.29) | - | 4 | 0 | losers at +1R first 4%, winners' MFE 0.83R, TP 0%, stops back +1R 31% | no |

## disc_nas100_h1_252699_up06_f: C-0265 from disc_nas100_h1_252699_up06_f@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +9.1R on 840; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 101 backtests (0 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_vol_max [invented: vol <= 0.829] | -8.6R (-0.015R/tr, 589, score -0.41) | +20.1R (+0.160R/tr, 126, score 1.83) | 19 (invented: vol <= 0.829, body >= 0.918, hour >= 11; 71 cuts made) | 1 | losers at +1R first 4%, winners' MFE 0.96R, TP 6%, stops back +1R 13% | yes |
| 2 | e2 | - | +20.1R (+0.160R/tr, 126, score 1.83) | - | 19 (invented: hour <= 15, range20 >= 0.922; 13 cuts made) | 0 | losers at +1R first 2%, winners' MFE 1.11R, TP 11%, stops back +1R 22% | no |
| 3 (½ step) | e2 | - | +20.1R (+0.160R/tr, 126, score 1.83) | - | 4 | 0 | losers at +1R first 2%, winners' MFE 1.11R, TP 11%, stops back +1R 22% | no |

Check (base: +18.4R (+0.073R/tr, 251, score 1.35)):

- e1 (+inv_vol_max [invented: vol <= 0.829]): train +20.1R (+0.160R/tr, 126, score 1.83), check +3.4R (+0.068R/tr, 50): 50 trades < 100

## stoch_daily_breakout_xauusd_h1: C-0264 from stoch_daily_breakout_xauusd_h1@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +10.1R on 659; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 59 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -12.7R (-0.029R/tr, 431, score -0.88) | - | 24 (invented: hour <= 12, weekday >= 3, range20 >= 0.737; 161 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.88R, TP 21%, stops back +1R 14% | no |
| 2 (½ step) | e1 | - | -12.7R (-0.029R/tr, 431, score -0.88) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 0.88R, TP 21%, stops back +1R 14% | no |

## envelope_reversion_index: C-0263 from envelope_reversion_index@v1 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +10.8R on 342; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 116 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -1.3R (-0.006R/tr, 206, score -0.11) | - | 22 (invented: trend >= -2.988, vol <= 1.425, trend_h4 >= -2.604; 35 cuts made) | 0 | losers at +1R first 2%, winners' MFE 0.43R, TP 0%, stops back +1R 9% | no |
| 2 (½ step) | e1 | - | -1.3R (-0.006R/tr, 206, score -0.11) | - | 6 | 0 | losers at +1R first 2%, winners' MFE 0.43R, TP 0%, stops back +1R 9% | no |

## index_sma200_timing: C-0262 from index_sma200_timing@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +13.1R on 156; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 172 backtests (0 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_max [invented: trend <= 3.214] | -1.0R (-0.008R/tr, 127, score -0.15) | +4.0R (+0.040R/tr, 100, score 0.58) | 17 (invented: trend <= 3.214, body <= 1.254, range20 <= 0.95; 17 cuts made) | 2 | losers at +1R first 4%, winners' MFE 2.84R, TP 0% | yes |
| 2 | e2 | - | +4.0R (+0.040R/tr, 100, score 0.58) | - | 15 (invented: none; 0 cuts made) | 0 | losers at +1R first 4%, winners' MFE 2.84R, TP 0% | no |
| 3 (½ step) | e2 | - | +4.0R (+0.040R/tr, 100, score 0.58) | - | 2 | 0 | losers at +1R first 4%, winners' MFE 2.84R, TP 0% | no |

Check (base: +12.9R (+0.446R/tr, 29, score 1.87)):

- e1 (+inv_trend_max [invented: trend <= 3.214]): train +4.0R (+0.040R/tr, 100, score 0.58), check +5.2R (+0.218R/tr, 24): 24 trades < 100

## index_tom_quarter_end: C-0261 from index_tom_quarter_end@v1 · 2026-10-15 · **refused**

the base on train: 99 trades < 100. Qualified by 10Y +13.5R on 144; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 3 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## bb_rsi_mean_reversion_h4: C-0260 from bb_rsi_mean_reversion_h4@v2 · 2026-10-15 · **noise**

the climb finds as much on shuffled prices: gain +2.141R a trade; 2 of 4 shuffled paths at least as good (best +3.925), p ≥ 0.030 > 0.02. Qualified by 10Y +16.6R on 1319; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 1095 backtests (1 from backfill cells), 0.51 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_vol_long_max [invented: vol <= 0.894 (long)] | -3.8R (-0.004R/tr, 946, score -0.13) | +40.1R (+0.069R/tr, 582, score 1.67) | 28 (invented: trend_h4 >= 1.279, vol <= 0.894 (long), trend >= 1.325; 174 cuts made) | 3 | losers at +1R first 7%, winners' MFE 0.98R, TP 7%, stops back +1R 21% | yes |
| 2 | e2 | rsi_period 8→9 | +40.1R (+0.069R/tr, 582, score 1.67) | +45.6R (+0.087R/tr, 524, score 2.01) | 29 (invented: range100 <= 0.835, hour <= 14 (short), trend_h4 >= 1.221 (short); 121 cuts made) | 1 | losers at +1R first 8%, winners' MFE 1.03R, TP 9%, stops back +1R 21% | yes |
| 3 | e3 | - | +45.6R (+0.087R/tr, 524, score 2.01) | - | 29 (invented: hour <= 13 (short), range100 <= 0.847, range20 >= 0.922 (short); 121 cuts made) | 0 | losers at +1R first 8%, winners' MFE 1.00R, TP 9%, stops back +1R 23% | no |
| 4 (½ step) | e3 | - | +45.6R (+0.087R/tr, 524, score 2.01) | - | 12 | 0 | losers at +1R first 8%, winners' MFE 1.00R, TP 9%, stops back +1R 23% | no |

Check (base: +20.4R (+0.055R/tr, 373, score 1.07)):

- e1 (+inv_vol_long_max [invented: vol <= 0.894 (long)]): train +40.1R (+0.069R/tr, 582, score 1.67), check +16.9R (+0.074R/tr, 229, score 1.11): 229 trades; check score +1.07→+1.11, total +20.4→+16.9R
- e2 (+inv_vol_long_max [invented: vol <= 0.894 (long)]; rsi_period 8→9): train +45.6R (+0.087R/tr, 524, score 2.01), check +16.7R (+0.082R/tr, 203, score 1.19): 203 trades; check score +1.07→+1.19, total +20.4→+16.7R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +2.141 in score; 2 of 4 paths at least as good (their best +3.925), p 0.0297, needs ≤ 0.02 on 100; 804 backtests on noise.

## chandelier_exit_trend: C-0259 from chandelier_exit_trend@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +17.5R on 170; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 148 backtests (2 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | sl_atr 4.0→3.5 | +3.7R (+0.033R/tr, 110, score 0.30) | +4.8R (+0.043R/tr, 110, score 0.34) | 18 (invented: none; 0 cuts made) | 1 | losers at +1R first 3%, winners' MFE 1.82R, TP 0%, stops back +1R 17% | yes |
| 2 | e2 | - | +4.8R (+0.043R/tr, 110, score 0.34) | - | 18 (invented: none; 0 cuts made) | 0 | losers at +1R first 4%, winners' MFE 2.08R, TP 0%, stops back +1R 12% | no |
| 3 (½ step) | e2 | - | +4.8R (+0.043R/tr, 110, score 0.34) | - | 6 | 0 | losers at +1R first 4%, winners' MFE 2.08R, TP 0%, stops back +1R 12% | no |

Check (base: +13.8R (+0.230R/tr, 60, score 1.45)):

- e1 (sl_atr 4.0→3.5): train +4.8R (+0.043R/tr, 110, score 0.34), check +16.0R (+0.266R/tr, 60): 60 trades < 100

## usdjpy_spx_selloff_rebound: C-0258 from usdjpy_spx_selloff_rebound@v1 · 2026-10-15 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +42.8R on 593; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 98 backtests (2 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_body_max [invented: body <= 0.122]; +inv_weekday_max [invented: weekday <= 1] | +20.5R (+0.049R/tr, 414, score 0.79) | +36.5R (+0.281R/tr, 130, score 2.27) | 19 (invented: body <= 0.122, weekday <= 1, trend_d1 <= -2.574; 47 cuts made) | 2 | losers at +1R first 14%, winners' MFE 1.51R, TP 0%, stops back +1R 25% | yes |
| 2 | e2 | - | +36.5R (+0.281R/tr, 130, score 2.27) | - | 18 | 0 | losers at +1R first 20%, winners' MFE 1.74R, TP 0%, stops back +1R 31% | no |
| 3 (½ step) | e2 | - | +36.5R (+0.281R/tr, 130, score 2.27) | - | 4 | 0 | losers at +1R first 20%, winners' MFE 1.74R, TP 0%, stops back +1R 31% | no |

Check (base: +22.3R (+0.124R/tr, 179, score 1.27)):

- e1 (+inv_body_max [invented: body <= 0.122]; +inv_weekday_max [invented: weekday <= 1]): train +36.5R (+0.281R/tr, 130, score 2.27), check +11.8R (+0.311R/tr, 38): 38 trades < 100

## keltner_d1_trend: C-0257 from keltner_d1_trend@v1 · 2026-10-15 · **noise**

the climb finds as much on shuffled prices: gain +0.417R a trade; 2 of 4 shuffled paths at least as good (best +1.578), p ≥ 0.030 > 0.02. Qualified by 10Y +43.4R on 377; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 1916 backtests (6 from backfill cells), 0.43 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +H1 (timeframe) | +3.1R (+0.012R/tr, 250, score 0.13) | +16.6R (+0.032R/tr, 521, score 0.35) | 14 (invented: hour >= 16, range100 <= 0.975, body >= 1.315; 49 cuts made) | 1 | losers at +1R first 19%, winners' MFE 2.69R, TP 0%, stops back +1R 8% | yes |
| 2 | e2 | +M30 (timeframe) | +16.6R (+0.032R/tr, 521, score 0.35) | +39.1R (+0.049R/tr, 794, score 0.55) | 14 (invented: trend_d1 <= 5.489, vol >= 0.971, hour >= 16; 70 cuts made) | 1 | losers at +1R first 17%, winners' MFE 2.52R, TP 0%, stops back +1R 8% | yes |
| 3 | e3 | - | +39.1R (+0.049R/tr, 794, score 0.55) | - | 14 (invented: vol >= 1.303, body >= 1.358, hour >= 15.5; 70 cuts made) | 0 | losers at +1R first 17%, winners' MFE 2.48R, TP 0%, stops back +1R 7% | no |
| 4 (½ step) | e3 | - | +39.1R (+0.049R/tr, 794, score 0.55) | - | 2 | 0 | losers at +1R first 17%, winners' MFE 2.48R, TP 0%, stops back +1R 7% | no |

Check (base: +38.6R (+0.295R/tr, 131, score 1.91)):

- e1 (+H1 (timeframe)): train +16.6R (+0.032R/tr, 521, score 0.35), check +87.5R (+0.317R/tr, 276, score 2.24): 276 trades; check score +1.91→+2.24, total +38.6→+87.5R
- e2 (+M30,H1 (timeframe)): train +39.1R (+0.049R/tr, 794, score 0.55), check +135.0R (+0.317R/tr, 426, score 2.18): 426 trades; check score +1.91→+2.18, total +38.6→+135.0R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +0.417 in score; 2 of 4 paths at least as good (their best +1.578), p 0.0297, needs ≤ 0.02 on 100; 966 backtests on noise.

## crypto_donchian_trend: C-0256 from crypto_donchian_trend@v2 · 2026-10-15 · **refused**

the base on train: 77 trades < 100. Qualified by 10Y +67.8R on 126; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## keltner_breakout: C-0255 from keltner_breakout@v6 · 2026-10-15 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +251.0R on 3454; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 317 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +85.2R (+0.037R/tr, 2273, score 0.93) | - | 20 (invented: vol <= 1.053, weekday >= 3, trend >= 4.251; 71 cuts made) | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | +85.2R (+0.037R/tr, 2273, score 0.93) | - | 5 | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 26% | no |

## w52wh_long: C-0254 from w52wh_long@v1 · 2026-10-15 · **noise**

the climb finds as much on shuffled prices: gain +1.416R a trade; 2 of 64 shuffled paths at least as good (best +1.591), p ≥ 0.030 > 0.02. Qualified by 10Y +18.9R on 227; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 3917 backtests (1 from backfill cells), 13.53 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +group crypto: BTCUSD,ETHUSD,XRPUSD,SOLUSD,XMRUSD (symbol) | +5.8R (+0.047R/tr, 124, score 0.61) | +49.3R (+0.304R/tr, 162, score 2.02) | 18 (invented: range100 >= 0.585, hour <= 17; 5 cuts made) | 1 | losers at +1R first 7%, winners' MFE 0.81R, TP 0%, stops back +1R 18% | yes |
| 2 | e2 | - | +49.3R (+0.304R/tr, 162, score 2.02) | - | 18 (invented: range100 >= 0.657, trend_d1 >= 1.934, range20 <= 0.96; 18 cuts made) | 0 | losers at +1R first 8%, winners' MFE 1.01R, TP 0%, stops back +1R 12% | no |
| 3 (½ step) | e2 | - | +49.3R (+0.304R/tr, 162, score 2.02) | - | 6 | 0 | losers at +1R first 8%, winners' MFE 1.01R, TP 0%, stops back +1R 12% | no |

Check (base: +12.6R (+0.121R/tr, 104, score 1.39)):

- e1 (+group crypto: BTCUSD,ETHUSD,XRPUSD,SOLUSD,XMRUSD (symbol)): train +49.3R (+0.304R/tr, 162, score 2.02), check +31.6R (+0.233R/tr, 136, score 1.47): 136 trades; check score +1.39→+1.47, total +12.6→+31.6R ← **the pick**

Noise test (the same climb on shuffled prices): **failed**: gain +1.416 in score; 2 of 64 paths at least as good (their best +1.591), p 0.0297, needs ≤ 0.02 on 100; 3596 backtests on noise.

## gold_turn_of_month: C-0253 from gold_turn_of_month@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +21.3R on 150; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 48 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +11.4R (+0.109R/tr, 105, score 1.11) | - | 15 (invented: none; 0 cuts made) | 0 | losers at +1R first 10%, winners' MFE 1.13R, TP 0%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +11.4R (+0.109R/tr, 105, score 1.11) | - | 4 | 0 | losers at +1R first 10%, winners' MFE 1.13R, TP 0%, stops back +1R 18% | no |

## h_turnaround_tuesday: C-0252 from h_turnaround_tuesday@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +23.1R on 350; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 64 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +17.5R (+0.066R/tr, 265, score 1.57) | - | 15 (invented: body <= -0.419, range20 <= 0.254, trend_h4 <= 1.35; 43 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.38R, TP 0%, stops back +1R 15% | no |
| 2 (½ step) | e1 | - | +17.5R (+0.066R/tr, 265, score 1.57) | - | 2 | 0 | losers at +1R first 0%, winners' MFE 0.38R, TP 0%, stops back +1R 15% | no |

## ger40_four_ema_long: C-0251 from ger40_four_ema_long@v2 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +24.3R on 2910; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 115 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -2.6R (-0.001R/tr, 1868, score -0.25) | - | 24 (invented: range100 <= 0.611, range20 <= 0.795, vol <= 0.976; 71 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.17R, TP 35%, stops back +1R 0% | no |
| 2 (½ step) | e1 | - | -2.6R (-0.001R/tr, 1868, score -0.25) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 0.17R, TP 35%, stops back +1R 0% | no |

## ichimoku_silver_h1: C-0250 from ichimoku_silver_h1@v1 · 2026-10-14 · **refused**

the base on train: 93 trades < 100. Qualified by 10Y +24.4R on 141; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 1 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## gold_h4_donchian_2r: C-0249 from gold_h4_donchian_2r@v1 · 2026-10-14 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +26.5R on 405; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 100 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_min [invented: trend_d1 >= 4.932] | -13.3R (-0.053R/tr, 251, score -0.85) | +7.6R (+0.068R/tr, 111, score 0.72) | 20 (invented: trend_d1 >= 4.932, trend_h4 >= 3.513, vol <= 0.979; 49 cuts made) | 2 | losers at +1R first 0%, winners' MFE 0.99R, TP 52%, stops back +1R 24% | yes |
| 2 | e2 | - | +7.6R (+0.068R/tr, 111, score 0.72) | - | 18 (invented: none; 0 cuts made) | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 58%, stops back +1R 35% | no |
| 3 (½ step) | e2 | - | +7.6R (+0.068R/tr, 111, score 0.72) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 58%, stops back +1R 35% | no |

Check (base: +40.6R (+0.263R/tr, 154, score 3.42)):

- e1 (+inv_trend_d1_min [invented: trend_d1 >= 4.932]): train +7.6R (+0.068R/tr, 111, score 0.72), check +23.6R (+0.268R/tr, 88): 88 trades < 100

## gold_friday_reversal: C-0248 from gold_friday_reversal@v1 · 2026-10-14 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +27.9R on 510; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 192 backtests (0 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_max [invented: trend_d1 <= 6.546] | +20.6R (+0.058R/tr, 357, score 1.03) | +30.1R (+0.095R/tr, 316, score 1.61) | 16 (invented: range20 <= 0.544 (short), vol >= 1.091 (short), trend_d1 <= 6.546; 126 cuts made) | 1 | losers at +1R first 8%, winners' MFE 1.09R, TP 0%, stops back +1R 19% | yes |
| 2 | e2 | - | +30.1R (+0.095R/tr, 316, score 1.61) | - | 17 (invented: vol >= 1.091 (short), range20 <= 0.591 (short), trend_h4 >= 0.807 (short); 108 cuts made) | 0 | losers at +1R first 7%, winners' MFE 1.08R, TP 0%, stops back +1R 19% | no |
| 3 (½ step) | e2 | sl_atr 3.0→2.75 | +30.1R (+0.095R/tr, 316, score 1.61) | +35.6R (+0.113R/tr, 316, score 1.78) | 2 | 1 | losers at +1R first 7%, winners' MFE 1.08R, TP 0%, stops back +1R 19% | yes |
| 4 | e3 | - | +35.6R (+0.113R/tr, 316, score 1.78) | - | 17 (invented: vol >= 1.091 (short), range20 <= 0.503, trend_h4 >= 0.807 (short); 108 cuts made) | 0 | losers at +1R first 7%, winners' MFE 1.19R, TP 0%, stops back +1R 19% | no |
| 5 (½ step) | e3 | sl_atr 2.75→2.625 | +35.6R (+0.113R/tr, 316, score 1.78) | +39.4R (+0.125R/tr, 316, score 1.89) | 2 | 1 | losers at +1R first 7%, winners' MFE 1.19R, TP 0%, stops back +1R 19% | yes |
| 6 | e4 | - | +39.4R (+0.125R/tr, 316, score 1.89) | - | 17 (invented: vol >= 1.091 (short), range20 <= 0.591 (short), trend_h4 >= 0.807 (short); 108 cuts made) | 0 | losers at +1R first 8%, winners' MFE 1.25R, TP 0%, stops back +1R 18% | no |
| 7 (½ step) | e4 | - | +39.4R (+0.125R/tr, 316, score 1.89) | - | 2 | 0 | losers at +1R first 8%, winners' MFE 1.25R, TP 0%, stops back +1R 18% | no |

Check (base: +7.3R (+0.048R/tr, 153, score 0.47)):

- e1 (+inv_trend_d1_max [invented: trend_d1 <= 6.546]): train +30.1R (+0.095R/tr, 316, score 1.61), check +5.0R (+0.043R/tr, 115, score 0.39): check score +0.47→+0.39, total +7.3→+5.0R: below the base
- e2 (+inv_trend_d1_max [invented: trend_d1 <= 6.546]; sl_atr 3.0→2.75): train +35.6R (+0.113R/tr, 316, score 1.78), check +1.5R (+0.013R/tr, 115, score 0.11): check score +0.47→+0.11, total +7.3→+1.5R: below the base
- e3 (+inv_trend_d1_max [invented: trend_d1 <= 6.546]; sl_atr 3.0→2.625): train +39.4R (+0.125R/tr, 316, score 1.89), check +3.2R (+0.028R/tr, 115, score 0.23): check score +0.47→+0.23, total +7.3→+3.2R: below the base

## ger40_late_lunch_long: C-0247 from ger40_late_lunch_long@v1 · 2026-10-14 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +29.0R on 808; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 153 backtests (1 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_max [invented: trend_d1 <= 7.429]; +inv_trend_h4_max [invented: trend_h4 <= -2.101] | +15.8R (+0.028R/tr, 565, score 0.71) | +25.5R (+0.228R/tr, 112, score 2.24) | 21 (invented: trend_h4 <= -2.101, trend_d1 <= 7.429, range100 >= 0.921; 62 cuts made) | 2 | losers at +1R first 5%, winners' MFE 1.10R, TP 7%, stops back +1R 24% | yes |
| 2 | e2 | sl_atr 3.0→3.5 | +25.5R (+0.228R/tr, 112, score 2.24) | +25.6R (+0.229R/tr, 112, score 2.62) | 20 | 1 | losers at +1R first 9%, winners' MFE 1.10R, TP 13%, stops back +1R 31% | yes |
| 3 | e3 | - | +25.6R (+0.229R/tr, 112, score 2.62) | - | 20 | 0 | losers at +1R first 2%, winners' MFE 0.90R, TP 13%, stops back +1R 19% | no |
| 4 (½ step) | e3 | - | +25.6R (+0.229R/tr, 112, score 2.62) | - | 4 | 0 | losers at +1R first 2%, winners' MFE 0.90R, TP 13%, stops back +1R 19% | no |

Check (base: +13.2R (+0.054R/tr, 243, score 0.89)):

- e1 (+inv_trend_d1_max [invented: trend_d1 <= 7.429]; +inv_trend_h4_max [invented: trend_h4 <= -2.101]): train +25.5R (+0.228R/tr, 112, score 2.24), check -5.7R (-0.146R/tr, 39): 39 trades < 100
- e2 (+inv_trend_d1_max [invented: trend_d1 <= 7.429]; +inv_trend_h4_max [invented: trend_h4 <= -2.101]; sl_atr 3.0→3.5): train +25.6R (+0.229R/tr, 112, score 2.62), check -6.0R (-0.154R/tr, 39): 39 trades < 100

## gold_friday_calendar_long: C-0246 from gold_friday_calendar_long@v1 · 2026-10-14 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +29.5R on 507; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 92 backtests (1 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range20_max [invented: range20 <= 0.799]; +inv_body_max [invented: body <= 0.017] | +16.7R (+0.047R/tr, 356, score 1.30) | +23.0R (+0.096R/tr, 240, score 2.12) | 16 (invented: body <= 0.017, range20 <= 0.799, trend <= -0.635; 42 cuts made) | 2 | losers at +1R first 2%, winners' MFE 0.64R, TP 0%, stops back +1R 9% | yes |
| 2 | e2 | - | +23.0R (+0.096R/tr, 240, score 2.12) | - | 15 | 0 | losers at +1R first 1%, winners' MFE 0.69R, TP 0%, stops back +1R 4% | no |
| 3 (½ step) | e2 | - | +23.0R (+0.096R/tr, 240, score 2.12) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.69R, TP 0%, stops back +1R 4% | no |

Check (base: +12.8R (+0.085R/tr, 151, score 1.42)):

- e1 (+inv_range20_max [invented: range20 <= 0.799]; +inv_body_max [invented: body <= 0.017]): train +23.0R (+0.096R/tr, 240, score 2.12), check +4.7R (+0.055R/tr, 86): 86 trades < 100

## crypto_donchian_trend: C-0245 from crypto_donchian_trend@v3 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +31.1R on 174; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 64 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +16.1R (+0.150R/tr, 107, score 0.52) | - | 15 (invented: none; 0 cuts made) | 0 | losers at +1R first 40%, winners' MFE 4.84R, TP 0%, stops back +1R 28% | no |
| 2 (½ step) | e1 | - | +16.1R (+0.150R/tr, 107, score 0.52) | - | 2 | 0 | losers at +1R first 40%, winners' MFE 4.84R, TP 0%, stops back +1R 28% | no |

## xauusd_h4_breakout_ema: C-0244 from xauusd_h4_breakout_ema@v1 · 2026-10-14 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +32.6R on 325; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 173 backtests (0 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +group jpy: USDJPY,EURJPY,GBPJPY (symbol) | -10.1R (-0.048R/tr, 211, score -0.54) | +64.0R (+0.081R/tr, 790, score 1.49) | 20 (invented: trend_d1 >= 3.037, body >= 0.996, trend_h4 >= 2.498; 35 cuts made) | 1 | losers at +1R first 26%, winners' MFE 1.98R, TP 32%, stops back +1R 28% | yes |
| 2 | e2 | - | +64.0R (+0.081R/tr, 790, score 1.49) | - | 19 (invented: trend >= 4.886, weekday <= 1, trend_h4 >= 2.311; 69 cuts made) | 0 | losers at +1R first 21%, winners' MFE 1.98R, TP 33%, stops back +1R 25% | no |
| 3 (½ step) | e2 | - | +64.0R (+0.081R/tr, 790, score 1.49) | - | 4 | 0 | losers at +1R first 21%, winners' MFE 1.98R, TP 33%, stops back +1R 25% | no |

Check (base: +43.4R (+0.381R/tr, 114, score 2.76)):

- e1 (+group jpy: USDJPY,EURJPY,GBPJPY (symbol)): train +64.0R (+0.081R/tr, 790, score 1.49), check +81.1R (+0.197R/tr, 413, score 2.73): check score +2.76→+2.73, total +43.4→+81.1R: below the base

## ichimoku_gold_breakout: C-0243 from ichimoku_gold_breakout@v1 · 2026-10-14 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +40.6R on 1050; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 199 backtests (1 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_max [invented: range100 <= 0.651] | -13.0R (-0.018R/tr, 703, score -0.37) | +24.8R (+0.176R/tr, 141, score 1.55) | 19 (invented: range100 <= 0.651, hour <= 9, body >= 0.898; 70 cuts made) | 1 | losers at +1R first 18%, winners' MFE 1.92R, TP 32%, stops back +1R 35% | yes |
| 2 | e2 | +inv_vol_min [invented: vol >= 0.851] | +24.8R (+0.176R/tr, 141, score 1.55) | +32.7R (+0.282R/tr, 116, score 2.20) | 20 (invented: vol >= 0.851, weekday <= 3, range20 >= 0.827; 16 cuts made) | 1 | losers at +1R first 17%, winners' MFE 1.96R, TP 39%, stops back +1R 33% | yes |
| 3 | e3 | - | +32.7R (+0.282R/tr, 116, score 2.20) | - | 18 | 0 | losers at +1R first 15%, winners' MFE 1.96R, TP 43%, stops back +1R 35% | no |
| 4 (½ step) | e3 | tp_atr 3.0→3.25 | +32.7R (+0.282R/tr, 116, score 2.20) | +39.1R (+0.337R/tr, 116, score 2.49) | 4 | 1 | losers at +1R first 15%, winners' MFE 1.96R, TP 43%, stops back +1R 35% | yes |
| 5 | e4 | - | +39.1R (+0.337R/tr, 116, score 2.49) | - | 18 | 0 | losers at +1R first 15%, winners' MFE 2.10R, TP 42%, stops back +1R 35% | no |
| 6 (½ step) | e4 | - | +39.1R (+0.337R/tr, 116, score 2.49) | - | 4 | 0 | losers at +1R first 15%, winners' MFE 2.10R, TP 42%, stops back +1R 35% | no |

Check (base: +53.6R (+0.154R/tr, 347, score 2.03)):

- e1 (+inv_range100_max [invented: range100 <= 0.651]): train +24.8R (+0.176R/tr, 141, score 1.55), check +9.3R (+0.169R/tr, 55): 55 trades < 100
- e2 (+inv_range100_max [invented: range100 <= 0.651]; +inv_vol_min [invented: vol >= 0.851]): train +32.7R (+0.282R/tr, 116, score 2.20), check +7.8R (+0.173R/tr, 45): 45 trades < 100
- e3 (+inv_range100_max [invented: range100 <= 0.651]; +inv_vol_min [invented: vol >= 0.851]; tp_atr 3.0→3.25): train +39.1R (+0.337R/tr, 116, score 2.49), check +10.3R (+0.229R/tr, 45): 45 trades < 100

## xauusd_h4_donchian: C-0242 from xauusd_h4_donchian@v5 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +45.4R on 301; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 58 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -6.7R (-0.034R/tr, 196, score -0.40) | - | 24 (invented: body >= 1.049, trend_d1 >= 1.877, range20 >= 0.901; 35 cuts made) | 0 | losers at +1R first 34%, winners' MFE 1.97R, TP 30%, stops back +1R 22% | no |
| 2 (½ step) | e1 | - | -6.7R (-0.034R/tr, 196, score -0.40) | - | 6 | 0 | losers at +1R first 34%, winners' MFE 1.97R, TP 30%, stops back +1R 22% | no |

## golden_master: C-0241 from golden_master@v8 · 2026-10-14 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +58.7R on 430; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 159 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_max [invented: range100 <= 0.501] | -0.1R (-0.000R/tr, 292, score -0.00) | +30.4R (+0.253R/tr, 120, score 1.23) | 22 (invented: hour <= 9, range100 <= 0.501, trend_h4 <= 1.365; 54 cuts made) | 2 | losers at +1R first 32%, winners' MFE 3.76R, TP 8%, stops back +1R 35% | yes |
| 2 | e2 | ema_len 200→175 | +30.4R (+0.253R/tr, 120, score 1.23) | +41.5R (+0.411R/tr, 101, score 1.75) | 21 (invented: hour <= 16; 2 cuts made) | 1 | losers at +1R first 34%, winners' MFE 4.25R, TP 12%, stops back +1R 38% | yes |
| 3 | e3 | - | +41.5R (+0.411R/tr, 101, score 1.75) | - | 20 (invented: none; 0 cuts made) | 0 | losers at +1R first 37%, winners' MFE 4.45R, TP 13%, stops back +1R 40% | no |
| 4 (½ step) | e3 | - | +41.5R (+0.411R/tr, 101, score 1.75) | - | 6 | 0 | losers at +1R first 37%, winners' MFE 4.45R, TP 13%, stops back +1R 40% | no |

Check (base: +59.6R (+0.432R/tr, 138, score 2.31)):

- e1 (+inv_range100_max [invented: range100 <= 0.501]): train +30.4R (+0.253R/tr, 120, score 1.23), check +17.6R (+0.382R/tr, 46): 46 trades < 100
- e2 (+inv_range100_max [invented: range100 <= 0.501]; ema_len 200→175): train +41.5R (+0.411R/tr, 101, score 1.75), check +13.3R (+0.358R/tr, 37): 37 trades < 100

## crypto_ma_momentum_d1: C-0240 from crypto_ma_momentum_d1@v1 · 2026-10-14 · **refused**

the base on train: 79 trades < 100. Qualified by 10Y +88.0R on 138; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## vwap_trend_pullback: C-0239 from vwap_trend_pullback@v1 · 2026-10-14 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +93.0R on 1282; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 140 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_min [invented: trend_d1 >= 0.227]; +inv_range20_min [invented: range20 >= 0.84] | +5.9R (+0.008R/tr, 764, score 0.08) | +71.2R (+0.311R/tr, 229, score 1.27) | 18 (invented: range20 >= 0.84, trend_d1 >= 0.227, body <= -1.272 (short); 170 cuts made) | 2 | losers at +1R first 23%, winners' MFE 5.73R, TP 0%, stops back +1R 26% | yes |
| 2 | e2 | - | +71.2R (+0.311R/tr, 229, score 1.27) | - | 17 | 0 | losers at +1R first 31%, winners' MFE 8.17R, TP 0%, stops back +1R 26% | no |
| 3 (½ step) | e2 | - | +71.2R (+0.311R/tr, 229, score 1.27) | - | 4 | 0 | losers at +1R first 31%, winners' MFE 8.17R, TP 0%, stops back +1R 26% | no |

Check (base: +87.9R (+0.170R/tr, 518, score 1.64)):

- e1 (+inv_trend_d1_min [invented: trend_d1 >= 0.227]; +inv_range20_min [invented: range20 >= 0.84]): train +71.2R (+0.311R/tr, 229, score 1.27), check +57.9R (+0.376R/tr, 154, score 1.48): check score +1.64→+1.48, total +87.9→+57.9R: below the base

## keltner_breakout: C-0238 from keltner_breakout@v7 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +103.5R on 6812; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 317 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -35.8R (-0.008R/tr, 4565, score -0.27) | - | 20 (invented: trend >= 4.243, range100 >= 0.745, vol <= 1.003; 175 cuts made) | 0 | losers at +1R first 26%, winners' MFE 2.68R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | -35.8R (-0.008R/tr, 4565, score -0.27) | - | 5 | 0 | losers at +1R first 26%, winners' MFE 2.68R, TP 0%, stops back +1R 26% | no |

## ger40_h1_dual_ma_long_trend: C-0237 from ger40_h1_dual_ma_long_trend@v6 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +119.5R on 950; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 54 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +31.2R (+0.047R/tr, 667, score 1.01) | - | 23 (invented: range20 >= 0.917, range100 >= 0.898, body >= 0.139; 62 cuts made) | 0 | losers at +1R first 12%, winners' MFE 1.47R, TP 3%, stops back +1R 32% | no |
| 2 (½ step) | e1 | - | +31.2R (+0.047R/tr, 667, score 1.01) | - | 2 | 0 | losers at +1R first 12%, winners' MFE 1.47R, TP 3%, stops back +1R 32% | no |

## tokyo_fix_gotobi: C-0236 from tokyo_fix_gotobi@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +126.4R on 1629; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 93 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +38.5R (+0.034R/tr, 1137, score 1.43) | - | 18 (invented: body >= 1.019, range20 >= 0.887, trend_h4 >= 7.007; 63 cuts made) | 0 | losers at +1R first 1%, winners' MFE 0.58R, TP 0%, stops back +1R 15% | no |
| 2 (½ step) | e1 | - | +38.5R (+0.034R/tr, 1137, score 1.43) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.58R, TP 0%, stops back +1R 15% | no |

## index_orb: C-0235 from index_orb@v2 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +259.9R on 1676; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 49 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +194.0R (+0.166R/tr, 1168, score 2.46) | - | 21 (invented: body >= 2.376 (long), trend_h4 >= -9.381, trend <= -4.22 (short); 157 cuts made) | 0 | - | no |
| 2 (½ step) | e1 | - | +194.0R (+0.166R/tr, 1168, score 2.46) | - | 2 | 0 | - | no |

## xauusd_h4_donchian: C-0233 from xauusd_h4_donchian@v5 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +45.4R on 301; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 58 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -6.7R (-0.034R/tr, 196, score -0.40) | - | 24 (invented: body >= 1.049, trend_d1 >= 1.877, range20 >= 0.901; 35 cuts made) | 0 | losers at +1R first 34%, winners' MFE 1.97R, TP 30%, stops back +1R 22% | no |
| 2 (½ step) | e1 | - | -6.7R (-0.034R/tr, 196, score -0.40) | - | 6 | 0 | losers at +1R first 34%, winners' MFE 1.97R, TP 30%, stops back +1R 22% | no |

## golden_master: C-0232 from golden_master@v8 · 2026-10-14 · **too_few**

too few trades to check (each evolution under 100 on check). Qualified by 10Y +58.7R on 430; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 159 backtests (0 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_range100_max [invented: range100 <= 0.501] | -0.1R (-0.000R/tr, 292, score -0.00) | +30.4R (+0.253R/tr, 120, score 1.23) | 22 (invented: hour <= 9, range100 <= 0.501, trend_h4 <= 1.365; 54 cuts made) | 2 | losers at +1R first 32%, winners' MFE 3.76R, TP 8%, stops back +1R 35% | yes |
| 2 | e2 | ema_len 200→175 | +30.4R (+0.253R/tr, 120, score 1.23) | +41.5R (+0.411R/tr, 101, score 1.75) | 21 (invented: hour <= 16; 2 cuts made) | 1 | losers at +1R first 34%, winners' MFE 4.25R, TP 12%, stops back +1R 38% | yes |
| 3 | e3 | - | +41.5R (+0.411R/tr, 101, score 1.75) | - | 20 (invented: none; 0 cuts made) | 0 | losers at +1R first 37%, winners' MFE 4.45R, TP 13%, stops back +1R 40% | no |
| 4 (½ step) | e3 | - | +41.5R (+0.411R/tr, 101, score 1.75) | - | 6 | 0 | losers at +1R first 37%, winners' MFE 4.45R, TP 13%, stops back +1R 40% | no |

Check (base: +59.6R (+0.432R/tr, 138, score 2.31)):

- e1 (+inv_range100_max [invented: range100 <= 0.501]): train +30.4R (+0.253R/tr, 120, score 1.23), check +17.6R (+0.382R/tr, 46): 46 trades < 100
- e2 (+inv_range100_max [invented: range100 <= 0.501]; ema_len 200→175): train +41.5R (+0.411R/tr, 101, score 1.75), check +13.3R (+0.358R/tr, 37): 37 trades < 100

## crypto_ma_momentum_d1: C-0231 from crypto_ma_momentum_d1@v1 · 2026-10-14 · **refused**

the base on train: 79 trades < 100. Qualified by 10Y +88.0R on 138; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## vwap_trend_pullback: C-0230 from vwap_trend_pullback@v1 · 2026-10-14 · **nothing**

no evolution holds on check: at least the base's score there, on a total above 0. Qualified by 10Y +93.0R on 1282; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 140 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +inv_trend_d1_min [invented: trend_d1 >= 0.227]; +inv_range20_min [invented: range20 >= 0.84] | +5.9R (+0.008R/tr, 764, score 0.08) | +71.2R (+0.311R/tr, 229, score 1.27) | 18 (invented: range20 >= 0.84, trend_d1 >= 0.227, body <= -1.272 (short); 170 cuts made) | 2 | losers at +1R first 23%, winners' MFE 5.73R, TP 0%, stops back +1R 26% | yes |
| 2 | e2 | - | +71.2R (+0.311R/tr, 229, score 1.27) | - | 17 | 0 | losers at +1R first 31%, winners' MFE 8.17R, TP 0%, stops back +1R 26% | no |
| 3 (½ step) | e2 | - | +71.2R (+0.311R/tr, 229, score 1.27) | - | 4 | 0 | losers at +1R first 31%, winners' MFE 8.17R, TP 0%, stops back +1R 26% | no |

Check (base: +87.9R (+0.170R/tr, 518, score 1.64)):

- e1 (+inv_trend_d1_min [invented: trend_d1 >= 0.227]; +inv_range20_min [invented: range20 >= 0.84]): train +71.2R (+0.311R/tr, 229, score 1.27), check +57.9R (+0.376R/tr, 154, score 1.48): check score +1.64→+1.48, total +87.9→+57.9R: below the base

## keltner_breakout: C-0229 from keltner_breakout@v7 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +103.5R on 6812; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 317 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -35.8R (-0.008R/tr, 4565, score -0.27) | - | 20 (invented: trend >= 4.243, range100 >= 0.745, vol <= 1.003; 175 cuts made) | 0 | losers at +1R first 26%, winners' MFE 2.68R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | -35.8R (-0.008R/tr, 4565, score -0.27) | - | 5 | 0 | losers at +1R first 26%, winners' MFE 2.68R, TP 0%, stops back +1R 26% | no |

## ger40_h1_dual_ma_long_trend: C-0228 from ger40_h1_dual_ma_long_trend@v6 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +119.5R on 950; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 54 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +31.2R (+0.047R/tr, 667, score 1.01) | - | 23 (invented: range20 >= 0.917, range100 >= 0.898, body >= 0.139; 62 cuts made) | 0 | losers at +1R first 12%, winners' MFE 1.47R, TP 3%, stops back +1R 32% | no |
| 2 (½ step) | e1 | - | +31.2R (+0.047R/tr, 667, score 1.01) | - | 2 | 0 | losers at +1R first 12%, winners' MFE 1.47R, TP 3%, stops back +1R 32% | no |

## tokyo_fix_gotobi: C-0227 from tokyo_fix_gotobi@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +126.4R on 1629; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 93 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +38.5R (+0.034R/tr, 1137, score 1.43) | - | 18 (invented: body >= 1.019, range20 >= 0.887, trend_h4 >= 7.007; 63 cuts made) | 0 | losers at +1R first 1%, winners' MFE 0.58R, TP 0%, stops back +1R 15% | no |
| 2 (½ step) | e1 | - | +38.5R (+0.034R/tr, 1137, score 1.43) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.58R, TP 0%, stops back +1R 15% | no |

## keltner_breakout: C-0225 from keltner_breakout@v7 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +103.5R on 6812; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 277 backtests (8 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -35.8R (-0.008R/tr, 4565, score -0.27) | - | 17 | 0 | losers at +1R first 26%, winners' MFE 2.68R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | -35.8R (-0.008R/tr, 4565, score -0.27) | - | 5 | 0 | losers at +1R first 26%, winners' MFE 2.68R, TP 0%, stops back +1R 26% | no |

## golden_master: C-0224 from golden_master@v8 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +58.7R on 430; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 53 backtests (0 from backfill cells), 0.08 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -0.1R (-0.000R/tr, 292, score -0.00) | - | 19 | 0 | losers at +1R first 32%, winners' MFE 3.76R, TP 8%, stops back +1R 35% | no |
| 2 (½ step) | e1 | - | -0.1R (-0.000R/tr, 292, score -0.00) | - | 6 | 0 | losers at +1R first 32%, winners' MFE 3.76R, TP 8%, stops back +1R 35% | no |

## envelope_reversion_index: C-0223 from envelope_reversion_index@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +10.8R on 342; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 104 backtests (3 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -1.3R (-0.006R/tr, 206, score -0.11) | - | 19 | 0 | losers at +1R first 2%, winners' MFE 0.43R, TP 0%, stops back +1R 9% | no |
| 2 (½ step) | e1 | - | -1.3R (-0.006R/tr, 206, score -0.11) | - | 6 | 0 | losers at +1R first 2%, winners' MFE 0.43R, TP 0%, stops back +1R 9% | no |

## keltner_breakout: C-0222 from keltner_breakout@v6 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +251.0R on 3454; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 277 backtests (8 from backfill cells), 0.45 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +85.2R (+0.037R/tr, 2273, score 0.93) | - | 17 | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | +85.2R (+0.037R/tr, 2273, score 0.93) | - | 5 | 0 | losers at +1R first 24%, winners' MFE 2.42R, TP 0%, stops back +1R 26% | no |

## nas100_macd_us_session: C-0221 from nas100_macd_us_session@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +13.5R on 371, 5Y +35.5R on 613; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 48 backtests (1 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -54.3R (-0.065R/tr, 836, score -2.03) | - | 16 | 0 | losers at +1R first 0%, winners' MFE 1.00R, TP 43%, stops back +1R 25% | no |
| 2 (½ step) | e1 | - | -54.3R (-0.065R/tr, 836, score -2.03) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 1.00R, TP 43%, stops back +1R 25% | no |

## stoch_daily_breakout_xauusd_h1: C-0220 from stoch_daily_breakout_xauusd_h1@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +10.1R on 659; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 55 backtests (0 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -12.7R (-0.029R/tr, 431, score -0.88) | - | 21 | 0 | losers at +1R first 0%, winners' MFE 0.88R, TP 21%, stops back +1R 14% | no |
| 2 (½ step) | e1 | - | -12.7R (-0.029R/tr, 431, score -0.88) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 0.88R, TP 21%, stops back +1R 14% | no |

## index_sma200_timing: C-0219 from index_sma200_timing@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +13.1R on 156; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 77 backtests (0 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -1.0R (-0.008R/tr, 127, score -0.15) | - | 14 | 0 | losers at +1R first 4%, winners' MFE 2.84R, TP 0% | no |
| 2 (½ step) | e1 | - | -1.0R (-0.008R/tr, 127, score -0.15) | - | 2 | 0 | losers at +1R first 4%, winners' MFE 2.84R, TP 0% | no |

## gold_h4_donchian_2r: C-0218 from gold_h4_donchian_2r@v1 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +26.5R on 405; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 48 backtests (0 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -13.3R (-0.053R/tr, 251, score -0.85) | - | 17 | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 52%, stops back +1R 24% | no |
| 2 (½ step) | e1 | - | -13.3R (-0.053R/tr, 251, score -0.85) | - | 4 | 0 | losers at +1R first 0%, winners' MFE 0.99R, TP 52%, stops back +1R 24% | no |

## golden_master: C-0217 from golden_master@v7 · 2026-10-14 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +44.4R on 435; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 53 backtests (0 from backfill cells), 0.13 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -19.0R (-0.065R/tr, 293, score -0.65) | - | 19 | 0 | losers at +1R first 30%, winners' MFE 3.61R, TP 14%, stops back +1R 35% | no |
| 2 (½ step) | e1 | - | -19.0R (-0.065R/tr, 293, score -0.65) | - | 6 | 0 | losers at +1R first 30%, winners' MFE 3.61R, TP 14%, stops back +1R 35% | no |

## turtle_fixed_bracket: C-0216 from turtle_fixed_bracket@v2 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +40.4R on 266, 5Y +15.2R on 459; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 58 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -50.8R (-0.077R/tr, 660, score -1.02) | - | 13 | 0 | losers at +1R first 22%, winners' MFE 3.05R, TP 0%, stops back +1R 29% | no |
| 2 (½ step) | e1 | - | -50.8R (-0.077R/tr, 660, score -1.02) | - | 2 | 0 | losers at +1R first 22%, winners' MFE 3.05R, TP 0%, stops back +1R 29% | no |

## ger40_h1_dual_ma_long_trend: C-0215 from ger40_h1_dual_ma_long_trend@v6 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +119.5R on 950; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 50 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +31.2R (+0.047R/tr, 667, score 1.01) | - | 20 | 0 | losers at +1R first 12%, winners' MFE 1.47R, TP 3%, stops back +1R 32% | no |
| 2 (½ step) | e1 | - | +31.2R (+0.047R/tr, 667, score 1.01) | - | 2 | 0 | losers at +1R first 12%, winners' MFE 1.47R, TP 3%, stops back +1R 32% | no |

## tokyo_fix_gotobi: C-0214 from tokyo_fix_gotobi@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +126.4R on 1629; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 81 backtests (3 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +38.5R (+0.034R/tr, 1137, score 1.43) | - | 15 | 0 | losers at +1R first 1%, winners' MFE 0.58R, TP 0%, stops back +1R 15% | no |
| 2 (½ step) | e1 | - | +38.5R (+0.034R/tr, 1137, score 1.43) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.58R, TP 0%, stops back +1R 15% | no |

## keltner_breakout: C-0213 from keltner_breakout@v4 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +276.8R on 5220; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 277 backtests (7 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +75.4R (+0.022R/tr, 3465, score 0.64) | - | 17 | 0 | losers at +1R first 22%, winners' MFE 2.35R, TP 0%, stops back +1R 25% | no |
| 2 (½ step) | e1 | - | +75.4R (+0.022R/tr, 3465, score 0.64) | - | 5 | 0 | losers at +1R first 22%, winners' MFE 2.35R, TP 0%, stops back +1R 25% | no |

## crypto_ma_momentum_d1: C-0211 from crypto_ma_momentum_d1@v1 · 2026-10-13 · **refused**

the base on train: 79 trades < 100. Qualified by 10Y +88.0R on 138; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## index_tom_quarter_end: C-0210 from index_tom_quarter_end@v1 · 2026-10-13 · **refused**

the base on train: 99 trades < 100. Qualified by 10Y +13.5R on 144; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 3 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## gold_turn_of_month: C-0209 from gold_turn_of_month@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +21.3R on 150; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 47 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +11.4R (+0.109R/tr, 105, score 1.11) | - | 15 | 0 | losers at +1R first 10%, winners' MFE 1.13R, TP 0%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +11.4R (+0.109R/tr, 105, score 1.11) | - | 4 | 0 | losers at +1R first 10%, winners' MFE 1.13R, TP 0%, stops back +1R 18% | no |

## gold_friday_reversal: C-0208 from gold_friday_reversal@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +27.9R on 510; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 43 backtests (1 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +20.6R (+0.058R/tr, 357, score 1.03) | - | 13 | 0 | losers at +1R first 8%, winners' MFE 1.09R, TP 0%, stops back +1R 19% | no |
| 2 (½ step) | e1 | - | +20.6R (+0.058R/tr, 357, score 1.03) | - | 2 | 0 | losers at +1R first 8%, winners' MFE 1.09R, TP 0%, stops back +1R 19% | no |

## gold_friday_calendar_long: C-0207 from gold_friday_calendar_long@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +29.5R on 507; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 43 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +16.7R (+0.047R/tr, 356, score 1.30) | - | 13 | 0 | losers at +1R first 2%, winners' MFE 0.64R, TP 0%, stops back +1R 9% | no |
| 2 (½ step) | e1 | - | +16.7R (+0.047R/tr, 356, score 1.30) | - | 2 | 0 | losers at +1R first 2%, winners' MFE 0.64R, TP 0%, stops back +1R 9% | no |

## vwap_trend_pullback: C-0206 from vwap_trend_pullback@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +93.0R on 1282; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 66 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +5.9R (+0.008R/tr, 764, score 0.08) | - | 15 | 0 | losers at +1R first 23%, winners' MFE 5.73R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | +5.9R (+0.008R/tr, 764, score 0.08) | - | 4 | 0 | losers at +1R first 23%, winners' MFE 5.73R, TP 0%, stops back +1R 26% | no |

## keltner_breakout: C-0205 from keltner_breakout@v3 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +257.2R on 5209; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 237 backtests (7 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +59.8R (+0.017R/tr, 3459, score 0.50) | - | 15 | 0 | losers at +1R first 21%, winners' MFE 2.36R, TP 0%, stops back +1R 26% | no |
| 2 (½ step) | e1 | - | +59.8R (+0.017R/tr, 3459, score 0.50) | - | 3 | 0 | losers at +1R first 21%, winners' MFE 2.36R, TP 0%, stops back +1R 26% | no |

## ichimoku_dax_kumo: C-0204 from ichimoku_dax_kumo@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +4.9R on 124, 5Y +0.3R on 234; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 95 backtests (2 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -22.4R (-0.065R/tr, 346, score -0.99) | - | 17 | 0 | losers at +1R first 9%, winners' MFE 1.54R, TP 0%, stops back +1R 13% | no |
| 2 (½ step) | e1 | - | -22.4R (-0.065R/tr, 346, score -0.99) | - | 4 | 0 | losers at +1R first 9%, winners' MFE 1.54R, TP 0%, stops back +1R 13% | no |

## three_down_close_50sma: C-0203 from three_down_close_50sma@v1 · 2026-10-13 · **refused**

the base on train: 95 trades < 100. Qualified by 10Y +5.9R on 136; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (2 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## rsi2_index_cfd_dip: C-0202 from rsi2_index_cfd_dip@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +8.0R on 212; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 70 backtests (2 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -3.6R (-0.029R/tr, 123, score -0.29) | - | 17 | 0 | losers at +1R first 4%, winners' MFE 0.83R, TP 0%, stops back +1R 31% | no |
| 2 (½ step) | e1 | - | -3.6R (-0.029R/tr, 123, score -0.29) | - | 4 | 0 | losers at +1R first 4%, winners' MFE 0.83R, TP 0%, stops back +1R 31% | no |

## ger40_h1_dual_ma_long_trend: C-0201 from ger40_h1_dual_ma_long_trend@v5 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +92.6R on 790; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 52 backtests (0 from backfill cells), 0.08 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +16.2R (+0.030R/tr, 549, score 0.52) | - | 20 | 0 | losers at +1R first 19%, winners' MFE 1.91R, TP 15%, stops back +1R 34% | no |
| 2 (½ step) | e1 | - | +16.2R (+0.030R/tr, 549, score 0.52) | - | 4 | 0 | losers at +1R first 19%, winners' MFE 1.91R, TP 15%, stops back +1R 34% | no |

## ichimoku_gold_breakout: C-0200 from ichimoku_gold_breakout@v1 · 2026-10-13 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +40.6R on 1050; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 48 backtests (1 from backfill cells), 0.07 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -13.0R (-0.018R/tr, 703, score -0.37) | - | 16 | 0 | losers at +1R first 18%, winners' MFE 1.92R, TP 32%, stops back +1R 35% | no |
| 2 (½ step) | e1 | - | -13.0R (-0.018R/tr, 703, score -0.37) | - | 4 | 0 | losers at +1R first 18%, winners' MFE 1.92R, TP 32%, stops back +1R 35% | no |

## keltner_breakout: C-0199 from keltner_breakout@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +131.1R on 4926; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 257 backtests (7 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +19.9R (+0.006R/tr, 3283, score 0.25) | - | 16 | 0 | losers at +1R first 8%, winners' MFE 1.47R, TP 0%, stops back +1R 12% | no |
| 2 (½ step) | e1 | - | +19.9R (+0.006R/tr, 3283, score 0.25) | - | 4 | 0 | losers at +1R first 8%, winners' MFE 1.47R, TP 0%, stops back +1R 12% | no |

## golden_master: C-0198 from golden_master@v5 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +11.0R on 437; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 55 backtests (0 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -31.3R (-0.106R/tr, 295, score -1.21) | - | 21 | 0 | losers at +1R first 26%, winners' MFE 2.83R, TP 18%, stops back +1R 35% | no |
| 2 (½ step) | e1 | - | -31.3R (-0.106R/tr, 295, score -1.21) | - | 6 | 0 | losers at +1R first 26%, winners' MFE 2.83R, TP 18%, stops back +1R 35% | no |

## ger40_four_ema_long: C-0197 from ger40_four_ema_long@v2 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +24.3R on 2910; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 107 backtests (2 from backfill cells), 0.14 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -2.6R (-0.001R/tr, 1868, score -0.25) | - | 21 | 0 | losers at +1R first 0%, winners' MFE 0.17R, TP 35%, stops back +1R 0% | no |
| 2 (½ step) | e1 | - | -2.6R (-0.001R/tr, 1868, score -0.25) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 0.17R, TP 35%, stops back +1R 0% | no |

## ger40_h1_dual_ma_long_trend: C-0196 from ger40_h1_dual_ma_long_trend@v3 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +80.6R on 950; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 52 backtests (0 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +31.8R (+0.048R/tr, 667, score 1.28) | - | 20 | 0 | losers at +1R first 5%, winners' MFE 1.14R, TP 4%, stops back +1R 25% | no |
| 2 (½ step) | e1 | - | +31.8R (+0.048R/tr, 667, score 1.28) | - | 4 | 0 | losers at +1R first 5%, winners' MFE 1.14R, TP 4%, stops back +1R 25% | no |

## h_turnaround_tuesday: C-0195 from h_turnaround_tuesday@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +23.1R on 350; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 56 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +17.5R (+0.066R/tr, 265, score 1.57) | - | 12 | 0 | losers at +1R first 0%, winners' MFE 0.38R, TP 0%, stops back +1R 15% | no |
| 2 (½ step) | e1 | - | +17.5R (+0.066R/tr, 265, score 1.57) | - | 2 | 0 | losers at +1R first 0%, winners' MFE 0.38R, TP 0%, stops back +1R 15% | no |

## ichimoku_silver_h1: C-0194 from ichimoku_silver_h1@v1 · 2026-10-12 · **refused**

the base on train: 93 trades < 100. Qualified by 10Y +24.4R on 141; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 1 backtests (1 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## ger40_ma_stack_rsi_engulf_long: C-0193 from ger40_ma_stack_rsi_engulf_long@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +18.0R on 182, 5Y +25.0R on 285; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 55 backtests (0 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -19.7R (-0.056R/tr, 355, score -1.12) | - | 21 | 0 | losers at +1R first 4%, winners' MFE 1.12R, TP 33%, stops back +1R 21% | no |
| 2 (½ step) | e1 | - | -19.7R (-0.056R/tr, 355, score -1.12) | - | 6 | 0 | losers at +1R first 4%, winners' MFE 1.12R, TP 33%, stops back +1R 21% | no |

## ger40_four_ema_long: C-0192 from ger40_four_ema_long@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +0.4R on 2910; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 107 backtests (2 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -0.1R (-0.000R/tr, 1868, score -0.32) | - | 21 | 0 | losers at +1R first 0%, winners' MFE 0.01R, TP 35% | no |
| 2 (½ step) | e1 | - | -0.1R (-0.000R/tr, 1868, score -0.32) | - | 6 | 0 | losers at +1R first 0%, winners' MFE 0.01R, TP 35% | no |

## ger40_late_lunch_long: C-0191 from ger40_late_lunch_long@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +29.0R on 808; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 50 backtests (1 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +15.8R (+0.028R/tr, 565, score 0.71) | - | 18 | 0 | losers at +1R first 5%, winners' MFE 1.10R, TP 7%, stops back +1R 24% | no |
| 2 (½ step) | e1 | - | +15.8R (+0.028R/tr, 565, score 0.71) | - | 4 | 0 | losers at +1R first 5%, winners' MFE 1.10R, TP 7%, stops back +1R 24% | no |

## index_trend_hold: C-0190 from index_trend_hold@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +15.7R on 362, 5Y +2.6R on 625; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 101 backtests (1 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -48.8R (-0.057R/tr, 857, score -3.25) | - | 12 | 0 | losers at +1R first 2%, winners' MFE 1.51R, TP 0%, stops back +1R 17% | no |
| 2 (½ step) | e1 | - | -48.8R (-0.057R/tr, 857, score -3.25) | - | 2 | 0 | losers at +1R first 2%, winners' MFE 1.51R, TP 0%, stops back +1R 17% | no |

## gold_day_session_trend: C-0189 from gold_day_session_trend@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +32.2R on 182, 5Y +4.5R on 379; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 55 backtests (1 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -31.8R (-0.061R/tr, 523, score -1.67) | - | 21 | 0 | losers at +1R first 2%, winners' MFE 0.94R, TP 0%, stops back +1R 15% | no |
| 2 (½ step) | e1 | - | -31.8R (-0.061R/tr, 523, score -1.67) | - | 6 | 0 | losers at +1R first 2%, winners' MFE 0.94R, TP 0%, stops back +1R 15% | no |

## disc_nas100_h1_252699_up06_f: C-0188 from disc_nas100_h1_252699_up06_f@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +9.1R on 840; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 39 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -8.6R (-0.015R/tr, 589, score -0.41) | - | 15 | 0 | losers at +1R first 4%, winners' MFE 0.96R, TP 6%, stops back +1R 13% | no |
| 2 (½ step) | e1 | - | -8.6R (-0.015R/tr, 589, score -0.41) | - | 4 | 0 | losers at +1R first 4%, winners' MFE 0.96R, TP 6%, stops back +1R 13% | no |

## xauusd_d1_regime_pullback: C-0187 from xauusd_d1_regime_pullback@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +3.7R on 526; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 49 backtests (1 from backfill cells), 0.05 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -4.8R (-0.014R/tr, 341) | - | 19 | 0 | losers at +1R first 0%, winners' MFE 0.05R, TP 0% | no |
| 2 (½ step) | e1 | - | -4.8R (-0.014R/tr, 341) | - | 8 | 0 | losers at +1R first 0%, winners' MFE 0.05R, TP 0% | no |

## volatility_regime_momentum: C-0186 from volatility_regime_momentum@v1 · 2026-10-12 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +3.9R on 689; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 178 backtests (4 from backfill cells), 0.12 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.6R (-0.025R/tr, 422) | - | 17 | 0 | losers at +1R first 0%, winners' MFE 0.44R, TP 10%, stops back +1R 8% | no |
| 2 (½ step) | e1 | - | -10.6R (-0.025R/tr, 422) | - | 8 | 0 | losers at +1R first 0%, winners' MFE 0.44R, TP 10%, stops back +1R 8% | no |

## turtle_fixed_bracket: C-0185 from turtle_fixed_bracket@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +12.0R on 280, 5Y +12.4R on 433; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 52 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -79.0R (-0.129R/tr, 611) | - | 13 | 0 | losers at +1R first 33%, winners' MFE 2.96R, TP 25%, stops back +1R 42% | no |
| 2 (½ step) | e1 | - | -79.0R (-0.129R/tr, 611) | - | 2 | 0 | losers at +1R first 33%, winners' MFE 2.96R, TP 25%, stops back +1R 42% | no |

## chandelier_exit_trend: C-0184 from chandelier_exit_trend@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +17.5R on 170; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 66 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +3.7R (+0.033R/tr, 110) | - | 17 | 0 | losers at +1R first 3%, winners' MFE 1.82R, TP 0%, stops back +1R 17% | no |
| 2 (½ step) | e1 | - | +3.7R (+0.033R/tr, 110) | - | 6 | 0 | losers at +1R first 3%, winners' MFE 1.82R, TP 0%, stops back +1R 17% | no |

## ger40_h1_dual_ma_long_trend: C-0183 from ger40_h1_dual_ma_long_trend@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +102.2R on 950; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 42 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +30.0R (+0.045R/tr, 667) | - | 18 | 0 | losers at +1R first 11%, winners' MFE 1.47R, TP 8%, stops back +1R 31% | no |
| 2 (½ step) | e1 | - | +30.0R (+0.045R/tr, 667) | - | 4 | 0 | losers at +1R first 11%, winners' MFE 1.47R, TP 8%, stops back +1R 31% | no |

## rsi_trend_pullback: C-0182 from rsi_trend_pullback@v2 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +72.9R on 1921, 5Y +18.5R on 3057; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 168 backtests (8 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -238.8R (-0.059R/tr, 4051) | - | 7 | 0 | losers at +1R first 22%, winners' MFE 2.95R, TP 0%, stops back +1R 30% | no |
| 2 (½ step) | e1 | - | -238.8R (-0.059R/tr, 4051) | - | 6 | 0 | losers at +1R first 22%, winners' MFE 2.95R, TP 0%, stops back +1R 30% | no |

## bb_rsi_mean_reversion_h4: C-0181 from bb_rsi_mean_reversion_h4@v2 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +16.6R on 1319; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 54 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -3.8R (-0.004R/tr, 946) | - | 14 | 0 | losers at +1R first 7%, winners' MFE 0.98R, TP 7%, stops back +1R 21% | no |
| 2 (½ step) | e1 | - | -3.8R (-0.004R/tr, 946) | - | 12 | 0 | losers at +1R first 7%, winners' MFE 0.98R, TP 7%, stops back +1R 21% | no |

## golden_master: C-0180 from golden_master@v4 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +26.7R on 436; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 17 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -21.8R (-0.074R/tr, 294) | - | 8 | 0 | losers at +1R first 27%, winners' MFE 2.85R, TP 20%, stops back +1R 35% | no |
| 2 (½ step) | e1 | - | -21.8R (-0.074R/tr, 294) | - | 6 | 0 | losers at +1R first 27%, winners' MFE 2.85R, TP 20%, stops back +1R 35% | no |

## crypto_donchian_trend: C-0179 from crypto_donchian_trend@v3 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +31.1R on 174; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 14 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +16.1R (+0.150R/tr, 107) | - | 4 | 0 | losers at +1R first 40%, winners' MFE 4.84R, TP 0%, stops back +1R 28% | no |
| 2 (½ step) | e1 | - | +16.1R (+0.150R/tr, 107) | - | 2 | 0 | losers at +1R first 40%, winners' MFE 4.84R, TP 0%, stops back +1R 28% | no |

## xauusd_h4_donchian: C-0178 from xauusd_h4_donchian@v5 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +45.4R on 301; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 18 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -6.7R (-0.034R/tr, 196) | - | 11 | 0 | losers at +1R first 34%, winners' MFE 1.97R, TP 30%, stops back +1R 22% | no |
| 2 (½ step) | e1 | - | -6.7R (-0.034R/tr, 196) | - | 6 | 0 | losers at +1R first 34%, winners' MFE 1.97R, TP 30%, stops back +1R 22% | no |

## bb_rsi_mean_reversion_h4: C-0177 from bb_rsi_mean_reversion_h4@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +3.2R on 1302; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 54 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -15.2R (-0.016R/tr, 931) | - | 14 | 0 | losers at +1R first 8%, winners' MFE 0.97R, TP 0%, stops back +1R 22% | no |
| 2 (½ step) | e1 | - | -15.2R (-0.016R/tr, 931) | - | 12 | 0 | losers at +1R first 8%, winners' MFE 0.97R, TP 0%, stops back +1R 22% | no |

## nas100_macd_session: C-0176 from nas100_macd_session@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +17.9R on 361, 5Y +46.3R on 599; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 18 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -51.7R (-0.063R/tr, 819) | - | 10 | 0 | losers at +1R first 4%, winners' MFE 1.19R, TP 37%, stops back +1R 25% | no |
| 2 (½ step) | e1 | - | -51.7R (-0.063R/tr, 819) | - | 6 | 0 | losers at +1R first 4%, winners' MFE 1.19R, TP 37%, stops back +1R 25% | no |

## xauusd_asia_drift: C-0175 from xauusd_asia_drift@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +34.1R on 771, 5Y +6.6R on 1286; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 7 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -139.9R (-0.077R/tr, 1805) | - | 3 | 0 | - | no |
| 2 (½ step) | e1 | - | -139.9R (-0.077R/tr, 1805) | - | 2 | 0 | - | no |

## fx_ema_cross_daily_trend: C-0174 from fx_ema_cross_daily_trend@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +13.0R on 319, 5Y +20.3R on 446; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 20 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -31.5R (-0.048R/tr, 662) | - | 5 | 0 | - | no |
| 2 (½ step) | e1 | - | -31.5R (-0.048R/tr, 662) | - | 4 | 0 | - | no |

## tsmom_12m: C-0173 from tsmom_12m@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +13.1R on 207, 5Y +27.2R on 348; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 49 backtests (7 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -22.8R (-0.049R/tr, 464) | - | 3 | 0 | - | no |
| 2 (½ step) | e1 | - | -22.8R (-0.049R/tr, 464) | - | 2 | 0 | - | no |

## rsi_trend_pullback: C-0172 from rsi_trend_pullback@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +64.0R on 1517, 5Y +45.5R on 2386; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 168 backtests (4 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -221.7R (-0.069R/tr, 3198) | - | 7 | 0 | losers at +1R first 26%, winners' MFE 2.94R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | -221.7R (-0.069R/tr, 3198) | - | 6 | 0 | losers at +1R first 26%, winners' MFE 2.94R, TP 0%, stops back +1R 36% | no |

## nas100_midday_long: C-0171 from nas100_midday_long@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +51.7R on 1541, 5Y +45.8R on 2574; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 10 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -70.0R (-0.019R/tr, 3603) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.62R, TP 0%, stops back +1R 10% | no |
| 2 (½ step) | e1 | - | -70.0R (-0.019R/tr, 3603) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.62R, TP 0%, stops back +1R 10% | no |

## ema200_adx_gold_cross: C-0170 from ema200_adx_gold_cross@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +100.5R on 782, 5Y +62.2R on 1259; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 50 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -252.8R (-0.146R/tr, 1732) | - | 15 | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |
| 2 (½ step) | e1 | - | -252.8R (-0.146R/tr, 1732) | - | 8 | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |

## nas100_orb30_break: C-0169 from nas100_orb30_break@v1 · 2026-10-11 · **nothing**

no evolution holds on check: at least the base's total and R a trade there. Qualified by 3Y +35.3R on 694, 5Y +71.5R on 1155; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 27 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +with_prev_day_l | -97.6R (-0.062R/tr, 1582) | -63.8R (-0.045R/tr, 1428) | 9 | 1 | - | yes |
| 2 | e2 | - | -63.8R (-0.045R/tr, 1428) | - | 9 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 23%, stops back +1R 21% | no |
| 3 (½ step) | e2 | - | -63.8R (-0.045R/tr, 1428) | - | 2 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 23%, stops back +1R 21% | no |

Check (base: +35.3R (+0.051R/tr, 694)):

- e1 (+with_prev_day_l): train -63.8R (-0.045R/tr, 1428), check +9.2R (+0.015R/tr, 617): check total +35.3→+9.2R, R/trade +0.051→+0.015: below the base

## orb_dynamic_range: C-0168 from orb_dynamic_range@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +60.0R on 1525, 5Y +122.8R on 2543; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 22 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -287.2R (-0.082R/tr, 3522) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |
| 2 (½ step) | e1 | - | -287.2R (-0.082R/tr, 3522) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |

## nas100_monday_ny_long: C-0167 from nas100_monday_ny_long@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +89.6R on 310, 5Y +134.2R on 514; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -168.3R (-0.236R/tr, 712) | - | 2 | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | -168.3R (-0.236R/tr, 712) | - | 2 | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |

## opening_range_breakout: C-0166 from opening_range_breakout@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +94.2R on 4594, 5Y +530.1R on 7651; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 14 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -822.4R (-0.077R/tr, 10685) | - | 3 | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |
| 2 (½ step) | e1 | - | -822.4R (-0.077R/tr, 10685) | - | 3 | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |

## w52wh_long: C-0165 from w52wh_long@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +18.9R on 227; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 39 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +5.8R (+0.047R/tr, 124) | - | 6 | 0 | losers at +1R first 7%, winners' MFE 0.81R, TP 0%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +5.8R (+0.047R/tr, 124) | - | 6 | 0 | losers at +1R first 7%, winners' MFE 0.81R, TP 0%, stops back +1R 18% | no |

## golden_master: C-0164 from golden_master@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +26.3R on 429; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 18 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -15.9R (-0.055R/tr, 288) | - | 8 | 0 | losers at +1R first 24%, winners' MFE 2.85R, TP 22%, stops back +1R 38% | no |
| 2 (½ step) | e1 | - | -15.9R (-0.055R/tr, 288) | - | 6 | 0 | losers at +1R first 24%, winners' MFE 2.85R, TP 22%, stops back +1R 38% | no |

## xauusd_h4_breakout_ema: C-0163 from xauusd_h4_breakout_ema@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +32.6R on 325; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.1R (-0.048R/tr, 211) | - | 7 | 0 | losers at +1R first 26%, winners' MFE 1.98R, TP 32%, stops back +1R 28% | no |
| 2 (½ step) | e1 | - | -10.1R (-0.048R/tr, 211) | - | 4 | 0 | losers at +1R first 26%, winners' MFE 1.98R, TP 32%, stops back +1R 28% | no |

## xauusd_h4_donchian: C-0162 from xauusd_h4_donchian@v1 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +40.7R on 291; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 14 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.8R (-0.058R/tr, 188) | - | 9 | 0 | losers at +1R first 29%, winners' MFE 1.98R, TP 35%, stops back +1R 30% | no |
| 2 (½ step) | e1 | - | -10.8R (-0.058R/tr, 188) | - | 4 | 0 | losers at +1R first 29%, winners' MFE 1.98R, TP 35%, stops back +1R 30% | no |

## crypto_donchian_trend: C-0161 from crypto_donchian_trend@v1 · 2026-10-11 · **refused**

the base on train: 75 trades < 100. Qualified by 10Y +73.7R on 119; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## index_orb: C-0160 from index_orb@v2 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +259.9R on 1676; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +194.0R (+0.166R/tr, 1168) | - | 9 | 0 | - | no |
| 2 (½ step) | e1 | - | +194.0R (+0.166R/tr, 1168) | - | 2 | 0 | - | no |

## xauusd_h4_donchian: C-0159 from xauusd_h4_donchian@v4 · 2026-10-11 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +40.7R on 291; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 18 backtests (0 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.8R (-0.058R/tr, 188) | - | 11 | 0 | losers at +1R first 29%, winners' MFE 1.98R, TP 35%, stops back +1R 30% | no |
| 2 (½ step) | e1 | - | -10.8R (-0.058R/tr, 188) | - | 6 | 0 | losers at +1R first 29%, winners' MFE 1.98R, TP 35%, stops back +1R 30% | no |

## crypto_donchian_trend: C-0158 from crypto_donchian_trend@v1 · 2026-10-10 · **refused**

the base on train: 75 trades < 100. Qualified by 10Y +73.7R on 119; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: -; 2 backtests (0 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|

## golden_master: C-0157 from golden_master@v1 · 2026-10-10 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +26.3R on 429; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 18 backtests (0 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -15.9R (-0.055R/tr, 288) | - | 8 | 0 | losers at +1R first 24%, winners' MFE 2.85R, TP 22%, stops back +1R 38% | no |
| 2 (½ step) | e1 | - | -15.9R (-0.055R/tr, 288) | - | 6 | 0 | losers at +1R first 24%, winners' MFE 2.85R, TP 22%, stops back +1R 38% | no |

## xauusd_h4_donchian: C-0156 from xauusd_h4_donchian@v3 · 2026-10-10 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +33.6R on 224; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -2.2R (-0.014R/tr, 152) | - | 9 | 0 | losers at +1R first 31%, winners' MFE 3.22R, TP 0%, stops back +1R 21% | no |
| 2 (½ step) | e1 | - | -2.2R (-0.014R/tr, 152) | - | 2 | 0 | losers at +1R first 31%, winners' MFE 3.22R, TP 0%, stops back +1R 21% | no |

## tsmom_12m: C-0155 from tsmom_12m@v3 · 2026-10-10 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +22.1R on 242, 5Y +34.5R on 407; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 49 backtests (3 from backfill cells), 0.11 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -34.4R (-0.067R/tr, 511) | - | 3 | 0 | losers at +1R first 9%, winners' MFE 1.13R, TP 0%, stops back +1R 16% | no |
| 2 (½ step) | e1 | - | -34.4R (-0.067R/tr, 511) | - | 2 | 0 | losers at +1R first 9%, winners' MFE 1.13R, TP 0%, stops back +1R 16% | no |

## nas100_monday_ny_long: C-0154 from nas100_monday_ny_long@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +89.6R on 310, 5Y +134.2R on 514; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -168.3R (-0.236R/tr, 712) | - | 2 | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | -168.3R (-0.236R/tr, 712) | - | 2 | 0 | losers at +1R first 23%, winners' MFE 4.85R, TP 0%, stops back +1R 36% | no |

## rsi_trend_pullback: C-0153 from rsi_trend_pullback@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +64.0R on 1517, 5Y +45.5R on 2386; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 168 backtests (4 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -221.7R (-0.069R/tr, 3198) | - | 7 | 0 | losers at +1R first 26%, winners' MFE 2.94R, TP 0%, stops back +1R 36% | no |
| 2 (½ step) | e1 | - | -221.7R (-0.069R/tr, 3198) | - | 6 | 0 | losers at +1R first 26%, winners' MFE 2.94R, TP 0%, stops back +1R 36% | no |

## xauusd_asia_drift: C-0152 from xauusd_asia_drift@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +34.1R on 771, 5Y +6.6R on 1286; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 7 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -139.9R (-0.077R/tr, 1805) | - | 3 | 0 | - | no |
| 2 (½ step) | e1 | - | -139.9R (-0.077R/tr, 1805) | - | 2 | 0 | - | no |

## tsmom_12m: C-0151 from tsmom_12m@v2 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +22.2R on 447, 5Y +9.8R on 753; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 91 backtests (11 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -82.4R (-0.093R/tr, 882) | - | 3 | 0 | losers at +1R first 8%, winners' MFE 1.11R, TP 0%, stops back +1R 16% | no |
| 2 (½ step) | e1 | - | -82.4R (-0.093R/tr, 882) | - | 2 | 0 | losers at +1R first 8%, winners' MFE 1.11R, TP 0%, stops back +1R 16% | no |

## fx_ema_cross_daily_trend: C-0150 from fx_ema_cross_daily_trend@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +13.0R on 319, 5Y +20.3R on 446; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 20 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -31.5R (-0.048R/tr, 662) | - | 5 | 0 | - | no |
| 2 (½ step) | e1 | - | -31.5R (-0.048R/tr, 662) | - | 4 | 0 | - | no |

## nas100_midday_long: C-0149 from nas100_midday_long@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +51.7R on 1541, 5Y +45.8R on 2574; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 10 backtests (2 from backfill cells), 0.0 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -70.0R (-0.019R/tr, 3603) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.62R, TP 0%, stops back +1R 10% | no |
| 2 (½ step) | e1 | - | -70.0R (-0.019R/tr, 3603) | - | 2 | 0 | losers at +1R first 1%, winners' MFE 0.62R, TP 0%, stops back +1R 10% | no |

## ema200_adx_gold_cross: C-0148 from ema200_adx_gold_cross@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +100.5R on 782, 5Y +62.2R on 1259; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 52 backtests (1 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -252.8R (-0.146R/tr, 1732) | - | 15 | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |
| 2 (½ step) | e1 | - | -252.8R (-0.146R/tr, 1732) | - | 8 | 0 | losers at +1R first 32%, winners' MFE 3.84R, TP 12%, stops back +1R 43% | no |

## nas100_orb30_break: C-0147 from nas100_orb30_break@v1 · 2026-10-09 · **nothing**

no evolution holds on check: at least the base's total and R a trade there. Qualified by 3Y +35.3R on 694, 5Y +71.5R on 1155; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 27 backtests (1 from backfill cells), 0.02 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | +with_prev_day_l | -97.6R (-0.062R/tr, 1582) | -63.8R (-0.045R/tr, 1428) | 9 | 1 | - | yes |
| 2 | e2 | - | -63.8R (-0.045R/tr, 1428) | - | 9 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 23%, stops back +1R 21% | no |
| 3 (½ step) | e2 | - | -63.8R (-0.045R/tr, 1428) | - | 2 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 23%, stops back +1R 21% | no |

Check (base: +35.3R (+0.051R/tr, 694)):

- e1 (+with_prev_day_l): train -63.8R (-0.045R/tr, 1428), check +9.2R (+0.015R/tr, 617): check total +35.3→+9.2R, R/trade +0.051→+0.015: below the base

## orb_dynamic_range: C-0146 from orb_dynamic_range@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +60.0R on 1525, 5Y +122.8R on 2543; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 22 backtests (2 from backfill cells), 0.06 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -287.2R (-0.082R/tr, 3522) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |
| 2 (½ step) | e1 | - | -287.2R (-0.082R/tr, 3522) | - | 4 | 0 | losers at +1R first 14%, winners' MFE 1.84R, TP 25%, stops back +1R 19% | no |

## opening_range_breakout: C-0145 from opening_range_breakout@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 3Y +94.2R on 4594, 5Y +530.1R on 7651; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 14 backtests (2 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -822.4R (-0.077R/tr, 10685) | - | 3 | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |
| 2 (½ step) | e1 | - | -822.4R (-0.077R/tr, 10685) | - | 3 | 0 | losers at +1R first 22%, winners' MFE 2.85R, TP 0%, stops back +1R 27% | no |

## w52wh_long: C-0144 from w52wh_long@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +18.9R on 227; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 39 backtests (1 from backfill cells), 0.03 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +5.8R (+0.047R/tr, 124) | - | 6 | 0 | losers at +1R first 7%, winners' MFE 0.81R, TP 0%, stops back +1R 18% | no |
| 2 (½ step) | e1 | - | +5.8R (+0.047R/tr, 124) | - | 6 | 0 | losers at +1R first 7%, winners' MFE 0.81R, TP 0%, stops back +1R 18% | no |

## xauusd_h4_breakout_ema: C-0143 from xauusd_h4_breakout_ema@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +32.6R on 325; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.1R (-0.048R/tr, 211) | - | 7 | 0 | losers at +1R first 26%, winners' MFE 1.98R, TP 32%, stops back +1R 28% | no |
| 2 (½ step) | e1 | - | -10.1R (-0.048R/tr, 211) | - | 4 | 0 | losers at +1R first 26%, winners' MFE 1.98R, TP 32%, stops back +1R 28% | no |

## xauusd_h4_donchian: C-0142 from xauusd_h4_donchian@v1 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +40.7R on 291; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 14 backtests (0 from backfill cells), 0.01 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | -10.8R (-0.058R/tr, 188) | - | 9 | 0 | losers at +1R first 29%, winners' MFE 1.98R, TP 35%, stops back +1R 30% | no |
| 2 (½ step) | e1 | - | -10.8R (-0.058R/tr, 188) | - | 4 | 0 | losers at +1R first 29%, winners' MFE 1.98R, TP 35%, stops back +1R 30% | no |

## supertrend_ema200_trend: C-0141 from supertrend_ema200_trend@v2 · 2026-10-09 · **new**

supertrend_ema200_trend@v4: sl_atr 5.0→3.0. Qualified by 10Y +125.7R on 1312; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 148 backtests (6 from backfill cells), 0.09 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | sl_atr 5.0→4.5 | +72.8R (+0.086R/tr, 841) | +80.1R (+0.095R/tr, 841) | 5 | 1 | losers at +1R first 5%, winners' MFE 2.48R, TP 0%, stops back +1R 17% | yes |
| 2 | e2 | sl_atr 4.5→4.0 | +80.1R (+0.095R/tr, 841) | +89.4R (+0.106R/tr, 841) | 5 | 1 | losers at +1R first 7%, winners' MFE 2.06R, TP 0%, stops back +1R 21% | yes |
| 3 | e3 | sl_atr 4.0→3.5 | +89.4R (+0.106R/tr, 841) | +99.9R (+0.119R/tr, 841) | 5 | 1 | losers at +1R first 12%, winners' MFE 2.31R, TP 0%, stops back +1R 22% | yes |
| 4 | e4 | sl_atr 3.5→3.0 | +99.9R (+0.119R/tr, 841) | +124.1R (+0.147R/tr, 841) | 5 | 1 | losers at +1R first 14%, winners' MFE 2.62R, TP 0%, stops back +1R 22% | yes |
| 5 | e5 | - | +124.1R (+0.147R/tr, 841) | - | 5 | 0 | losers at +1R first 19%, winners' MFE 2.99R, TP 0%, stops back +1R 22% | no |
| 6 (½ step) | e5 | - | +124.1R (+0.147R/tr, 841) | - | 2 | 0 | losers at +1R first 19%, winners' MFE 2.99R, TP 0%, stops back +1R 22% | no |

Check (base: +52.7R (+0.112R/tr, 471)):

- e1 (sl_atr 5.0→4.5): train +80.1R (+0.095R/tr, 841), check +58.4R (+0.124R/tr, 471): 471 trades; check total +52.7→+58.4R, R/trade +0.112→+0.124
- e2 (sl_atr 5.0→4.0): train +89.4R (+0.106R/tr, 841), check +69.0R (+0.146R/tr, 471): 471 trades; check total +52.7→+69.0R, R/trade +0.112→+0.146
- e3 (sl_atr 5.0→3.5): train +99.9R (+0.119R/tr, 841), check +82.9R (+0.176R/tr, 471): 471 trades; check total +52.7→+82.9R, R/trade +0.112→+0.176
- e4 (sl_atr 5.0→3.0): train +124.1R (+0.147R/tr, 841), check +98.9R (+0.210R/tr, 471): 471 trades; check total +52.7→+98.9R, R/trade +0.112→+0.210 ← **the pick**

Noise retest 2026-10-11 (supertrend_ema200_trend@v4): passes: gain +0.061R a trade; 0 of 100 shuffled paths at least as good (best +0.000), p 0.010 ≤ 0.02; 3868 backtests, 4.21 h.

→ **supertrend_ema200_trend@v4** (strategies/; the backfill, placebo, stress and the switch rule decide whether it trades).

## index_orb: C-0140 from index_orb@v2 · 2026-10-09 · **nothing**

no evolution: no step better on train, at full and half steps. Qualified by 10Y +259.9R on 1676; train 2016-04-01..2023-04-01, check 2023-04-01..2026-04-01; ended: no step better on train, at full and half steps; 12 backtests (1 from backfill cells), 0.04 h.

| round | e | change | train before | train after | tried | better | hints (before) | kept |
|---|---|---|---|---|---|---|---|---|
| 1 | e1 | - | +194.0R (+0.166R/tr, 1168) | - | 9 | 0 | - | no |
| 2 (½ step) | e1 | - | +194.0R (+0.166R/tr, 1168) | - | 2 | 0 | - | no |
