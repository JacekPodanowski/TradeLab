# JOB supertrend-v7-new-markets | backtest | supertrend_ema200_trend@v7 | 2026-10-13 00:34 UTC | 48 runs in 190s
Q: Does supertrend_ema200_trend@v7 (3-ATR stop, H4 agreeing) earn on XAGUSD, ETHUSD, NAS100, US500, GER40, JP225, USDJPY, GBPJPY?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | 3Y | 1853 | +51.1 | +0.028 ±0.056 |  |
| supertrend_ema200_trend@v7 | base | 5Y | 3091 | +50.8 | +0.016 ±0.043 |  |
| supertrend_ema200_trend@v7 | base | 10Y | 5967 | -262.0 | -0.044 ±0.031 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | XAGUSD | H1 | 3Y | 150 | +0.9 | +0.006 ±0.185 | 1.012 | 15.4 |  |
| supertrend_ema200_trend@v7 | base | XAGUSD | H1 | 5Y | 268 | -25.2 | -0.094 ±0.127 | 0.825 | 38.8 |  |
| supertrend_ema200_trend@v7 | base | XAGUSD | H1 | 10Y | 493 | -47.1 | -0.095 ±0.107 | 0.833 | 60.9 |  |
| supertrend_ema200_trend@v7 | base | XAGUSD | H4 | 3Y | 49 | +14.0 | +0.285 ±0.463 | 1.52 | 11.1 | n<100 |
| supertrend_ema200_trend@v7 | base | XAGUSD | H4 | 5Y | 87 | +7.9 | +0.090 ±0.295 | 1.169 | 20.5 | n<100 |
| supertrend_ema200_trend@v7 | base | XAGUSD | H4 | 10Y | 181 | -8.9 | -0.049 ±0.187 | 0.911 | 36.8 |  |
| supertrend_ema200_trend@v7 | base | ETHUSD | H1 | 3Y | 189 | -5.6 | -0.029 ±0.205 | 0.949 | 26.3 |  |
| supertrend_ema200_trend@v7 | base | ETHUSD | H1 | 5Y | 294 | +10.3 | +0.035 ±0.168 | 1.065 | 41.0 |  |
| supertrend_ema200_trend@v7 | base | ETHUSD | H1 | 10Y | 459 | -17.5 | -0.038 ±0.158 | 0.941 | 47.8 | ! |
| supertrend_ema200_trend@v7 | base | ETHUSD | H4 | 3Y | 81 | +9.3 | +0.115 ±0.344 | 1.217 | 8.6 | n<100 |
| supertrend_ema200_trend@v7 | base | ETHUSD | H4 | 5Y | 123 | +25.7 | +0.209 ±0.271 | 1.431 | 8.6 |  |
| supertrend_ema200_trend@v7 | base | ETHUSD | H4 | 10Y | 186 | +41.5 | +0.223 ±0.252 | 1.412 | 23.5 | ! |
| supertrend_ema200_trend@v7 | base | NAS100 | H1 | 3Y | 170 | -12.3 | -0.073 ±0.170 | 0.867 | 27.3 |  |
| supertrend_ema200_trend@v7 | base | NAS100 | H1 | 5Y | 284 | -17.8 | -0.063 ±0.129 | 0.883 | 27.3 |  |
| supertrend_ema200_trend@v7 | base | NAS100 | H1 | 10Y | 564 | -57.0 | -0.101 ±0.085 | 0.811 | 58.8 |  |
| supertrend_ema200_trend@v7 | base | NAS100 | H4 | 3Y | 73 | -4.5 | -0.061 ±0.203 | 0.871 | 9.9 | n<100 |
| supertrend_ema200_trend@v7 | base | NAS100 | H4 | 5Y | 125 | -4.7 | -0.038 ±0.152 | 0.917 | 9.9 |  |
| supertrend_ema200_trend@v7 | base | NAS100 | H4 | 10Y | 233 | -4.3 | -0.019 ±0.118 | 0.96 | 13.4 |  |
| supertrend_ema200_trend@v7 | base | US500 | H1 | 3Y | 161 | -15.7 | -0.098 ±0.166 | 0.813 | 27.7 |  |
| supertrend_ema200_trend@v7 | base | US500 | H1 | 5Y | 271 | -18.4 | -0.068 ±0.130 | 0.866 | 28.7 |  |
| supertrend_ema200_trend@v7 | base | US500 | H1 | 10Y | 555 | -84.0 | -0.151 ±0.083 | 0.719 | 84.1 |  |
| supertrend_ema200_trend@v7 | base | US500 | H4 | 3Y | 72 | +0.9 | +0.013 ±0.217 | 1.03 | 6.1 | n<100 |
| supertrend_ema200_trend@v7 | base | US500 | H4 | 5Y | 115 | -2.8 | -0.024 ±0.166 | 0.946 | 6.1 |  |
| supertrend_ema200_trend@v7 | base | US500 | H4 | 10Y | 232 | -27.8 | -0.120 ±0.117 | 0.761 | 31.0 |  |
| supertrend_ema200_trend@v7 | base | GER40 | H1 | 3Y | 148 | +17.4 | +0.118 ±0.247 | 1.231 | 14.7 |  |
| supertrend_ema200_trend@v7 | base | GER40 | H1 | 5Y | 262 | +13.1 | +0.050 ±0.159 | 1.101 | 19.5 |  |
| supertrend_ema200_trend@v7 | base | GER40 | H1 | 10Y | 539 | -10.4 | -0.019 ±0.113 | 0.963 | 49.4 |  |
| supertrend_ema200_trend@v7 | base | GER40 | H4 | 3Y | 77 | -17.6 | -0.229 ±0.200 | 0.603 | 17.7 | n<100 |
| supertrend_ema200_trend@v7 | base | GER40 | H4 | 5Y | 121 | -13.5 | -0.112 ±0.238 | 0.802 | 19.4 |  |
| supertrend_ema200_trend@v7 | base | GER40 | H4 | 10Y | 234 | -39.4 | -0.168 ±0.148 | 0.701 | 39.4 |  |
| supertrend_ema200_trend@v7 | base | JP225 | H1 | 3Y | 169 | -1.5 | -0.009 ±0.189 | 0.983 | 18.7 |  |
| supertrend_ema200_trend@v7 | base | JP225 | H1 | 5Y | 281 | +1.1 | +0.004 ±0.143 | 1.008 | 20.2 |  |
| supertrend_ema200_trend@v7 | base | JP225 | H1 | 10Y | 565 | -53.2 | -0.094 ±0.093 | 0.819 | 61.5 |  |
| supertrend_ema200_trend@v7 | base | JP225 | H4 | 3Y | 69 | +11.4 | +0.165 ±0.263 | 1.384 | 7.4 | n<100 |
| supertrend_ema200_trend@v7 | base | JP225 | H4 | 5Y | 112 | +1.3 | +0.012 ±0.185 | 1.026 | 14.4 |  |
| supertrend_ema200_trend@v7 | base | JP225 | H4 | 10Y | 224 | -17.1 | -0.076 ±0.143 | 0.85 | 33.9 |  |
| supertrend_ema200_trend@v7 | base | USDJPY | H1 | 3Y | 150 | +46.8 | +0.312 ±0.204 | 1.766 | 6.4 |  |
| supertrend_ema200_trend@v7 | base | USDJPY | H1 | 5Y | 254 | +56.5 | +0.222 ±0.163 | 1.509 | 15.6 |  |
| supertrend_ema200_trend@v7 | base | USDJPY | H1 | 10Y | 534 | +27.7 | +0.052 ±0.104 | 1.106 | 50.2 |  |
| supertrend_ema200_trend@v7 | base | USDJPY | H4 | 3Y | 63 | +18.5 | +0.294 ±0.278 | 1.903 | 3.0 | n<100 |
| supertrend_ema200_trend@v7 | base | USDJPY | H4 | 5Y | 111 | +24.1 | +0.217 ±0.241 | 1.538 | 11.3 |  |
| supertrend_ema200_trend@v7 | base | USDJPY | H4 | 10Y | 216 | +2.5 | +0.011 ±0.149 | 1.025 | 33.0 |  |
| supertrend_ema200_trend@v7 | base | GBPJPY | H1 | 3Y | 158 | -3.2 | -0.020 ±0.174 | 0.959 | 16.3 |  |
| supertrend_ema200_trend@v7 | base | GBPJPY | H1 | 5Y | 266 | +4.6 | +0.017 ±0.138 | 1.036 | 16.3 |  |
| supertrend_ema200_trend@v7 | base | GBPJPY | H1 | 10Y | 542 | +27.4 | +0.051 ±0.096 | 1.108 | 16.3 |  |
| supertrend_ema200_trend@v7 | base | GBPJPY | H4 | 3Y | 74 | -7.8 | -0.105 ±0.229 | 0.789 | 17.0 | n<100 |
| supertrend_ema200_trend@v7 | base | GBPJPY | H4 | 5Y | 117 | -11.3 | -0.096 ±0.167 | 0.794 | 17.0 |  |
| supertrend_ema200_trend@v7 | base | GBPJPY | H4 | 10Y | 210 | +5.6 | +0.027 ±0.161 | 1.058 | 17.0 |  |

Data warnings:
- supertrend_ema200_trend@v7|base|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v7|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
