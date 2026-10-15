# JOB auto-regime-keltner_d1_trend-v1 | filter | keltner_d1_trend@v1 | 2026-10-15 13:10 UTC | 112 runs in 626s
Q: Does keltner_d1_trend@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | 5Y | 197 | +55.5 | +0.282 ±0.198 | screen ✓ |
| keltner_d1_trend@v1 | base | 10Y | 377 | +43.4 | +0.115 ±0.130 | screen ✓ |
| keltner_d1_trend@v1 | +vol_calm | 5Y | 80 | +3.6 | +0.045 ±0.226 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | 10Y | 168 | -19.3 | -0.115 ±0.137 |  |
| keltner_d1_trend@v1 | -vol_calm | 5Y | 165 | +58.0 | +0.352 ±0.225 | screen ✓ |
| keltner_d1_trend@v1 | -vol_calm | 10Y | 319 | +43.9 | +0.138 ±0.148 | screen ✓ |
| keltner_d1_trend@v1 | +vol_expanding | 5Y | 100 | +30.5 | +0.305 ±0.270 | screen ✓ |
| keltner_d1_trend@v1 | +vol_expanding | 10Y | 190 | +29.1 | +0.153 ±0.182 | screen ✓ |
| keltner_d1_trend@v1 | -vol_expanding | 5Y | 171 | +39.0 | +0.228 ±0.200 | screen ✓ |
| keltner_d1_trend@v1 | -vol_expanding | 10Y | 327 | +15.5 | +0.047 ±0.132 |  |
| keltner_d1_trend@v1 | +d1_uptrend | 5Y | 164 | +50.6 | +0.309 ±0.227 | screen ✓ |
| keltner_d1_trend@v1 | +d1_uptrend | 10Y | 317 | +34.7 | +0.109 ±0.145 | screen ✓ |
| keltner_d1_trend@v1 | -d1_uptrend | 5Y | 36 | +3.7 | +0.102 ±0.323 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | 10Y | 58 | -2.1 | -0.036 ±0.229 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 10Y | 45 | +29.4 | +0.653 ±0.522 | 2.667 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 10Y | 49 | +9.7 | +0.199 ±0.365 | 1.456 | 5.4 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 5Y | 24 | +1.9 | +0.078 ±0.334 | 1.242 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 10Y | 51 | -5.9 | -0.116 ±0.199 | 0.706 | 9.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 5Y | 20 | +2.0 | +0.100 ±0.451 | 1.244 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 10Y | 45 | -5.4 | -0.119 ±0.242 | 0.74 | 9.8 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 5Y | 21 | +2.2 | +0.106 ±0.364 | 1.345 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 10Y | 47 | -6.3 | -0.134 ±0.284 | 0.702 | 12.3 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 10Y | 49 | +8.8 | +0.179 ±0.332 | 1.396 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 5Y | 30 | +5.1 | +0.169 ±0.629 | 1.356 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 10Y | 44 | +6.6 | +0.151 ±0.462 | 1.345 | 5.7 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | BTCUSD | H4 | 5Y | 5 | +5.6 | +1.113 ±1.961 | 4.134 | 1.2 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | BTCUSD | H4 | 10Y | 12 | +4.0 | +0.330 ±0.865 | 1.89 | 3.2 | n<100 ! |
| keltner_d1_trend@v1 | +vol_calm | XAUUSD | H4 | 5Y | 7 | -3.5 | -0.498 ±0.355 | 0.133 | 3.5 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | XAUUSD | H4 | 10Y | 13 | -0.9 | -0.072 ±0.475 | 0.847 | 3.5 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | NAS100 | H4 | 5Y | 17 | -2.3 | -0.135 ±0.294 | 0.641 | 3.4 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | NAS100 | H4 | 10Y | 36 | -9.8 | -0.272 ±0.196 | 0.408 | 12.1 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | GER40 | H4 | 5Y | 13 | +0.4 | +0.029 ±0.613 | 1.06 | 2.9 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | GER40 | H4 | 10Y | 27 | -1.6 | -0.059 ±0.335 | 0.862 | 4.0 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | US500 | H4 | 5Y | 18 | -2.2 | -0.121 ±0.274 | 0.655 | 3.3 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | US500 | H4 | 10Y | 40 | -13.9 | -0.348 ±0.178 | 0.297 | 13.9 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | XAGUSD | H4 | 5Y | 2 | -0.1 | -0.058 ±1.044 | 0.832 | 0.7 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | XAGUSD | H4 | 10Y | 8 | +3.5 | +0.437 ±1.092 | 1.996 | 2.8 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | ETHUSD | H4 | 5Y | 3 | +5.7 | +1.916 ±2.794 | 6.644 | 1.0 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | ETHUSD | H4 | 10Y | 8 | +2.2 | +0.275 ±1.248 | 1.432 | 5.1 | n<100 ! |
| keltner_d1_trend@v1 | +vol_calm | USDJPY | H4 | 5Y | 15 | -0.0 | -0.003 ±0.397 | 0.993 | 2.3 | n<100 |
| keltner_d1_trend@v1 | +vol_calm | USDJPY | H4 | 10Y | 24 | -2.7 | -0.111 ±0.272 | 0.712 | 3.8 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | BTCUSD | H4 | 5Y | 22 | +15.8 | +0.716 ±0.723 | 2.992 | 2.1 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | BTCUSD | H4 | 10Y | 41 | +26.9 | +0.657 ±0.544 | 2.634 | 3.2 | n<100 ! |
| keltner_d1_trend@v1 | -vol_calm | XAUUSD | H4 | 5Y | 23 | +12.1 | +0.526 ±0.614 | 2.506 | 3.6 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | XAUUSD | H4 | 10Y | 44 | +7.4 | +0.168 ±0.392 | 1.387 | 6.8 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | NAS100 | H4 | 5Y | 19 | -1.6 | -0.083 ±0.426 | 0.825 | 4.9 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | NAS100 | H4 | 10Y | 40 | -9.3 | -0.233 ±0.237 | 0.516 | 10.1 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | GER40 | H4 | 5Y | 15 | +3.4 | +0.223 ±0.556 | 1.639 | 2.9 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | GER40 | H4 | 10Y | 35 | -1.6 | -0.046 ±0.292 | 0.892 | 6.8 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | US500 | H4 | 5Y | 12 | +4.2 | +0.352 ±0.569 | 2.412 | 1.8 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | US500 | H4 | 10Y | 28 | +0.7 | +0.025 ±0.454 | 1.057 | 7.8 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | XAGUSD | H4 | 5Y | 24 | +9.4 | +0.390 ±0.732 | 2.023 | 4.7 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | XAGUSD | H4 | 10Y | 45 | +6.7 | +0.148 ±0.466 | 1.305 | 8.4 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | ETHUSD | H4 | 5Y | 26 | +8.3 | +0.320 ±0.432 | 1.872 | 3.6 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | ETHUSD | H4 | 10Y | 49 | +6.1 | +0.125 ±0.313 | 1.271 | 7.9 | n<100 ! |
| keltner_d1_trend@v1 | -vol_calm | USDJPY | H4 | 5Y | 24 | +6.5 | +0.271 ±0.767 | 1.573 | 3.8 | n<100 |
| keltner_d1_trend@v1 | -vol_calm | USDJPY | H4 | 10Y | 37 | +7.0 | +0.190 ±0.538 | 1.418 | 5.5 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 17 | +9.0 | +0.531 ±0.822 | 2.547 | 3.0 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 34 | +13.2 | +0.387 ±0.574 | 1.818 | 4.3 | n<100 ! |
| keltner_d1_trend@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 15 | +9.5 | +0.630 ±0.669 | 3.103 | 3.1 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 30 | +4.5 | +0.148 ±0.408 | 1.354 | 5.9 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | NAS100 | H4 | 5Y | 6 | -3.3 | -0.547 ±0.297 | 0.071 | 3.3 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | NAS100 | H4 | 10Y | 13 | -5.9 | -0.454 ±0.235 | 0.136 | 6.2 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | GER40 | H4 | 5Y | 4 | +0.7 | +0.175 ±0.839 | 1.54 | 1.3 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | GER40 | H4 | 10Y | 12 | +1.2 | +0.096 ±0.367 | 1.346 | 1.3 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | US500 | H4 | 5Y | 6 | -0.4 | -0.064 ±1.060 | 0.89 | 3.1 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | US500 | H4 | 10Y | 13 | -1.4 | -0.107 ±0.549 | 0.785 | 4.8 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | XAGUSD | H4 | 5Y | 18 | +8.7 | +0.481 ±0.938 | 2.108 | 4.6 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | XAGUSD | H4 | 10Y | 31 | +5.4 | +0.174 ±0.601 | 1.34 | 9.2 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | ETHUSD | H4 | 5Y | 21 | +4.1 | +0.197 ±0.367 | 1.574 | 3.1 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | ETHUSD | H4 | 10Y | 39 | +5.8 | +0.148 ±0.314 | 1.364 | 4.3 | n<100 ! |
| keltner_d1_trend@v1 | +vol_expanding | USDJPY | H4 | 5Y | 13 | +2.2 | +0.173 ±0.563 | 1.462 | 2.2 | n<100 |
| keltner_d1_trend@v1 | +vol_expanding | USDJPY | H4 | 10Y | 18 | +6.4 | +0.358 ±0.565 | 1.978 | 2.2 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 20 | +8.3 | +0.416 ±0.623 | 2.124 | 2.4 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 37 | +23.2 | +0.626 ±0.514 | 2.865 | 2.5 | n<100 ! |
| keltner_d1_trend@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 22 | +4.2 | +0.190 ±0.640 | 1.37 | 4.3 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 42 | +5.0 | +0.119 ±0.410 | 1.241 | 4.7 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | NAS100 | H4 | 5Y | 24 | +1.4 | +0.057 ±0.335 | 1.173 | 2.2 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | NAS100 | H4 | 10Y | 47 | -5.6 | -0.118 ±0.214 | 0.71 | 9.9 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | GER40 | H4 | 5Y | 19 | +2.9 | +0.151 ±0.467 | 1.389 | 2.1 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | GER40 | H4 | 10Y | 41 | -3.4 | -0.082 ±0.259 | 0.815 | 8.5 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | US500 | H4 | 5Y | 21 | +1.4 | +0.066 ±0.354 | 1.199 | 2.7 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | US500 | H4 | 10Y | 47 | -8.1 | -0.172 ±0.281 | 0.638 | 13.2 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | XAGUSD | H4 | 5Y | 19 | +7.0 | +0.367 ±0.733 | 1.916 | 3.6 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | XAGUSD | H4 | 10Y | 39 | +2.9 | +0.075 ±0.438 | 1.15 | 9.0 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | ETHUSD | H4 | 5Y | 20 | +6.1 | +0.305 ±0.557 | 1.887 | 1.9 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | ETHUSD | H4 | 10Y | 35 | -3.2 | -0.091 ±0.365 | 0.821 | 10.1 | n<100 ! |
| keltner_d1_trend@v1 | -vol_expanding | USDJPY | H4 | 5Y | 26 | +7.8 | +0.299 ±0.711 | 1.701 | 3.8 | n<100 |
| keltner_d1_trend@v1 | -vol_expanding | USDJPY | H4 | 10Y | 39 | +4.6 | +0.119 ±0.481 | 1.295 | 4.5 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | BTCUSD | H4 | 5Y | 16 | +14.7 | +0.918 ±1.001 | 3.748 | 1.3 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | BTCUSD | H4 | 10Y | 34 | +22.9 | +0.674 ±0.599 | 2.803 | 3.4 | n<100 ! |
| keltner_d1_trend@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 26 | +6.5 | +0.250 ±0.571 | 1.517 | 3.7 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 41 | +11.4 | +0.279 ±0.430 | 1.614 | 3.7 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | NAS100 | H4 | 5Y | 22 | +2.0 | +0.091 ±0.358 | 1.29 | 1.9 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | NAS100 | H4 | 10Y | 47 | -5.3 | -0.113 ±0.211 | 0.713 | 9.8 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | GER40 | H4 | 5Y | 20 | +1.0 | +0.052 ±0.431 | 1.126 | 2.9 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | GER40 | H4 | 10Y | 39 | -4.9 | -0.126 ±0.261 | 0.728 | 8.8 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | US500 | H4 | 5Y | 19 | +2.6 | +0.136 ±0.399 | 1.438 | 2.2 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | US500 | H4 | 10Y | 43 | -5.1 | -0.118 ±0.309 | 0.744 | 11.9 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | XAGUSD | H4 | 5Y | 18 | +12.6 | +0.701 ±0.946 | 3.239 | 2.5 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | XAGUSD | H4 | 10Y | 39 | +6.8 | +0.174 ±0.525 | 1.353 | 10.0 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | ETHUSD | H4 | 5Y | 17 | +3.6 | +0.209 ±0.629 | 1.476 | 2.8 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | ETHUSD | H4 | 10Y | 37 | +4.0 | +0.108 ±0.401 | 1.215 | 6.7 | n<100 ! |
| keltner_d1_trend@v1 | +d1_uptrend | USDJPY | H4 | 5Y | 26 | +7.6 | +0.293 ±0.714 | 1.677 | 3.3 | n<100 |
| keltner_d1_trend@v1 | +d1_uptrend | USDJPY | H4 | 10Y | 37 | +4.8 | +0.131 ±0.518 | 1.297 | 6.0 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | BTCUSD | H4 | 5Y | 5 | +0.4 | +0.081 ±1.382 | 1.135 | 2.3 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | BTCUSD | H4 | 10Y | 10 | +0.5 | +0.051 ±0.780 | 1.097 | 2.3 | n<100 ! |
| keltner_d1_trend@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 3 | +3.2 | +1.074 ±1.002 | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 7 | +1.6 | +0.231 ±0.629 | 2.008 | 1.6 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | NAS100 | H4 | 5Y | 3 | -0.1 | -0.047 ±0.608 | 0.812 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | NAS100 | H4 | 10Y | 3 | -0.1 | -0.047 ±0.608 | 0.812 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | GER40 | H4 | 5Y | 2 | +3.2 | +1.592 ±0.735 | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | GER40 | H4 | 10Y | 4 | +2.6 | +0.658 ±0.995 | 4.379 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | US500 | H4 | 5Y | 2 | -0.4 | -0.179 ±0.607 | 0.347 | 0.5 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | US500 | H4 | 10Y | 2 | -0.4 | -0.179 ±0.607 | 0.347 | 0.5 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | XAGUSD | H4 | 5Y | 4 | -2.6 | -0.658 ±0.291 | 0.0 | 2.6 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | XAGUSD | H4 | 10Y | 9 | -4.0 | -0.446 ±0.253 | 0.097 | 4.2 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | ETHUSD | H4 | 5Y | 11 | +3.0 | +0.269 ±0.611 | 1.724 | 2.0 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | ETHUSD | H4 | 10Y | 15 | -0.0 | -0.001 ±0.527 | 0.999 | 4.1 | n<100 ! |
| keltner_d1_trend@v1 | -d1_uptrend | USDJPY | H4 | 5Y | 6 | -3.0 | -0.493 ±0.527 | 0.264 | 3.0 | n<100 |
| keltner_d1_trend@v1 | -d1_uptrend | USDJPY | H4 | 10Y | 8 | -2.3 | -0.289 ±0.452 | 0.425 | 3.0 | n<100 |

Data warnings:
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
