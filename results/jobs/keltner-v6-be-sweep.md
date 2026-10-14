# JOB keltner-v6-be-sweep | sweep | keltner_breakout@v6 | 2026-10-14 12:44 UTC | 80 runs in 144s
Q: Does keltner_breakout@v6 earn more with break-even at 1.0, 1.5, 2.0 or 2.5R?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base (be_at_r=1.5) | 5Y | 1860 | +176.7 | +0.095 ±0.062 | screen ✓ |
| keltner_breakout@v6 | base (be_at_r=1.5) | 10Y | 3454 | +251.0 | +0.073 ±0.046 | screen ✓ |
| keltner_breakout@v6 | be_at_r=1.0 | 5Y | 1878 | +176.4 | +0.094 ±0.060 | screen ✓ |
| keltner_breakout@v6 | be_at_r=1.0 | 10Y | 3487 | +243.6 | +0.070 ±0.044 | screen ✓ |
| keltner_breakout@v6 | be_at_r=2.0 | 5Y | 1856 | +182.7 | +0.098 ±0.062 | screen ✓ |
| keltner_breakout@v6 | be_at_r=2.0 | 10Y | 3450 | +251.6 | +0.073 ±0.046 | screen ✓ |
| keltner_breakout@v6 | be_at_r=2.5 | 5Y | 1855 | +187.2 | +0.101 ±0.063 | screen ✓ |
| keltner_breakout@v6 | be_at_r=2.5 | 10Y | 3449 | +252.5 | +0.073 ±0.046 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base (be_at_r=1.5) | BTCUSD | H1 | 5Y | 270 | +63.5 | +0.235 ±0.194 | 1.482 | 14.8 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | BTCUSD | H1 | 10Y | 446 | +106.3 | +0.238 ±0.166 | 1.456 | 14.8 | ! |
| keltner_breakout@v6 | base (be_at_r=1.5) | BTCUSD | H4 | 5Y | 81 | +40.6 | +0.501 ±0.426 | 1.935 | 9.1 | n<100 |
| keltner_breakout@v6 | base (be_at_r=1.5) | BTCUSD | H4 | 10Y | 158 | +62.0 | +0.392 ±0.293 | 1.708 | 9.1 | ! |
| keltner_breakout@v6 | base (be_at_r=1.5) | XAUUSD | H1 | 5Y | 311 | +9.0 | +0.029 ±0.139 | 1.055 | 37.8 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | XAUUSD | H1 | 10Y | 567 | +34.7 | +0.061 ±0.111 | 1.112 | 39.8 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | XAUUSD | H4 | 5Y | 111 | +8.0 | +0.072 ±0.198 | 1.174 | 12.7 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | XAUUSD | H4 | 10Y | 196 | +16.9 | +0.086 ±0.162 | 1.193 | 14.0 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | NAS100 | H1 | 5Y | 299 | +64.7 | +0.216 ±0.165 | 1.431 | 22.6 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | NAS100 | H1 | 10Y | 602 | +45.6 | +0.076 ±0.105 | 1.145 | 30.2 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | NAS100 | H4 | 5Y | 104 | +4.7 | +0.046 ±0.181 | 1.108 | 9.8 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | NAS100 | H4 | 10Y | 200 | -7.8 | -0.039 ±0.129 | 0.917 | 14.3 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | XTIUSD | H1 | 5Y | 283 | -53.1 | -0.188 ±0.117 | 0.668 | 58.2 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | XTIUSD | H1 | 10Y | 487 | -76.0 | -0.156 ±0.094 | 0.726 | 91.0 | ! |
| keltner_breakout@v6 | base (be_at_r=1.5) | XTIUSD | H4 | 5Y | 66 | -0.6 | -0.009 ±0.330 | 0.982 | 14.0 | n<100 |
| keltner_breakout@v6 | base (be_at_r=1.5) | XTIUSD | H4 | 10Y | 135 | -4.9 | -0.037 ±0.193 | 0.927 | 22.6 | ! |
| keltner_breakout@v6 | base (be_at_r=1.5) | GER40 | H1 | 5Y | 250 | +33.4 | +0.134 ±0.180 | 1.256 | 15.3 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | GER40 | H1 | 10Y | 506 | +53.7 | +0.106 ±0.124 | 1.193 | 23.0 |  |
| keltner_breakout@v6 | base (be_at_r=1.5) | GER40 | H4 | 5Y | 85 | +6.5 | +0.077 ±0.244 | 1.152 | 10.0 | n<100 |
| keltner_breakout@v6 | base (be_at_r=1.5) | GER40 | H4 | 10Y | 157 | +20.6 | +0.131 ±0.174 | 1.284 | 17.2 |  |
| keltner_breakout@v6 | be_at_r=1.0 | BTCUSD | H1 | 5Y | 272 | +56.9 | +0.209 ±0.187 | 1.448 | 21.1 |  |
| keltner_breakout@v6 | be_at_r=1.0 | BTCUSD | H1 | 10Y | 450 | +94.4 | +0.210 ±0.159 | 1.415 | 21.1 | ! |
| keltner_breakout@v6 | be_at_r=1.0 | BTCUSD | H4 | 5Y | 82 | +42.8 | +0.522 ±0.416 | 2.094 | 7.5 | n<100 |
| keltner_breakout@v6 | be_at_r=1.0 | BTCUSD | H4 | 10Y | 161 | +58.4 | +0.363 ±0.285 | 1.695 | 8.6 | ! |
| keltner_breakout@v6 | be_at_r=1.0 | XAUUSD | H1 | 5Y | 316 | +6.2 | +0.020 ±0.135 | 1.039 | 34.7 |  |
| keltner_breakout@v6 | be_at_r=1.0 | XAUUSD | H1 | 10Y | 576 | +24.0 | +0.042 ±0.107 | 1.079 | 36.7 |  |
| keltner_breakout@v6 | be_at_r=1.0 | XAUUSD | H4 | 5Y | 112 | +9.6 | +0.085 ±0.193 | 1.227 | 11.9 |  |
| keltner_breakout@v6 | be_at_r=1.0 | XAUUSD | H4 | 10Y | 197 | +18.0 | +0.091 ±0.160 | 1.215 | 13.3 |  |
| keltner_breakout@v6 | be_at_r=1.0 | NAS100 | H1 | 5Y | 300 | +68.1 | +0.227 ±0.161 | 1.481 | 20.2 |  |
| keltner_breakout@v6 | be_at_r=1.0 | NAS100 | H1 | 10Y | 606 | +51.2 | +0.084 ±0.102 | 1.171 | 28.2 |  |
| keltner_breakout@v6 | be_at_r=1.0 | NAS100 | H4 | 5Y | 105 | +2.2 | +0.021 ±0.170 | 1.053 | 8.7 |  |
| keltner_breakout@v6 | be_at_r=1.0 | NAS100 | H4 | 10Y | 202 | -10.4 | -0.052 ±0.124 | 0.886 | 15.2 |  |
| keltner_breakout@v6 | be_at_r=1.0 | XTIUSD | H1 | 5Y | 286 | -48.3 | -0.169 ±0.114 | 0.678 | 54.6 |  |
| keltner_breakout@v6 | be_at_r=1.0 | XTIUSD | H1 | 10Y | 491 | -67.3 | -0.137 ±0.091 | 0.741 | 83.4 | ! |
| keltner_breakout@v6 | be_at_r=1.0 | XTIUSD | H4 | 5Y | 66 | +0.3 | +0.005 ±0.328 | 1.01 | 12.9 | n<100 |
| keltner_breakout@v6 | be_at_r=1.0 | XTIUSD | H4 | 10Y | 135 | -5.1 | -0.038 ±0.192 | 0.922 | 22.8 | ! |
| keltner_breakout@v6 | be_at_r=1.0 | GER40 | H1 | 5Y | 253 | +31.5 | +0.124 ±0.176 | 1.252 | 15.3 |  |
| keltner_breakout@v6 | be_at_r=1.0 | GER40 | H1 | 10Y | 510 | +58.9 | +0.115 ±0.122 | 1.224 | 20.8 |  |
| keltner_breakout@v6 | be_at_r=1.0 | GER40 | H4 | 5Y | 86 | +7.0 | +0.081 ±0.241 | 1.164 | 10.0 | n<100 |
| keltner_breakout@v6 | be_at_r=1.0 | GER40 | H4 | 10Y | 159 | +21.5 | +0.135 ±0.172 | 1.299 | 16.5 |  |
| keltner_breakout@v6 | be_at_r=2.0 | BTCUSD | H1 | 5Y | 269 | +63.8 | +0.237 ±0.196 | 1.476 | 14.8 |  |
| keltner_breakout@v6 | be_at_r=2.0 | BTCUSD | H1 | 10Y | 445 | +107.7 | +0.242 ±0.166 | 1.458 | 14.8 | ! |
| keltner_breakout@v6 | be_at_r=2.0 | BTCUSD | H4 | 5Y | 81 | +40.6 | +0.501 ±0.426 | 1.935 | 9.1 | n<100 |
| keltner_breakout@v6 | be_at_r=2.0 | BTCUSD | H4 | 10Y | 158 | +65.0 | +0.412 ±0.295 | 1.735 | 9.1 | ! |
| keltner_breakout@v6 | be_at_r=2.0 | XAUUSD | H1 | 5Y | 311 | +5.5 | +0.018 ±0.139 | 1.032 | 39.5 |  |
| keltner_breakout@v6 | be_at_r=2.0 | XAUUSD | H1 | 10Y | 567 | +31.8 | +0.056 ±0.111 | 1.101 | 41.4 |  |
| keltner_breakout@v6 | be_at_r=2.0 | XAUUSD | H4 | 5Y | 110 | +10.5 | +0.095 ±0.206 | 1.219 | 12.7 |  |
| keltner_breakout@v6 | be_at_r=2.0 | XAUUSD | H4 | 10Y | 195 | +18.4 | +0.095 ±0.165 | 1.204 | 14.0 |  |
| keltner_breakout@v6 | be_at_r=2.0 | NAS100 | H1 | 5Y | 299 | +66.9 | +0.224 ±0.166 | 1.446 | 22.6 |  |
| keltner_breakout@v6 | be_at_r=2.0 | NAS100 | H1 | 10Y | 602 | +44.8 | +0.074 ±0.105 | 1.141 | 33.3 |  |
| keltner_breakout@v6 | be_at_r=2.0 | NAS100 | H4 | 5Y | 104 | +5.9 | +0.057 ±0.182 | 1.135 | 9.8 |  |
| keltner_breakout@v6 | be_at_r=2.0 | NAS100 | H4 | 10Y | 200 | -6.7 | -0.033 ±0.129 | 0.929 | 14.4 |  |
| keltner_breakout@v6 | be_at_r=2.0 | XTIUSD | H1 | 5Y | 282 | -50.1 | -0.178 ±0.119 | 0.687 | 54.1 |  |
| keltner_breakout@v6 | be_at_r=2.0 | XTIUSD | H1 | 10Y | 486 | -77.5 | -0.159 ±0.094 | 0.726 | 91.3 | ! |
| keltner_breakout@v6 | be_at_r=2.0 | XTIUSD | H4 | 5Y | 65 | +2.3 | +0.035 ±0.356 | 1.066 | 14.0 | n<100 |
| keltner_breakout@v6 | be_at_r=2.0 | XTIUSD | H4 | 10Y | 134 | -1.7 | -0.013 ±0.203 | 0.975 | 22.3 | ! |
| keltner_breakout@v6 | be_at_r=2.0 | GER40 | H1 | 5Y | 250 | +30.9 | +0.124 ±0.181 | 1.231 | 17.0 |  |
| keltner_breakout@v6 | be_at_r=2.0 | GER40 | H1 | 10Y | 506 | +49.1 | +0.097 ±0.124 | 1.174 | 23.0 |  |
| keltner_breakout@v6 | be_at_r=2.0 | GER40 | H4 | 5Y | 85 | +6.5 | +0.076 ±0.244 | 1.15 | 10.0 | n<100 |
| keltner_breakout@v6 | be_at_r=2.0 | GER40 | H4 | 10Y | 157 | +20.6 | +0.131 ±0.174 | 1.283 | 17.2 |  |
| keltner_breakout@v6 | be_at_r=2.5 | BTCUSD | H1 | 5Y | 269 | +64.7 | +0.241 ±0.196 | 1.481 | 14.8 |  |
| keltner_breakout@v6 | be_at_r=2.5 | BTCUSD | H1 | 10Y | 445 | +107.8 | +0.242 ±0.167 | 1.455 | 14.8 | ! |
| keltner_breakout@v6 | be_at_r=2.5 | BTCUSD | H4 | 5Y | 81 | +40.6 | +0.501 ±0.426 | 1.935 | 9.1 | n<100 |
| keltner_breakout@v6 | be_at_r=2.5 | BTCUSD | H4 | 10Y | 158 | +65.0 | +0.412 ±0.295 | 1.735 | 9.1 | ! |
| keltner_breakout@v6 | be_at_r=2.5 | XAUUSD | H1 | 5Y | 310 | +11.7 | +0.038 ±0.143 | 1.069 | 37.0 |  |
| keltner_breakout@v6 | be_at_r=2.5 | XAUUSD | H1 | 10Y | 566 | +37.1 | +0.065 ±0.113 | 1.118 | 38.9 |  |
| keltner_breakout@v6 | be_at_r=2.5 | XAUUSD | H4 | 5Y | 110 | +10.8 | +0.099 ±0.206 | 1.228 | 12.3 |  |
| keltner_breakout@v6 | be_at_r=2.5 | XAUUSD | H4 | 10Y | 195 | +17.6 | +0.090 ±0.166 | 1.192 | 13.6 |  |
| keltner_breakout@v6 | be_at_r=2.5 | NAS100 | H1 | 5Y | 299 | +63.7 | +0.213 ±0.166 | 1.416 | 24.5 |  |
| keltner_breakout@v6 | be_at_r=2.5 | NAS100 | H1 | 10Y | 602 | +42.3 | +0.070 ±0.105 | 1.132 | 32.6 |  |
| keltner_breakout@v6 | be_at_r=2.5 | NAS100 | H4 | 5Y | 104 | +5.9 | +0.057 ±0.182 | 1.135 | 9.8 |  |
| keltner_breakout@v6 | be_at_r=2.5 | NAS100 | H4 | 10Y | 200 | -5.9 | -0.029 ±0.130 | 0.938 | 13.6 |  |
| keltner_breakout@v6 | be_at_r=2.5 | XTIUSD | H1 | 5Y | 282 | -50.1 | -0.178 ±0.119 | 0.687 | 54.1 |  |
| keltner_breakout@v6 | be_at_r=2.5 | XTIUSD | H1 | 10Y | 486 | -77.7 | -0.160 ±0.094 | 0.725 | 91.5 | ! |
| keltner_breakout@v6 | be_at_r=2.5 | XTIUSD | H4 | 5Y | 65 | +2.3 | +0.035 ±0.356 | 1.066 | 14.0 | n<100 |
| keltner_breakout@v6 | be_at_r=2.5 | XTIUSD | H4 | 10Y | 134 | -1.7 | -0.013 ±0.203 | 0.975 | 22.3 | ! |
| keltner_breakout@v6 | be_at_r=2.5 | GER40 | H1 | 5Y | 250 | +30.9 | +0.124 ±0.181 | 1.231 | 17.0 |  |
| keltner_breakout@v6 | be_at_r=2.5 | GER40 | H1 | 10Y | 506 | +47.4 | +0.094 ±0.124 | 1.166 | 23.2 |  |
| keltner_breakout@v6 | be_at_r=2.5 | GER40 | H4 | 5Y | 85 | +6.5 | +0.076 ±0.244 | 1.15 | 10.0 | n<100 |
| keltner_breakout@v6 | be_at_r=2.5 | GER40 | H4 | 10Y | 157 | +20.6 | +0.131 ±0.174 | 1.283 | 17.2 |  |

Data warnings:
- keltner_breakout@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|be_at_r=1.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|be_at_r=1.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|be_at_r=1.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|be_at_r=1.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|be_at_r=2.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|be_at_r=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|be_at_r=2.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|be_at_r=2.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|be_at_r=2.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|be_at_r=2.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|be_at_r=2.5|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|be_at_r=2.5|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
