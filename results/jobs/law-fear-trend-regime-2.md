# JOB law-fear-trend-regime-2 | filter | keltner_d1_trend@v4, crypto_donchian_trend@v4, xauusd_h4_donchian@v8, xauusd_h4_breakout_ema@v4, ger40_h1_dual_ma_long_trend@v6 | 2026-10-21 04:37 UTC | 130 runs in 582s
Q: Do the other trend and breakout rules (gold's two H4 breakouts, the daily keltner, the coins' Donchian, the DAX uptrend) earn more on entries taken while CNN's Fear & Greed Index is under 40 than when it is 50 or higher?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | 3Y | 138 | +36.4 | +0.264 ±0.237 | +1.81 | screen ✓ |
| keltner_d1_trend@v4 | base | 5Y | 221 | +33.5 | +0.151 ±0.176 | +1.39 | screen ✓ |
| keltner_d1_trend@v4 | +fear40 | 3Y | 45 | +16.2 | +0.360 ±0.478 | +1.21 | n<100 screen ✓ |
| keltner_d1_trend@v4 | +fear40 | 5Y | 97 | +20.4 | +0.210 ±0.297 | +1.14 | n<100 screen ✓ |
| keltner_d1_trend@v4 | -fear40 | 3Y | 117 | +24.3 | +0.207 ±0.238 | +1.43 | screen ✓ |
| keltner_d1_trend@v4 | -fear40 | 5Y | 174 | +13.5 | +0.078 ±0.171 | +0.74 |  |
| keltner_d1_trend@v4 | +calm50 | 3Y | 100 | +15.6 | +0.156 ±0.247 | +1.03 | screen ✓ |
| keltner_d1_trend@v4 | +calm50 | 5Y | 133 | +6.5 | +0.049 ±0.197 | +0.40 |  |
| keltner_d1_trend@v4 | -calm50 | 3Y | 64 | +13.6 | +0.213 ±0.359 | +0.95 | n<100 screen ✓ |
| keltner_d1_trend@v4 | -calm50 | 5Y | 130 | +13.9 | +0.107 ±0.234 | +0.72 |  |
| crypto_donchian_trend@v4 | base | 3Y | 57 | +30.6 | +0.538 ±0.568 | +1.53 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | base | 5Y | 100 | +36.0 | +0.360 ±0.382 | +1.52 | screen ✓ |
| crypto_donchian_trend@v4 | +fear40 | 3Y | 15 | +1.0 | +0.067 ±0.754 | +0.15 | n<100 |
| crypto_donchian_trend@v4 | +fear40 | 5Y | 30 | +9.3 | +0.311 ±0.495 | +1.01 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | -fear40 | 3Y | 43 | +30.9 | +0.719 ±0.706 | +1.64 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | -fear40 | 5Y | 78 | +27.3 | +0.350 ±0.455 | +1.26 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | +calm50 | 3Y | 37 | +33.5 | +0.905 ±0.799 | +1.80 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | +calm50 | 5Y | 64 | +17.0 | +0.266 ±0.496 | +0.88 | n<100 screen ✓ |
| crypto_donchian_trend@v4 | -calm50 | 3Y | 25 | +5.0 | +0.200 ±0.603 | +0.55 | n<100 |
| crypto_donchian_trend@v4 | -calm50 | 5Y | 50 | +25.8 | +0.516 ±0.471 | +1.73 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | base | 3Y | 112 | +56.8 | +0.507 ±0.186 | +4.25 | screen ✓ |
| xauusd_h4_donchian@v8 | base | 5Y | 117 | +59.1 | +0.506 ±0.182 | +4.26 | screen ✓ |
| xauusd_h4_donchian@v8 | +fear40 | 3Y | 34 | +18.3 | +0.539 ±0.338 | +2.50 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | +fear40 | 5Y | 38 | +21.7 | +0.571 ±0.317 | +2.68 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | -fear40 | 3Y | 82 | +34.5 | +0.420 ±0.222 | +3.01 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | -fear40 | 5Y | 83 | +33.4 | +0.403 ±0.221 | +2.90 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | +calm50 | 3Y | 61 | +33.9 | +0.556 ±0.250 | +3.36 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | +calm50 | 5Y | 61 | +33.9 | +0.556 ±0.250 | +3.35 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | -calm50 | 3Y | 56 | +22.5 | +0.401 ±0.271 | +2.38 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | -calm50 | 5Y | 61 | +24.8 | +0.406 ±0.260 | +2.45 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | base | 3Y | 129 | +55.2 | +0.428 ±0.173 | +3.97 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | base | 5Y | 134 | +57.6 | +0.430 ±0.170 | +4.00 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +fear40 | 3Y | 38 | +20.5 | +0.538 ±0.313 | +2.75 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | +fear40 | 5Y | 42 | +23.8 | +0.568 ±0.296 | +2.90 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | -fear40 | 3Y | 95 | +33.2 | +0.349 ±0.205 | +2.76 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | -fear40 | 5Y | 96 | +32.1 | +0.335 ±0.204 | +2.66 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | +calm50 | 3Y | 73 | +31.2 | +0.428 ±0.230 | +2.89 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | +calm50 | 5Y | 73 | +31.2 | +0.428 ±0.230 | +2.89 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | -calm50 | 3Y | 61 | +26.1 | +0.427 ±0.256 | +2.70 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | -calm50 | 5Y | 66 | +28.4 | +0.430 ±0.246 | +2.75 | n<100 screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 3Y | 283 | +88.4 | +0.312 ±0.147 | +3.57 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | +3.03 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +fear40 | 3Y | 75 | +29.5 | +0.393 ±0.320 | +2.03 | n<100 screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +fear40 | 5Y | 156 | +47.6 | +0.305 ±0.209 | +2.44 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -fear40 | 3Y | 208 | +58.9 | +0.283 ±0.165 | +2.90 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -fear40 | 5Y | 321 | +44.1 | +0.137 ±0.123 | +1.88 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm50 | 3Y | 166 | +52.2 | +0.314 ±0.186 | +2.80 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm50 | 5Y | 234 | +43.0 | +0.184 ±0.146 | +2.11 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm50 | 3Y | 117 | +36.2 | +0.310 ±0.241 | +2.19 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm50 | 5Y | 243 | +48.8 | +0.201 ±0.158 | +2.17 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 3Y | 16 | +15.9 | +0.994 ±1.015 | 4.018 | 1.4 | n<100 |
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 5Y | 29 | +14.4 | +0.498 ±0.607 | 2.274 | 4.4 | n<100 |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 3Y | 21 | +4.7 | +0.224 ±0.668 | 1.457 | 3.6 | n<100 |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 5Y | 34 | +2.9 | +0.086 ±0.440 | 1.184 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 3Y | 14 | +3.5 | +0.249 ±0.527 | 1.819 | 1.9 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 5Y | 25 | +2.7 | +0.108 ±0.330 | 1.337 | 1.9 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 3Y | 16 | +1.5 | +0.093 ±0.531 | 1.224 | 2.9 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 5Y | 25 | -2.1 | -0.082 ±0.359 | 0.811 | 6.4 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 3Y | 13 | +4.1 | +0.314 ±0.547 | 2.152 | 2.2 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 5Y | 20 | +1.6 | +0.078 ±0.385 | 1.234 | 2.5 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 3Y | 16 | +10.6 | +0.660 ±1.077 | 2.612 | 3.2 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.629 | 1.908 | 4.7 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 3Y | 22 | +0.1 | +0.005 ±0.487 | 1.011 | 3.4 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 5Y | 29 | -1.5 | -0.050 ±0.392 | 0.892 | 5.3 | n<100 |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 3Y | 20 | -4.0 | -0.199 ±0.281 | 0.531 | 4.2 | n<100 |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 5Y | 31 | +6.2 | +0.201 ±0.603 | 1.47 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +fear40 | BTCUSD | H4 | 3Y | 5 | +6.1 | +1.228 ±2.553 | 3.225 | 1.0 | n<100 |
| keltner_d1_trend@v4 | +fear40 | BTCUSD | H4 | 5Y | 13 | +5.0 | +0.385 ±1.026 | 1.748 | 4.9 | n<100 |
| keltner_d1_trend@v4 | +fear40 | XAUUSD | H4 | 3Y | 8 | +0.7 | +0.092 ±0.594 | 1.25 | 1.5 | n<100 |
| keltner_d1_trend@v4 | +fear40 | XAUUSD | H4 | 5Y | 17 | +0.1 | +0.007 ±0.334 | 1.022 | 1.6 | n<100 |
| keltner_d1_trend@v4 | +fear40 | NAS100 | H4 | 3Y | 3 | +1.3 | +0.437 ±1.154 | 3.491 | 0.5 | n<100 |
| keltner_d1_trend@v4 | +fear40 | NAS100 | H4 | 5Y | 10 | +0.6 | +0.061 ±0.459 | 1.191 | 1.0 | n<100 |
| keltner_d1_trend@v4 | +fear40 | GER40 | H4 | 3Y | 5 | +5.7 | +1.133 ±1.150 | 18.721 | 0.3 | n<100 |
| keltner_d1_trend@v4 | +fear40 | GER40 | H4 | 5Y | 9 | +4.4 | +0.491 ±0.770 | 3.027 | 1.5 | n<100 |
| keltner_d1_trend@v4 | +fear40 | US500 | H4 | 3Y | 2 | +0.5 | +0.268 ±1.385 | 1.932 | 0.6 | n<100 |
| keltner_d1_trend@v4 | +fear40 | US500 | H4 | 5Y | 7 | -1.3 | -0.181 ±0.467 | 0.566 | 2.2 | n<100 |
| keltner_d1_trend@v4 | +fear40 | XAGUSD | H4 | 3Y | 6 | +5.3 | +0.886 ±2.596 | 2.543 | 3.4 | n<100 |
| keltner_d1_trend@v4 | +fear40 | XAGUSD | H4 | 5Y | 14 | +4.8 | +0.339 ±1.097 | 1.807 | 4.1 | n<100 |
| keltner_d1_trend@v4 | +fear40 | ETHUSD | H4 | 3Y | 6 | -0.1 | -0.009 ±0.655 | 0.978 | 1.0 | n<100 |
| keltner_d1_trend@v4 | +fear40 | ETHUSD | H4 | 5Y | 10 | -0.5 | -0.049 ±0.536 | 0.89 | 2.2 | n<100 |
| keltner_d1_trend@v4 | +fear40 | USDJPY | H4 | 3Y | 10 | -3.5 | -0.345 ±0.296 | 0.224 | 3.5 | n<100 |
| keltner_d1_trend@v4 | +fear40 | USDJPY | H4 | 5Y | 17 | +7.2 | +0.426 ±1.051 | 1.982 | 4.6 | n<100 |
| keltner_d1_trend@v4 | -fear40 | BTCUSD | H4 | 3Y | 14 | +11.0 | +0.784 ±0.830 | 4.122 | 1.3 | n<100 |
| keltner_d1_trend@v4 | -fear40 | BTCUSD | H4 | 5Y | 24 | +8.6 | +0.359 ±0.527 | 2.122 | 3.0 | n<100 |
| keltner_d1_trend@v4 | -fear40 | XAUUSD | H4 | 3Y | 16 | +4.1 | +0.255 ±0.854 | 1.472 | 3.1 | n<100 |
| keltner_d1_trend@v4 | -fear40 | XAUUSD | H4 | 5Y | 24 | +2.2 | +0.094 ±0.599 | 1.176 | 5.2 | n<100 |
| keltner_d1_trend@v4 | -fear40 | NAS100 | H4 | 3Y | 14 | +2.6 | +0.189 ±0.527 | 1.557 | 2.4 | n<100 |
| keltner_d1_trend@v4 | -fear40 | NAS100 | H4 | 5Y | 22 | +1.8 | +0.082 ±0.357 | 1.248 | 2.4 | n<100 |
| keltner_d1_trend@v4 | -fear40 | GER40 | H4 | 3Y | 15 | -3.2 | -0.213 ±0.387 | 0.567 | 3.9 | n<100 |
| keltner_d1_trend@v4 | -fear40 | GER40 | H4 | 5Y | 21 | -4.9 | -0.232 ±0.293 | 0.501 | 4.9 | n<100 |
| keltner_d1_trend@v4 | -fear40 | US500 | H4 | 3Y | 13 | +3.8 | +0.290 ±0.557 | 1.981 | 2.5 | n<100 |
| keltner_d1_trend@v4 | -fear40 | US500 | H4 | 5Y | 17 | +2.6 | +0.154 ±0.439 | 1.499 | 2.5 | n<100 |
| keltner_d1_trend@v4 | -fear40 | XAGUSD | H4 | 3Y | 14 | +9.0 | +0.640 ±0.993 | 2.576 | 3.2 | n<100 |
| keltner_d1_trend@v4 | -fear40 | XAGUSD | H4 | 5Y | 22 | +5.5 | +0.248 ±0.655 | 1.586 | 6.7 | n<100 |
| keltner_d1_trend@v4 | -fear40 | ETHUSD | H4 | 3Y | 18 | -0.9 | -0.048 ±0.567 | 0.901 | 4.1 | n<100 |
| keltner_d1_trend@v4 | -fear40 | ETHUSD | H4 | 5Y | 22 | -1.6 | -0.074 ±0.468 | 0.838 | 4.8 | n<100 |
| keltner_d1_trend@v4 | -fear40 | USDJPY | H4 | 3Y | 13 | -2.1 | -0.160 ±0.386 | 0.628 | 3.0 | n<100 |
| keltner_d1_trend@v4 | -fear40 | USDJPY | H4 | 5Y | 22 | -0.7 | -0.034 ±0.385 | 0.924 | 3.8 | n<100 |
| keltner_d1_trend@v4 | +calm50 | BTCUSD | H4 | 3Y | 14 | +6.6 | +0.470 ±0.753 | 2.843 | 1.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | BTCUSD | H4 | 5Y | 18 | +6.2 | +0.346 ±0.594 | 2.358 | 1.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | XAUUSD | H4 | 3Y | 12 | +4.9 | +0.412 ±1.104 | 1.791 | 3.1 | n<100 |
| keltner_d1_trend@v4 | +calm50 | XAUUSD | H4 | 5Y | 17 | +3.5 | +0.208 ±0.822 | 1.366 | 4.9 | n<100 |
| keltner_d1_trend@v4 | +calm50 | NAS100 | H4 | 3Y | 12 | +1.4 | +0.115 ±0.557 | 1.348 | 3.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | NAS100 | H4 | 5Y | 15 | +1.1 | +0.073 ±0.468 | 1.211 | 3.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | GER40 | H4 | 3Y | 13 | -3.1 | -0.238 ±0.446 | 0.556 | 3.7 | n<100 |
| keltner_d1_trend@v4 | +calm50 | GER40 | H4 | 5Y | 17 | -5.0 | -0.293 ±0.347 | 0.437 | 5.0 | n<100 |
| keltner_d1_trend@v4 | +calm50 | US500 | H4 | 3Y | 11 | +3.6 | +0.323 ±0.655 | 2.019 | 3.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | US500 | H4 | 5Y | 13 | +2.3 | +0.179 ±0.573 | 1.496 | 3.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | XAGUSD | H4 | 3Y | 10 | +4.9 | +0.486 ±0.927 | 2.391 | 2.4 | n<100 |
| keltner_d1_trend@v4 | +calm50 | XAGUSD | H4 | 5Y | 15 | +2.9 | +0.192 ±0.641 | 1.513 | 4.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | ETHUSD | H4 | 3Y | 16 | -0.7 | -0.041 ±0.643 | 0.923 | 4.3 | n<100 |
| keltner_d1_trend@v4 | +calm50 | ETHUSD | H4 | 5Y | 19 | -2.1 | -0.112 ±0.546 | 0.79 | 5.7 | n<100 |
| keltner_d1_trend@v4 | +calm50 | USDJPY | H4 | 3Y | 12 | -1.9 | -0.161 ±0.419 | 0.645 | 2.9 | n<100 |
| keltner_d1_trend@v4 | +calm50 | USDJPY | H4 | 5Y | 19 | -2.4 | -0.129 ±0.400 | 0.739 | 3.4 | n<100 |
| keltner_d1_trend@v4 | -calm50 | BTCUSD | H4 | 3Y | 7 | +10.3 | +1.473 ±1.829 | 5.765 | 1.0 | n<100 |
| keltner_d1_trend@v4 | -calm50 | BTCUSD | H4 | 5Y | 19 | +8.2 | +0.429 ±0.768 | 1.952 | 4.7 | n<100 |
| keltner_d1_trend@v4 | -calm50 | XAUUSD | H4 | 3Y | 11 | -0.8 | -0.073 ±0.483 | 0.836 | 2.5 | n<100 |
| keltner_d1_trend@v4 | -calm50 | XAUUSD | H4 | 5Y | 21 | -1.2 | -0.059 ±0.293 | 0.837 | 2.6 | n<100 |
| keltner_d1_trend@v4 | -calm50 | NAS100 | H4 | 3Y | 5 | +0.7 | +0.137 ±0.947 | 1.292 | 2.3 | n<100 |
| keltner_d1_trend@v4 | -calm50 | NAS100 | H4 | 5Y | 14 | -0.6 | -0.040 ±0.394 | 0.902 | 2.3 | n<100 |
| keltner_d1_trend@v4 | -calm50 | GER40 | H4 | 3Y | 8 | +3.3 | +0.416 ±0.909 | 2.216 | 1.4 | n<100 |
| keltner_d1_trend@v4 | -calm50 | GER40 | H4 | 5Y | 14 | +0.8 | +0.055 ±0.564 | 1.129 | 2.6 | n<100 |
| keltner_d1_trend@v4 | -calm50 | US500 | H4 | 3Y | 4 | +0.7 | +0.172 ±0.668 | 1.679 | 1.0 | n<100 |
| keltner_d1_trend@v4 | -calm50 | US500 | H4 | 5Y | 10 | -1.6 | -0.162 ±0.369 | 0.584 | 2.7 | n<100 |
| keltner_d1_trend@v4 | -calm50 | XAGUSD | H4 | 3Y | 9 | +3.3 | +0.368 ±1.731 | 1.608 | 5.4 | n<100 |
| keltner_d1_trend@v4 | -calm50 | XAGUSD | H4 | 5Y | 19 | +1.6 | +0.084 ±0.820 | 1.177 | 7.7 | n<100 |
| keltner_d1_trend@v4 | -calm50 | ETHUSD | H4 | 3Y | 7 | -0.2 | -0.035 ±0.560 | 0.903 | 1.0 | n<100 |
| keltner_d1_trend@v4 | -calm50 | ETHUSD | H4 | 5Y | 12 | -1.0 | -0.087 ±0.447 | 0.791 | 2.2 | n<100 |
| keltner_d1_trend@v4 | -calm50 | USDJPY | H4 | 3Y | 13 | -3.7 | -0.282 ±0.254 | 0.299 | 3.7 | n<100 |
| keltner_d1_trend@v4 | -calm50 | USDJPY | H4 | 5Y | 21 | +7.9 | +0.374 ±0.857 | 1.973 | 5.3 | n<100 |
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 3Y | 29 | +15.0 | +0.517 ±0.836 | 1.953 | 5.8 | n<100 |
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 5Y | 52 | +12.2 | +0.234 ±0.552 | 1.369 | 7.4 | n<100 |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 3Y | 28 | +15.7 | +0.559 ±0.783 | 2.112 | 4.0 | n<100 |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 5Y | 48 | +23.9 | +0.497 ±0.530 | 2.009 | 7.0 | n<100 |
| crypto_donchian_trend@v4 | +fear40 | BTCUSD | H4 | 3Y | 7 | +3.6 | +0.512 ±1.581 | 1.832 | 2.4 | n<100 |
| crypto_donchian_trend@v4 | +fear40 | BTCUSD | H4 | 5Y | 14 | +6.0 | +0.431 ±0.877 | 1.82 | 3.1 | n<100 |
| crypto_donchian_trend@v4 | +fear40 | ETHUSD | H4 | 3Y | 8 | -2.6 | -0.322 ±0.361 | 0.283 | 2.8 | n<100 |
| crypto_donchian_trend@v4 | +fear40 | ETHUSD | H4 | 5Y | 16 | +3.3 | +0.205 ±0.549 | 1.508 | 4.0 | n<100 |
| crypto_donchian_trend@v4 | -fear40 | BTCUSD | H4 | 3Y | 23 | +12.7 | +0.552 ±0.958 | 2.111 | 4.9 | n<100 |
| crypto_donchian_trend@v4 | -fear40 | BTCUSD | H4 | 5Y | 41 | +6.7 | +0.164 ±0.640 | 1.254 | 6.7 | n<100 |
| crypto_donchian_trend@v4 | -fear40 | ETHUSD | H4 | 3Y | 20 | +18.2 | +0.912 ±1.067 | 2.739 | 3.5 | n<100 |
| crypto_donchian_trend@v4 | -fear40 | ETHUSD | H4 | 5Y | 37 | +20.6 | +0.557 ±0.650 | 2.128 | 5.7 | n<100 |
| crypto_donchian_trend@v4 | +calm50 | BTCUSD | H4 | 3Y | 20 | +15.3 | +0.763 ±1.107 | 2.591 | 4.7 | n<100 |
| crypto_donchian_trend@v4 | +calm50 | BTCUSD | H4 | 5Y | 33 | +4.0 | +0.121 ±0.707 | 1.189 | 11.2 | n<100 |
| crypto_donchian_trend@v4 | +calm50 | ETHUSD | H4 | 3Y | 17 | +18.2 | +1.073 ±1.184 | 3.275 | 2.2 | n<100 |
| crypto_donchian_trend@v4 | +calm50 | ETHUSD | H4 | 5Y | 31 | +13.0 | +0.420 ±0.703 | 1.764 | 9.1 | n<100 |
| crypto_donchian_trend@v4 | -calm50 | BTCUSD | H4 | 3Y | 12 | +5.9 | +0.488 ±1.078 | 1.876 | 2.1 | n<100 |
| crypto_donchian_trend@v4 | -calm50 | BTCUSD | H4 | 5Y | 24 | +13.0 | +0.544 ±0.786 | 1.945 | 3.5 | n<100 |
| crypto_donchian_trend@v4 | -calm50 | ETHUSD | H4 | 3Y | 13 | -0.9 | -0.066 ±0.616 | 0.858 | 4.1 | n<100 |
| crypto_donchian_trend@v4 | -calm50 | ETHUSD | H4 | 5Y | 26 | +12.7 | +0.490 ±0.559 | 2.306 | 4.1 | n<100 |
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 3Y | 112 | +56.8 | +0.507 ±0.186 | 2.312 | 4.4 |  |
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 5Y | 117 | +59.1 | +0.506 ±0.182 | 2.303 | 4.4 |  |
| xauusd_h4_donchian@v8 | +fear40 | XAUUSD | H4 | 3Y | 34 | +18.3 | +0.539 ±0.338 | 2.457 | 3.3 | n<100 |
| xauusd_h4_donchian@v8 | +fear40 | XAUUSD | H4 | 5Y | 38 | +21.7 | +0.571 ±0.317 | 2.595 | 3.3 | n<100 |
| xauusd_h4_donchian@v8 | -fear40 | XAUUSD | H4 | 3Y | 82 | +34.5 | +0.420 ±0.222 | 1.99 | 4.3 | n<100 |
| xauusd_h4_donchian@v8 | -fear40 | XAUUSD | H4 | 5Y | 83 | +33.4 | +0.403 ±0.221 | 1.932 | 4.3 | n<100 |
| xauusd_h4_donchian@v8 | +calm50 | XAUUSD | H4 | 3Y | 61 | +33.9 | +0.556 ±0.250 | 2.521 | 2.2 | n<100 |
| xauusd_h4_donchian@v8 | +calm50 | XAUUSD | H4 | 5Y | 61 | +33.9 | +0.556 ±0.250 | 2.521 | 2.2 | n<100 |
| xauusd_h4_donchian@v8 | -calm50 | XAUUSD | H4 | 3Y | 56 | +22.5 | +0.401 ±0.271 | 1.923 | 3.6 | n<100 |
| xauusd_h4_donchian@v8 | -calm50 | XAUUSD | H4 | 5Y | 61 | +24.8 | +0.406 ±0.260 | 1.939 | 5.2 | n<100 |
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 3Y | 129 | +55.2 | +0.428 ±0.173 | 2.056 | 3.6 |  |
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 5Y | 134 | +57.6 | +0.430 ±0.170 | 2.059 | 4.1 |  |
| xauusd_h4_breakout_ema@v4 | +fear40 | XAUUSD | H4 | 3Y | 38 | +20.5 | +0.538 ±0.313 | 2.529 | 2.1 | n<100 |
| xauusd_h4_breakout_ema@v4 | +fear40 | XAUUSD | H4 | 5Y | 42 | +23.8 | +0.568 ±0.296 | 2.654 | 2.1 | n<100 |
| xauusd_h4_breakout_ema@v4 | -fear40 | XAUUSD | H4 | 3Y | 95 | +33.2 | +0.349 ±0.205 | 1.79 | 6.4 | n<100 |
| xauusd_h4_breakout_ema@v4 | -fear40 | XAUUSD | H4 | 5Y | 96 | +32.1 | +0.335 ±0.204 | 1.747 | 6.4 | n<100 |
| xauusd_h4_breakout_ema@v4 | +calm50 | XAUUSD | H4 | 3Y | 73 | +31.2 | +0.428 ±0.230 | 2.061 | 3.6 | n<100 |
| xauusd_h4_breakout_ema@v4 | +calm50 | XAUUSD | H4 | 5Y | 73 | +31.2 | +0.428 ±0.230 | 2.061 | 3.6 | n<100 |
| xauusd_h4_breakout_ema@v4 | -calm50 | XAUUSD | H4 | 3Y | 61 | +26.1 | +0.427 ±0.256 | 2.036 | 3.2 | n<100 |
| xauusd_h4_breakout_ema@v4 | -calm50 | XAUUSD | H4 | 5Y | 66 | +28.4 | +0.430 ±0.246 | 2.043 | 4.5 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | +fear40 | GER40 | H1 | 3Y | 75 | +29.5 | +0.393 ±0.320 | 1.783 | 6.8 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +fear40 | GER40 | H1 | 5Y | 156 | +47.6 | +0.305 ±0.209 | 1.616 | 8.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | -fear40 | GER40 | H1 | 3Y | 208 | +58.9 | +0.283 ±0.165 | 1.657 | 7.8 |  |
| ger40_h1_dual_ma_long_trend@v6 | -fear40 | GER40 | H1 | 5Y | 321 | +44.1 | +0.137 ±0.123 | 1.294 | 19.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm50 | GER40 | H1 | 3Y | 166 | +52.2 | +0.314 ±0.186 | 1.745 | 7.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm50 | GER40 | H1 | 5Y | 234 | +43.0 | +0.184 ±0.146 | 1.408 | 13.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm50 | GER40 | H1 | 3Y | 117 | +36.2 | +0.310 ±0.241 | 1.632 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm50 | GER40 | H1 | 5Y | 243 | +48.8 | +0.201 ±0.158 | 1.4 | 11.7 |  |
