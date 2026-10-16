# JOB auto-regime-williams_r_trend_pullback-v1 | filter | williams_r_trend_pullback@v1 | 2026-10-16 01:56 UTC | 42 runs in 269s
Q: Does williams_r_trend_pullback@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 | base | 5Y | 528 | +15.4 | +0.029 ±0.100 |  |
| williams_r_trend_pullback@v1 | base | 10Y | 962 | +11.8 | +0.012 ±0.073 |  |
| williams_r_trend_pullback@v1 | +vol_calm | 5Y | 154 | +61.3 | +0.398 ±0.229 | screen ✓ |
| williams_r_trend_pullback@v1 | +vol_calm | 10Y | 271 | +70.7 | +0.261 ±0.163 | screen ✓ |
| williams_r_trend_pullback@v1 | -vol_calm | 5Y | 415 | -30.7 | -0.074 ±0.102 |  |
| williams_r_trend_pullback@v1 | -vol_calm | 10Y | 744 | -53.9 | -0.072 ±0.076 |  |
| williams_r_trend_pullback@v1 | +vol_expanding | 5Y | 129 | +16.3 | +0.126 ±0.192 | screen ✓ |
| williams_r_trend_pullback@v1 | +vol_expanding | 10Y | 272 | +13.3 | +0.049 ±0.129 |  |
| williams_r_trend_pullback@v1 | -vol_expanding | 5Y | 425 | -0.8 | -0.002 ±0.112 |  |
| williams_r_trend_pullback@v1 | -vol_expanding | 10Y | 723 | +7.6 | +0.010 ±0.085 |  |
| williams_r_trend_pullback@v1 | +d1_uptrend | 5Y | 445 | +7.9 | +0.018 ±0.104 |  |
| williams_r_trend_pullback@v1 | +d1_uptrend | 10Y | 733 | +8.1 | +0.011 ±0.081 |  |
| williams_r_trend_pullback@v1 | -d1_uptrend | 5Y | 85 | +6.7 | +0.079 ±0.303 | n<100 |
| williams_r_trend_pullback@v1 | -d1_uptrend | 10Y | 167 | +1.6 | +0.010 ±0.191 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 | base | XAUUSD | H4 | 5Y | 208 | +19.4 | +0.093 ±0.148 | 1.189 | 23.7 |  |
| williams_r_trend_pullback@v1 | base | XAUUSD | H4 | 10Y | 381 | +14.4 | +0.038 ±0.110 | 1.073 | 28.6 |  |
| williams_r_trend_pullback@v1 | base | EURUSD | H4 | 5Y | 169 | -15.8 | -0.094 ±0.167 | 0.831 | 24.0 |  |
| williams_r_trend_pullback@v1 | base | EURUSD | H4 | 10Y | 322 | -17.9 | -0.056 ±0.120 | 0.898 | 27.3 |  |
| williams_r_trend_pullback@v1 | base | BTCUSD | H4 | 5Y | 151 | +11.8 | +0.078 ±0.214 | 1.15 | 11.0 |  |
| williams_r_trend_pullback@v1 | base | BTCUSD | H4 | 10Y | 259 | +15.4 | +0.059 ±0.155 | 1.112 | 21.7 | ! |
| williams_r_trend_pullback@v1 | +vol_calm | XAUUSD | H4 | 5Y | 61 | +27.9 | +0.457 ±0.334 | 2.038 | 4.1 | n<100 |
| williams_r_trend_pullback@v1 | +vol_calm | XAUUSD | H4 | 10Y | 111 | +37.9 | +0.341 ±0.243 | 1.713 | 7.1 |  |
| williams_r_trend_pullback@v1 | +vol_calm | EURUSD | H4 | 5Y | 45 | +3.9 | +0.086 ±0.348 | 1.16 | 4.5 | n<100 |
| williams_r_trend_pullback@v1 | +vol_calm | EURUSD | H4 | 10Y | 83 | +12.1 | +0.146 ±0.277 | 1.275 | 7.2 | n<100 |
| williams_r_trend_pullback@v1 | +vol_calm | BTCUSD | H4 | 5Y | 48 | +29.6 | +0.616 ±0.504 | 2.413 | 5.3 | n<100 |
| williams_r_trend_pullback@v1 | +vol_calm | BTCUSD | H4 | 10Y | 77 | +20.7 | +0.269 ±0.347 | 1.547 | 15.0 | n<100 ! |
| williams_r_trend_pullback@v1 | -vol_calm | XAUUSD | H4 | 5Y | 163 | +4.3 | +0.027 ±0.156 | 1.053 | 24.8 |  |
| williams_r_trend_pullback@v1 | -vol_calm | XAUUSD | H4 | 10Y | 292 | -16.9 | -0.058 ±0.116 | 0.892 | 43.7 |  |
| williams_r_trend_pullback@v1 | -vol_calm | EURUSD | H4 | 5Y | 136 | -17.2 | -0.126 ±0.179 | 0.766 | 22.8 |  |
| williams_r_trend_pullback@v1 | -vol_calm | EURUSD | H4 | 10Y | 254 | -27.6 | -0.109 ±0.125 | 0.797 | 37.2 |  |
| williams_r_trend_pullback@v1 | -vol_calm | BTCUSD | H4 | 5Y | 116 | -17.9 | -0.154 ±0.200 | 0.734 | 17.9 |  |
| williams_r_trend_pullback@v1 | -vol_calm | BTCUSD | H4 | 10Y | 198 | -9.4 | -0.048 ±0.163 | 0.916 | 17.9 | ! |
| williams_r_trend_pullback@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 48 | +13.5 | +0.282 ±0.334 | 1.638 | 4.4 | n<100 |
| williams_r_trend_pullback@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 97 | +6.5 | +0.067 ±0.230 | 1.127 | 12.5 | n<100 |
| williams_r_trend_pullback@v1 | +vol_expanding | EURUSD | H4 | 5Y | 32 | +5.7 | +0.177 ±0.398 | 1.399 | 3.8 | n<100 |
| williams_r_trend_pullback@v1 | +vol_expanding | EURUSD | H4 | 10Y | 74 | +4.8 | +0.065 ±0.233 | 1.144 | 7.1 | n<100 |
| williams_r_trend_pullback@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 49 | -2.9 | -0.059 ±0.285 | 0.882 | 7.0 | n<100 |
| williams_r_trend_pullback@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 101 | +2.1 | +0.020 ±0.211 | 1.041 | 8.1 | ! |
| williams_r_trend_pullback@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 165 | +8.5 | +0.052 ±0.162 | 1.102 | 23.0 |  |
| williams_r_trend_pullback@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 292 | +8.3 | +0.028 ±0.123 | 1.055 | 23.7 |  |
| williams_r_trend_pullback@v1 | -vol_expanding | EURUSD | H4 | 5Y | 145 | -20.5 | -0.141 ±0.176 | 0.752 | 24.9 |  |
| williams_r_trend_pullback@v1 | -vol_expanding | EURUSD | H4 | 10Y | 256 | -15.5 | -0.061 ±0.136 | 0.89 | 25.9 |  |
| williams_r_trend_pullback@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 115 | +11.2 | +0.098 ±0.259 | 1.182 | 12.4 |  |
| williams_r_trend_pullback@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 175 | +14.8 | +0.084 ±0.203 | 1.155 | 22.3 | ! |
| williams_r_trend_pullback@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 185 | +18.1 | +0.098 ±0.156 | 1.2 | 22.8 |  |
| williams_r_trend_pullback@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 312 | +16.4 | +0.053 ±0.122 | 1.103 | 25.6 |  |
| williams_r_trend_pullback@v1 | +d1_uptrend | EURUSD | H4 | 5Y | 133 | -14.6 | -0.110 ±0.168 | 0.799 | 18.8 |  |
| williams_r_trend_pullback@v1 | +d1_uptrend | EURUSD | H4 | 10Y | 225 | -15.9 | -0.071 ±0.136 | 0.871 | 24.0 |  |
| williams_r_trend_pullback@v1 | +d1_uptrend | BTCUSD | H4 | 5Y | 127 | +4.4 | +0.035 ±0.223 | 1.066 | 9.4 |  |
| williams_r_trend_pullback@v1 | +d1_uptrend | BTCUSD | H4 | 10Y | 196 | +7.6 | +0.039 ±0.174 | 1.074 | 14.3 | ! |
| williams_r_trend_pullback@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 23 | +1.2 | +0.050 ±0.477 | 1.099 | 4.1 | n<100 |
| williams_r_trend_pullback@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 47 | +1.8 | +0.037 ±0.312 | 1.074 | 7.1 | n<100 |
| williams_r_trend_pullback@v1 | -d1_uptrend | EURUSD | H4 | 5Y | 37 | -0.8 | -0.021 ±0.469 | 0.962 | 10.1 | n<100 |
| williams_r_trend_pullback@v1 | -d1_uptrend | EURUSD | H4 | 10Y | 77 | +2.7 | +0.035 ±0.285 | 1.068 | 10.1 | n<100 |
| williams_r_trend_pullback@v1 | -d1_uptrend | BTCUSD | H4 | 5Y | 25 | +6.4 | +0.254 ±0.635 | 1.495 | 5.5 | n<100 |
| williams_r_trend_pullback@v1 | -d1_uptrend | BTCUSD | H4 | 10Y | 43 | -2.8 | -0.066 ±0.423 | 0.896 | 13.6 | n<100 ! |

Data warnings:
- williams_r_trend_pullback@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
