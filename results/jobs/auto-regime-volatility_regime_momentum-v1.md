# JOB auto-regime-volatility_regime_momentum-v1 | filter | volatility_regime_momentum@v1 | 2026-10-15 13:23 UTC | 84 runs in 569s
Q: Does volatility_regime_momentum@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 | base | 5Y | 377 | +15.1 | +0.040 ±0.040 | screen ✓ |
| volatility_regime_momentum@v1 | base | 10Y | 689 | +3.9 | +0.006 ±0.029 |  |
| volatility_regime_momentum@v1 | +vol_calm | 5Y | 210 | +11.9 | +0.057 ±0.046 | screen ✓ |
| volatility_regime_momentum@v1 | +vol_calm | 10Y | 375 | +13.3 | +0.036 ±0.035 | screen ✓ |
| volatility_regime_momentum@v1 | -vol_calm | 5Y | 365 | +16.5 | +0.045 ±0.040 | screen ✓ |
| volatility_regime_momentum@v1 | -vol_calm | 10Y | 657 | +8.6 | +0.013 ±0.030 |  |
| volatility_regime_momentum@v1 | +vol_expanding | 5Y | 243 | +11.4 | +0.047 ±0.052 | screen ✓ |
| volatility_regime_momentum@v1 | +vol_expanding | 10Y | 428 | +4.7 | +0.011 ±0.039 |  |
| volatility_regime_momentum@v1 | -vol_expanding | 5Y | 331 | +12.3 | +0.037 ±0.039 | screen ✓ |
| volatility_regime_momentum@v1 | -vol_expanding | 10Y | 603 | +9.7 | +0.016 ±0.029 | screen ✓ |
| volatility_regime_momentum@v1 | +d1_uptrend | 5Y | 377 | +15.1 | +0.040 ±0.040 | screen ✓ |
| volatility_regime_momentum@v1 | +d1_uptrend | 10Y | 689 | +3.6 | +0.005 ±0.029 |  |
| volatility_regime_momentum@v1 | -d1_uptrend | 5Y | 24 | +0.3 | +0.011 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | 10Y | 47 | -2.1 | -0.045 ±0.117 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 | base | XAUUSD | H4 | 5Y | 82 | +5.0 | +0.061 ±0.100 | 1.311 | 3.8 | n<100 |
| volatility_regime_momentum@v1 | base | XAUUSD | H4 | 10Y | 137 | +0.3 | +0.002 ±0.076 | 1.01 | 8.2 |  |
| volatility_regime_momentum@v1 | base | EURUSD | H4 | 5Y | 53 | +1.8 | +0.034 ±0.086 | 1.242 | 1.4 | n<100 |
| volatility_regime_momentum@v1 | base | EURUSD | H4 | 10Y | 96 | +3.4 | +0.035 ±0.070 | 1.235 | 2.2 | n<100 |
| volatility_regime_momentum@v1 | base | USDJPY | H4 | 5Y | 71 | +1.1 | +0.015 ±0.095 | 1.081 | 2.9 | n<100 |
| volatility_regime_momentum@v1 | base | USDJPY | H4 | 10Y | 110 | -5.6 | -0.051 ±0.075 | 0.766 | 8.0 |  |
| volatility_regime_momentum@v1 | base | NAS100 | H4 | 5Y | 67 | +2.9 | +0.043 ±0.085 | 1.287 | 2.0 | n<100 |
| volatility_regime_momentum@v1 | base | NAS100 | H4 | 10Y | 139 | +1.5 | +0.011 ±0.062 | 1.063 | 5.7 |  |
| volatility_regime_momentum@v1 | base | US500 | H4 | 5Y | 64 | +1.7 | +0.026 ±0.092 | 1.158 | 2.7 | n<100 |
| volatility_regime_momentum@v1 | base | US500 | H4 | 10Y | 127 | -0.5 | -0.004 ±0.063 | 0.975 | 5.0 |  |
| volatility_regime_momentum@v1 | base | XTIUSD | H4 | 5Y | 40 | +2.7 | +0.067 ±0.129 | 1.392 | 3.1 | n<100 |
| volatility_regime_momentum@v1 | base | XTIUSD | H4 | 10Y | 80 | +4.8 | +0.060 ±0.085 | 1.382 | 3.2 | n<100 ! |
| volatility_regime_momentum@v1 | +vol_calm | XAUUSD | H4 | 5Y | 35 | -1.7 | -0.050 ±0.144 | 0.781 | 4.4 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | XAUUSD | H4 | 10Y | 58 | +0.4 | +0.008 ±0.111 | 1.037 | 4.6 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | EURUSD | H4 | 5Y | 28 | -0.3 | -0.009 ±0.113 | 0.93 | 1.8 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | EURUSD | H4 | 10Y | 43 | +1.2 | +0.028 ±0.093 | 1.216 | 1.8 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | USDJPY | H4 | 5Y | 39 | +3.9 | +0.100 ±0.111 | 1.817 | 1.2 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | USDJPY | H4 | 10Y | 57 | +0.8 | +0.015 ±0.096 | 1.088 | 4.0 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | NAS100 | H4 | 5Y | 47 | +5.0 | +0.107 ±0.077 | 2.367 | 0.7 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | NAS100 | H4 | 10Y | 91 | +4.6 | +0.051 ±0.066 | 1.412 | 3.7 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | US500 | H4 | 5Y | 47 | +2.5 | +0.053 ±0.089 | 1.432 | 1.9 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | US500 | H4 | 10Y | 89 | +1.6 | +0.018 ±0.065 | 1.13 | 4.2 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | XTIUSD | H4 | 5Y | 14 | +2.4 | +0.175 ±0.188 | 2.618 | 1.0 | n<100 |
| volatility_regime_momentum@v1 | +vol_calm | XTIUSD | H4 | 10Y | 37 | +4.6 | +0.125 ±0.114 | 2.09 | 2.1 | n<100 ! |
| volatility_regime_momentum@v1 | -vol_calm | XAUUSD | H4 | 5Y | 79 | +5.9 | +0.074 ±0.101 | 1.389 | 3.6 | n<100 |
| volatility_regime_momentum@v1 | -vol_calm | XAUUSD | H4 | 10Y | 131 | +1.9 | +0.014 ±0.077 | 1.066 | 6.7 |  |
| volatility_regime_momentum@v1 | -vol_calm | EURUSD | H4 | 5Y | 54 | +1.3 | +0.024 ±0.088 | 1.168 | 1.3 | n<100 |
| volatility_regime_momentum@v1 | -vol_calm | EURUSD | H4 | 10Y | 96 | +2.9 | +0.030 ±0.071 | 1.197 | 2.1 | n<100 |
| volatility_regime_momentum@v1 | -vol_calm | USDJPY | H4 | 5Y | 68 | +1.1 | +0.016 ±0.099 | 1.085 | 2.4 | n<100 |
| volatility_regime_momentum@v1 | -vol_calm | USDJPY | H4 | 10Y | 104 | -3.5 | -0.034 ±0.077 | 0.837 | 5.9 |  |
| volatility_regime_momentum@v1 | -vol_calm | NAS100 | H4 | 5Y | 65 | +2.7 | +0.042 ±0.088 | 1.272 | 2.4 | n<100 |
| volatility_regime_momentum@v1 | -vol_calm | NAS100 | H4 | 10Y | 134 | +2.1 | +0.016 ±0.064 | 1.094 | 5.1 |  |
| volatility_regime_momentum@v1 | -vol_calm | US500 | H4 | 5Y | 59 | +3.0 | +0.051 ±0.091 | 1.349 | 2.3 | n<100 |
| volatility_regime_momentum@v1 | -vol_calm | US500 | H4 | 10Y | 115 | +0.1 | +0.001 ±0.068 | 1.006 | 6.3 |  |
| volatility_regime_momentum@v1 | -vol_calm | XTIUSD | H4 | 5Y | 40 | +2.5 | +0.062 ±0.128 | 1.362 | 3.1 | n<100 |
| volatility_regime_momentum@v1 | -vol_calm | XTIUSD | H4 | 10Y | 77 | +5.0 | +0.065 ±0.086 | 1.42 | 3.1 | n<100 ! |
| volatility_regime_momentum@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 56 | +3.5 | +0.063 ±0.125 | 1.3 | 3.6 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 92 | +3.3 | +0.036 ±0.095 | 1.167 | 5.6 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | EURUSD | H4 | 5Y | 31 | +1.2 | +0.037 ±0.134 | 1.216 | 2.1 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | EURUSD | H4 | 10Y | 61 | -0.1 | -0.001 ±0.096 | 0.993 | 4.1 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | USDJPY | H4 | 5Y | 46 | +1.4 | +0.030 ±0.121 | 1.168 | 2.7 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | USDJPY | H4 | 10Y | 65 | -2.3 | -0.036 ±0.100 | 0.828 | 4.7 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | NAS100 | H4 | 5Y | 45 | +3.8 | +0.085 ±0.112 | 1.576 | 1.1 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | NAS100 | H4 | 10Y | 86 | +0.1 | +0.001 ±0.087 | 1.005 | 4.8 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | US500 | H4 | 5Y | 39 | +1.6 | +0.041 ±0.120 | 1.241 | 3.5 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | US500 | H4 | 10Y | 73 | +1.1 | +0.015 ±0.090 | 1.084 | 3.5 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | XTIUSD | H4 | 5Y | 26 | -0.1 | -0.002 ±0.169 | 0.99 | 3.5 | n<100 |
| volatility_regime_momentum@v1 | +vol_expanding | XTIUSD | H4 | 10Y | 51 | +2.6 | +0.051 ±0.112 | 1.295 | 3.5 | n<100 ! |
| volatility_regime_momentum@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 66 | +2.3 | +0.035 ±0.102 | 1.19 | 5.3 | n<100 |
| volatility_regime_momentum@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 112 | +1.0 | +0.009 ±0.075 | 1.049 | 6.3 |  |
| volatility_regime_momentum@v1 | -vol_expanding | EURUSD | H4 | 5Y | 47 | +1.2 | +0.025 ±0.091 | 1.183 | 1.8 | n<100 |
| volatility_regime_momentum@v1 | -vol_expanding | EURUSD | H4 | 10Y | 83 | +2.4 | +0.029 ±0.073 | 1.201 | 2.3 | n<100 |
| volatility_regime_momentum@v1 | -vol_expanding | USDJPY | H4 | 5Y | 64 | +2.9 | +0.045 ±0.090 | 1.304 | 1.6 | n<100 |
| volatility_regime_momentum@v1 | -vol_expanding | USDJPY | H4 | 10Y | 100 | -1.6 | -0.016 ±0.074 | 0.911 | 6.5 |  |
| volatility_regime_momentum@v1 | -vol_expanding | NAS100 | H4 | 5Y | 65 | +4.4 | +0.068 ±0.081 | 1.534 | 1.5 | n<100 |
| volatility_regime_momentum@v1 | -vol_expanding | NAS100 | H4 | 10Y | 125 | +5.6 | +0.045 ±0.060 | 1.319 | 3.1 |  |
| volatility_regime_momentum@v1 | -vol_expanding | US500 | H4 | 5Y | 61 | +0.1 | +0.001 ±0.094 | 1.007 | 3.6 | n<100 |
| volatility_regime_momentum@v1 | -vol_expanding | US500 | H4 | 10Y | 120 | -1.0 | -0.008 ±0.063 | 0.953 | 6.1 |  |
| volatility_regime_momentum@v1 | -vol_expanding | XTIUSD | H4 | 5Y | 28 | +1.4 | +0.051 ±0.116 | 1.404 | 2.2 | n<100 |
| volatility_regime_momentum@v1 | -vol_expanding | XTIUSD | H4 | 10Y | 63 | +3.2 | +0.051 ±0.081 | 1.394 | 2.2 | n<100 ! |
| volatility_regime_momentum@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 82 | +5.0 | +0.061 ±0.100 | 1.311 | 3.8 | n<100 |
| volatility_regime_momentum@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 137 | +0.3 | +0.002 ±0.076 | 1.01 | 8.2 |  |
| volatility_regime_momentum@v1 | +d1_uptrend | EURUSD | H4 | 5Y | 53 | +1.8 | +0.034 ±0.086 | 1.242 | 1.4 | n<100 |
| volatility_regime_momentum@v1 | +d1_uptrend | EURUSD | H4 | 10Y | 96 | +3.1 | +0.033 ±0.070 | 1.216 | 2.2 | n<100 |
| volatility_regime_momentum@v1 | +d1_uptrend | USDJPY | H4 | 5Y | 71 | +1.1 | +0.015 ±0.095 | 1.081 | 2.9 | n<100 |
| volatility_regime_momentum@v1 | +d1_uptrend | USDJPY | H4 | 10Y | 110 | -5.6 | -0.051 ±0.075 | 0.766 | 8.0 |  |
| volatility_regime_momentum@v1 | +d1_uptrend | NAS100 | H4 | 5Y | 67 | +2.9 | +0.043 ±0.085 | 1.287 | 2.0 | n<100 |
| volatility_regime_momentum@v1 | +d1_uptrend | NAS100 | H4 | 10Y | 139 | +1.5 | +0.011 ±0.062 | 1.063 | 5.7 |  |
| volatility_regime_momentum@v1 | +d1_uptrend | US500 | H4 | 5Y | 64 | +1.7 | +0.026 ±0.092 | 1.158 | 2.7 | n<100 |
| volatility_regime_momentum@v1 | +d1_uptrend | US500 | H4 | 10Y | 127 | -0.5 | -0.004 ±0.063 | 0.975 | 5.0 |  |
| volatility_regime_momentum@v1 | +d1_uptrend | XTIUSD | H4 | 5Y | 40 | +2.7 | +0.067 ±0.129 | 1.392 | 3.1 | n<100 |
| volatility_regime_momentum@v1 | +d1_uptrend | XTIUSD | H4 | 10Y | 80 | +4.8 | +0.060 ±0.085 | 1.382 | 3.2 | n<100 ! |
| volatility_regime_momentum@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 8 | -1.5 | -0.188 ±0.329 | 0.379 | 1.5 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 9 | -1.9 | -0.211 ±0.292 | 0.326 | 1.9 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | EURUSD | H4 | 5Y | 4 | +0.8 | +0.212 ±0.422 | 3.046 | 0.4 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | EURUSD | H4 | 10Y | 7 | +0.5 | +0.076 ±0.251 | 1.72 | 0.4 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | USDJPY | H4 | 5Y | 3 | +0.6 | +0.186 ±0.519 | 3.174 | 0.3 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | USDJPY | H4 | 10Y | 15 | -0.3 | -0.017 ±0.254 | 0.931 | 1.9 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | NAS100 | H4 | 5Y | 1 | +0.4 | +0.407 | - | 0.0 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | NAS100 | H4 | 10Y | 2 | -0.2 | -0.085 ±0.810 | 0.706 | 0.6 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | US500 | H4 | 5Y | 1 | -0.5 | -0.479 | 0.0 | 0.5 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | US500 | H4 | 10Y | 3 | -1.2 | -0.401 ±0.374 | 0.02 | 1.2 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | XTIUSD | H4 | 5Y | 7 | +0.4 | +0.061 ±0.254 | 1.417 | 0.9 | n<100 |
| volatility_regime_momentum@v1 | -d1_uptrend | XTIUSD | H4 | 10Y | 11 | +0.9 | +0.079 ±0.161 | 1.805 | 0.9 | n<100 ! |

Data warnings:
- volatility_regime_momentum@v1|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|+vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|-vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|+vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|-vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|+d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|-d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
