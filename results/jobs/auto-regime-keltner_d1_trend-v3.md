# JOB auto-regime-keltner_d1_trend-v3 | filter | keltner_d1_trend@v3 | 2026-10-16 13:12 UTC | 112 runs in 758s
Q: Does keltner_d1_trend@v3 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 | base | 5Y | 152 | +46.3 | +0.305 ±0.244 | +2.03 | screen ✓ |
| keltner_d1_trend@v3 | base | 10Y | 288 | +40.1 | +0.139 ±0.155 | +1.46 | screen ✓ |
| keltner_d1_trend@v3 | +vol_calm | 5Y | 64 | +4.9 | +0.077 | +0.45 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | 10Y | 135 | -18.3 | -0.135 ±0.161 | -1.31 |  |
| keltner_d1_trend@v3 | -vol_calm | 5Y | 129 | +45.7 | +0.354 ±0.274 | +2.11 | screen ✓ |
| keltner_d1_trend@v3 | -vol_calm | 10Y | 239 | +44.2 | +0.185 ±0.179 | +1.68 | screen ✓ |
| keltner_d1_trend@v3 | +vol_expanding | 5Y | 75 | +25.1 | +0.334 ±0.344 | +1.59 | n<100 screen ✓ |
| keltner_d1_trend@v3 | +vol_expanding | 10Y | 142 | +26.8 | +0.189 ±0.217 | +1.43 | screen ✓ |
| keltner_d1_trend@v3 | -vol_expanding | 5Y | 135 | +33.5 | +0.248 ±0.240 | +1.68 | screen ✓ |
| keltner_d1_trend@v3 | -vol_expanding | 10Y | 253 | +21.4 | +0.084 ±0.156 | +0.88 | screen ✓ |
| keltner_d1_trend@v3 | +d1_uptrend | 5Y | 148 | +45.8 | +0.309 ±0.249 | +2.03 | screen ✓ |
| keltner_d1_trend@v3 | +d1_uptrend | 10Y | 280 | +37.3 | +0.133 ±0.159 | +1.37 | screen ✓ |
| keltner_d1_trend@v3 | -d1_uptrend | 5Y | 12 | +1.5 | +0.127 | +0.39 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | 10Y | 22 | +1.8 | +0.081 ±0.338 | +0.40 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 5Y | 16 | +12.6 | +0.785 ±1.008 | 3.139 | 2.0 | n<100 |
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 10Y | 33 | +19.6 | +0.593 ±0.604 | 2.553 | 4.2 | n<100 ! |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 5Y | 26 | +7.0 | +0.269 ±0.564 | 1.593 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 10Y | 38 | +10.5 | +0.277 ±0.437 | 1.623 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 5Y | 20 | +2.5 | +0.123 ±0.392 | 1.38 | 1.9 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 10Y | 43 | -4.6 | -0.107 ±0.222 | 0.728 | 8.2 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 5Y | 16 | +1.1 | +0.068 ±0.534 | 1.156 | 3.3 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 10Y | 34 | -4.5 | -0.132 ±0.293 | 0.721 | 8.9 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 5Y | 14 | +3.4 | +0.242 ±0.520 | 1.799 | 2.2 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 10Y | 41 | -4.4 | -0.108 ±0.324 | 0.769 | 11.4 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 5Y | 16 | +11.6 | +0.727 ±1.065 | 3.065 | 2.5 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 10Y | 31 | +11.6 | +0.376 ±0.642 | 1.848 | 5.9 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 5Y | 17 | +1.4 | +0.084 ±0.619 | 1.177 | 2.8 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 10Y | 34 | +5.7 | +0.168 ±0.421 | 1.358 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 5Y | 27 | +6.8 | +0.250 ±0.689 | 1.568 | 4.0 | n<100 |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 10Y | 34 | +6.2 | +0.183 ±0.558 | 1.43 | 4.0 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | BTCUSD | H4 | 5Y | 5 | +5.6 | +1.113 ±1.961 | 4.134 | 1.2 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | BTCUSD | H4 | 10Y | 9 | +2.9 | +0.326 ±1.167 | 1.659 | 3.9 | n<100 ! |
| keltner_d1_trend@v3 | +vol_calm | XAUUSD | H4 | 5Y | 7 | -3.5 | -0.498 ±0.355 | 0.133 | 3.5 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | XAUUSD | H4 | 10Y | 12 | -0.1 | -0.005 ±0.503 | 0.989 | 3.5 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | NAS100 | H4 | 5Y | 15 | -1.4 | -0.092 ±0.331 | 0.747 | 3.1 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | NAS100 | H4 | 10Y | 32 | -10.1 | -0.316 ±0.206 | 0.353 | 11.2 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | GER40 | H4 | 5Y | 9 | +1.0 | +0.110 ±0.843 | 1.213 | 2.9 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | GER40 | H4 | 10Y | 20 | -0.7 | -0.034 ±0.430 | 0.928 | 4.7 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | US500 | H4 | 5Y | 12 | -1.5 | -0.121 ±0.383 | 0.684 | 3.3 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | US500 | H4 | 10Y | 35 | -11.9 | -0.340 ±0.200 | 0.327 | 11.9 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | XAGUSD | H4 | 5Y | 1 | -0.7 | -0.693 | 0.0 | 0.7 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | XAGUSD | H4 | 10Y | 4 | +2.7 | +0.672 ±2.002 | 2.651 | 0.9 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | ETHUSD | H4 | 5Y | 1 | +4.9 | +4.865 | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | ETHUSD | H4 | 10Y | 4 | +1.7 | +0.426 ±2.434 | 1.539 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | +vol_calm | USDJPY | H4 | 5Y | 14 | +0.5 | +0.037 ±0.394 | 1.11 | 2.1 | n<100 |
| keltner_d1_trend@v3 | +vol_calm | USDJPY | H4 | 10Y | 19 | -2.9 | -0.151 ±0.316 | 0.644 | 4.3 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | BTCUSD | H4 | 5Y | 14 | +11.1 | +0.790 ±1.028 | 3.309 | 1.3 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | BTCUSD | H4 | 10Y | 28 | +20.7 | +0.740 ±0.644 | 3.345 | 2.8 | n<100 ! |
| keltner_d1_trend@v3 | -vol_calm | XAUUSD | H4 | 5Y | 23 | +9.6 | +0.416 ±0.621 | 2.041 | 3.6 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | XAUUSD | H4 | 10Y | 33 | +8.6 | +0.260 ±0.480 | 1.605 | 4.0 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | NAS100 | H4 | 5Y | 16 | -1.4 | -0.089 ±0.500 | 0.826 | 4.9 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | NAS100 | H4 | 10Y | 35 | -9.2 | -0.264 ±0.266 | 0.499 | 9.9 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | GER40 | H4 | 5Y | 13 | +1.9 | +0.148 ±0.640 | 1.344 | 3.3 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | GER40 | H4 | 10Y | 27 | -1.0 | -0.037 ±0.355 | 0.917 | 6.2 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | US500 | H4 | 5Y | 8 | +6.0 | +0.751 ±0.742 | 6.897 | 1.0 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | US500 | H4 | 10Y | 23 | +2.2 | +0.097 ±0.550 | 1.207 | 7.5 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | XAGUSD | H4 | 5Y | 16 | +11.6 | +0.727 ±1.065 | 3.065 | 2.5 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | XAGUSD | H4 | 10Y | 30 | +12.3 | +0.412 ±0.663 | 1.942 | 5.9 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | ETHUSD | H4 | 5Y | 17 | +0.4 | +0.021 ±0.540 | 1.044 | 2.8 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | ETHUSD | H4 | 10Y | 34 | +4.6 | +0.135 ±0.395 | 1.288 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | -vol_calm | USDJPY | H4 | 5Y | 22 | +6.6 | +0.300 ±0.829 | 1.662 | 3.1 | n<100 |
| keltner_d1_trend@v3 | -vol_calm | USDJPY | H4 | 10Y | 29 | +5.9 | +0.204 ±0.642 | 1.467 | 3.7 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | BTCUSD | H4 | 5Y | 13 | +5.9 | +0.453 ±1.055 | 2.147 | 3.0 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | BTCUSD | H4 | 10Y | 26 | +8.1 | +0.312 ±0.628 | 1.683 | 4.8 | n<100 ! |
| keltner_d1_trend@v3 | +vol_expanding | XAUUSD | H4 | 5Y | 15 | +8.1 | +0.538 ±0.662 | 2.788 | 3.1 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | XAUUSD | H4 | 10Y | 23 | +7.3 | +0.319 ±0.494 | 1.888 | 3.1 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | NAS100 | H4 | 5Y | 5 | -2.9 | -0.581 ±0.357 | 0.08 | 2.9 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | NAS100 | H4 | 10Y | 12 | -5.5 | -0.460 ±0.255 | 0.144 | 5.8 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | GER40 | H4 | 5Y | 4 | +0.7 | +0.175 ±0.839 | 1.54 | 1.3 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | GER40 | H4 | 10Y | 8 | +2.5 | +0.310 ±0.461 | 2.548 | 1.3 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | US500 | H4 | 5Y | 4 | +1.2 | +0.300 ±1.562 | 1.619 | 1.5 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | US500 | H4 | 10Y | 12 | -0.8 | -0.064 ±0.592 | 0.869 | 4.1 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | XAGUSD | H4 | 5Y | 10 | +11.3 | +1.131 ±1.615 | 3.907 | 2.2 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | XAGUSD | H4 | 10Y | 22 | +6.8 | +0.308 ±0.825 | 1.572 | 5.3 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | ETHUSD | H4 | 5Y | 12 | -0.8 | -0.070 ±0.456 | 0.842 | 1.9 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | ETHUSD | H4 | 10Y | 25 | +5.0 | +0.199 ±0.420 | 1.483 | 2.2 | n<100 ! |
| keltner_d1_trend@v3 | +vol_expanding | USDJPY | H4 | 5Y | 12 | +1.6 | +0.137 ±0.612 | 1.326 | 2.3 | n<100 |
| keltner_d1_trend@v3 | +vol_expanding | USDJPY | H4 | 10Y | 14 | +3.5 | +0.247 ±0.569 | 1.66 | 2.3 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | BTCUSD | H4 | 5Y | 14 | +4.0 | +0.288 ±0.767 | 1.736 | 2.4 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | BTCUSD | H4 | 10Y | 26 | +14.4 | +0.555 ±0.590 | 2.681 | 2.4 | n<100 ! |
| keltner_d1_trend@v3 | -vol_expanding | XAUUSD | H4 | 5Y | 21 | +3.4 | +0.163 ±0.649 | 1.326 | 3.8 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | XAUUSD | H4 | 10Y | 32 | +6.8 | +0.211 ±0.487 | 1.447 | 4.6 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | NAS100 | H4 | 5Y | 20 | +2.0 | +0.099 ±0.394 | 1.294 | 2.2 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | NAS100 | H4 | 10Y | 40 | -5.0 | -0.126 ±0.239 | 0.698 | 8.2 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | GER40 | H4 | 5Y | 15 | +1.6 | +0.109 ±0.565 | 1.254 | 2.7 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | GER40 | H4 | 10Y | 33 | -4.3 | -0.132 ±0.298 | 0.719 | 8.7 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | US500 | H4 | 5Y | 14 | +2.5 | +0.182 ±0.508 | 1.535 | 2.7 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | US500 | H4 | 10Y | 41 | -6.2 | -0.151 ±0.322 | 0.694 | 12.3 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | XAGUSD | H4 | 5Y | 16 | +7.3 | +0.459 ±0.861 | 2.111 | 3.3 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | XAGUSD | H4 | 10Y | 28 | +7.4 | +0.264 ±0.574 | 1.595 | 5.9 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | ETHUSD | H4 | 5Y | 12 | +2.7 | +0.225 ±0.815 | 1.558 | 2.0 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | ETHUSD | H4 | 10Y | 23 | +1.4 | +0.061 ±0.486 | 1.14 | 4.3 | n<100 ! |
| keltner_d1_trend@v3 | -vol_expanding | USDJPY | H4 | 5Y | 23 | +9.9 | +0.428 ±0.790 | 2.149 | 2.3 | n<100 |
| keltner_d1_trend@v3 | -vol_expanding | USDJPY | H4 | 10Y | 30 | +7.0 | +0.232 ±0.612 | 1.607 | 4.2 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | BTCUSD | H4 | 5Y | 15 | +13.2 | +0.878 ±1.066 | 3.499 | 1.4 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | BTCUSD | H4 | 10Y | 31 | +18.8 | +0.607 ±0.640 | 2.547 | 4.4 | n<100 ! |
| keltner_d1_trend@v3 | +d1_uptrend | XAUUSD | H4 | 5Y | 26 | +5.2 | +0.198 ±0.570 | 1.402 | 4.7 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | XAUUSD | H4 | 10Y | 38 | +8.4 | +0.220 ±0.441 | 1.46 | 4.7 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | NAS100 | H4 | 5Y | 20 | +2.5 | +0.123 ±0.392 | 1.38 | 1.9 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | NAS100 | H4 | 10Y | 43 | -4.6 | -0.107 ±0.222 | 0.728 | 8.2 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | GER40 | H4 | 5Y | 16 | +0.6 | +0.037 ±0.515 | 1.084 | 3.3 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | GER40 | H4 | 10Y | 33 | -4.9 | -0.147 ±0.294 | 0.695 | 8.7 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | US500 | H4 | 5Y | 14 | +3.4 | +0.242 ±0.520 | 1.799 | 2.2 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | US500 | H4 | 10Y | 41 | -4.4 | -0.108 ±0.324 | 0.769 | 11.4 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | XAGUSD | H4 | 5Y | 16 | +11.6 | +0.727 ±1.065 | 3.065 | 2.5 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | XAGUSD | H4 | 10Y | 29 | +12.5 | +0.432 ±0.682 | 2.005 | 4.3 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | ETHUSD | H4 | 5Y | 15 | +2.1 | +0.143 ±0.674 | 1.322 | 2.4 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | ETHUSD | H4 | 10Y | 32 | +4.8 | +0.150 ±0.440 | 1.313 | 4.5 | n<100 ! |
| keltner_d1_trend@v3 | +d1_uptrend | USDJPY | H4 | 5Y | 26 | +7.2 | +0.279 ±0.715 | 1.634 | 3.7 | n<100 |
| keltner_d1_trend@v3 | +d1_uptrend | USDJPY | H4 | 10Y | 33 | +6.7 | +0.203 ±0.574 | 1.48 | 3.7 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | BTCUSD | H4 | 5Y | 1 | -0.6 | -0.604 | 0.0 | 0.6 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | BTCUSD | H4 | 10Y | 4 | +0.6 | +0.153 ±0.711 | 1.64 | 0.6 | n<100 ! |
| keltner_d1_trend@v3 | -d1_uptrend | XAUUSD | H4 | 5Y | 3 | +3.0 | +0.990 ±0.868 | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | XAUUSD | H4 | 10Y | 4 | +2.8 | +0.709 ±0.768 | 22.302 | 0.1 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | GER40 | H4 | 5Y | 1 | +2.0 | +2.038 | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | GER40 | H4 | 10Y | 2 | +1.9 | +0.953 ±1.786 | 15.349 | 0.1 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | US500 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | US500 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | XAGUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | XAGUSD | H4 | 10Y | 4 | -1.5 | -0.374 ±0.452 | 0.197 | 1.6 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | ETHUSD | H4 | 5Y | 5 | -1.4 | -0.280 ±0.801 | 0.532 | 1.6 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | ETHUSD | H4 | 10Y | 6 | -0.6 | -0.099 ±0.718 | 0.801 | 1.6 | n<100 ! |
| keltner_d1_trend@v3 | -d1_uptrend | USDJPY | H4 | 5Y | 2 | -1.5 | -0.743 ±0.431 | 0.0 | 1.5 | n<100 |
| keltner_d1_trend@v3 | -d1_uptrend | USDJPY | H4 | 10Y | 2 | -1.5 | -0.743 ±0.431 | 0.0 | 1.5 | n<100 |

Data warnings:
- keltner_d1_trend@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
