# JOB auto-regime-keltner_d1_trend-v6 | filter | keltner_d1_trend@v6 | 2026-10-28 11:05 UTC | 144 runs in 1141s
Q: Does keltner_d1_trend@v6 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | 5Y | 203 | +24.7 | +0.121 ±0.149 | +1.27 | screen ✓ |
| keltner_d1_trend@v6 | base | 10Y | 375 | +36.9 | +0.098 ±0.134 | +1.15 | screen ✓ |
| keltner_d1_trend@v6 | +vol_calm | 5Y | 117 | +5.1 | +0.043 ±0.189 | +0.36 |  |
| keltner_d1_trend@v6 | +vol_calm | 10Y | 226 | +2.9 | +0.013 ±0.164 | +0.13 |  |
| keltner_d1_trend@v6 | -vol_calm | 5Y | 171 | +25.1 | +0.147 ±0.177 | +1.33 | screen ✓ |
| keltner_d1_trend@v6 | -vol_calm | 10Y | 315 | +26.5 | +0.084 ±0.143 | +0.93 | screen ✓ |
| keltner_d1_trend@v6 | +vol_expanding | 5Y | 96 | +6.4 | +0.066 ±0.207 | +0.52 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | 10Y | 172 | +29.5 | +0.172 ±0.212 | +1.32 | screen ✓ |
| keltner_d1_trend@v6 | -vol_expanding | 5Y | 187 | +22.3 | +0.119 ±0.159 | +1.16 | screen ✓ |
| keltner_d1_trend@v6 | -vol_expanding | 10Y | 343 | +24.9 | +0.072 ±0.134 | +0.85 | screen ✓ |
| keltner_d1_trend@v6 | +d1_uptrend | 5Y | 160 | +30.8 | +0.192 ±0.175 | +1.68 | screen ✓ |
| keltner_d1_trend@v6 | +d1_uptrend | 10Y | 297 | +20.9 | +0.070 ±0.126 | +0.86 | screen ✓ |
| keltner_d1_trend@v6 | -d1_uptrend | 5Y | 52 | -0.6 | -0.012 ±0.261 | -0.07 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | 10Y | 85 | -5.8 | -0.068 ±0.194 | -0.55 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | 5Y | 163 | +23.6 | +0.145 ±0.175 | +1.29 | screen ✓ |
| keltner_d1_trend@v6 | +d1_mom12_with | 10Y | 283 | +20.9 | +0.074 ±0.135 | +0.86 | screen ✓ |
| keltner_d1_trend@v6 | -d1_mom12_with | 5Y | 50 | -2.5 | -0.050 ±0.229 | -0.34 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | 10Y | 92 | -6.8 | -0.073 ±0.194 | -0.60 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 5Y | 28 | -0.2 | -0.006 ±0.462 | 0.988 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | BTCUSD | H4 | 10Y | 45 | +18.4 | +0.409 ±0.655 | 1.727 | 5.7 | n<100 ! |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 5Y | 27 | +3.5 | +0.130 ±0.389 | 1.28 | 5.4 | n<100 |
| keltner_d1_trend@v6 | base | XAUUSD | H4 | 10Y | 48 | +4.1 | +0.085 ±0.291 | 1.174 | 7.6 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 5Y | 27 | +0.2 | +0.008 ±0.316 | 1.018 | 4.2 | n<100 |
| keltner_d1_trend@v6 | base | NAS100 | H4 | 10Y | 55 | -5.3 | -0.097 ±0.200 | 0.78 | 8.9 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 5Y | 24 | -1.5 | -0.063 ±0.352 | 0.867 | 5.1 | n<100 |
| keltner_d1_trend@v6 | base | GER40 | H4 | 10Y | 47 | -5.3 | -0.112 ±0.217 | 0.75 | 9.6 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 5Y | 25 | -0.8 | -0.030 ±0.299 | 0.925 | 4.3 | n<100 |
| keltner_d1_trend@v6 | base | US500 | H4 | 10Y | 52 | -6.0 | -0.115 ±0.187 | 0.72 | 9.4 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 5Y | 21 | +7.6 | +0.362 ±0.661 | 1.831 | 5.3 | n<100 |
| keltner_d1_trend@v6 | base | XAGUSD | H4 | 10Y | 41 | +10.4 | +0.253 ±0.441 | 1.547 | 7.9 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 5Y | 27 | +4.2 | +0.154 ±0.456 | 1.315 | 3.9 | n<100 |
| keltner_d1_trend@v6 | base | ETHUSD | H4 | 10Y | 40 | +13.8 | +0.344 ±0.618 | 1.613 | 8.1 | n<100 ! |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 5Y | 24 | +11.6 | +0.483 ±0.421 | 3.07 | 1.5 | n<100 |
| keltner_d1_trend@v6 | base | USDJPY | H4 | 10Y | 47 | +6.8 | +0.145 ±0.314 | 1.362 | 8.7 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | BTCUSD | H4 | 5Y | 14 | -2.9 | -0.208 ±0.696 | 0.694 | 4.1 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | BTCUSD | H4 | 10Y | 24 | +17.5 | +0.729 ±1.110 | 2.171 | 4.1 | n<100 ! |
| keltner_d1_trend@v6 | +vol_calm | XAUUSD | H4 | 5Y | 11 | +4.7 | +0.429 ±0.677 | 2.41 | 2.0 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | XAUUSD | H4 | 10Y | 20 | +8.2 | +0.411 ±0.461 | 2.499 | 2.0 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | NAS100 | H4 | 5Y | 19 | +3.9 | +0.205 ±0.376 | 1.63 | 2.1 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | NAS100 | H4 | 10Y | 40 | -2.8 | -0.070 ±0.256 | 0.85 | 7.9 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | GER40 | H4 | 5Y | 19 | -5.8 | -0.303 ±0.355 | 0.446 | 5.8 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | GER40 | H4 | 10Y | 35 | -7.4 | -0.212 ±0.230 | 0.541 | 7.5 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | US500 | H4 | 5Y | 20 | -3.2 | -0.162 ±0.326 | 0.662 | 5.1 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | US500 | H4 | 10Y | 43 | -6.1 | -0.141 ±0.254 | 0.694 | 9.3 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | XAGUSD | H4 | 5Y | 5 | +5.8 | +1.166 ±2.227 | 4.202 | 1.8 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | XAGUSD | H4 | 10Y | 14 | +0.0 | +0.003 ±0.895 | 1.005 | 7.6 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | ETHUSD | H4 | 5Y | 14 | -3.6 | -0.257 ±0.448 | 0.55 | 5.0 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | ETHUSD | H4 | 10Y | 20 | -4.1 | -0.207 ±0.402 | 0.64 | 5.0 | n<100 ! |
| keltner_d1_trend@v6 | +vol_calm | USDJPY | H4 | 5Y | 15 | +6.1 | +0.409 ±0.421 | 3.251 | 1.0 | n<100 |
| keltner_d1_trend@v6 | +vol_calm | USDJPY | H4 | 10Y | 30 | -2.5 | -0.082 ±0.274 | 0.799 | 9.1 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | BTCUSD | H4 | 5Y | 25 | -1.2 | -0.048 ±0.413 | 0.903 | 4.7 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | BTCUSD | H4 | 10Y | 38 | +8.8 | +0.232 ±0.546 | 1.441 | 7.5 | n<100 ! |
| keltner_d1_trend@v6 | -vol_calm | XAUUSD | H4 | 5Y | 26 | +4.7 | +0.179 ±0.401 | 1.4 | 4.2 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | XAUUSD | H4 | 10Y | 46 | +0.8 | +0.018 ±0.284 | 1.036 | 7.4 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | NAS100 | H4 | 5Y | 18 | +2.7 | +0.150 ±0.360 | 1.425 | 2.6 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | NAS100 | H4 | 10Y | 38 | +0.1 | +0.004 ±0.241 | 1.01 | 6.0 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | GER40 | H4 | 5Y | 15 | +2.6 | +0.171 ±0.487 | 1.435 | 2.7 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | GER40 | H4 | 10Y | 36 | -1.5 | -0.041 ±0.262 | 0.904 | 6.0 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | US500 | H4 | 5Y | 19 | -3.5 | -0.185 ±0.363 | 0.642 | 4.8 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | US500 | H4 | 10Y | 37 | -2.8 | -0.074 ±0.229 | 0.812 | 5.5 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | XAGUSD | H4 | 5Y | 20 | +11.8 | +0.589 ±0.907 | 2.449 | 5.3 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | XAGUSD | H4 | 10Y | 39 | +7.8 | +0.200 ±0.507 | 1.41 | 10.1 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | ETHUSD | H4 | 5Y | 24 | -0.8 | -0.031 ±0.469 | 0.943 | 6.3 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | ETHUSD | H4 | 10Y | 36 | +8.5 | +0.236 ±0.678 | 1.375 | 9.5 | n<100 ! |
| keltner_d1_trend@v6 | -vol_calm | USDJPY | H4 | 5Y | 24 | +8.9 | +0.369 ±0.447 | 2.137 | 2.0 | n<100 |
| keltner_d1_trend@v6 | -vol_calm | USDJPY | H4 | 10Y | 45 | +4.7 | +0.105 ±0.330 | 1.236 | 8.0 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | BTCUSD | H4 | 5Y | 18 | -2.0 | -0.113 ±0.629 | 0.815 | 4.5 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | BTCUSD | H4 | 10Y | 28 | +5.6 | +0.201 ±0.676 | 1.313 | 5.0 | n<100 ! |
| keltner_d1_trend@v6 | +vol_expanding | XAUUSD | H4 | 5Y | 11 | +8.9 | +0.806 ±0.701 | 4.031 | 1.1 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | XAUUSD | H4 | 10Y | 26 | +3.4 | +0.132 ±0.432 | 1.266 | 5.4 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | NAS100 | H4 | 5Y | 9 | +2.8 | +0.306 ±0.566 | 2.146 | 1.3 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | NAS100 | H4 | 10Y | 18 | +5.7 | +0.316 ±0.416 | 2.112 | 2.1 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | GER40 | H4 | 5Y | 5 | +4.2 | +0.842 ±1.293 | 4.665 | 1.0 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | GER40 | H4 | 10Y | 14 | +2.0 | +0.145 ±0.559 | 1.365 | 3.1 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | US500 | H4 | 5Y | 9 | -3.6 | -0.397 ±0.544 | 0.387 | 4.7 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | US500 | H4 | 10Y | 17 | -2.5 | -0.149 ±0.395 | 0.711 | 5.4 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | XAGUSD | H4 | 5Y | 16 | -1.8 | -0.110 ±0.376 | 0.764 | 5.2 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | XAGUSD | H4 | 10Y | 28 | -2.2 | -0.080 ±0.298 | 0.829 | 7.0 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | ETHUSD | H4 | 5Y | 16 | -3.4 | -0.214 ±0.451 | 0.597 | 3.8 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | ETHUSD | H4 | 10Y | 24 | +12.5 | +0.519 ±0.986 | 2.0 | 4.0 | n<100 ! |
| keltner_d1_trend@v6 | +vol_expanding | USDJPY | H4 | 5Y | 12 | +1.3 | +0.110 ±0.383 | 1.43 | 1.0 | n<100 |
| keltner_d1_trend@v6 | +vol_expanding | USDJPY | H4 | 10Y | 17 | +5.0 | +0.297 ±0.522 | 1.984 | 1.3 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | BTCUSD | H4 | 5Y | 27 | -0.5 | -0.017 ±0.518 | 0.97 | 5.9 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | BTCUSD | H4 | 10Y | 40 | +22.7 | +0.566 ±0.738 | 2.03 | 5.9 | n<100 ! |
| keltner_d1_trend@v6 | -vol_expanding | XAUUSD | H4 | 5Y | 24 | +3.2 | +0.134 ±0.432 | 1.284 | 6.0 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | XAUUSD | H4 | 10Y | 41 | +6.1 | +0.148 ±0.330 | 1.319 | 6.0 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | NAS100 | H4 | 5Y | 26 | -0.1 | -0.002 ±0.318 | 0.995 | 3.2 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | NAS100 | H4 | 10Y | 51 | -4.9 | -0.096 ±0.212 | 0.783 | 6.9 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | GER40 | H4 | 5Y | 23 | -2.1 | -0.093 ±0.365 | 0.813 | 5.1 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | GER40 | H4 | 10Y | 45 | -6.6 | -0.146 ±0.231 | 0.699 | 9.8 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | US500 | H4 | 5Y | 24 | -3.6 | -0.150 ±0.282 | 0.666 | 5.4 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | US500 | H4 | 10Y | 49 | -7.6 | -0.156 ±0.193 | 0.635 | 9.5 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | XAGUSD | H4 | 5Y | 18 | +10.7 | +0.597 ±0.750 | 2.666 | 3.7 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | XAGUSD | H4 | 10Y | 37 | +10.5 | +0.284 ±0.487 | 1.593 | 9.5 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | ETHUSD | H4 | 5Y | 23 | +2.1 | +0.091 ±0.475 | 1.184 | 3.9 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | ETHUSD | H4 | 10Y | 36 | +1.9 | +0.052 ±0.436 | 1.089 | 9.4 | n<100 ! |
| keltner_d1_trend@v6 | -vol_expanding | USDJPY | H4 | 5Y | 22 | +12.5 | +0.567 ±0.445 | 3.679 | 1.1 | n<100 |
| keltner_d1_trend@v6 | -vol_expanding | USDJPY | H4 | 10Y | 44 | +2.8 | +0.064 ±0.298 | 1.151 | 12.7 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | BTCUSD | H4 | 5Y | 20 | +4.8 | +0.239 ±0.652 | 1.512 | 3.9 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | BTCUSD | H4 | 10Y | 31 | +13.5 | +0.436 ±0.655 | 1.848 | 5.4 | n<100 ! |
| keltner_d1_trend@v6 | +d1_uptrend | XAUUSD | H4 | 5Y | 24 | +3.8 | +0.160 ±0.421 | 1.35 | 4.4 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | XAUUSD | H4 | 10Y | 40 | +5.3 | +0.132 ±0.335 | 1.271 | 7.2 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | NAS100 | H4 | 5Y | 24 | +2.8 | +0.115 ±0.364 | 1.273 | 4.2 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | NAS100 | H4 | 10Y | 47 | +2.4 | +0.051 ±0.229 | 1.13 | 5.2 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | GER40 | H4 | 5Y | 21 | -2.8 | -0.132 ±0.333 | 0.716 | 5.4 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | GER40 | H4 | 10Y | 40 | -9.0 | -0.224 ±0.227 | 0.56 | 13.4 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | US500 | H4 | 5Y | 19 | +0.4 | +0.020 ±0.391 | 1.045 | 3.1 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | US500 | H4 | 10Y | 47 | -5.8 | -0.123 ±0.209 | 0.725 | 9.3 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | XAGUSD | H4 | 5Y | 16 | +11.4 | +0.714 ±0.807 | 3.3 | 1.9 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | XAGUSD | H4 | 10Y | 31 | +6.4 | +0.208 ±0.478 | 1.455 | 7.5 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | ETHUSD | H4 | 5Y | 14 | +1.4 | +0.097 ±0.661 | 1.184 | 2.9 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | ETHUSD | H4 | 10Y | 24 | +6.5 | +0.269 ±0.554 | 1.536 | 5.7 | n<100 ! |
| keltner_d1_trend@v6 | +d1_uptrend | USDJPY | H4 | 5Y | 22 | +9.0 | +0.408 ±0.442 | 2.51 | 1.5 | n<100 |
| keltner_d1_trend@v6 | +d1_uptrend | USDJPY | H4 | 10Y | 37 | +1.5 | +0.042 ±0.307 | 1.103 | 10.1 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | BTCUSD | H4 | 5Y | 10 | -1.3 | -0.126 ±0.736 | 0.79 | 4.5 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | BTCUSD | H4 | 10Y | 16 | -5.9 | -0.369 ±0.475 | 0.445 | 8.8 | n<100 ! |
| keltner_d1_trend@v6 | -d1_uptrend | XAUUSD | H4 | 5Y | 5 | +0.8 | +0.169 ±0.773 | 1.449 | 1.9 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | XAUUSD | H4 | 10Y | 9 | +0.6 | +0.070 ±0.518 | 1.188 | 1.9 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | NAS100 | H4 | 5Y | 5 | +0.2 | +0.034 ±0.589 | 1.11 | 1.6 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | NAS100 | H4 | 10Y | 7 | -0.3 | -0.040 ±0.509 | 0.894 | 2.0 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | GER40 | H4 | 5Y | 4 | +0.5 | +0.129 ±0.889 | 1.337 | 1.5 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | GER40 | H4 | 10Y | 7 | +2.1 | +0.305 ±0.499 | 2.396 | 1.5 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | US500 | H4 | 5Y | 2 | -0.7 | -0.352 ±0.135 | 0.0 | 0.7 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | US500 | H4 | 10Y | 4 | -0.2 | -0.038 ±0.347 | 0.783 | 0.7 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | XAGUSD | H4 | 5Y | 8 | -4.0 | -0.501 ±0.421 | 0.219 | 4.7 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | XAGUSD | H4 | 10Y | 14 | -3.5 | -0.252 ±0.367 | 0.494 | 4.7 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | ETHUSD | H4 | 5Y | 13 | +1.5 | +0.116 ±0.686 | 1.228 | 2.8 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | ETHUSD | H4 | 10Y | 17 | -4.0 | -0.233 ±0.592 | 0.673 | 8.3 | n<100 ! |
| keltner_d1_trend@v6 | -d1_uptrend | USDJPY | H4 | 5Y | 5 | +2.3 | +0.459 ±0.692 | 6.534 | 0.3 | n<100 |
| keltner_d1_trend@v6 | -d1_uptrend | USDJPY | H4 | 10Y | 11 | +5.3 | +0.477 ±0.560 | 4.024 | 1.3 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | BTCUSD | H4 | 5Y | 20 | +3.9 | +0.197 ±0.614 | 1.421 | 3.9 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | BTCUSD | H4 | 10Y | 31 | +9.0 | +0.291 ±0.621 | 1.557 | 7.6 | n<100 ! |
| keltner_d1_trend@v6 | +d1_mom12_with | XAUUSD | H4 | 5Y | 24 | +3.2 | +0.135 ±0.406 | 1.309 | 5.7 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | XAUUSD | H4 | 10Y | 38 | +2.5 | +0.066 ±0.356 | 1.129 | 7.8 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | NAS100 | H4 | 5Y | 24 | +0.2 | +0.007 ±0.398 | 1.015 | 4.2 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | NAS100 | H4 | 10Y | 46 | -1.4 | -0.030 ±0.247 | 0.934 | 6.0 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | GER40 | H4 | 5Y | 21 | -2.8 | -0.133 ±0.381 | 0.74 | 6.4 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | GER40 | H4 | 10Y | 37 | -8.4 | -0.226 ±0.257 | 0.582 | 12.6 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | US500 | H4 | 5Y | 16 | +1.9 | +0.119 ±0.457 | 1.274 | 2.2 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | US500 | H4 | 10Y | 43 | -2.9 | -0.068 ±0.223 | 0.837 | 6.5 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | XAGUSD | H4 | 5Y | 16 | +9.7 | +0.605 ±0.820 | 2.719 | 3.2 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | XAGUSD | H4 | 10Y | 27 | +14.1 | +0.521 ±0.625 | 2.227 | 4.0 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | ETHUSD | H4 | 5Y | 19 | -2.6 | -0.135 ±0.535 | 0.781 | 4.0 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | ETHUSD | H4 | 10Y | 28 | +3.4 | +0.123 ±0.497 | 1.222 | 4.0 | n<100 ! |
| keltner_d1_trend@v6 | +d1_mom12_with | USDJPY | H4 | 5Y | 23 | +10.0 | +0.437 ±0.431 | 2.736 | 1.5 | n<100 |
| keltner_d1_trend@v6 | +d1_mom12_with | USDJPY | H4 | 10Y | 33 | +4.5 | +0.137 ±0.332 | 1.388 | 6.7 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | BTCUSD | H4 | 5Y | 10 | -5.8 | -0.582 ±0.353 | 0.172 | 5.8 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | BTCUSD | H4 | 10Y | 13 | -2.1 | -0.162 ±0.753 | 0.746 | 6.3 | n<100 ! |
| keltner_d1_trend@v6 | -d1_mom12_with | XAUUSD | H4 | 5Y | 6 | -0.8 | -0.139 ±0.792 | 0.765 | 3.6 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | XAUUSD | H4 | 10Y | 12 | +0.8 | +0.068 ±0.612 | 1.129 | 3.6 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | NAS100 | H4 | 5Y | 4 | +0.9 | +0.230 ±0.656 | 2.09 | 0.8 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | NAS100 | H4 | 10Y | 5 | +1.5 | +0.304 ±0.522 | 2.801 | 0.8 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | GER40 | H4 | 5Y | 4 | +0.4 | +0.100 ±0.852 | 1.261 | 1.5 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | GER40 | H4 | 10Y | 11 | +0.5 | +0.043 ±0.360 | 1.145 | 1.6 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | US500 | H4 | 5Y | 4 | -1.1 | -0.267 ±0.333 | 0.216 | 1.4 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | US500 | H4 | 10Y | 6 | -0.5 | -0.086 ±0.302 | 0.621 | 1.4 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | XAGUSD | H4 | 5Y | 8 | -2.9 | -0.366 ±0.488 | 0.383 | 4.7 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | XAGUSD | H4 | 10Y | 15 | -6.0 | -0.397 ±0.375 | 0.382 | 7.8 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | ETHUSD | H4 | 5Y | 8 | +5.7 | +0.712 ±0.804 | 4.74 | 1.1 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | ETHUSD | H4 | 10Y | 13 | +0.0 | +0.001 ±0.672 | 1.002 | 6.5 | n<100 ! |
| keltner_d1_trend@v6 | -d1_mom12_with | USDJPY | H4 | 5Y | 6 | +1.2 | +0.192 ±0.535 | 2.09 | 0.8 | n<100 |
| keltner_d1_trend@v6 | -d1_mom12_with | USDJPY | H4 | 10Y | 17 | -1.0 | -0.059 ±0.419 | 0.859 | 5.4 | n<100 |

Data warnings:
- keltner_d1_trend@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
