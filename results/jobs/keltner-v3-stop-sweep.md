# JOB keltner-v3-stop-sweep | sweep | keltner_breakout@v3 | 2026-10-13 12:50 UTC | 80 runs in 168s
Q: Does keltner_breakout@v3 earn more with a 1.0, 1.25, 1.5 or 2.0-ATR stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base (sl_atr=1.5) | 5Y | 2831 | +203.3 | +0.072 ±0.050 | screen ✓ |
| keltner_breakout@v3 | base (sl_atr=1.5) | 10Y | 5209 | +257.2 | +0.049 ±0.037 | screen ✓ |
| keltner_breakout@v3 | sl_atr=1.0 | 5Y | 3043 | +295.7 | +0.097 ±0.064 | screen ✓ |
| keltner_breakout@v3 | sl_atr=1.0 | 10Y | 5592 | +411.7 | +0.074 ±0.047 | screen ✓ |
| keltner_breakout@v3 | sl_atr=1.25 | 5Y | 2905 | +259.6 | +0.089 ±0.057 | screen ✓ |
| keltner_breakout@v3 | sl_atr=1.25 | 10Y | 5346 | +358.4 | +0.067 ±0.042 | screen ✓ |
| keltner_breakout@v3 | sl_atr=2.0 | 5Y | 2723 | +135.2 | +0.050 ±0.042 | screen ✓ |
| keltner_breakout@v3 | sl_atr=2.0 | 10Y | 5017 | +179.0 | +0.036 ±0.031 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v3 | base (sl_atr=1.5) | BTCUSD | H1 | 5Y | 399 | +29.9 | +0.075 ±0.151 | 1.131 | 18.0 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | BTCUSD | H1 | 10Y | 638 | +67.5 | +0.106 ±0.130 | 1.185 | 18.0 | ! |
| keltner_breakout@v3 | base (sl_atr=1.5) | BTCUSD | H4 | 5Y | 117 | +42.9 | +0.367 ±0.348 | 1.692 | 8.6 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | BTCUSD | H4 | 10Y | 221 | +76.9 | +0.348 ±0.243 | 1.649 | 9.3 | ! |
| keltner_breakout@v3 | base (sl_atr=1.5) | XAUUSD | H1 | 5Y | 452 | +29.0 | +0.064 ±0.131 | 1.111 | 58.8 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | XAUUSD | H1 | 10Y | 819 | +62.1 | +0.076 ±0.099 | 1.133 | 58.8 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | XAUUSD | H4 | 5Y | 153 | +30.3 | +0.198 ±0.194 | 1.45 | 17.7 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | XAUUSD | H4 | 10Y | 287 | +31.0 | +0.108 ±0.147 | 1.222 | 22.8 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | NAS100 | H1 | 5Y | 446 | +37.9 | +0.085 ±0.127 | 1.157 | 37.9 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | NAS100 | H1 | 10Y | 905 | -4.0 | -0.004 ±0.081 | 0.992 | 48.8 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | NAS100 | H4 | 5Y | 168 | +20.0 | +0.119 ±0.154 | 1.289 | 15.1 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | NAS100 | H4 | 10Y | 340 | -1.3 | -0.004 ±0.103 | 0.992 | 27.7 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | XTIUSD | H1 | 5Y | 448 | -55.2 | -0.123 ±0.105 | 0.788 | 68.8 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | XTIUSD | H1 | 10Y | 750 | -65.9 | -0.088 ±0.086 | 0.848 | 84.8 | ! |
| keltner_breakout@v3 | base (sl_atr=1.5) | XTIUSD | H4 | 5Y | 135 | -8.7 | -0.065 ±0.211 | 0.88 | 24.3 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | XTIUSD | H4 | 10Y | 241 | -16.2 | -0.067 ±0.144 | 0.875 | 34.1 | ! |
| keltner_breakout@v3 | base (sl_atr=1.5) | GER40 | H1 | 5Y | 385 | +52.7 | +0.137 ±0.146 | 1.259 | 14.8 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | GER40 | H1 | 10Y | 760 | +54.1 | +0.071 ±0.101 | 1.126 | 45.8 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | GER40 | H4 | 5Y | 128 | +24.3 | +0.190 ±0.202 | 1.439 | 10.1 |  |
| keltner_breakout@v3 | base (sl_atr=1.5) | GER40 | H4 | 10Y | 248 | +53.0 | +0.214 ±0.144 | 1.507 | 11.6 |  |
| keltner_breakout@v3 | sl_atr=1.0 | BTCUSD | H1 | 5Y | 428 | +53.0 | +0.124 ±0.196 | 1.177 | 20.4 |  |
| keltner_breakout@v3 | sl_atr=1.0 | BTCUSD | H1 | 10Y | 695 | +63.9 | +0.092 ±0.160 | 1.127 | 26.8 | ! |
| keltner_breakout@v3 | sl_atr=1.0 | BTCUSD | H4 | 5Y | 123 | +66.4 | +0.540 ±0.460 | 1.839 | 10.4 |  |
| keltner_breakout@v3 | sl_atr=1.0 | BTCUSD | H4 | 10Y | 233 | +121.5 | +0.521 ±0.312 | 1.818 | 12.0 | ! |
| keltner_breakout@v3 | sl_atr=1.0 | XAUUSD | H1 | 5Y | 487 | +34.7 | +0.071 ±0.160 | 1.102 | 72.4 |  |
| keltner_breakout@v3 | sl_atr=1.0 | XAUUSD | H1 | 10Y | 885 | +83.0 | +0.094 ±0.122 | 1.135 | 72.4 |  |
| keltner_breakout@v3 | sl_atr=1.0 | XAUUSD | H4 | 5Y | 169 | +25.0 | +0.148 ±0.232 | 1.252 | 27.2 |  |
| keltner_breakout@v3 | sl_atr=1.0 | XAUUSD | H4 | 10Y | 311 | +32.0 | +0.103 ±0.185 | 1.166 | 29.3 |  |
| keltner_breakout@v3 | sl_atr=1.0 | NAS100 | H1 | 5Y | 466 | +89.3 | +0.192 ±0.164 | 1.301 | 40.5 |  |
| keltner_breakout@v3 | sl_atr=1.0 | NAS100 | H1 | 10Y | 951 | +66.9 | +0.070 ±0.104 | 1.109 | 49.0 |  |
| keltner_breakout@v3 | sl_atr=1.0 | NAS100 | H4 | 5Y | 175 | +26.5 | +0.151 ±0.200 | 1.287 | 17.4 |  |
| keltner_breakout@v3 | sl_atr=1.0 | NAS100 | H4 | 10Y | 352 | +5.3 | +0.015 ±0.133 | 1.026 | 23.8 |  |
| keltner_breakout@v3 | sl_atr=1.0 | XTIUSD | H1 | 5Y | 499 | -87.8 | -0.176 ±0.126 | 0.754 | 110.9 |  |
| keltner_breakout@v3 | sl_atr=1.0 | XTIUSD | H1 | 10Y | 826 | -102.5 | -0.124 ±0.104 | 0.826 | 128.8 | ! |
| keltner_breakout@v3 | sl_atr=1.0 | XTIUSD | H4 | 5Y | 144 | -12.5 | -0.087 ±0.270 | 0.867 | 36.5 |  |
| keltner_breakout@v3 | sl_atr=1.0 | XTIUSD | H4 | 10Y | 255 | -20.0 | -0.078 ±0.186 | 0.881 | 48.7 | ! |
| keltner_breakout@v3 | sl_atr=1.0 | GER40 | H1 | 5Y | 417 | +67.9 | +0.163 ±0.188 | 1.245 | 19.2 |  |
| keltner_breakout@v3 | sl_atr=1.0 | GER40 | H1 | 10Y | 822 | +87.1 | +0.106 ±0.129 | 1.154 | 51.3 |  |
| keltner_breakout@v3 | sl_atr=1.0 | GER40 | H4 | 5Y | 135 | +33.1 | +0.245 ±0.261 | 1.445 | 14.0 |  |
| keltner_breakout@v3 | sl_atr=1.0 | GER40 | H4 | 10Y | 262 | +74.3 | +0.284 ±0.188 | 1.523 | 20.3 |  |
| keltner_breakout@v3 | sl_atr=1.25 | BTCUSD | H1 | 5Y | 408 | +43.6 | +0.107 ±0.171 | 1.171 | 18.5 |  |
| keltner_breakout@v3 | sl_atr=1.25 | BTCUSD | H1 | 10Y | 655 | +83.9 | +0.128 ±0.146 | 1.204 | 18.5 | ! |
| keltner_breakout@v3 | sl_atr=1.25 | BTCUSD | H4 | 5Y | 119 | +52.0 | +0.437 ±0.401 | 1.727 | 10.4 |  |
| keltner_breakout@v3 | sl_atr=1.25 | BTCUSD | H4 | 10Y | 226 | +93.1 | +0.412 ±0.273 | 1.691 | 11.3 | ! |
| keltner_breakout@v3 | sl_atr=1.25 | XAUUSD | H1 | 5Y | 468 | +30.7 | +0.066 ±0.144 | 1.103 | 68.6 |  |
| keltner_breakout@v3 | sl_atr=1.25 | XAUUSD | H1 | 10Y | 848 | +73.3 | +0.086 ±0.110 | 1.137 | 68.6 |  |
| keltner_breakout@v3 | sl_atr=1.25 | XAUUSD | H4 | 5Y | 157 | +27.9 | +0.178 ±0.212 | 1.349 | 20.2 |  |
| keltner_breakout@v3 | sl_atr=1.25 | XAUUSD | H4 | 10Y | 297 | +26.4 | +0.089 ±0.163 | 1.16 | 31.2 |  |
| keltner_breakout@v3 | sl_atr=1.25 | NAS100 | H1 | 5Y | 452 | +63.3 | +0.140 ±0.144 | 1.24 | 40.9 |  |
| keltner_breakout@v3 | sl_atr=1.25 | NAS100 | H1 | 10Y | 919 | +35.7 | +0.039 ±0.092 | 1.066 | 43.8 |  |
| keltner_breakout@v3 | sl_atr=1.25 | NAS100 | H4 | 5Y | 172 | +17.1 | +0.100 ±0.171 | 1.209 | 19.3 |  |
| keltner_breakout@v3 | sl_atr=1.25 | NAS100 | H4 | 10Y | 346 | -3.5 | -0.010 ±0.114 | 0.98 | 24.1 |  |
| keltner_breakout@v3 | sl_atr=1.25 | XTIUSD | H1 | 5Y | 462 | -53.4 | -0.116 ±0.116 | 0.816 | 69.9 |  |
| keltner_breakout@v3 | sl_atr=1.25 | XTIUSD | H1 | 10Y | 775 | -65.2 | -0.084 ±0.095 | 0.866 | 86.5 | ! |
| keltner_breakout@v3 | sl_atr=1.25 | XTIUSD | H4 | 5Y | 139 | -8.3 | -0.060 ±0.237 | 0.898 | 26.2 |  |
| keltner_breakout@v3 | sl_atr=1.25 | XTIUSD | H4 | 10Y | 247 | -15.6 | -0.063 ±0.162 | 0.892 | 36.7 | ! |
| keltner_breakout@v3 | sl_atr=1.25 | GER40 | H1 | 5Y | 398 | +59.2 | +0.149 ±0.163 | 1.254 | 19.4 |  |
| keltner_breakout@v3 | sl_atr=1.25 | GER40 | H1 | 10Y | 780 | +72.1 | +0.092 ±0.113 | 1.15 | 44.9 |  |
| keltner_breakout@v3 | sl_atr=1.25 | GER40 | H4 | 5Y | 130 | +27.5 | +0.212 ±0.229 | 1.433 | 11.3 |  |
| keltner_breakout@v3 | sl_atr=1.25 | GER40 | H4 | 10Y | 253 | +58.3 | +0.230 ±0.163 | 1.475 | 14.3 |  |
| keltner_breakout@v3 | sl_atr=2.0 | BTCUSD | H1 | 5Y | 386 | +17.3 | +0.045 ±0.126 | 1.092 | 16.3 |  |
| keltner_breakout@v3 | sl_atr=2.0 | BTCUSD | H1 | 10Y | 613 | +58.6 | +0.096 ±0.110 | 1.201 | 16.3 | ! |
| keltner_breakout@v3 | sl_atr=2.0 | BTCUSD | H4 | 5Y | 113 | +32.8 | +0.290 ±0.278 | 1.67 | 8.5 |  |
| keltner_breakout@v3 | sl_atr=2.0 | BTCUSD | H4 | 10Y | 215 | +59.7 | +0.277 ±0.195 | 1.639 | 8.5 | ! |
| keltner_breakout@v3 | sl_atr=2.0 | XAUUSD | H1 | 5Y | 432 | +18.5 | +0.043 ±0.109 | 1.089 | 47.1 |  |
| keltner_breakout@v3 | sl_atr=2.0 | XAUUSD | H1 | 10Y | 784 | +38.9 | +0.050 ±0.082 | 1.104 | 47.1 |  |
| keltner_breakout@v3 | sl_atr=2.0 | XAUUSD | H4 | 5Y | 149 | +22.5 | +0.151 ±0.156 | 1.423 | 12.1 |  |
| keltner_breakout@v3 | sl_atr=2.0 | XAUUSD | H4 | 10Y | 278 | +26.0 | +0.093 ±0.119 | 1.241 | 15.4 |  |
| keltner_breakout@v3 | sl_atr=2.0 | NAS100 | H1 | 5Y | 426 | +29.1 | +0.068 ±0.107 | 1.152 | 32.1 |  |
| keltner_breakout@v3 | sl_atr=2.0 | NAS100 | H1 | 10Y | 869 | -3.7 | -0.004 ±0.068 | 0.991 | 37.8 |  |
| keltner_breakout@v3 | sl_atr=2.0 | NAS100 | H4 | 5Y | 163 | +12.4 | +0.076 ±0.126 | 1.22 | 12.7 |  |
| keltner_breakout@v3 | sl_atr=2.0 | NAS100 | H4 | 10Y | 331 | -6.1 | -0.018 ±0.084 | 0.952 | 23.3 |  |
| keltner_breakout@v3 | sl_atr=2.0 | XTIUSD | H1 | 5Y | 431 | -48.4 | -0.112 ±0.089 | 0.772 | 55.7 |  |
| keltner_breakout@v3 | sl_atr=2.0 | XTIUSD | H1 | 10Y | 723 | -54.3 | -0.075 ±0.073 | 0.845 | 73.3 | ! |
| keltner_breakout@v3 | sl_atr=2.0 | XTIUSD | H4 | 5Y | 129 | -4.2 | -0.033 ±0.170 | 0.921 | 15.7 |  |
| keltner_breakout@v3 | sl_atr=2.0 | XTIUSD | H4 | 10Y | 231 | -8.2 | -0.036 ±0.117 | 0.914 | 22.0 | ! |
| keltner_breakout@v3 | sl_atr=2.0 | GER40 | H1 | 5Y | 367 | +43.4 | +0.118 ±0.121 | 1.271 | 8.1 |  |
| keltner_breakout@v3 | sl_atr=2.0 | GER40 | H1 | 10Y | 730 | +33.9 | +0.046 ±0.083 | 1.098 | 35.9 |  |
| keltner_breakout@v3 | sl_atr=2.0 | GER40 | H4 | 5Y | 127 | +12.0 | +0.094 ±0.161 | 1.249 | 10.0 |  |
| keltner_breakout@v3 | sl_atr=2.0 | GER40 | H4 | 10Y | 243 | +34.4 | +0.142 ±0.117 | 1.395 | 10.0 |  |

Data warnings:
- keltner_breakout@v3|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|sl_atr=1.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|sl_atr=1.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|sl_atr=1.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|sl_atr=1.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|sl_atr=1.25|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|sl_atr=1.25|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|sl_atr=1.25|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|sl_atr=1.25|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|sl_atr=2.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|sl_atr=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|sl_atr=2.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|sl_atr=2.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
