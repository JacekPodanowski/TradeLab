# JOB supertrend-v12-sides | filter | supertrend_ema200_trend@v12 | 2026-10-18 00:56 UTC | 60 runs in 555s
Q: Do supertrend v12's gated shorts earn, or do its longs carry the edge?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | 3Y | 468 | +115.7 | +0.247 ±0.121 | +3.24 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 5Y | 672 | +114.1 | +0.170 ±0.094 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v12 | base | 10Y | 1114 | +202.4 | +0.182 ±0.083 | +3.36 | screen ✓ |
| supertrend_ema200_trend@v12 | +long_only | 3Y | 443 | +108.1 | +0.244 ±0.125 | +3.14 | screen ✓ |
| supertrend_ema200_trend@v12 | +long_only | 5Y | 505 | +116.2 | +0.230 ±0.113 | +3.26 | screen ✓ |
| supertrend_ema200_trend@v12 | +long_only | 10Y | 813 | +182.6 | +0.225 ±0.095 | +3.59 | screen ✓ |
| supertrend_ema200_trend@v12 | -long_only | 3Y | 25 | +7.6 | +0.305 ±0.499 | +0.87 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | 5Y | 167 | -2.1 | -0.013 ±0.158 | -0.12 |  |
| supertrend_ema200_trend@v12 | -long_only | 10Y | 301 | +19.8 | +0.066 ±0.170 | +0.63 |  |
| supertrend_ema200_trend@v12 | +strong_long | 3Y | 395 | +117.7 | +0.298 ±0.135 | +3.53 | screen ✓ |
| supertrend_ema200_trend@v12 | +strong_long | 5Y | 403 | +121.2 | +0.301 ±0.133 | +3.60 | screen ✓ |
| supertrend_ema200_trend@v12 | +strong_long | 10Y | 656 | +164.3 | +0.250 ±0.107 | +3.61 | screen ✓ |
| supertrend_ema200_trend@v12 | -strong_long | 3Y | 73 | -2.0 | -0.027 ±0.255 | -0.16 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | 5Y | 269 | -7.1 | -0.027 ±0.119 | -0.34 |  |
| supertrend_ema200_trend@v12 | -strong_long | 10Y | 458 | +38.1 | +0.083 ±0.132 | +1.00 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 3Y | 163 | +31.6 | +0.194 ±0.218 | 1.473 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v12 | base | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 3Y | 66 | +23.2 | +0.351 ±0.400 | 1.997 | 4.0 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | base | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 3Y | 156 | +27.6 | +0.177 ±0.167 | 1.443 | 9.5 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 3Y | 83 | +33.4 | +0.403 ±0.288 | 2.253 | 6.1 | n<100 |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v12 | base | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v12 | +long_only | BTCUSD | H1 | 3Y | 145 | +27.5 | +0.190 ±0.235 | 1.467 | 5.6 |  |
| supertrend_ema200_trend@v12 | +long_only | BTCUSD | H1 | 5Y | 152 | +27.7 | +0.182 ±0.225 | 1.458 | 5.6 |  |
| supertrend_ema200_trend@v12 | +long_only | BTCUSD | H1 | 10Y | 261 | +34.7 | +0.133 ±0.181 | 1.287 | 16.2 | ! |
| supertrend_ema200_trend@v12 | +long_only | BTCUSD | H4 | 3Y | 59 | +19.6 | +0.332 ±0.433 | 1.885 | 4.0 | n<100 |
| supertrend_ema200_trend@v12 | +long_only | BTCUSD | H4 | 5Y | 60 | +19.0 | +0.317 ±0.426 | 1.836 | 4.2 | n<100 |
| supertrend_ema200_trend@v12 | +long_only | BTCUSD | H4 | 10Y | 106 | +40.9 | +0.386 ±0.311 | 2.026 | 5.0 | ! |
| supertrend_ema200_trend@v12 | +long_only | XAUUSD | H1 | 3Y | 156 | +27.6 | +0.177 ±0.167 | 1.443 | 9.5 |  |
| supertrend_ema200_trend@v12 | +long_only | XAUUSD | H1 | 5Y | 192 | +35.1 | +0.183 ±0.149 | 1.47 | 10.9 |  |
| supertrend_ema200_trend@v12 | +long_only | XAUUSD | H1 | 10Y | 291 | +58.3 | +0.200 ±0.129 | 1.525 | 10.9 |  |
| supertrend_ema200_trend@v12 | +long_only | XAUUSD | H4 | 3Y | 83 | +33.4 | +0.403 ±0.288 | 2.253 | 6.1 | n<100 |
| supertrend_ema200_trend@v12 | +long_only | XAUUSD | H4 | 5Y | 101 | +34.3 | +0.340 ±0.246 | 2.041 | 8.2 |  |
| supertrend_ema200_trend@v12 | +long_only | XAUUSD | H4 | 10Y | 155 | +48.7 | +0.314 ±0.226 | 1.933 | 8.2 |  |
| supertrend_ema200_trend@v12 | -long_only | BTCUSD | H1 | 3Y | 18 | +4.0 | +0.224 ±0.577 | 1.525 | 2.7 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | BTCUSD | H1 | 5Y | 54 | +14.5 | +0.268 ±0.372 | 1.692 | 4.2 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | BTCUSD | H1 | 10Y | 90 | +29.6 | +0.329 ±0.399 | 1.824 | 12.3 | n<100 ! |
| supertrend_ema200_trend@v12 | -long_only | BTCUSD | H4 | 3Y | 7 | +3.6 | +0.512 ±1.053 | 4.22 | 1.1 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | BTCUSD | H4 | 5Y | 29 | +2.6 | +0.091 ±0.407 | 1.237 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | BTCUSD | H4 | 10Y | 51 | +9.0 | +0.176 ±0.565 | 1.349 | 5.6 | n<100 ! |
| supertrend_ema200_trend@v12 | -long_only | XAUUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | XAUUSD | H1 | 5Y | 58 | -15.8 | -0.272 ±0.155 | 0.402 | 15.8 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | XAUUSD | H1 | 10Y | 115 | -15.3 | -0.133 ±0.175 | 0.726 | 19.0 |  |
| supertrend_ema200_trend@v12 | -long_only | XAUUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | XAUUSD | H4 | 5Y | 26 | -3.5 | -0.133 ±0.290 | 0.691 | 7.0 | n<100 |
| supertrend_ema200_trend@v12 | -long_only | XAUUSD | H4 | 10Y | 45 | -3.4 | -0.076 ±0.223 | 0.814 | 8.7 | n<100 |
| supertrend_ema200_trend@v12 | +strong_long | BTCUSD | H1 | 3Y | 121 | +30.0 | +0.248 ±0.270 | 1.627 | 5.9 |  |
| supertrend_ema200_trend@v12 | +strong_long | BTCUSD | H1 | 5Y | 122 | +29.0 | +0.237 ±0.268 | 1.592 | 5.9 |  |
| supertrend_ema200_trend@v12 | +strong_long | BTCUSD | H1 | 10Y | 221 | +21.6 | +0.098 ±0.188 | 1.206 | 27.8 | ! |
| supertrend_ema200_trend@v12 | +strong_long | BTCUSD | H4 | 3Y | 56 | +19.6 | +0.350 ±0.454 | 1.926 | 4.0 | n<100 |
| supertrend_ema200_trend@v12 | +strong_long | BTCUSD | H4 | 5Y | 56 | +19.6 | +0.350 ±0.454 | 1.926 | 4.0 | n<100 |
| supertrend_ema200_trend@v12 | +strong_long | BTCUSD | H4 | 10Y | 99 | +27.6 | +0.279 ±0.299 | 1.722 | 8.3 | n<100 ! |
| supertrend_ema200_trend@v12 | +strong_long | XAUUSD | H1 | 3Y | 143 | +36.5 | +0.255 ±0.178 | 1.69 | 6.8 |  |
| supertrend_ema200_trend@v12 | +strong_long | XAUUSD | H1 | 5Y | 148 | +40.4 | +0.273 ±0.175 | 1.748 | 6.8 |  |
| supertrend_ema200_trend@v12 | +strong_long | XAUUSD | H1 | 10Y | 220 | +68.3 | +0.311 ±0.157 | 1.881 | 6.8 |  |
| supertrend_ema200_trend@v12 | +strong_long | XAUUSD | H4 | 3Y | 75 | +31.6 | +0.422 ±0.300 | 2.363 | 4.7 | n<100 |
| supertrend_ema200_trend@v12 | +strong_long | XAUUSD | H4 | 5Y | 77 | +32.2 | +0.418 ±0.293 | 2.361 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +strong_long | XAUUSD | H4 | 10Y | 116 | +46.9 | +0.404 ±0.283 | 2.234 | 5.6 |  |
| supertrend_ema200_trend@v12 | -strong_long | BTCUSD | H1 | 3Y | 42 | +1.5 | +0.037 ±0.337 | 1.082 | 6.5 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | BTCUSD | H1 | 5Y | 84 | +13.2 | +0.157 ±0.267 | 1.405 | 6.5 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | BTCUSD | H1 | 10Y | 130 | +42.7 | +0.329 ±0.324 | 1.82 | 7.1 | ! |
| supertrend_ema200_trend@v12 | -strong_long | BTCUSD | H4 | 3Y | 10 | +3.6 | +0.362 ±0.764 | 2.698 | 1.1 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | BTCUSD | H4 | 5Y | 33 | +2.1 | +0.063 ±0.365 | 1.163 | 5.2 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | BTCUSD | H4 | 10Y | 58 | +22.3 | +0.384 ±0.555 | 1.814 | 5.2 | n<100 ! |
| supertrend_ema200_trend@v12 | -strong_long | XAUUSD | H1 | 3Y | 13 | -8.9 | -0.685 ±0.214 | 0.043 | 8.9 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | XAUUSD | H1 | 5Y | 102 | -21.1 | -0.207 ±0.143 | 0.55 | 24.7 |  |
| supertrend_ema200_trend@v12 | -strong_long | XAUUSD | H1 | 10Y | 186 | -25.3 | -0.136 ±0.131 | 0.716 | 25.5 |  |
| supertrend_ema200_trend@v12 | -strong_long | XAUUSD | H4 | 3Y | 8 | +1.8 | +0.223 ±1.086 | 1.514 | 3.4 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | XAUUSD | H4 | 5Y | 50 | -1.3 | -0.026 ±0.253 | 0.936 | 7.7 | n<100 |
| supertrend_ema200_trend@v12 | -strong_long | XAUUSD | H4 | 10Y | 84 | -1.6 | -0.019 ±0.184 | 0.952 | 7.7 | n<100 |

Data warnings:
- supertrend_ema200_trend@v12|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+long_only|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+long_only|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-long_only|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-long_only|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+strong_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|+strong_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-strong_long|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|-strong_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
