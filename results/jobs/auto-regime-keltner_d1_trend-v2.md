# JOB auto-regime-keltner_d1_trend-v2 | filter | keltner_d1_trend@v2 | 2026-10-16 01:51 UTC | 112 runs in 776s
Q: Does keltner_d1_trend@v2 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v2 | base | 5Y | 280 | +79.8 | +0.285 ±0.198 | screen ✓ |
| keltner_d1_trend@v2 | base | 10Y | 539 | +65.5 | +0.122 ±0.127 | screen ✓ |
| keltner_d1_trend@v2 | +vol_calm | 5Y | 136 | +20.8 | +0.153 ±0.204 | screen ✓ |
| keltner_d1_trend@v2 | +vol_calm | 10Y | 269 | +7.1 | +0.026 ±0.145 |  |
| keltner_d1_trend@v2 | -vol_calm | 5Y | 233 | +71.7 | +0.308 ±0.223 | screen ✓ |
| keltner_d1_trend@v2 | -vol_calm | 10Y | 449 | +56.0 | +0.125 ±0.143 | screen ✓ |
| keltner_d1_trend@v2 | +vol_expanding | 5Y | 118 | +28.5 | +0.242 ±0.237 | screen ✓ |
| keltner_d1_trend@v2 | +vol_expanding | 10Y | 225 | +32.0 | +0.142 ±0.175 | screen ✓ |
| keltner_d1_trend@v2 | -vol_expanding | 5Y | 250 | +70.4 | +0.282 ±0.213 | screen ✓ |
| keltner_d1_trend@v2 | -vol_expanding | 10Y | 474 | +28.5 | +0.060 ±0.132 |  |
| keltner_d1_trend@v2 | +d1_uptrend | 5Y | 226 | +65.1 | +0.288 ±0.230 | screen ✓ |
| keltner_d1_trend@v2 | +d1_uptrend | 10Y | 430 | +50.5 | +0.117 ±0.145 | screen ✓ |
| keltner_d1_trend@v2 | -d1_uptrend | 5Y | 61 | +6.7 | +0.109 ±0.310 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | 10Y | 106 | -5.0 | -0.047 ±0.200 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 5Y | 38 | +13.3 | +0.351 ±0.597 | 1.659 | 6.6 | n<100 |
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 10Y | 63 | +30.5 | +0.485 ±0.492 | 1.945 | 6.6 | n<100 ! |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 5Y | 39 | +5.2 | +0.134 ±0.431 | 1.254 | 5.6 | n<100 |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 10Y | 70 | +5.5 | +0.079 ±0.303 | 1.151 | 7.3 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 5Y | 33 | +7.0 | +0.212 ±0.397 | 1.544 | 3.5 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 10Y | 75 | -3.5 | -0.047 ±0.219 | 0.899 | 13.2 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 5Y | 31 | +0.6 | +0.018 ±0.352 | 1.043 | 3.6 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 10Y | 69 | -11.5 | -0.167 ±0.201 | 0.663 | 15.7 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 5Y | 34 | +0.7 | +0.019 ±0.324 | 1.046 | 4.9 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 10Y | 73 | -9.3 | -0.127 ±0.227 | 0.738 | 14.1 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 5Y | 29 | +23.9 | +0.824 ±1.164 | 3.148 | 5.4 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 10Y | 61 | +21.0 | +0.345 ±0.614 | 1.688 | 14.5 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 5Y | 38 | +16.9 | +0.446 ±0.486 | 1.987 | 6.1 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 10Y | 63 | +17.9 | +0.284 ±0.363 | 1.527 | 9.0 | n<100 ! |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 5Y | 38 | +12.2 | +0.321 ±0.534 | 1.747 | 5.2 | n<100 |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 10Y | 65 | +14.9 | +0.230 ±0.384 | 1.547 | 8.1 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | BTCUSD | H4 | 5Y | 15 | +6.8 | +0.452 ±1.020 | 1.811 | 3.1 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | BTCUSD | H4 | 10Y | 30 | +13.2 | +0.439 ±0.682 | 1.834 | 4.5 | n<100 ! |
| keltner_d1_trend@v2 | +vol_calm | XAUUSD | H4 | 5Y | 16 | -2.8 | -0.176 ±0.436 | 0.673 | 5.1 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | XAUUSD | H4 | 10Y | 27 | +2.6 | +0.097 ±0.402 | 1.216 | 5.1 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | NAS100 | H4 | 5Y | 20 | +10.0 | +0.501 ±0.577 | 2.672 | 2.2 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | NAS100 | H4 | 10Y | 44 | +3.9 | +0.088 ±0.314 | 1.215 | 7.0 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | GER40 | H4 | 5Y | 21 | -7.1 | -0.340 ±0.262 | 0.338 | 7.1 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | GER40 | H4 | 10Y | 41 | -10.9 | -0.267 ±0.195 | 0.441 | 11.3 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | US500 | H4 | 5Y | 23 | -0.0 | -0.001 ±0.326 | 0.997 | 2.8 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | US500 | H4 | 10Y | 54 | -7.9 | -0.147 ±0.304 | 0.704 | 13.0 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | XAGUSD | H4 | 5Y | 6 | -0.6 | -0.104 ±0.774 | 0.814 | 2.7 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | XAGUSD | H4 | 10Y | 16 | +0.4 | +0.023 ±0.830 | 1.036 | 7.0 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | ETHUSD | H4 | 5Y | 14 | +7.9 | +0.565 ±0.959 | 2.204 | 5.2 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | ETHUSD | H4 | 10Y | 21 | +4.3 | +0.207 ±0.684 | 1.368 | 5.2 | n<100 ! |
| keltner_d1_trend@v2 | +vol_calm | USDJPY | H4 | 5Y | 21 | +6.7 | +0.318 ±0.400 | 2.187 | 2.9 | n<100 |
| keltner_d1_trend@v2 | +vol_calm | USDJPY | H4 | 10Y | 36 | +1.6 | +0.045 ±0.274 | 1.129 | 5.4 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | BTCUSD | H4 | 5Y | 31 | +15.0 | +0.485 ±0.640 | 2.057 | 4.5 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | BTCUSD | H4 | 10Y | 52 | +22.8 | +0.438 ±0.526 | 1.856 | 7.3 | n<100 ! |
| keltner_d1_trend@v2 | -vol_calm | XAUUSD | H4 | 5Y | 36 | +6.8 | +0.190 ±0.461 | 1.37 | 4.2 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | XAUUSD | H4 | 10Y | 64 | +4.6 | +0.071 ±0.325 | 1.134 | 6.9 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | NAS100 | H4 | 5Y | 25 | +4.2 | +0.166 ±0.397 | 1.464 | 2.6 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | NAS100 | H4 | 10Y | 54 | -1.5 | -0.027 ±0.247 | 0.94 | 8.2 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | GER40 | H4 | 5Y | 20 | +4.3 | +0.213 ±0.515 | 1.505 | 2.6 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | GER40 | H4 | 10Y | 53 | -6.3 | -0.119 ±0.253 | 0.769 | 11.9 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | US500 | H4 | 5Y | 27 | -2.8 | -0.104 ±0.388 | 0.795 | 7.1 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | US500 | H4 | 10Y | 53 | -5.5 | -0.105 ±0.297 | 0.796 | 11.3 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | XAGUSD | H4 | 5Y | 28 | +24.4 | +0.872 ±1.203 | 3.319 | 5.4 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | XAGUSD | H4 | 10Y | 58 | +19.2 | +0.331 ±0.642 | 1.644 | 14.3 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | ETHUSD | H4 | 5Y | 33 | +7.6 | +0.230 ±0.433 | 1.499 | 4.7 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | ETHUSD | H4 | 10Y | 58 | +7.7 | +0.133 ±0.336 | 1.242 | 8.4 | n<100 ! |
| keltner_d1_trend@v2 | -vol_calm | USDJPY | H4 | 5Y | 33 | +12.2 | +0.371 ±0.611 | 1.785 | 4.1 | n<100 |
| keltner_d1_trend@v2 | -vol_calm | USDJPY | H4 | 10Y | 57 | +15.0 | +0.264 ±0.432 | 1.605 | 7.2 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | BTCUSD | H4 | 5Y | 23 | +3.4 | +0.149 ±0.753 | 1.251 | 4.5 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | BTCUSD | H4 | 10Y | 38 | +2.5 | +0.066 ±0.604 | 1.105 | 10.2 | n<100 ! |
| keltner_d1_trend@v2 | +vol_expanding | XAUUSD | H4 | 5Y | 14 | +8.0 | +0.571 ±0.655 | 2.551 | 2.1 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | XAUUSD | H4 | 10Y | 34 | +1.6 | +0.048 ±0.367 | 1.092 | 7.5 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | NAS100 | H4 | 5Y | 12 | +1.6 | +0.131 ±0.647 | 1.313 | 2.3 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | NAS100 | H4 | 10Y | 26 | +0.1 | +0.003 ±0.370 | 1.007 | 2.7 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | GER40 | H4 | 5Y | 6 | +3.3 | +0.551 ±1.020 | 2.446 | 1.4 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | GER40 | H4 | 10Y | 18 | +1.4 | +0.076 ±0.425 | 1.189 | 3.3 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | US500 | H4 | 5Y | 9 | +0.6 | +0.067 ±0.858 | 1.132 | 4.2 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | US500 | H4 | 10Y | 18 | +1.0 | +0.056 ±0.526 | 1.123 | 5.9 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | XAGUSD | H4 | 5Y | 18 | +5.0 | +0.278 ±0.619 | 1.712 | 3.9 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | XAGUSD | H4 | 10Y | 33 | +0.0 | +0.000 ±0.428 | 1.0 | 10.8 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | ETHUSD | H4 | 5Y | 21 | +3.0 | +0.142 ±0.514 | 1.336 | 2.4 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | ETHUSD | H4 | 10Y | 37 | +13.5 | +0.364 ±0.414 | 1.917 | 2.4 | n<100 ! |
| keltner_d1_trend@v2 | +vol_expanding | USDJPY | H4 | 5Y | 15 | +3.6 | +0.243 ±0.407 | 1.853 | 1.0 | n<100 |
| keltner_d1_trend@v2 | +vol_expanding | USDJPY | H4 | 10Y | 21 | +12.0 | +0.569 ±0.694 | 2.807 | 1.7 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | BTCUSD | H4 | 5Y | 32 | +13.7 | +0.430 ±0.664 | 1.954 | 5.6 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | BTCUSD | H4 | 10Y | 53 | +24.0 | +0.452 ±0.501 | 1.976 | 6.0 | n<100 ! |
| keltner_d1_trend@v2 | -vol_expanding | XAUUSD | H4 | 5Y | 34 | +2.2 | +0.065 ±0.477 | 1.119 | 7.7 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | XAUUSD | H4 | 10Y | 57 | +7.8 | +0.137 ±0.352 | 1.282 | 7.7 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | NAS100 | H4 | 5Y | 33 | +5.6 | +0.168 ±0.398 | 1.411 | 4.4 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | NAS100 | H4 | 10Y | 69 | -6.9 | -0.099 ±0.228 | 0.797 | 13.3 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | GER40 | H4 | 5Y | 30 | +1.4 | +0.048 ±0.364 | 1.113 | 3.6 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | GER40 | H4 | 10Y | 66 | -11.7 | -0.177 ±0.212 | 0.659 | 18.0 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | US500 | H4 | 5Y | 30 | +0.4 | +0.012 ±0.293 | 1.031 | 4.3 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | US500 | H4 | 10Y | 67 | -10.8 | -0.161 ±0.228 | 0.673 | 14.8 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | XAGUSD | H4 | 5Y | 26 | +24.7 | +0.949 ±1.288 | 3.613 | 4.1 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | XAGUSD | H4 | 10Y | 53 | +21.5 | +0.406 ±0.692 | 1.845 | 12.5 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | ETHUSD | H4 | 5Y | 29 | +9.6 | +0.332 ±0.551 | 1.711 | 5.5 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | ETHUSD | H4 | 10Y | 47 | -0.0 | -0.001 ±0.380 | 0.998 | 11.2 | n<100 ! |
| keltner_d1_trend@v2 | -vol_expanding | USDJPY | H4 | 5Y | 36 | +12.8 | +0.355 ±0.561 | 1.829 | 5.4 | n<100 |
| keltner_d1_trend@v2 | -vol_expanding | USDJPY | H4 | 10Y | 62 | +4.5 | +0.073 ±0.341 | 1.167 | 10.4 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | BTCUSD | H4 | 5Y | 24 | +12.9 | +0.539 ±0.820 | 2.126 | 2.7 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | BTCUSD | H4 | 10Y | 44 | +22.5 | +0.512 ±0.577 | 2.001 | 5.2 | n<100 ! |
| keltner_d1_trend@v2 | +d1_uptrend | XAUUSD | H4 | 5Y | 36 | +3.0 | +0.082 ±0.457 | 1.148 | 6.4 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | XAUUSD | H4 | 10Y | 57 | +8.0 | +0.141 ±0.360 | 1.263 | 9.5 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | NAS100 | H4 | 5Y | 29 | +8.0 | +0.276 ±0.440 | 1.751 | 3.5 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | NAS100 | H4 | 10Y | 64 | +2.7 | +0.042 ±0.246 | 1.099 | 9.4 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | GER40 | H4 | 5Y | 29 | -3.7 | -0.129 ±0.341 | 0.728 | 6.2 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | GER40 | H4 | 10Y | 58 | -14.2 | -0.245 ±0.211 | 0.53 | 16.7 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | US500 | H4 | 5Y | 32 | +0.4 | +0.012 ±0.343 | 1.027 | 5.2 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | US500 | H4 | 10Y | 65 | -6.7 | -0.104 ±0.251 | 0.787 | 14.0 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | XAGUSD | H4 | 5Y | 22 | +26.4 | +1.199 ±1.516 | 4.262 | 3.1 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | XAGUSD | H4 | 10Y | 48 | +19.8 | +0.412 ±0.766 | 1.781 | 12.9 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | ETHUSD | H4 | 5Y | 21 | +5.3 | +0.251 ±0.617 | 1.551 | 2.7 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | ETHUSD | H4 | 10Y | 42 | +10.2 | +0.244 ±0.445 | 1.451 | 7.8 | n<100 ! |
| keltner_d1_trend@v2 | +d1_uptrend | USDJPY | H4 | 5Y | 33 | +12.9 | +0.392 ±0.597 | 1.974 | 3.3 | n<100 |
| keltner_d1_trend@v2 | +d1_uptrend | USDJPY | H4 | 10Y | 52 | +8.2 | +0.157 ±0.403 | 1.373 | 8.9 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | BTCUSD | H4 | 5Y | 12 | -2.5 | -0.210 ±0.870 | 0.686 | 6.6 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | BTCUSD | H4 | 10Y | 21 | -5.0 | -0.237 ±0.548 | 0.627 | 9.1 | n<100 ! |
| keltner_d1_trend@v2 | -d1_uptrend | XAUUSD | H4 | 5Y | 5 | +3.1 | +0.615 ±0.982 | 3.169 | 1.4 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | XAUUSD | H4 | 10Y | 10 | +3.3 | +0.332 ±0.520 | 2.455 | 1.4 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | NAS100 | H4 | 5Y | 6 | +0.4 | +0.064 ±0.604 | 1.178 | 1.6 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | NAS100 | H4 | 10Y | 8 | -0.5 | -0.062 ±0.496 | 0.845 | 2.1 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | GER40 | H4 | 5Y | 4 | +2.8 | +0.699 ±1.209 | 3.464 | 1.1 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | GER40 | H4 | 10Y | 10 | -0.2 | -0.021 ±0.608 | 0.958 | 4.1 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | US500 | H4 | 5Y | 3 | -0.8 | -0.254 ±0.741 | 0.417 | 1.3 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | US500 | H4 | 10Y | 5 | -1.3 | -0.262 ±0.535 | 0.418 | 1.7 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | XAGUSD | H4 | 5Y | 7 | -3.3 | -0.478 ±0.291 | 0.104 | 3.3 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | XAGUSD | H4 | 10Y | 16 | -4.9 | -0.304 ±0.246 | 0.309 | 4.9 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | ETHUSD | H4 | 5Y | 16 | +6.3 | +0.396 ±0.756 | 1.826 | 3.7 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | ETHUSD | H4 | 10Y | 21 | +2.6 | +0.124 ±0.628 | 1.206 | 4.7 | n<100 ! |
| keltner_d1_trend@v2 | -d1_uptrend | USDJPY | H4 | 5Y | 8 | +0.7 | +0.088 ±0.817 | 1.173 | 3.1 | n<100 |
| keltner_d1_trend@v2 | -d1_uptrend | USDJPY | H4 | 10Y | 15 | +0.9 | +0.062 ±0.480 | 1.155 | 3.1 | n<100 |

Data warnings:
- keltner_d1_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
