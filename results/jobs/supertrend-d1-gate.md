# JOB supertrend-d1-gate | filter | supertrend_ema200_trend@v9 | 2026-10-16 06:58 UTC | 60 runs in 386s
Q: Do supertrend_ema200_trend v9's flips against the daily trend (the 200-day SMA, the 12-month return) earn less?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | 3Y | 765 | +133.1 | +0.174 ±0.091 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 5Y | 1202 | +148.0 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 10Y | 2135 | +234.9 | +0.110 ±0.055 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_sma200_with | 3Y | 502 | +82.8 | +0.165 ±0.112 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_sma200_with | 5Y | 734 | +80.4 | +0.109 ±0.085 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_sma200_with | 10Y | 1256 | +186.9 | +0.149 ±0.075 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_sma200_with | 3Y | 272 | +56.3 | +0.207 ±0.156 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_sma200_with | 5Y | 414 | +76.6 | +0.185 ±0.118 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_sma200_with | 10Y | 737 | +36.1 | +0.049 ±0.085 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom12_with | 3Y | 468 | +115.7 | +0.247 ±0.121 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom12_with | 5Y | 672 | +114.1 | +0.170 ±0.094 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom12_with | 10Y | 1114 | +202.4 | +0.182 ±0.083 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom12_with | 3Y | 306 | +23.5 | +0.077 ±0.137 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom12_with | 5Y | 457 | +38.7 | +0.085 ±0.103 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom12_with | 10Y | 842 | +11.3 | +0.013 ±0.076 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 3Y | 286 | +60.2 | +0.210 ±0.167 | 1.524 | 8.4 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 3Y | 120 | +15.5 | +0.129 ±0.241 | 1.338 | 8.4 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 3Y | 252 | +35.6 | +0.141 ±0.136 | 1.363 | 13.4 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 3Y | 107 | +21.8 | +0.204 ±0.223 | 1.546 | 6.8 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | BTCUSD | H1 | 3Y | 175 | +19.5 | +0.111 ±0.203 | 1.263 | 12.5 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | BTCUSD | H1 | 5Y | 225 | +21.8 | +0.097 ±0.170 | 1.228 | 12.5 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | BTCUSD | H1 | 10Y | 384 | +62.0 | +0.162 ±0.160 | 1.352 | 12.5 | ! |
| supertrend_ema200_trend@v9 | +d1_sma200_with | BTCUSD | H4 | 3Y | 81 | +6.3 | +0.078 ±0.284 | 1.189 | 7.3 | n<100 |
| supertrend_ema200_trend@v9 | +d1_sma200_with | BTCUSD | H4 | 5Y | 115 | +5.1 | +0.045 ±0.221 | 1.106 | 11.4 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | BTCUSD | H4 | 10Y | 207 | +28.7 | +0.139 ±0.209 | 1.314 | 11.4 | ! |
| supertrend_ema200_trend@v9 | +d1_sma200_with | XAUUSD | H1 | 3Y | 163 | +23.7 | +0.145 ±0.173 | 1.35 | 12.8 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | XAUUSD | H1 | 5Y | 261 | +20.2 | +0.077 ±0.124 | 1.192 | 17.2 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | XAUUSD | H1 | 10Y | 442 | +37.0 | +0.084 ±0.096 | 1.208 | 17.2 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | XAUUSD | H4 | 3Y | 83 | +33.4 | +0.403 ±0.288 | 2.253 | 6.1 | n<100 |
| supertrend_ema200_trend@v9 | +d1_sma200_with | XAUUSD | H4 | 5Y | 133 | +33.2 | +0.250 ±0.200 | 1.722 | 7.2 |  |
| supertrend_ema200_trend@v9 | +d1_sma200_with | XAUUSD | H4 | 10Y | 223 | +59.2 | +0.266 ±0.171 | 1.768 | 7.2 |  |
| supertrend_ema200_trend@v9 | -d1_sma200_with | BTCUSD | H1 | 3Y | 113 | +40.5 | +0.358 ±0.282 | 1.983 | 5.2 |  |
| supertrend_ema200_trend@v9 | -d1_sma200_with | BTCUSD | H1 | 5Y | 160 | +61.5 | +0.384 ±0.228 | 2.15 | 5.2 |  |
| supertrend_ema200_trend@v9 | -d1_sma200_with | BTCUSD | H1 | 10Y | 255 | +32.5 | +0.127 ±0.170 | 1.284 | 37.1 | ! |
| supertrend_ema200_trend@v9 | -d1_sma200_with | BTCUSD | H4 | 3Y | 41 | +9.7 | +0.238 ±0.438 | 1.715 | 6.1 | n<100 |
| supertrend_ema200_trend@v9 | -d1_sma200_with | BTCUSD | H4 | 5Y | 50 | +10.0 | +0.200 ±0.376 | 1.58 | 6.1 | n<100 |
| supertrend_ema200_trend@v9 | -d1_sma200_with | BTCUSD | H4 | 10Y | 77 | +11.0 | +0.143 ±0.304 | 1.337 | 8.5 | n<100 ! |
| supertrend_ema200_trend@v9 | -d1_sma200_with | XAUUSD | H1 | 3Y | 91 | +12.5 | +0.137 ±0.215 | 1.405 | 10.8 | n<100 |
| supertrend_ema200_trend@v9 | -d1_sma200_with | XAUUSD | H1 | 5Y | 153 | +12.3 | +0.080 ±0.156 | 1.224 | 10.8 |  |
| supertrend_ema200_trend@v9 | -d1_sma200_with | XAUUSD | H1 | 10Y | 307 | +4.1 | +0.013 ±0.115 | 1.032 | 30.7 |  |
| supertrend_ema200_trend@v9 | -d1_sma200_with | XAUUSD | H4 | 3Y | 27 | -6.4 | -0.236 ±0.346 | 0.563 | 9.4 | n<100 |
| supertrend_ema200_trend@v9 | -d1_sma200_with | XAUUSD | H4 | 5Y | 51 | -7.3 | -0.142 ±0.215 | 0.666 | 9.4 | n<100 |
| supertrend_ema200_trend@v9 | -d1_sma200_with | XAUUSD | H4 | 10Y | 98 | -11.4 | -0.116 ±0.152 | 0.722 | 15.7 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H1 | 3Y | 163 | +31.6 | +0.194 ±0.218 | 1.473 | 6.5 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H4 | 3Y | 66 | +23.2 | +0.351 ±0.400 | 1.997 | 4.0 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H1 | 3Y | 156 | +27.6 | +0.177 ±0.167 | 1.443 | 9.5 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H4 | 3Y | 83 | +33.4 | +0.403 ±0.288 | 2.253 | 6.1 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H1 | 3Y | 125 | +28.4 | +0.227 ±0.256 | 1.586 | 6.9 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H1 | 5Y | 161 | +40.8 | +0.254 ±0.216 | 1.662 | 6.9 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H1 | 10Y | 276 | +28.6 | +0.104 ±0.166 | 1.222 | 22.2 | ! |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H4 | 3Y | 56 | -7.2 | -0.128 ±0.208 | 0.698 | 9.7 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H4 | 5Y | 73 | -9.8 | -0.134 ±0.181 | 0.686 | 12.3 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H4 | 10Y | 123 | -9.1 | -0.074 ±0.180 | 0.84 | 14.4 | ! |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H1 | 3Y | 98 | +8.6 | +0.088 ±0.227 | 1.237 | 10.8 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H1 | 5Y | 165 | +13.2 | +0.080 ±0.159 | 1.223 | 10.8 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H1 | 10Y | 327 | -9.0 | -0.028 ±0.102 | 0.931 | 39.8 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H4 | 3Y | 27 | -6.4 | -0.236 ±0.346 | 0.563 | 9.4 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H4 | 5Y | 58 | -5.6 | -0.096 ±0.210 | 0.771 | 9.4 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H4 | 10Y | 116 | +0.8 | +0.007 ±0.160 | 1.018 | 9.4 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_sma200_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_sma200_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_sma200_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_sma200_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
