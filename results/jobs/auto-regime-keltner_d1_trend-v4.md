# JOB auto-regime-keltner_d1_trend-v4 | filter | keltner_d1_trend@v4 | 2026-10-17 07:25 UTC | 144 runs in 1381s
Q: Does keltner_d1_trend@v4 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | 5Y | 206 | +36.5 | +0.177 ±0.187 | +1.54 | screen ✓ |
| keltner_d1_trend@v4 | base | 10Y | 400 | +21.5 | +0.054 ±0.120 | +0.73 |  |
| keltner_d1_trend@v4 | +vol_calm | 5Y | 76 | -1.1 | -0.015 ±0.235 | -0.10 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | 10Y | 160 | -35.4 | -0.221 ±0.142 | -2.41 |  |
| keltner_d1_trend@v4 | -vol_calm | 5Y | 180 | +37.2 | +0.207 ±0.205 | +1.64 | screen ✓ |
| keltner_d1_trend@v4 | -vol_calm | 10Y | 344 | +31.9 | +0.093 ±0.134 | +1.12 | screen ✓ |
| keltner_d1_trend@v4 | +vol_expanding | 5Y | 108 | +21.3 | +0.197 ±0.249 | +1.30 | screen ✓ |
| keltner_d1_trend@v4 | +vol_expanding | 10Y | 211 | +20.8 | +0.099 ±0.160 | +1.02 | screen ✓ |
| keltner_d1_trend@v4 | -vol_expanding | 5Y | 182 | +17.4 | +0.095 ±0.186 | +0.83 | screen ✓ |
| keltner_d1_trend@v4 | -vol_expanding | 10Y | 337 | -7.6 | -0.023 ±0.123 | -0.29 |  |
| keltner_d1_trend@v4 | +d1_uptrend | 5Y | 154 | +41.5 | +0.270 ±0.241 | +1.83 | screen ✓ |
| keltner_d1_trend@v4 | +d1_uptrend | 10Y | 300 | +30.5 | +0.102 ±0.150 | +1.11 | screen ✓ |
| keltner_d1_trend@v4 | -d1_uptrend | 5Y | 61 | -4.6 | -0.075 ±0.181 | -0.62 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | 10Y | 119 | -11.3 | -0.095 ±0.150 | -1.00 |  |
| keltner_d1_trend@v4 | +d1_mom12_with | 5Y | 206 | +36.5 | +0.177 ±0.187 | +1.54 | screen ✓ |
| keltner_d1_trend@v4 | +d1_mom12_with | 10Y | 400 | +21.5 | +0.054 ±0.120 | +0.73 |  |
| keltner_d1_trend@v4 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 5Y | 25 | +12.7 | +0.509 ±0.691 | 2.279 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | BTCUSD | H4 | 10Y | 45 | +25.4 | +0.565 ±0.490 | 2.509 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 5Y | 34 | +2.9 | +0.086 ±0.440 | 1.184 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | XAUUSD | H4 | 10Y | 51 | +5.2 | +0.102 ±0.334 | 1.228 | 5.5 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 5Y | 25 | +2.7 | +0.108 ±0.330 | 1.337 | 1.9 | n<100 |
| keltner_d1_trend@v4 | base | NAS100 | H4 | 10Y | 51 | -6.5 | -0.128 ±0.198 | 0.684 | 10.4 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 5Y | 21 | -0.0 | -0.001 ±0.418 | 0.999 | 5.1 | n<100 |
| keltner_d1_trend@v4 | base | GER40 | H4 | 10Y | 48 | -7.3 | -0.152 ±0.218 | 0.649 | 11.6 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 5Y | 20 | +1.6 | +0.078 ±0.385 | 1.234 | 2.5 | n<100 |
| keltner_d1_trend@v4 | base | US500 | H4 | 10Y | 49 | -7.0 | -0.142 ±0.276 | 0.69 | 13.9 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 5Y | 21 | +11.8 | +0.564 ±0.822 | 2.666 | 3.6 | n<100 |
| keltner_d1_trend@v4 | base | XAGUSD | H4 | 10Y | 50 | +8.5 | +0.170 ±0.423 | 1.386 | 6.7 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 5Y | 29 | -1.5 | -0.050 ±0.392 | 0.892 | 5.3 | n<100 |
| keltner_d1_trend@v4 | base | ETHUSD | H4 | 10Y | 54 | -0.7 | -0.012 ±0.296 | 0.976 | 6.8 | n<100 ! |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 5Y | 31 | +6.2 | +0.201 ±0.603 | 1.47 | 4.6 | n<100 |
| keltner_d1_trend@v4 | base | USDJPY | H4 | 10Y | 52 | +3.8 | +0.073 ±0.391 | 1.165 | 6.9 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | BTCUSD | H4 | 5Y | 9 | +2.6 | +0.291 ±1.166 | 1.554 | 3.2 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | BTCUSD | H4 | 10Y | 15 | -0.6 | -0.043 ±0.722 | 0.923 | 6.4 | n<100 ! |
| keltner_d1_trend@v4 | +vol_calm | XAUUSD | H4 | 5Y | 9 | -5.0 | -0.556 ±0.278 | 0.097 | 5.0 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | XAUUSD | H4 | 10Y | 15 | -2.5 | -0.165 ±0.423 | 0.676 | 5.0 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | NAS100 | H4 | 5Y | 15 | -1.4 | -0.092 ±0.331 | 0.747 | 3.1 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | NAS100 | H4 | 10Y | 32 | -10.1 | -0.316 ±0.206 | 0.353 | 11.2 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | GER40 | H4 | 5Y | 9 | +1.0 | +0.110 ±0.843 | 1.213 | 2.9 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | GER40 | H4 | 10Y | 20 | -0.7 | -0.034 ±0.430 | 0.928 | 4.7 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | US500 | H4 | 5Y | 12 | -1.5 | -0.121 ±0.383 | 0.684 | 3.3 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | US500 | H4 | 10Y | 35 | -11.9 | -0.340 ±0.200 | 0.327 | 11.9 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | XAGUSD | H4 | 5Y | 4 | -2.5 | -0.630 ±0.293 | 0.0 | 2.5 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | XAGUSD | H4 | 10Y | 10 | -1.8 | -0.183 ±0.836 | 0.702 | 3.1 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | ETHUSD | H4 | 5Y | 3 | +5.7 | +1.888 ±2.720 | 7.679 | 0.8 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | ETHUSD | H4 | 10Y | 11 | -2.8 | -0.250 ±0.950 | 0.703 | 8.4 | n<100 ! |
| keltner_d1_trend@v4 | +vol_calm | USDJPY | H4 | 5Y | 15 | -0.0 | -0.003 ±0.372 | 0.993 | 2.3 | n<100 |
| keltner_d1_trend@v4 | +vol_calm | USDJPY | H4 | 10Y | 22 | -5.0 | -0.227 ±0.282 | 0.508 | 5.9 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | BTCUSD | H4 | 5Y | 22 | +11.8 | +0.535 ±0.707 | 2.411 | 2.8 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | BTCUSD | H4 | 10Y | 39 | +27.1 | +0.695 ±0.519 | 3.16 | 2.7 | n<100 ! |
| keltner_d1_trend@v4 | -vol_calm | XAUUSD | H4 | 5Y | 30 | +6.3 | +0.209 ±0.487 | 1.502 | 3.6 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | XAUUSD | H4 | 10Y | 45 | +4.0 | +0.090 ±0.360 | 1.208 | 6.1 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | NAS100 | H4 | 5Y | 21 | -1.2 | -0.056 ±0.400 | 0.879 | 4.9 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | NAS100 | H4 | 10Y | 43 | -11.2 | -0.260 ±0.230 | 0.496 | 12.1 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | GER40 | H4 | 5Y | 18 | +0.8 | +0.045 ±0.477 | 1.11 | 5.1 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | GER40 | H4 | 10Y | 41 | -3.8 | -0.093 ±0.246 | 0.771 | 9.0 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | US500 | H4 | 5Y | 14 | +4.2 | +0.299 ±0.497 | 2.218 | 2.2 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | US500 | H4 | 10Y | 31 | -0.3 | -0.010 ±0.417 | 0.978 | 10.0 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | XAGUSD | H4 | 5Y | 20 | +11.9 | +0.593 ±0.863 | 2.673 | 3.6 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | XAGUSD | H4 | 10Y | 47 | +10.3 | +0.218 ±0.449 | 1.503 | 6.7 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | ETHUSD | H4 | 5Y | 29 | -2.5 | -0.087 ±0.350 | 0.812 | 5.3 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | ETHUSD | H4 | 10Y | 51 | +2.3 | +0.045 ±0.287 | 1.099 | 5.3 | n<100 ! |
| keltner_d1_trend@v4 | -vol_calm | USDJPY | H4 | 5Y | 26 | +6.1 | +0.233 ±0.705 | 1.536 | 3.6 | n<100 |
| keltner_d1_trend@v4 | -vol_calm | USDJPY | H4 | 10Y | 47 | +3.5 | +0.075 ±0.425 | 1.164 | 6.9 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | BTCUSD | H4 | 5Y | 18 | +6.8 | +0.375 ±0.807 | 1.917 | 3.0 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | BTCUSD | H4 | 10Y | 33 | +14.5 | +0.440 ±0.563 | 2.029 | 3.6 | n<100 ! |
| keltner_d1_trend@v4 | +vol_expanding | XAUUSD | H4 | 5Y | 19 | +6.2 | +0.327 ±0.544 | 1.971 | 3.1 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | XAUUSD | H4 | 10Y | 30 | +4.9 | +0.163 ±0.393 | 1.428 | 3.6 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | NAS100 | H4 | 5Y | 8 | -2.7 | -0.334 ±0.321 | 0.252 | 2.7 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | NAS100 | H4 | 10Y | 17 | -6.4 | -0.379 ±0.210 | 0.196 | 6.7 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | GER40 | H4 | 5Y | 8 | -0.3 | -0.033 ±0.418 | 0.886 | 2.1 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | GER40 | H4 | 10Y | 19 | +0.5 | +0.027 ±0.243 | 1.108 | 2.4 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | US500 | H4 | 5Y | 10 | -1.6 | -0.157 ±0.635 | 0.689 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | US500 | H4 | 10Y | 20 | -4.4 | -0.221 ±0.373 | 0.553 | 7.8 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | XAGUSD | H4 | 5Y | 11 | +11.4 | +1.038 ±1.469 | 3.933 | 2.2 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | XAGUSD | H4 | 10Y | 31 | +2.9 | +0.094 ±0.594 | 1.184 | 8.9 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | ETHUSD | H4 | 5Y | 19 | +0.1 | +0.006 ±0.337 | 1.015 | 2.8 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | ETHUSD | H4 | 10Y | 35 | +4.7 | +0.135 ±0.321 | 1.35 | 2.9 | n<100 ! |
| keltner_d1_trend@v4 | +vol_expanding | USDJPY | H4 | 5Y | 15 | +1.3 | +0.090 ±0.503 | 1.22 | 2.6 | n<100 |
| keltner_d1_trend@v4 | +vol_expanding | USDJPY | H4 | 10Y | 26 | +4.2 | +0.160 ±0.405 | 1.393 | 3.2 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | BTCUSD | H4 | 5Y | 22 | +0.3 | +0.014 ±0.518 | 1.03 | 4.5 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | BTCUSD | H4 | 10Y | 36 | +9.9 | +0.275 ±0.452 | 1.68 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | -vol_expanding | XAUUSD | H4 | 5Y | 28 | -0.9 | -0.031 ±0.496 | 0.941 | 8.1 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | XAUUSD | H4 | 10Y | 44 | +1.1 | +0.024 ±0.364 | 1.05 | 8.9 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | NAS100 | H4 | 5Y | 25 | +1.8 | +0.072 ±0.336 | 1.207 | 2.2 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | NAS100 | H4 | 10Y | 46 | -6.2 | -0.136 ±0.219 | 0.684 | 9.2 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | GER40 | H4 | 5Y | 18 | +1.3 | +0.072 ±0.483 | 1.172 | 3.8 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | GER40 | H4 | 10Y | 40 | -6.2 | -0.156 ±0.254 | 0.66 | 10.6 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | US500 | H4 | 5Y | 19 | -0.1 | -0.006 ±0.401 | 0.985 | 3.4 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | US500 | H4 | 10Y | 47 | -8.6 | -0.183 ±0.285 | 0.627 | 14.8 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | XAGUSD | H4 | 5Y | 21 | +7.5 | +0.359 ±0.667 | 1.934 | 4.7 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | XAGUSD | H4 | 10Y | 43 | +6.9 | +0.161 ±0.402 | 1.383 | 5.9 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | ETHUSD | H4 | 5Y | 22 | -0.3 | -0.013 ±0.490 | 0.971 | 5.4 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | ETHUSD | H4 | 10Y | 39 | -5.0 | -0.128 ±0.335 | 0.756 | 10.0 | n<100 ! |
| keltner_d1_trend@v4 | -vol_expanding | USDJPY | H4 | 5Y | 27 | +7.7 | +0.285 ±0.680 | 1.719 | 3.8 | n<100 |
| keltner_d1_trend@v4 | -vol_expanding | USDJPY | H4 | 10Y | 42 | +0.6 | +0.015 ±0.447 | 1.034 | 8.7 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | BTCUSD | H4 | 5Y | 16 | +12.3 | +0.768 ±1.013 | 2.995 | 2.3 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | BTCUSD | H4 | 10Y | 33 | +17.5 | +0.530 ±0.607 | 2.3 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | +d1_uptrend | XAUUSD | H4 | 5Y | 27 | +4.4 | +0.163 ±0.551 | 1.323 | 5.5 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | XAUUSD | H4 | 10Y | 41 | +6.4 | +0.157 ±0.413 | 1.318 | 5.5 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | NAS100 | H4 | 5Y | 20 | +2.5 | +0.123 ±0.392 | 1.38 | 1.9 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | NAS100 | H4 | 10Y | 44 | -5.6 | -0.128 ±0.220 | 0.686 | 9.2 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | GER40 | H4 | 5Y | 17 | -0.4 | -0.025 ±0.494 | 0.946 | 4.3 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | GER40 | H4 | 10Y | 37 | -6.7 | -0.181 ±0.267 | 0.628 | 10.6 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | US500 | H4 | 5Y | 14 | +3.4 | +0.242 ±0.520 | 1.799 | 2.2 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | US500 | H4 | 10Y | 42 | -5.4 | -0.128 ±0.318 | 0.733 | 12.3 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | XAGUSD | H4 | 5Y | 17 | +11.5 | +0.678 ±1.004 | 3.005 | 2.5 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | XAGUSD | H4 | 10Y | 31 | +11.9 | +0.384 ±0.640 | 1.908 | 4.4 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | ETHUSD | H4 | 5Y | 17 | +0.6 | +0.038 ±0.604 | 1.08 | 3.2 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | ETHUSD | H4 | 10Y | 36 | +3.2 | +0.090 ±0.396 | 1.187 | 4.6 | n<100 ! |
| keltner_d1_trend@v4 | +d1_uptrend | USDJPY | H4 | 5Y | 26 | +7.2 | +0.279 ±0.715 | 1.634 | 3.7 | n<100 |
| keltner_d1_trend@v4 | +d1_uptrend | USDJPY | H4 | 10Y | 36 | +9.1 | +0.254 ±0.528 | 1.653 | 3.7 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | BTCUSD | H4 | 5Y | 9 | +0.5 | +0.051 ±0.664 | 1.12 | 2.6 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | BTCUSD | H4 | 10Y | 14 | +7.8 | +0.555 ±0.697 | 2.993 | 2.4 | n<100 ! |
| keltner_d1_trend@v4 | -d1_uptrend | XAUUSD | H4 | 5Y | 10 | -0.3 | -0.033 ±0.433 | 0.9 | 3.3 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | XAUUSD | H4 | 10Y | 14 | -0.5 | -0.036 ±0.322 | 0.879 | 3.3 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | NAS100 | H4 | 5Y | 5 | +0.2 | +0.050 ±0.592 | 1.159 | 0.9 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | NAS100 | H4 | 10Y | 7 | -0.9 | -0.130 ±0.457 | 0.665 | 1.2 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | GER40 | H4 | 5Y | 5 | +1.9 | +0.390 ±0.754 | 3.428 | 0.8 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | GER40 | H4 | 10Y | 13 | +0.3 | +0.025 ±0.347 | 1.095 | 1.7 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | US500 | H4 | 5Y | 6 | -1.8 | -0.305 ±0.356 | 0.243 | 2.2 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | US500 | H4 | 10Y | 7 | -1.6 | -0.230 ±0.325 | 0.333 | 2.2 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | XAGUSD | H4 | 5Y | 5 | -0.3 | -0.056 ±0.621 | 0.855 | 2.0 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | XAGUSD | H4 | 10Y | 22 | -4.6 | -0.208 ±0.326 | 0.55 | 5.5 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | ETHUSD | H4 | 5Y | 15 | -2.8 | -0.185 ±0.379 | 0.596 | 3.1 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | ETHUSD | H4 | 10Y | 23 | -5.1 | -0.221 ±0.336 | 0.579 | 5.5 | n<100 ! |
| keltner_d1_trend@v4 | -d1_uptrend | USDJPY | H4 | 5Y | 6 | -2.0 | -0.338 ±0.418 | 0.277 | 2.8 | n<100 |
| keltner_d1_trend@v4 | -d1_uptrend | USDJPY | H4 | 10Y | 19 | -6.7 | -0.351 ±0.372 | 0.396 | 9.9 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | BTCUSD | H4 | 5Y | 25 | +12.7 | +0.509 ±0.691 | 2.279 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | BTCUSD | H4 | 10Y | 45 | +25.4 | +0.565 ±0.490 | 2.509 | 4.4 | n<100 ! |
| keltner_d1_trend@v4 | +d1_mom12_with | XAUUSD | H4 | 5Y | 34 | +2.9 | +0.086 ±0.440 | 1.184 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | XAUUSD | H4 | 10Y | 51 | +5.2 | +0.102 ±0.334 | 1.228 | 5.5 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | NAS100 | H4 | 5Y | 25 | +2.7 | +0.108 ±0.330 | 1.337 | 1.9 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | NAS100 | H4 | 10Y | 51 | -6.5 | -0.128 ±0.198 | 0.684 | 10.4 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | GER40 | H4 | 5Y | 21 | -0.0 | -0.001 ±0.418 | 0.999 | 5.1 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | GER40 | H4 | 10Y | 48 | -7.3 | -0.152 ±0.218 | 0.649 | 11.6 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | US500 | H4 | 5Y | 20 | +1.6 | +0.078 ±0.385 | 1.234 | 2.5 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | US500 | H4 | 10Y | 49 | -7.0 | -0.142 ±0.276 | 0.69 | 13.9 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | XAGUSD | H4 | 5Y | 21 | +11.8 | +0.564 ±0.822 | 2.666 | 3.6 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | XAGUSD | H4 | 10Y | 50 | +8.5 | +0.170 ±0.423 | 1.386 | 6.7 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | ETHUSD | H4 | 5Y | 29 | -1.5 | -0.050 ±0.392 | 0.892 | 5.3 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | ETHUSD | H4 | 10Y | 54 | -0.7 | -0.012 ±0.296 | 0.976 | 6.8 | n<100 ! |
| keltner_d1_trend@v4 | +d1_mom12_with | USDJPY | H4 | 5Y | 31 | +6.2 | +0.201 ±0.603 | 1.47 | 4.6 | n<100 |
| keltner_d1_trend@v4 | +d1_mom12_with | USDJPY | H4 | 10Y | 52 | +3.8 | +0.073 ±0.391 | 1.165 | 6.9 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | BTCUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | BTCUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_d1_trend@v4 | -d1_mom12_with | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | GER40 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | US500 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | US500 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | XAGUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | XAGUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | ETHUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | ETHUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_d1_trend@v4 | -d1_mom12_with | USDJPY | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v4 | -d1_mom12_with | USDJPY | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |

Data warnings:
- keltner_d1_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
