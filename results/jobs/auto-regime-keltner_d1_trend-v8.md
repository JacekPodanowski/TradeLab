# JOB auto-regime-keltner_d1_trend-v8 | filter | keltner_d1_trend@v8 | 2026-11-02 09:45 UTC | 144 runs in 1011s
Q: Does keltner_d1_trend@v8 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | 5Y | 338 | +216.6 | +0.641 ±0.357 | +2.75 | screen ✓ |
| keltner_d1_trend@v8 | base | 10Y | 651 | +214.2 | +0.329 ±0.223 | +2.29 | screen ✓ |
| keltner_d1_trend@v8 | +vol_calm | 5Y | 148 | +53.1 | +0.359 ±0.382 | +1.40 | screen ✓ |
| keltner_d1_trend@v8 | +vol_calm | 10Y | 300 | +44.1 | +0.147 ±0.253 | +0.91 | screen ✓ |
| keltner_d1_trend@v8 | -vol_calm | 5Y | 282 | +200.6 | +0.711 ±0.403 | +2.77 | screen ✓ |
| keltner_d1_trend@v8 | -vol_calm | 10Y | 543 | +193.2 | +0.356 ±0.253 | +2.22 | screen ✓ |
| keltner_d1_trend@v8 | +vol_expanding | 5Y | 133 | +87.8 | +0.660 ±0.477 | +2.21 | screen ✓ |
| keltner_d1_trend@v8 | +vol_expanding | 10Y | 271 | +89.1 | +0.329 ±0.306 | +1.71 | screen ✓ |
| keltner_d1_trend@v8 | -vol_expanding | 5Y | 303 | +171.6 | +0.566 ±0.370 | +2.40 | screen ✓ |
| keltner_d1_trend@v8 | -vol_expanding | 10Y | 561 | +128.4 | +0.229 ±0.230 | +1.58 | screen ✓ |
| keltner_d1_trend@v8 | +d1_uptrend | 5Y | 270 | +185.0 | +0.685 ±0.422 | +2.52 | screen ✓ |
| keltner_d1_trend@v8 | +d1_uptrend | 10Y | 516 | +174.5 | +0.338 ±0.258 | +2.06 | screen ✓ |
| keltner_d1_trend@v8 | -d1_uptrend | 5Y | 79 | +20.2 | +0.255 ±0.509 | +0.72 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | 10Y | 127 | -7.5 | -0.059 ±0.345 | -0.25 |  |
| keltner_d1_trend@v8 | +d1_mom12_with | 5Y | 266 | +180.6 | +0.679 ±0.427 | +2.49 | screen ✓ |
| keltner_d1_trend@v8 | +d1_mom12_with | 10Y | 470 | +194.1 | +0.413 ±0.276 | +2.34 | screen ✓ |
| keltner_d1_trend@v8 | -d1_mom12_with | 5Y | 79 | +20.6 | +0.261 ±0.511 | +0.76 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | 10Y | 147 | +5.6 | +0.038 ±0.357 | +0.16 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 5Y | 45 | +53.2 | +1.181 ±1.187 | 2.715 | 9.1 | n<100 |
| keltner_d1_trend@v8 | base | BTCUSD | H4 | 10Y | 74 | +92.4 | +1.249 ±0.920 | 2.748 | 9.1 | n<100 ! |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 5Y | 44 | +33.1 | +0.752 ±0.967 | 2.035 | 8.6 | n<100 |
| keltner_d1_trend@v8 | base | XAUUSD | H4 | 10Y | 81 | +41.5 | +0.512 ±0.630 | 1.691 | 11.7 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 5Y | 40 | +18.4 | +0.461 ±0.686 | 1.738 | 6.0 | n<100 |
| keltner_d1_trend@v8 | base | NAS100 | H4 | 10Y | 90 | -3.9 | -0.043 ±0.355 | 0.941 | 25.9 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 5Y | 37 | +5.5 | +0.148 ±0.668 | 1.204 | 7.3 | n<100 |
| keltner_d1_trend@v8 | base | GER40 | H4 | 10Y | 80 | -10.5 | -0.132 ±0.367 | 0.831 | 25.3 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 5Y | 35 | +14.1 | +0.404 ±0.662 | 1.668 | 7.2 | n<100 |
| keltner_d1_trend@v8 | base | US500 | H4 | 10Y | 82 | -4.3 | -0.053 ±0.394 | 0.929 | 26.4 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 5Y | 44 | +30.8 | +0.700 ±1.504 | 1.874 | 20.9 | n<100 |
| keltner_d1_trend@v8 | base | XAGUSD | H4 | 10Y | 85 | +26.5 | +0.311 ±0.857 | 1.372 | 30.9 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 5Y | 48 | +28.5 | +0.594 ±0.803 | 1.78 | 8.4 | n<100 |
| keltner_d1_trend@v8 | base | ETHUSD | H4 | 10Y | 82 | +35.1 | +0.428 ±0.579 | 1.496 | 18.7 | n<100 ! |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 5Y | 45 | +32.9 | +0.732 ±1.083 | 2.168 | 7.5 | n<100 |
| keltner_d1_trend@v8 | base | USDJPY | H4 | 10Y | 77 | +37.6 | +0.488 ±0.737 | 1.731 | 17.0 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | BTCUSD | H4 | 5Y | 16 | +22.7 | +1.421 ±2.054 | 2.936 | 4.1 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | BTCUSD | H4 | 10Y | 31 | +41.7 | +1.345 ±1.333 | 3.072 | 5.2 | n<100 ! |
| keltner_d1_trend@v8 | +vol_calm | XAUUSD | H4 | 5Y | 16 | -9.0 | -0.561 ±0.567 | 0.36 | 10.9 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | XAUUSD | H4 | 10Y | 31 | -5.3 | -0.171 ±0.620 | 0.795 | 11.9 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | NAS100 | H4 | 5Y | 21 | +22.4 | +1.068 ±1.147 | 3.145 | 3.5 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | NAS100 | H4 | 10Y | 49 | +12.3 | +0.250 ±0.562 | 1.386 | 12.3 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | GER40 | H4 | 5Y | 25 | -14.9 | -0.597 ±0.369 | 0.299 | 14.9 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | GER40 | H4 | 10Y | 46 | -18.8 | -0.408 ±0.303 | 0.467 | 21.5 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | US500 | H4 | 5Y | 24 | +5.0 | +0.209 ±0.584 | 1.391 | 3.9 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | US500 | H4 | 10Y | 61 | -5.8 | -0.095 ±0.485 | 0.871 | 22.3 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | XAGUSD | H4 | 5Y | 5 | +2.4 | +0.474 ±1.639 | 1.72 | 2.2 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | XAGUSD | H4 | 10Y | 17 | +7.7 | +0.451 ±1.459 | 1.556 | 8.4 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | ETHUSD | H4 | 5Y | 15 | +20.7 | +1.379 ±1.847 | 3.008 | 6.2 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | ETHUSD | H4 | 10Y | 23 | +16.3 | +0.707 ±1.271 | 1.882 | 8.1 | n<100 ! |
| keltner_d1_trend@v8 | +vol_calm | USDJPY | H4 | 5Y | 26 | +3.8 | +0.145 ±0.639 | 1.243 | 8.4 | n<100 |
| keltner_d1_trend@v8 | +vol_calm | USDJPY | H4 | 10Y | 42 | -3.9 | -0.092 ±0.434 | 0.858 | 8.4 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | BTCUSD | H4 | 5Y | 37 | +51.8 | +1.400 ±1.301 | 3.239 | 5.4 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | BTCUSD | H4 | 10Y | 65 | +71.0 | +1.092 ±0.972 | 2.413 | 13.7 | n<100 ! |
| keltner_d1_trend@v8 | -vol_calm | XAUUSD | H4 | 5Y | 40 | +36.0 | +0.901 ±1.055 | 2.277 | 7.5 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | XAUUSD | H4 | 10Y | 74 | +39.4 | +0.532 ±0.677 | 1.729 | 10.9 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | NAS100 | H4 | 5Y | 29 | +16.1 | +0.557 ±0.713 | 2.027 | 3.8 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | NAS100 | H4 | 10Y | 64 | -0.6 | -0.009 ±0.399 | 0.988 | 19.6 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | GER40 | H4 | 5Y | 24 | +14.4 | +0.600 ±0.977 | 1.911 | 4.6 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | GER40 | H4 | 10Y | 60 | +4.5 | +0.074 ±0.478 | 1.098 | 15.5 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | US500 | H4 | 5Y | 26 | +11.7 | +0.452 ±0.861 | 1.668 | 7.8 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | US500 | H4 | 10Y | 58 | +1.9 | +0.033 ±0.535 | 1.041 | 19.4 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | XAGUSD | H4 | 5Y | 43 | +31.7 | +0.738 ±1.538 | 1.928 | 21.0 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | XAGUSD | H4 | 10Y | 80 | +28.0 | +0.350 ±0.902 | 1.427 | 30.6 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | ETHUSD | H4 | 5Y | 44 | +5.6 | +0.126 ±0.659 | 1.161 | 18.1 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | ETHUSD | H4 | 10Y | 75 | +11.6 | +0.155 ±0.529 | 1.176 | 18.1 | n<100 ! |
| keltner_d1_trend@v8 | -vol_calm | USDJPY | H4 | 5Y | 39 | +33.2 | +0.850 ±1.242 | 2.266 | 6.1 | n<100 |
| keltner_d1_trend@v8 | -vol_calm | USDJPY | H4 | 10Y | 67 | +37.5 | +0.559 ±0.838 | 1.804 | 15.0 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | BTCUSD | H4 | 5Y | 26 | +23.8 | +0.917 ±1.639 | 2.182 | 6.4 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | BTCUSD | H4 | 10Y | 48 | +14.4 | +0.300 ±1.047 | 1.318 | 17.9 | n<100 ! |
| keltner_d1_trend@v8 | +vol_expanding | XAUUSD | H4 | 5Y | 14 | +29.2 | +2.084 ±1.733 | 5.924 | 2.3 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | XAUUSD | H4 | 10Y | 36 | +24.9 | +0.691 ±0.823 | 2.088 | 8.4 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | NAS100 | H4 | 5Y | 13 | +11.0 | +0.850 ±1.325 | 2.347 | 3.3 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | NAS100 | H4 | 10Y | 30 | +3.3 | +0.109 ±0.635 | 1.159 | 11.1 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | GER40 | H4 | 5Y | 7 | +6.3 | +0.897 ±1.782 | 2.204 | 2.7 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | GER40 | H4 | 10Y | 21 | +1.2 | +0.059 ±0.756 | 1.072 | 8.4 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | US500 | H4 | 5Y | 9 | +9.5 | +1.061 ±1.801 | 2.697 | 4.4 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | US500 | H4 | 10Y | 19 | +8.1 | +0.429 ±1.024 | 1.584 | 8.1 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | XAGUSD | H4 | 5Y | 24 | +2.2 | +0.092 ±0.888 | 1.112 | 11.9 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | XAGUSD | H4 | 10Y | 48 | -6.6 | -0.138 ±0.566 | 0.837 | 22.3 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | ETHUSD | H4 | 5Y | 23 | -0.2 | -0.007 ±0.846 | 0.99 | 7.7 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | ETHUSD | H4 | 10Y | 46 | +19.6 | +0.426 ±0.675 | 1.596 | 8.3 | n<100 ! |
| keltner_d1_trend@v8 | +vol_expanding | USDJPY | H4 | 5Y | 17 | +5.9 | +0.344 ±0.682 | 1.667 | 3.0 | n<100 |
| keltner_d1_trend@v8 | +vol_expanding | USDJPY | H4 | 10Y | 23 | +24.2 | +1.052 ±1.268 | 2.919 | 3.0 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | BTCUSD | H4 | 5Y | 39 | +34.2 | +0.876 ±1.102 | 2.322 | 8.1 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | BTCUSD | H4 | 10Y | 60 | +68.0 | +1.133 ±0.917 | 2.767 | 8.1 | n<100 ! |
| keltner_d1_trend@v8 | -vol_expanding | XAUUSD | H4 | 5Y | 39 | +16.3 | +0.418 ±0.963 | 1.539 | 10.1 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | XAUUSD | H4 | 10Y | 66 | +30.6 | +0.463 ±0.701 | 1.616 | 11.4 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | NAS100 | H4 | 5Y | 41 | +11.9 | +0.291 ±0.662 | 1.43 | 8.0 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | NAS100 | H4 | 10Y | 85 | -10.7 | -0.126 ±0.366 | 0.838 | 26.9 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | GER40 | H4 | 5Y | 35 | +8.1 | +0.232 ±0.696 | 1.337 | 7.3 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | GER40 | H4 | 10Y | 74 | -5.6 | -0.076 ±0.387 | 0.899 | 25.1 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | US500 | H4 | 5Y | 32 | +9.1 | +0.283 ±0.586 | 1.486 | 8.1 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | US500 | H4 | 10Y | 77 | -9.2 | -0.119 ±0.376 | 0.84 | 29.2 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | XAGUSD | H4 | 5Y | 37 | +36.1 | +0.977 ±1.773 | 2.242 | 15.6 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | XAGUSD | H4 | 10Y | 66 | +34.8 | +0.527 ±1.069 | 1.651 | 22.8 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | ETHUSD | H4 | 5Y | 37 | +22.4 | +0.607 ±0.920 | 1.827 | 8.3 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | ETHUSD | H4 | 10Y | 57 | +6.4 | +0.113 ±0.652 | 1.123 | 20.7 | n<100 ! |
| keltner_d1_trend@v8 | -vol_expanding | USDJPY | H4 | 5Y | 43 | +33.5 | +0.779 ±1.132 | 2.229 | 7.7 | n<100 |
| keltner_d1_trend@v8 | -vol_expanding | USDJPY | H4 | 10Y | 76 | +14.2 | +0.186 ±0.660 | 1.268 | 23.2 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | BTCUSD | H4 | 5Y | 30 | +46.9 | +1.562 ±1.616 | 3.353 | 4.2 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | BTCUSD | H4 | 10Y | 51 | +72.0 | +1.411 ±1.168 | 2.964 | 9.1 | n<100 ! |
| keltner_d1_trend@v8 | +d1_uptrend | XAUUSD | H4 | 5Y | 42 | +24.1 | +0.573 ±0.990 | 1.743 | 8.6 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | XAUUSD | H4 | 10Y | 66 | +41.1 | +0.622 ±0.750 | 1.816 | 11.6 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | NAS100 | H4 | 5Y | 33 | +23.8 | +0.721 ±0.808 | 2.274 | 4.0 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | NAS100 | H4 | 10Y | 74 | +5.2 | +0.071 ±0.416 | 1.101 | 19.8 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | GER40 | H4 | 5Y | 35 | -4.3 | -0.122 ±0.628 | 0.842 | 11.1 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | GER40 | H4 | 10Y | 68 | -18.5 | -0.272 ±0.380 | 0.663 | 25.3 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | US500 | H4 | 5Y | 27 | +15.3 | +0.566 ±0.828 | 1.931 | 6.0 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | US500 | H4 | 10Y | 71 | +2.1 | +0.030 ±0.448 | 1.04 | 26.0 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | XAGUSD | H4 | 5Y | 35 | +40.4 | +1.153 ±1.876 | 2.571 | 11.4 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | XAGUSD | H4 | 10Y | 67 | +31.9 | +0.476 ±1.068 | 1.568 | 21.2 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | ETHUSD | H4 | 5Y | 27 | +9.3 | +0.346 ±1.014 | 1.468 | 8.3 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | ETHUSD | H4 | 10Y | 56 | +18.9 | +0.337 ±0.688 | 1.398 | 13.4 | n<100 ! |
| keltner_d1_trend@v8 | +d1_uptrend | USDJPY | H4 | 5Y | 41 | +29.6 | +0.722 ±1.174 | 2.132 | 6.4 | n<100 |
| keltner_d1_trend@v8 | +d1_uptrend | USDJPY | H4 | 10Y | 63 | +21.8 | +0.347 ±0.799 | 1.511 | 15.1 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | BTCUSD | H4 | 5Y | 17 | +3.8 | +0.226 ±1.348 | 1.284 | 9.1 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | BTCUSD | H4 | 10Y | 25 | -0.7 | -0.029 ±0.962 | 0.966 | 10.1 | n<100 ! |
| keltner_d1_trend@v8 | -d1_uptrend | XAUUSD | H4 | 5Y | 6 | +7.2 | +1.207 ±1.898 | 3.358 | 3.1 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | XAUUSD | H4 | 10Y | 12 | +4.8 | +0.402 ±1.070 | 1.616 | 3.3 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | NAS100 | H4 | 5Y | 8 | -4.6 | -0.578 ±0.535 | 0.267 | 5.0 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | NAS100 | H4 | 10Y | 11 | -6.9 | -0.627 ±0.402 | 0.196 | 7.2 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | GER40 | H4 | 5Y | 6 | +4.8 | +0.805 ±2.096 | 2.03 | 3.3 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | GER40 | H4 | 10Y | 12 | +1.3 | +0.107 ±1.115 | 1.13 | 6.8 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | US500 | H4 | 5Y | 3 | -0.4 | -0.143 ±1.124 | 0.737 | 1.6 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | US500 | H4 | 10Y | 6 | -1.8 | -0.302 ±0.681 | 0.518 | 1.8 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | XAGUSD | H4 | 5Y | 11 | -11.7 | -1.065 ±0.098 | 0.0 | 11.7 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | XAGUSD | H4 | 10Y | 18 | -13.4 | -0.746 ±0.339 | 0.16 | 13.4 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | ETHUSD | H4 | 5Y | 19 | +17.5 | +0.920 ±1.324 | 2.294 | 5.3 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | ETHUSD | H4 | 10Y | 25 | +8.7 | +0.348 ±1.108 | 1.351 | 10.2 | n<100 ! |
| keltner_d1_trend@v8 | -d1_uptrend | USDJPY | H4 | 5Y | 9 | +3.5 | +0.392 ±1.321 | 1.581 | 5.1 | n<100 |
| keltner_d1_trend@v8 | -d1_uptrend | USDJPY | H4 | 10Y | 18 | +0.6 | +0.034 ±0.760 | 1.047 | 7.3 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | BTCUSD | H4 | 5Y | 31 | +47.7 | +1.539 ±1.563 | 3.469 | 4.2 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | BTCUSD | H4 | 10Y | 50 | +69.8 | +1.397 ±1.161 | 3.166 | 8.3 | n<100 ! |
| keltner_d1_trend@v8 | +d1_mom12_with | XAUUSD | H4 | 5Y | 40 | +28.6 | +0.715 ±1.022 | 2.028 | 8.6 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | XAUUSD | H4 | 10Y | 60 | +35.8 | +0.596 ±0.758 | 1.801 | 8.8 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | NAS100 | H4 | 5Y | 33 | +20.1 | +0.609 ±0.818 | 1.964 | 5.1 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | NAS100 | H4 | 10Y | 71 | +6.9 | +0.097 ±0.428 | 1.141 | 14.4 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | GER40 | H4 | 5Y | 32 | +1.3 | +0.040 ±0.714 | 1.055 | 9.5 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | GER40 | H4 | 10Y | 58 | -9.9 | -0.171 ±0.452 | 0.785 | 22.8 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | US500 | H4 | 5Y | 21 | +20.2 | +0.962 ±1.023 | 2.759 | 3.7 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | US500 | H4 | 10Y | 66 | +6.2 | +0.093 ±0.480 | 1.126 | 21.4 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | XAGUSD | H4 | 5Y | 35 | +35.8 | +1.022 ±1.880 | 2.279 | 16.0 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | XAGUSD | H4 | 10Y | 51 | +48.2 | +0.946 ±1.387 | 2.209 | 20.8 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | ETHUSD | H4 | 5Y | 32 | -3.7 | -0.115 ±0.794 | 0.859 | 17.5 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | ETHUSD | H4 | 10Y | 57 | +13.9 | +0.243 ±0.647 | 1.298 | 17.5 | n<100 ! |
| keltner_d1_trend@v8 | +d1_mom12_with | USDJPY | H4 | 5Y | 42 | +30.7 | +0.731 ±1.152 | 2.156 | 8.6 | n<100 |
| keltner_d1_trend@v8 | +d1_mom12_with | USDJPY | H4 | 10Y | 57 | +23.3 | +0.409 ±0.858 | 1.649 | 11.1 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | BTCUSD | H4 | 5Y | 15 | +4.6 | +0.307 ±1.519 | 1.369 | 8.6 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | BTCUSD | H4 | 10Y | 21 | +9.1 | +0.433 ±1.292 | 1.499 | 9.6 | n<100 ! |
| keltner_d1_trend@v8 | -d1_mom12_with | XAUUSD | H4 | 5Y | 8 | +4.0 | +0.497 ±1.707 | 1.621 | 6.4 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | XAUUSD | H4 | 10Y | 16 | +16.7 | +1.044 ±1.563 | 2.461 | 6.4 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | NAS100 | H4 | 5Y | 7 | -1.7 | -0.236 ±0.650 | 0.603 | 3.8 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | NAS100 | H4 | 10Y | 8 | -2.8 | -0.345 ±0.591 | 0.476 | 4.9 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | GER40 | H4 | 5Y | 6 | +3.4 | +0.565 ±1.704 | 1.789 | 3.3 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | GER40 | H4 | 10Y | 17 | +0.4 | +0.025 ±0.684 | 1.038 | 6.5 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | US500 | H4 | 5Y | 7 | -3.9 | -0.556 ±0.518 | 0.236 | 5.1 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | US500 | H4 | 10Y | 10 | -6.1 | -0.611 ±0.383 | 0.164 | 6.1 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | XAGUSD | H4 | 5Y | 14 | -10.4 | -0.746 ±0.411 | 0.181 | 12.7 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | XAGUSD | H4 | 10Y | 27 | -23.2 | -0.857 ±0.233 | 0.096 | 25.4 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | ETHUSD | H4 | 5Y | 13 | +24.1 | +1.856 ±1.948 | 3.804 | 4.4 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | ETHUSD | H4 | 10Y | 23 | +12.0 | +0.524 ±1.275 | 1.492 | 12.9 | n<100 ! |
| keltner_d1_trend@v8 | -d1_mom12_with | USDJPY | H4 | 5Y | 9 | +0.5 | +0.060 ±1.015 | 1.088 | 4.0 | n<100 |
| keltner_d1_trend@v8 | -d1_mom12_with | USDJPY | H4 | 10Y | 25 | -0.6 | -0.025 ±0.691 | 0.967 | 11.8 | n<100 |

Data warnings:
- keltner_d1_trend@v8|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|+vol_calm|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|+vol_calm|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|-vol_calm|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|-vol_calm|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|+vol_expanding|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|+vol_expanding|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|-vol_expanding|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|-vol_expanding|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|+d1_uptrend|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|+d1_uptrend|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|-d1_uptrend|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|-d1_uptrend|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|+d1_mom12_with|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|+d1_mom12_with|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|-d1_mom12_with|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|-d1_mom12_with|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
