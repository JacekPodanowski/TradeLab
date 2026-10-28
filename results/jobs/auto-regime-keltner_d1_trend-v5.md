# JOB auto-regime-keltner_d1_trend-v5 | filter | keltner_d1_trend@v5 | 2026-10-28 02:35 UTC | 144 runs in 1047s
Q: Does keltner_d1_trend@v5 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | 5Y | 170 | +58.7 | +0.345 ±0.288 | +1.90 | screen ✓ |
| keltner_d1_trend@v5 | base | 10Y | 299 | +56.7 | +0.190 ±0.186 | +1.62 | screen ✓ |
| keltner_d1_trend@v5 | +vol_calm | 5Y | 89 | -5.8 | -0.065 ±0.227 | -0.47 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | 10Y | 157 | -1.4 | -0.009 ±0.190 | -0.08 |  |
| keltner_d1_trend@v5 | -vol_calm | 5Y | 140 | +59.2 | +0.423 ±0.336 | +1.98 | screen ✓ |
| keltner_d1_trend@v5 | -vol_calm | 10Y | 248 | +51.0 | +0.206 ±0.214 | +1.53 | screen ✓ |
| keltner_d1_trend@v5 | +vol_expanding | 5Y | 67 | +23.0 | +0.344 ±0.346 | +1.66 | n<100 screen ✓ |
| keltner_d1_trend@v5 | +vol_expanding | 10Y | 130 | +12.4 | +0.096 ±0.216 | +0.75 |  |
| keltner_d1_trend@v5 | -vol_expanding | 5Y | 156 | +51.2 | +0.328 ±0.307 | +1.73 | screen ✓ |
| keltner_d1_trend@v5 | -vol_expanding | 10Y | 260 | +42.7 | +0.164 ±0.206 | +1.28 | screen ✓ |
| keltner_d1_trend@v5 | +d1_uptrend | 5Y | 165 | +56.8 | +0.344 ±0.295 | +1.84 | screen ✓ |
| keltner_d1_trend@v5 | +d1_uptrend | 10Y | 293 | +52.8 | +0.180 ±0.190 | +1.52 | screen ✓ |
| keltner_d1_trend@v5 | -d1_uptrend | 5Y | 9 | +0.3 | +0.037 | +0.10 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | 10Y | 14 | +0.1 | +0.010 | +0.04 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | 5Y | 170 | +58.7 | +0.345 ±0.288 | +1.90 | screen ✓ |
| keltner_d1_trend@v5 | +d1_mom12_with | 10Y | 299 | +56.7 | +0.190 ±0.186 | +1.62 | screen ✓ |
| keltner_d1_trend@v5 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 5Y | 25 | +13.8 | +0.554 ±0.796 | 2.136 | 2.7 | n<100 |
| keltner_d1_trend@v5 | base | BTCUSD | H4 | 10Y | 39 | +21.0 | +0.540 ±0.615 | 2.144 | 4.5 | n<100 ! |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 5Y | 29 | +3.7 | +0.127 ±0.527 | 1.245 | 5.6 | n<100 |
| keltner_d1_trend@v5 | base | XAUUSD | H4 | 10Y | 42 | +5.6 | +0.134 ±0.419 | 1.258 | 8.8 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 5Y | 25 | +2.5 | +0.100 ±0.363 | 1.26 | 4.3 | n<100 |
| keltner_d1_trend@v5 | base | NAS100 | H4 | 10Y | 55 | -3.7 | -0.067 ±0.216 | 0.842 | 7.5 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 5Y | 26 | -4.1 | -0.157 ±0.354 | 0.669 | 6.6 | n<100 |
| keltner_d1_trend@v5 | base | GER40 | H4 | 10Y | 39 | -7.7 | -0.197 ±0.276 | 0.612 | 10.2 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 5Y | 17 | +4.5 | +0.264 ±0.576 | 1.691 | 3.2 | n<100 |
| keltner_d1_trend@v5 | base | US500 | H4 | 10Y | 48 | -1.6 | -0.034 ±0.323 | 0.93 | 9.9 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 5Y | 14 | +23.5 | +1.682 ±2.335 | 6.551 | 2.5 | n<100 |
| keltner_d1_trend@v5 | base | XAGUSD | H4 | 10Y | 23 | +18.7 | +0.813 ±1.457 | 2.843 | 7.5 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 5Y | 14 | +0.2 | +0.013 ±0.725 | 1.024 | 4.4 | n<100 |
| keltner_d1_trend@v5 | base | ETHUSD | H4 | 10Y | 30 | +9.3 | +0.310 ±0.538 | 1.584 | 4.4 | n<100 ! |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 5Y | 20 | +14.6 | +0.729 ±0.923 | 3.248 | 2.9 | n<100 |
| keltner_d1_trend@v5 | base | USDJPY | H4 | 10Y | 23 | +15.0 | +0.654 ±0.804 | 3.296 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | BTCUSD | H4 | 5Y | 9 | +4.5 | +0.497 ±1.354 | 1.865 | 2.6 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | BTCUSD | H4 | 10Y | 15 | +10.9 | +0.726 ±1.060 | 2.645 | 2.6 | n<100 ! |
| keltner_d1_trend@v5 | +vol_calm | XAUUSD | H4 | 5Y | 15 | -7.1 | -0.471 ±0.358 | 0.269 | 7.2 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | XAUUSD | H4 | 10Y | 21 | -1.7 | -0.082 ±0.459 | 0.847 | 7.2 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | NAS100 | H4 | 5Y | 15 | +2.0 | +0.135 ±0.483 | 1.376 | 2.2 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | NAS100 | H4 | 10Y | 32 | -4.1 | -0.129 ±0.271 | 0.699 | 6.5 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | GER40 | H4 | 5Y | 17 | -8.7 | -0.510 ±0.222 | 0.139 | 8.7 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | GER40 | H4 | 10Y | 22 | -7.7 | -0.350 ±0.291 | 0.386 | 9.5 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | US500 | H4 | 5Y | 11 | -0.6 | -0.055 ±0.587 | 0.871 | 2.8 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | US500 | H4 | 10Y | 37 | -4.2 | -0.113 ±0.428 | 0.788 | 10.7 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | XAGUSD | H4 | 5Y | 4 | -0.9 | -0.236 ±0.738 | 0.532 | 1.1 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | XAGUSD | H4 | 10Y | 7 | -3.4 | -0.482 ±0.452 | 0.242 | 3.4 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | ETHUSD | H4 | 5Y | 4 | +3.0 | +0.745 ±2.281 | 2.581 | 1.8 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | ETHUSD | H4 | 10Y | 8 | +7.6 | +0.946 ±1.303 | 3.519 | 1.8 | n<100 ! |
| keltner_d1_trend@v5 | +vol_calm | USDJPY | H4 | 5Y | 14 | +2.0 | +0.145 ±0.482 | 1.462 | 3.0 | n<100 |
| keltner_d1_trend@v5 | +vol_calm | USDJPY | H4 | 10Y | 15 | +1.2 | +0.080 ±0.462 | 1.228 | 3.0 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | BTCUSD | H4 | 5Y | 22 | +13.6 | +0.617 ±0.843 | 2.329 | 2.7 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | BTCUSD | H4 | 10Y | 35 | +17.1 | +0.490 ±0.624 | 2.015 | 5.0 | n<100 ! |
| keltner_d1_trend@v5 | -vol_calm | XAUUSD | H4 | 5Y | 25 | +6.3 | +0.253 ±0.597 | 1.533 | 4.2 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | XAUUSD | H4 | 10Y | 36 | +5.7 | +0.159 ±0.471 | 1.315 | 6.0 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | NAS100 | H4 | 5Y | 19 | +2.5 | +0.132 ±0.411 | 1.38 | 3.9 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | NAS100 | H4 | 10Y | 40 | -1.1 | -0.027 ±0.265 | 0.937 | 5.3 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | GER40 | H4 | 5Y | 17 | -1.1 | -0.065 ±0.516 | 0.864 | 3.6 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | GER40 | H4 | 10Y | 31 | -6.1 | -0.197 ±0.335 | 0.634 | 8.4 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | US500 | H4 | 5Y | 14 | +5.0 | +0.356 ±0.654 | 1.919 | 3.2 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | US500 | H4 | 10Y | 37 | -1.2 | -0.033 ±0.398 | 0.936 | 9.4 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | XAGUSD | H4 | 5Y | 13 | +24.1 | +1.853 ±2.503 | 7.616 | 2.5 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | XAGUSD | H4 | 10Y | 20 | +20.7 | +1.037 ±1.664 | 3.585 | 6.6 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | ETHUSD | H4 | 5Y | 14 | -5.9 | -0.425 ±0.398 | 0.344 | 6.6 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | ETHUSD | H4 | 10Y | 30 | +0.6 | +0.021 ±0.452 | 1.035 | 7.0 | n<100 ! |
| keltner_d1_trend@v5 | -vol_calm | USDJPY | H4 | 5Y | 16 | +14.7 | +0.920 ±1.149 | 3.379 | 3.6 | n<100 |
| keltner_d1_trend@v5 | -vol_calm | USDJPY | H4 | 10Y | 19 | +15.2 | +0.799 ±0.969 | 3.429 | 3.6 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | BTCUSD | H4 | 5Y | 18 | +4.6 | +0.253 ±0.932 | 1.436 | 3.5 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | BTCUSD | H4 | 10Y | 27 | -2.1 | -0.076 ±0.638 | 0.881 | 7.8 | n<100 ! |
| keltner_d1_trend@v5 | +vol_expanding | XAUUSD | H4 | 5Y | 9 | +5.2 | +0.582 ±0.781 | 3.184 | 2.1 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | XAUUSD | H4 | 10Y | 17 | +2.9 | +0.171 ±0.500 | 1.442 | 3.1 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | NAS100 | H4 | 5Y | 9 | +0.7 | +0.076 ±0.583 | 1.19 | 2.3 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | NAS100 | H4 | 10Y | 22 | -1.1 | -0.048 ±0.353 | 0.891 | 2.4 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | GER40 | H4 | 5Y | 5 | +1.5 | +0.309 ±1.151 | 1.677 | 1.4 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | GER40 | H4 | 10Y | 12 | +0.1 | +0.007 ±0.541 | 1.016 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | US500 | H4 | 5Y | 5 | +3.1 | +0.610 ±1.458 | 2.422 | 1.7 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | US500 | H4 | 10Y | 14 | +1.1 | +0.080 ±0.655 | 1.165 | 5.5 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | XAGUSD | H4 | 5Y | 7 | +5.6 | +0.794 ±1.258 | 4.56 | 1.6 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | XAGUSD | H4 | 10Y | 12 | +3.5 | +0.290 ±0.809 | 1.741 | 4.7 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | ETHUSD | H4 | 5Y | 7 | -1.5 | -0.219 ±0.688 | 0.611 | 2.5 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | ETHUSD | H4 | 10Y | 19 | +4.0 | +0.211 ±0.621 | 1.408 | 2.5 | n<100 ! |
| keltner_d1_trend@v5 | +vol_expanding | USDJPY | H4 | 5Y | 7 | +3.9 | +0.562 ±0.745 | 2.95 | 1.0 | n<100 |
| keltner_d1_trend@v5 | +vol_expanding | USDJPY | H4 | 10Y | 7 | +3.9 | +0.562 ±0.745 | 2.95 | 1.0 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | BTCUSD | H4 | 5Y | 21 | +14.1 | +0.671 ±0.890 | 2.65 | 2.4 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | BTCUSD | H4 | 10Y | 30 | +25.2 | +0.841 ±0.743 | 3.333 | 2.4 | n<100 ! |
| keltner_d1_trend@v5 | -vol_expanding | XAUUSD | H4 | 5Y | 26 | +1.3 | +0.051 ±0.577 | 1.089 | 7.0 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | XAUUSD | H4 | 10Y | 36 | +3.3 | +0.093 ±0.473 | 1.168 | 8.2 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | NAS100 | H4 | 5Y | 25 | +0.5 | +0.019 ±0.347 | 1.046 | 5.2 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | NAS100 | H4 | 10Y | 50 | -8.7 | -0.173 ±0.212 | 0.628 | 9.5 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | GER40 | H4 | 5Y | 25 | -3.9 | -0.155 ±0.372 | 0.681 | 6.3 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | GER40 | H4 | 10Y | 38 | -9.9 | -0.261 ±0.290 | 0.545 | 12.3 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | US500 | H4 | 5Y | 14 | +3.4 | +0.239 ±0.529 | 1.767 | 2.8 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | US500 | H4 | 10Y | 43 | -2.8 | -0.065 ±0.332 | 0.866 | 9.9 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | XAGUSD | H4 | 5Y | 14 | +22.8 | +1.629 ±2.345 | 5.577 | 3.2 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | XAGUSD | H4 | 10Y | 21 | +18.5 | +0.879 ±1.596 | 2.885 | 7.2 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | ETHUSD | H4 | 5Y | 11 | -1.5 | -0.134 ±0.863 | 0.791 | 5.0 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | ETHUSD | H4 | 10Y | 19 | +2.0 | +0.107 ±0.631 | 1.196 | 5.0 | n<100 ! |
| keltner_d1_trend@v5 | -vol_expanding | USDJPY | H4 | 5Y | 20 | +14.6 | +0.728 ±0.923 | 3.243 | 2.9 | n<100 |
| keltner_d1_trend@v5 | -vol_expanding | USDJPY | H4 | 10Y | 23 | +15.0 | +0.653 ±0.804 | 3.291 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | BTCUSD | H4 | 5Y | 25 | +11.0 | +0.439 ±0.804 | 1.801 | 2.7 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | BTCUSD | H4 | 10Y | 38 | +17.1 | +0.451 ±0.637 | 1.84 | 5.6 | n<100 ! |
| keltner_d1_trend@v5 | +d1_uptrend | XAUUSD | H4 | 5Y | 29 | +2.1 | +0.071 ±0.529 | 1.13 | 7.2 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | XAUUSD | H4 | 10Y | 42 | +4.0 | +0.096 ±0.421 | 1.177 | 10.4 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | NAS100 | H4 | 5Y | 25 | +2.5 | +0.100 ±0.363 | 1.26 | 4.3 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | NAS100 | H4 | 10Y | 55 | -3.7 | -0.067 ±0.216 | 0.842 | 7.5 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | GER40 | H4 | 5Y | 26 | -4.1 | -0.157 ±0.354 | 0.669 | 6.6 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | GER40 | H4 | 10Y | 39 | -7.7 | -0.197 ±0.276 | 0.612 | 10.2 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | US500 | H4 | 5Y | 17 | +4.5 | +0.264 ±0.576 | 1.691 | 3.2 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | US500 | H4 | 10Y | 48 | -1.6 | -0.034 ±0.323 | 0.93 | 9.9 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | XAGUSD | H4 | 5Y | 14 | +23.5 | +1.682 ±2.335 | 6.551 | 2.5 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | XAGUSD | H4 | 10Y | 23 | +18.4 | +0.800 ±1.459 | 2.765 | 7.5 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | ETHUSD | H4 | 5Y | 10 | +3.0 | +0.304 ±0.912 | 1.773 | 1.6 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | ETHUSD | H4 | 10Y | 26 | +12.2 | +0.467 ±0.590 | 2.008 | 3.0 | n<100 ! |
| keltner_d1_trend@v5 | +d1_uptrend | USDJPY | H4 | 5Y | 19 | +14.3 | +0.752 ±0.973 | 3.201 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +d1_uptrend | USDJPY | H4 | 10Y | 22 | +14.0 | +0.638 ±0.843 | 3.072 | 2.9 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | BTCUSD | H4 | 5Y | 2 | +1.2 | +0.611 ±1.199 | 11.341 | 0.1 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | BTCUSD | H4 | 10Y | 5 | +1.0 | +0.205 ±0.543 | 2.19 | 0.7 | n<100 ! |
| keltner_d1_trend@v5 | -d1_uptrend | XAUUSD | H4 | 5Y | 1 | +0.7 | +0.702 | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | XAUUSD | H4 | 10Y | 1 | +0.7 | +0.702 | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | GER40 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | US500 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | US500 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | XAGUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | XAGUSD | H4 | 10Y | 1 | -0.5 | -0.468 | 0.0 | 0.5 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | ETHUSD | H4 | 5Y | 5 | -1.9 | -0.378 ±0.972 | 0.511 | 2.8 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | ETHUSD | H4 | 10Y | 5 | -1.9 | -0.378 ±0.972 | 0.511 | 2.8 | n<100 ! |
| keltner_d1_trend@v5 | -d1_uptrend | USDJPY | H4 | 5Y | 1 | +0.3 | +0.300 | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_uptrend | USDJPY | H4 | 10Y | 2 | +0.8 | +0.383 ±0.136 | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | BTCUSD | H4 | 5Y | 25 | +13.8 | +0.554 ±0.796 | 2.136 | 2.7 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | BTCUSD | H4 | 10Y | 39 | +21.0 | +0.540 ±0.615 | 2.144 | 4.5 | n<100 ! |
| keltner_d1_trend@v5 | +d1_mom12_with | XAUUSD | H4 | 5Y | 29 | +3.7 | +0.127 ±0.527 | 1.245 | 5.6 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | XAUUSD | H4 | 10Y | 42 | +5.6 | +0.134 ±0.419 | 1.258 | 8.8 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | NAS100 | H4 | 5Y | 25 | +2.5 | +0.100 ±0.363 | 1.26 | 4.3 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | NAS100 | H4 | 10Y | 55 | -3.7 | -0.067 ±0.216 | 0.842 | 7.5 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | GER40 | H4 | 5Y | 26 | -4.1 | -0.157 ±0.354 | 0.669 | 6.6 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | GER40 | H4 | 10Y | 39 | -7.7 | -0.197 ±0.276 | 0.612 | 10.2 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | US500 | H4 | 5Y | 17 | +4.5 | +0.264 ±0.576 | 1.691 | 3.2 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | US500 | H4 | 10Y | 48 | -1.6 | -0.034 ±0.323 | 0.93 | 9.9 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | XAGUSD | H4 | 5Y | 14 | +23.5 | +1.682 ±2.335 | 6.551 | 2.5 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | XAGUSD | H4 | 10Y | 23 | +18.7 | +0.813 ±1.457 | 2.843 | 7.5 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | ETHUSD | H4 | 5Y | 14 | +0.2 | +0.013 ±0.725 | 1.024 | 4.4 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | ETHUSD | H4 | 10Y | 30 | +9.3 | +0.310 ±0.538 | 1.584 | 4.4 | n<100 ! |
| keltner_d1_trend@v5 | +d1_mom12_with | USDJPY | H4 | 5Y | 20 | +14.6 | +0.729 ±0.923 | 3.248 | 2.9 | n<100 |
| keltner_d1_trend@v5 | +d1_mom12_with | USDJPY | H4 | 10Y | 23 | +15.0 | +0.654 ±0.804 | 3.296 | 2.9 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | BTCUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | BTCUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_d1_trend@v5 | -d1_mom12_with | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | GER40 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | US500 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | US500 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | XAGUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | XAGUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | ETHUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | ETHUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| keltner_d1_trend@v5 | -d1_mom12_with | USDJPY | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v5 | -d1_mom12_with | USDJPY | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |

Data warnings:
- keltner_d1_trend@v5|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v5|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
