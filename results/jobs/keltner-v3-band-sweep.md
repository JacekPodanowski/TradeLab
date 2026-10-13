# JOB keltner-v3-band-sweep | sweep | keltner_breakout@v3 | 2026-10-13 12:46 UTC | 80 runs in 144s
Q: Does keltner_breakout@v3 earn more per trade with the band at 1.5, 2.0, 2.5 or 3.0 ATR?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base (kc_mult=2.0) | 5Y | 2831 | +203.3 | +0.072 ±0.050 | screen ✓ |
| keltner_breakout@v3 | base (kc_mult=2.0) | 10Y | 5209 | +257.2 | +0.049 ±0.037 | screen ✓ |
| keltner_breakout@v3 | kc_mult=1.5 | 5Y | 4056 | +161.5 | +0.040 ±0.041 | screen ✓ |
| keltner_breakout@v3 | kc_mult=1.5 | 10Y | 7509 | +99.4 | +0.013 ±0.030 |  |
| keltner_breakout@v3 | kc_mult=2.5 | 5Y | 1854 | +184.2 | +0.099 ±0.063 | screen ✓ |
| keltner_breakout@v3 | kc_mult=2.5 | 10Y | 3448 | +248.9 | +0.072 ±0.046 | screen ✓ |
| keltner_breakout@v3 | kc_mult=3.0 | 5Y | 1162 | +35.6 | +0.031 ±0.078 |  |
| keltner_breakout@v3 | kc_mult=3.0 | 10Y | 2190 | +62.1 | +0.028 ±0.056 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base (kc_mult=2.0) | BTCUSD | H1 | 5Y | 399 | +29.9 | +0.075 ±0.151 | 1.131 | 18.0 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | BTCUSD | H1 | 10Y | 638 | +67.5 | +0.106 ±0.130 | 1.185 | 18.0 | ! |
| keltner_breakout@v3 | base (kc_mult=2.0) | BTCUSD | H4 | 5Y | 117 | +42.9 | +0.367 ±0.348 | 1.692 | 8.6 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | BTCUSD | H4 | 10Y | 221 | +76.9 | +0.348 ±0.243 | 1.649 | 9.3 | ! |
| keltner_breakout@v3 | base (kc_mult=2.0) | XAUUSD | H1 | 5Y | 452 | +29.0 | +0.064 ±0.131 | 1.111 | 58.8 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | XAUUSD | H1 | 10Y | 819 | +62.1 | +0.076 ±0.099 | 1.133 | 58.8 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | XAUUSD | H4 | 5Y | 153 | +30.3 | +0.198 ±0.194 | 1.45 | 17.7 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | XAUUSD | H4 | 10Y | 287 | +31.0 | +0.108 ±0.147 | 1.222 | 22.8 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | NAS100 | H1 | 5Y | 446 | +37.9 | +0.085 ±0.127 | 1.157 | 37.9 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | NAS100 | H1 | 10Y | 905 | -4.0 | -0.004 ±0.081 | 0.992 | 48.8 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | NAS100 | H4 | 5Y | 168 | +20.0 | +0.119 ±0.154 | 1.289 | 15.1 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | NAS100 | H4 | 10Y | 340 | -1.3 | -0.004 ±0.103 | 0.992 | 27.7 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | XTIUSD | H1 | 5Y | 448 | -55.2 | -0.123 ±0.105 | 0.788 | 68.8 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | XTIUSD | H1 | 10Y | 750 | -65.9 | -0.088 ±0.086 | 0.848 | 84.8 | ! |
| keltner_breakout@v3 | base (kc_mult=2.0) | XTIUSD | H4 | 5Y | 135 | -8.7 | -0.065 ±0.211 | 0.88 | 24.3 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | XTIUSD | H4 | 10Y | 241 | -16.2 | -0.067 ±0.144 | 0.875 | 34.1 | ! |
| keltner_breakout@v3 | base (kc_mult=2.0) | GER40 | H1 | 5Y | 385 | +52.7 | +0.137 ±0.146 | 1.259 | 14.8 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | GER40 | H1 | 10Y | 760 | +54.1 | +0.071 ±0.101 | 1.126 | 45.8 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | GER40 | H4 | 5Y | 128 | +24.3 | +0.190 ±0.202 | 1.439 | 10.1 |  |
| keltner_breakout@v3 | base (kc_mult=2.0) | GER40 | H4 | 10Y | 248 | +53.0 | +0.214 ±0.144 | 1.507 | 11.6 |  |
| keltner_breakout@v3 | kc_mult=1.5 | BTCUSD | H1 | 5Y | 568 | +33.1 | +0.058 ±0.122 | 1.104 | 24.4 |  |
| keltner_breakout@v3 | kc_mult=1.5 | BTCUSD | H1 | 10Y | 909 | +59.3 | +0.065 ±0.106 | 1.113 | 36.5 | ! |
| keltner_breakout@v3 | kc_mult=1.5 | BTCUSD | H4 | 5Y | 185 | +20.1 | +0.108 ±0.225 | 1.208 | 13.3 |  |
| keltner_breakout@v3 | kc_mult=1.5 | BTCUSD | H4 | 10Y | 312 | +43.7 | +0.140 ±0.166 | 1.272 | 13.3 | ! |
| keltner_breakout@v3 | kc_mult=1.5 | XAUUSD | H1 | 5Y | 621 | +34.8 | +0.056 ±0.110 | 1.1 | 64.3 |  |
| keltner_breakout@v3 | kc_mult=1.5 | XAUUSD | H1 | 10Y | 1166 | +42.3 | +0.036 ±0.081 | 1.063 | 64.3 |  |
| keltner_breakout@v3 | kc_mult=1.5 | XAUUSD | H4 | 5Y | 195 | +49.5 | +0.254 ±0.172 | 1.613 | 16.2 |  |
| keltner_breakout@v3 | kc_mult=1.5 | XAUUSD | H4 | 10Y | 381 | +41.0 | +0.108 ±0.123 | 1.228 | 25.9 |  |
| keltner_breakout@v3 | kc_mult=1.5 | NAS100 | H1 | 5Y | 621 | +33.2 | +0.053 ±0.107 | 1.096 | 34.4 |  |
| keltner_breakout@v3 | kc_mult=1.5 | NAS100 | H1 | 10Y | 1280 | -17.2 | -0.013 ±0.069 | 0.976 | 79.4 |  |
| keltner_breakout@v3 | kc_mult=1.5 | NAS100 | H4 | 5Y | 234 | +5.6 | +0.024 ±0.134 | 1.05 | 20.6 |  |
| keltner_breakout@v3 | kc_mult=1.5 | NAS100 | H4 | 10Y | 467 | -17.7 | -0.038 ±0.090 | 0.924 | 30.1 |  |
| keltner_breakout@v3 | kc_mult=1.5 | XTIUSD | H1 | 5Y | 642 | -29.7 | -0.046 ±0.095 | 0.916 | 59.2 |  |
| keltner_breakout@v3 | kc_mult=1.5 | XTIUSD | H1 | 10Y | 1075 | -52.5 | -0.049 ±0.074 | 0.912 | 82.5 | ! |
| keltner_breakout@v3 | kc_mult=1.5 | XTIUSD | H4 | 5Y | 212 | -16.0 | -0.075 ±0.150 | 0.85 | 34.4 |  |
| keltner_breakout@v3 | kc_mult=1.5 | XTIUSD | H4 | 10Y | 367 | -12.3 | -0.034 ±0.111 | 0.931 | 39.2 | ! |
| keltner_breakout@v3 | kc_mult=1.5 | GER40 | H1 | 5Y | 583 | +22.7 | +0.039 ±0.117 | 1.068 | 19.6 |  |
| keltner_breakout@v3 | kc_mult=1.5 | GER40 | H1 | 10Y | 1168 | -5.2 | -0.004 ±0.080 | 0.993 | 71.1 |  |
| keltner_breakout@v3 | kc_mult=1.5 | GER40 | H4 | 5Y | 195 | +8.2 | +0.042 ±0.157 | 1.088 | 10.2 |  |
| keltner_breakout@v3 | kc_mult=1.5 | GER40 | H4 | 10Y | 384 | +18.1 | +0.047 ±0.110 | 1.1 | 18.0 |  |
| keltner_breakout@v3 | kc_mult=2.5 | BTCUSD | H1 | 5Y | 269 | +63.4 | +0.236 ±0.196 | 1.462 | 15.4 |  |
| keltner_breakout@v3 | kc_mult=2.5 | BTCUSD | H1 | 10Y | 445 | +106.4 | +0.239 ±0.167 | 1.444 | 15.4 | ! |
| keltner_breakout@v3 | kc_mult=2.5 | BTCUSD | H4 | 5Y | 81 | +43.0 | +0.530 ±0.427 | 1.993 | 9.1 | n<100 |
| keltner_breakout@v3 | kc_mult=2.5 | BTCUSD | H4 | 10Y | 158 | +67.1 | +0.425 ±0.296 | 1.755 | 9.1 | ! |
| keltner_breakout@v3 | kc_mult=2.5 | XAUUSD | H1 | 5Y | 309 | +10.7 | +0.034 ±0.143 | 1.062 | 37.0 |  |
| keltner_breakout@v3 | kc_mult=2.5 | XAUUSD | H1 | 10Y | 565 | +34.6 | +0.061 ±0.113 | 1.109 | 38.9 |  |
| keltner_breakout@v3 | kc_mult=2.5 | XAUUSD | H4 | 5Y | 110 | +9.8 | +0.089 ±0.207 | 1.203 | 12.3 |  |
| keltner_breakout@v3 | kc_mult=2.5 | XAUUSD | H4 | 10Y | 195 | +17.2 | +0.088 ±0.167 | 1.184 | 14.6 |  |
| keltner_breakout@v3 | kc_mult=2.5 | NAS100 | H1 | 5Y | 299 | +61.7 | +0.206 ±0.166 | 1.397 | 24.5 |  |
| keltner_breakout@v3 | kc_mult=2.5 | NAS100 | H1 | 10Y | 602 | +40.0 | +0.066 ±0.106 | 1.124 | 32.9 |  |
| keltner_breakout@v3 | kc_mult=2.5 | NAS100 | H4 | 5Y | 104 | +5.9 | +0.057 ±0.182 | 1.135 | 9.8 |  |
| keltner_breakout@v3 | kc_mult=2.5 | NAS100 | H4 | 10Y | 200 | -5.9 | -0.029 ±0.130 | 0.938 | 13.6 |  |
| keltner_breakout@v3 | kc_mult=2.5 | XTIUSD | H1 | 5Y | 282 | -49.7 | -0.176 ±0.119 | 0.69 | 53.7 |  |
| keltner_breakout@v3 | kc_mult=2.5 | XTIUSD | H1 | 10Y | 486 | -76.9 | -0.158 ±0.095 | 0.728 | 90.7 | ! |
| keltner_breakout@v3 | kc_mult=2.5 | XTIUSD | H4 | 5Y | 65 | +2.3 | +0.035 ±0.356 | 1.066 | 14.0 | n<100 |
| keltner_breakout@v3 | kc_mult=2.5 | XTIUSD | H4 | 10Y | 134 | -1.7 | -0.013 ±0.203 | 0.975 | 22.3 | ! |
| keltner_breakout@v3 | kc_mult=2.5 | GER40 | H1 | 5Y | 250 | +30.7 | +0.123 ±0.181 | 1.23 | 17.1 |  |
| keltner_breakout@v3 | kc_mult=2.5 | GER40 | H1 | 10Y | 506 | +47.7 | +0.094 ±0.124 | 1.168 | 23.2 |  |
| keltner_breakout@v3 | kc_mult=2.5 | GER40 | H4 | 5Y | 85 | +6.5 | +0.076 ±0.244 | 1.15 | 10.0 | n<100 |
| keltner_breakout@v3 | kc_mult=2.5 | GER40 | H4 | 10Y | 157 | +20.2 | +0.129 ±0.174 | 1.277 | 17.2 |  |
| keltner_breakout@v3 | kc_mult=3.0 | BTCUSD | H1 | 5Y | 185 | +37.5 | +0.203 ±0.247 | 1.376 | 15.5 |  |
| keltner_breakout@v3 | kc_mult=3.0 | BTCUSD | H1 | 10Y | 312 | +57.1 | +0.183 ±0.189 | 1.324 | 19.0 | ! |
| keltner_breakout@v3 | kc_mult=3.0 | BTCUSD | H4 | 5Y | 56 | +35.0 | +0.625 ±0.473 | 2.237 | 3.5 | n<100 |
| keltner_breakout@v3 | kc_mult=3.0 | BTCUSD | H4 | 10Y | 108 | +57.4 | +0.532 ±0.320 | 2.109 | 6.3 | ! |
| keltner_breakout@v3 | kc_mult=3.0 | XAUUSD | H1 | 5Y | 209 | -16.6 | -0.079 ±0.162 | 0.865 | 35.7 |  |
| keltner_breakout@v3 | kc_mult=3.0 | XAUUSD | H1 | 10Y | 374 | -7.0 | -0.019 ±0.129 | 0.968 | 35.7 |  |
| keltner_breakout@v3 | kc_mult=3.0 | XAUUSD | H4 | 5Y | 74 | -16.1 | -0.218 ±0.230 | 0.632 | 17.2 | n<100 |
| keltner_breakout@v3 | kc_mult=3.0 | XAUUSD | H4 | 10Y | 127 | -8.8 | -0.070 ±0.212 | 0.879 | 17.2 |  |
| keltner_breakout@v3 | kc_mult=3.0 | NAS100 | H1 | 5Y | 193 | +28.8 | +0.149 ±0.187 | 1.294 | 11.8 |  |
| keltner_breakout@v3 | kc_mult=3.0 | NAS100 | H1 | 10Y | 388 | +6.3 | +0.016 ±0.124 | 1.03 | 30.3 |  |
| keltner_breakout@v3 | kc_mult=3.0 | NAS100 | H4 | 5Y | 50 | +3.0 | +0.060 ±0.296 | 1.118 | 7.7 | n<100 |
| keltner_breakout@v3 | kc_mult=3.0 | NAS100 | H4 | 10Y | 102 | -13.5 | -0.133 ±0.187 | 0.764 | 23.5 |  |
| keltner_breakout@v3 | kc_mult=3.0 | XTIUSD | H1 | 5Y | 163 | -51.7 | -0.317 ±0.145 | 0.506 | 58.3 |  |
| keltner_breakout@v3 | kc_mult=3.0 | XTIUSD | H1 | 10Y | 293 | -69.6 | -0.237 ±0.117 | 0.619 | 84.3 | ! |
| keltner_breakout@v3 | kc_mult=3.0 | XTIUSD | H4 | 5Y | 35 | -3.6 | -0.102 ±0.485 | 0.813 | 12.6 | n<100 |
| keltner_breakout@v3 | kc_mult=3.0 | XTIUSD | H4 | 10Y | 77 | -13.8 | -0.179 ±0.256 | 0.672 | 24.7 | n<100 ! |
| keltner_breakout@v3 | kc_mult=3.0 | GER40 | H1 | 5Y | 154 | +2.6 | +0.017 ±0.227 | 1.028 | 21.5 |  |
| keltner_breakout@v3 | kc_mult=3.0 | GER40 | H1 | 10Y | 325 | +20.0 | +0.061 ±0.150 | 1.107 | 28.7 |  |
| keltner_breakout@v3 | kc_mult=3.0 | GER40 | H4 | 5Y | 43 | +16.6 | +0.387 ±0.331 | 2.253 | 4.0 | n<100 |
| keltner_breakout@v3 | kc_mult=3.0 | GER40 | H4 | 10Y | 84 | +34.1 | +0.406 ±0.225 | 2.406 | 6.3 | n<100 |

Data warnings:
- keltner_breakout@v3|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|kc_mult=1.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|kc_mult=1.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|kc_mult=1.5|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|kc_mult=1.5|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|kc_mult=2.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|kc_mult=2.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|kc_mult=2.5|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|kc_mult=2.5|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|kc_mult=3.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|kc_mult=3.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|kc_mult=3.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|kc_mult=3.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
