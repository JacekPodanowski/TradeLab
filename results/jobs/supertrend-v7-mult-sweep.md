# JOB supertrend-v7-mult-sweep | sweep | supertrend_ema200_trend@v7 | 2026-10-14 01:04 UTC | 32 runs in 143s
Q: Does supertrend_ema200_trend@v7 earn more with a Supertrend band of 2.0, 3.0, 4.0 or 5.0?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | 5Y | 755 | +105.9 | +0.140 ±0.110 | screen ✓ |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | 10Y | 1312 | +224.7 | +0.171 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v7 | st_mult=2.0 | 5Y | 1202 | +148.0 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v7 | st_mult=2.0 | 10Y | 2135 | +234.9 | +0.110 ±0.055 | screen ✓ |
| supertrend_ema200_trend@v7 | st_mult=4.0 | 5Y | 559 | +40.5 | +0.072 ±0.142 |  |
| supertrend_ema200_trend@v7 | st_mult=4.0 | 10Y | 962 | +61.5 | +0.064 ±0.113 | screen ✓ |
| supertrend_ema200_trend@v7 | st_mult=5.0 | 5Y | 400 | +77.6 | +0.194 ±0.212 | screen ✓ |
| supertrend_ema200_trend@v7 | st_mult=5.0 | 10Y | 679 | +130.1 | +0.192 ±0.161 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | BTCUSD | H1 | 5Y | 282 | +46.4 | +0.165 ±0.217 | 1.304 | 19.2 |  |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | BTCUSD | H1 | 10Y | 429 | +96.9 | +0.226 ±0.198 | 1.392 | 20.8 | ! |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | BTCUSD | H4 | 5Y | 118 | -0.7 | -0.006 ±0.223 | 0.989 | 17.3 |  |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | XAUUSD | H1 | 5Y | 251 | +41.5 | +0.166 ±0.164 | 1.347 | 22.1 |  |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | XAUUSD | H1 | 10Y | 485 | +73.9 | +0.152 ±0.132 | 1.308 | 22.2 |  |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | XAUUSD | H4 | 5Y | 104 | +18.6 | +0.179 ±0.262 | 1.374 | 10.4 |  |
| supertrend_ema200_trend@v7 | base (st_mult=3.0) | XAUUSD | H4 | 10Y | 216 | +19.2 | +0.089 ±0.174 | 1.18 | 16.7 |  |
| supertrend_ema200_trend@v7 | st_mult=2.0 | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v7 | st_mult=2.0 | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v7 | st_mult=2.0 | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v7 | st_mult=2.0 | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v7 | st_mult=2.0 | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v7 | st_mult=2.0 | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v7 | st_mult=2.0 | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v7 | st_mult=2.0 | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v7 | st_mult=4.0 | BTCUSD | H1 | 5Y | 208 | -9.0 | -0.043 ±0.209 | 0.932 | 36.9 |  |
| supertrend_ema200_trend@v7 | st_mult=4.0 | BTCUSD | H1 | 10Y | 317 | +1.3 | +0.004 ±0.183 | 1.006 | 47.5 | ! |
| supertrend_ema200_trend@v7 | st_mult=4.0 | BTCUSD | H4 | 5Y | 86 | +14.7 | +0.171 ±0.402 | 1.314 | 9.6 | n<100 |
| supertrend_ema200_trend@v7 | st_mult=4.0 | BTCUSD | H4 | 10Y | 136 | +42.3 | +0.311 ±0.408 | 1.491 | 15.0 | ! |
| supertrend_ema200_trend@v7 | st_mult=4.0 | XAUUSD | H1 | 5Y | 187 | +23.7 | +0.127 ±0.244 | 1.216 | 23.2 |  |
| supertrend_ema200_trend@v7 | st_mult=4.0 | XAUUSD | H1 | 10Y | 340 | +29.9 | +0.088 ±0.179 | 1.145 | 26.8 |  |
| supertrend_ema200_trend@v7 | st_mult=4.0 | XAUUSD | H4 | 5Y | 78 | +11.1 | +0.142 ±0.441 | 1.25 | 13.6 | n<100 |
| supertrend_ema200_trend@v7 | st_mult=4.0 | XAUUSD | H4 | 10Y | 169 | -11.9 | -0.070 ±0.239 | 0.884 | 37.0 |  |
| supertrend_ema200_trend@v7 | st_mult=5.0 | BTCUSD | H1 | 5Y | 149 | +11.9 | +0.080 ±0.340 | 1.116 | 28.9 |  |
| supertrend_ema200_trend@v7 | st_mult=5.0 | BTCUSD | H1 | 10Y | 226 | +23.2 | +0.103 ±0.272 | 1.14 | 28.9 | ! |
| supertrend_ema200_trend@v7 | st_mult=5.0 | BTCUSD | H4 | 5Y | 61 | +17.4 | +0.284 ±0.540 | 1.455 | 9.4 | n<100 |
| supertrend_ema200_trend@v7 | st_mult=5.0 | BTCUSD | H4 | 10Y | 94 | +48.6 | +0.517 ±0.521 | 1.796 | 9.4 | n<100 ! |
| supertrend_ema200_trend@v7 | st_mult=5.0 | XAUUSD | H1 | 5Y | 131 | +9.7 | +0.074 ±0.289 | 1.114 | 22.9 |  |
| supertrend_ema200_trend@v7 | st_mult=5.0 | XAUUSD | H1 | 10Y | 244 | +10.5 | +0.043 ±0.222 | 1.066 | 28.0 |  |
| supertrend_ema200_trend@v7 | st_mult=5.0 | XAUUSD | H4 | 5Y | 59 | +38.7 | +0.656 ±0.784 | 2.157 | 6.9 | n<100 |
| supertrend_ema200_trend@v7 | st_mult=5.0 | XAUUSD | H4 | 10Y | 115 | +47.7 | +0.415 ±0.465 | 1.692 | 9.2 |  |

Data warnings:
- supertrend_ema200_trend@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_mult=2.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_mult=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_mult=4.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_mult=4.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_mult=5.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_mult=5.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
