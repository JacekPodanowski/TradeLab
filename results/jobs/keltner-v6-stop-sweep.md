# JOB keltner-v6-stop-sweep | sweep | keltner_breakout@v6 | 2026-10-15 00:57 UTC | 80 runs in 163s
Q: Does keltner_breakout@v6 (the 2.5 band) earn more with a 1.5, 2.0, 2.5 or 3.0-ATR stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base (sl_atr=1.5) | 5Y | 1860 | +176.7 | +0.095 ±0.062 | screen ✓ |
| keltner_breakout@v6 | base (sl_atr=1.5) | 10Y | 3454 | +251.0 | +0.073 ±0.046 | screen ✓ |
| keltner_breakout@v6 | sl_atr=2.0 | 5Y | 1801 | +130.2 | +0.072 ±0.051 | screen ✓ |
| keltner_breakout@v6 | sl_atr=2.0 | 10Y | 3354 | +172.0 | +0.051 ±0.038 | screen ✓ |
| keltner_breakout@v6 | sl_atr=2.5 | 5Y | 1771 | +108.3 | +0.061 ±0.043 | screen ✓ |
| keltner_breakout@v6 | sl_atr=2.5 | 10Y | 3299 | +151.0 | +0.046 ±0.032 | screen ✓ |
| keltner_breakout@v6 | sl_atr=3.0 | 5Y | 1762 | +79.8 | +0.045 ±0.037 | screen ✓ |
| keltner_breakout@v6 | sl_atr=3.0 | 10Y | 3282 | +105.5 | +0.032 ±0.028 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base (sl_atr=1.5) | BTCUSD | H1 | 5Y | 270 | +63.5 | +0.235 ±0.194 | 1.482 | 14.8 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | BTCUSD | H1 | 10Y | 446 | +106.3 | +0.238 ±0.166 | 1.456 | 14.8 | ! |
| keltner_breakout@v6 | base (sl_atr=1.5) | BTCUSD | H4 | 5Y | 81 | +40.6 | +0.501 ±0.426 | 1.935 | 9.1 | n<100 |
| keltner_breakout@v6 | base (sl_atr=1.5) | BTCUSD | H4 | 10Y | 158 | +62.0 | +0.392 ±0.293 | 1.708 | 9.1 | ! |
| keltner_breakout@v6 | base (sl_atr=1.5) | XAUUSD | H1 | 5Y | 311 | +9.0 | +0.029 ±0.139 | 1.055 | 37.8 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | XAUUSD | H1 | 10Y | 567 | +34.7 | +0.061 ±0.111 | 1.112 | 39.8 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | XAUUSD | H4 | 5Y | 111 | +8.0 | +0.072 ±0.198 | 1.174 | 12.7 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | XAUUSD | H4 | 10Y | 196 | +16.9 | +0.086 ±0.162 | 1.193 | 14.0 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | NAS100 | H1 | 5Y | 299 | +64.7 | +0.216 ±0.165 | 1.431 | 22.6 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | NAS100 | H1 | 10Y | 602 | +45.6 | +0.076 ±0.105 | 1.145 | 30.2 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | NAS100 | H4 | 5Y | 104 | +4.7 | +0.046 ±0.181 | 1.108 | 9.8 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | NAS100 | H4 | 10Y | 200 | -7.8 | -0.039 ±0.129 | 0.917 | 14.3 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | XTIUSD | H1 | 5Y | 283 | -53.1 | -0.188 ±0.117 | 0.668 | 58.2 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | XTIUSD | H1 | 10Y | 487 | -76.0 | -0.156 ±0.094 | 0.726 | 91.0 | ! |
| keltner_breakout@v6 | base (sl_atr=1.5) | XTIUSD | H4 | 5Y | 66 | -0.6 | -0.009 ±0.330 | 0.982 | 14.0 | n<100 |
| keltner_breakout@v6 | base (sl_atr=1.5) | XTIUSD | H4 | 10Y | 135 | -4.9 | -0.037 ±0.193 | 0.927 | 22.6 | ! |
| keltner_breakout@v6 | base (sl_atr=1.5) | GER40 | H1 | 5Y | 250 | +33.4 | +0.134 ±0.180 | 1.256 | 15.3 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | GER40 | H1 | 10Y | 506 | +53.7 | +0.106 ±0.124 | 1.193 | 23.0 |  |
| keltner_breakout@v6 | base (sl_atr=1.5) | GER40 | H4 | 5Y | 85 | +6.5 | +0.077 ±0.244 | 1.152 | 10.0 | n<100 |
| keltner_breakout@v6 | base (sl_atr=1.5) | GER40 | H4 | 10Y | 157 | +20.6 | +0.131 ±0.174 | 1.284 | 17.2 |  |
| keltner_breakout@v6 | sl_atr=2.0 | BTCUSD | H1 | 5Y | 263 | +38.4 | +0.146 ±0.157 | 1.334 | 13.3 |  |
| keltner_breakout@v6 | sl_atr=2.0 | BTCUSD | H1 | 10Y | 432 | +81.4 | +0.188 ±0.137 | 1.423 | 13.3 | ! |
| keltner_breakout@v6 | sl_atr=2.0 | BTCUSD | H4 | 5Y | 80 | +25.6 | +0.320 ±0.337 | 1.67 | 6.4 | n<100 |
| keltner_breakout@v6 | sl_atr=2.0 | BTCUSD | H4 | 10Y | 155 | +44.6 | +0.288 ±0.236 | 1.609 | 7.3 | ! |
| keltner_breakout@v6 | sl_atr=2.0 | XAUUSD | H1 | 5Y | 294 | +12.1 | +0.041 ±0.121 | 1.092 | 21.5 |  |
| keltner_breakout@v6 | sl_atr=2.0 | XAUUSD | H1 | 10Y | 544 | +26.4 | +0.049 ±0.094 | 1.105 | 24.1 |  |
| keltner_breakout@v6 | sl_atr=2.0 | XAUUSD | H4 | 5Y | 109 | +7.3 | +0.067 ±0.164 | 1.191 | 8.6 |  |
| keltner_breakout@v6 | sl_atr=2.0 | XAUUSD | H4 | 10Y | 194 | +10.5 | +0.054 ±0.131 | 1.142 | 10.2 |  |
| keltner_breakout@v6 | sl_atr=2.0 | NAS100 | H1 | 5Y | 291 | +46.7 | +0.161 ±0.137 | 1.374 | 20.7 |  |
| keltner_breakout@v6 | sl_atr=2.0 | NAS100 | H1 | 10Y | 585 | +22.2 | +0.038 ±0.087 | 1.085 | 32.7 |  |
| keltner_breakout@v6 | sl_atr=2.0 | NAS100 | H4 | 5Y | 103 | +0.8 | +0.008 ±0.149 | 1.021 | 8.1 |  |
| keltner_breakout@v6 | sl_atr=2.0 | NAS100 | H4 | 10Y | 198 | -9.9 | -0.050 ±0.106 | 0.872 | 13.7 |  |
| keltner_breakout@v6 | sl_atr=2.0 | XTIUSD | H1 | 5Y | 270 | -31.0 | -0.115 ±0.104 | 0.749 | 36.4 |  |
| keltner_breakout@v6 | sl_atr=2.0 | XTIUSD | H1 | 10Y | 468 | -46.8 | -0.100 ±0.085 | 0.789 | 57.8 | ! |
| keltner_breakout@v6 | sl_atr=2.0 | XTIUSD | H4 | 5Y | 65 | +1.1 | +0.016 ±0.276 | 1.038 | 10.9 | n<100 |
| keltner_breakout@v6 | sl_atr=2.0 | XTIUSD | H4 | 10Y | 131 | +2.0 | +0.015 ±0.165 | 1.04 | 14.9 | ! |
| keltner_breakout@v6 | sl_atr=2.0 | GER40 | H1 | 5Y | 242 | +24.1 | +0.099 ±0.147 | 1.226 | 14.3 |  |
| keltner_breakout@v6 | sl_atr=2.0 | GER40 | H1 | 10Y | 492 | +24.6 | +0.050 ±0.100 | 1.105 | 20.8 |  |
| keltner_breakout@v6 | sl_atr=2.0 | GER40 | H4 | 5Y | 84 | +5.2 | +0.062 ±0.192 | 1.156 | 8.7 | n<100 |
| keltner_breakout@v6 | sl_atr=2.0 | GER40 | H4 | 10Y | 155 | +16.9 | +0.109 ±0.137 | 1.304 | 13.8 |  |
| keltner_breakout@v6 | sl_atr=2.5 | BTCUSD | H1 | 5Y | 254 | +40.2 | +0.158 ±0.135 | 1.444 | 9.7 |  |
| keltner_breakout@v6 | sl_atr=2.5 | BTCUSD | H1 | 10Y | 420 | +79.6 | +0.190 ±0.118 | 1.521 | 9.7 | ! |
| keltner_breakout@v6 | sl_atr=2.5 | BTCUSD | H4 | 5Y | 79 | +19.2 | +0.243 ±0.281 | 1.582 | 5.7 | n<100 |
| keltner_breakout@v6 | sl_atr=2.5 | BTCUSD | H4 | 10Y | 153 | +35.5 | +0.232 ±0.197 | 1.571 | 6.5 | ! |
| keltner_breakout@v6 | sl_atr=2.5 | XAUUSD | H1 | 5Y | 289 | +11.7 | +0.040 ±0.104 | 1.105 | 18.6 |  |
| keltner_breakout@v6 | sl_atr=2.5 | XAUUSD | H1 | 10Y | 534 | +31.3 | +0.059 ±0.081 | 1.153 | 21.5 |  |
| keltner_breakout@v6 | sl_atr=2.5 | XAUUSD | H4 | 5Y | 108 | +6.7 | +0.062 ±0.133 | 1.221 | 5.8 |  |
| keltner_breakout@v6 | sl_atr=2.5 | XAUUSD | H4 | 10Y | 192 | +6.8 | +0.035 ±0.109 | 1.111 | 7.0 |  |
| keltner_breakout@v6 | sl_atr=2.5 | NAS100 | H1 | 5Y | 289 | +28.8 | +0.100 ±0.114 | 1.263 | 20.7 |  |
| keltner_breakout@v6 | sl_atr=2.5 | NAS100 | H1 | 10Y | 576 | +11.3 | +0.020 ±0.073 | 1.051 | 22.9 |  |
| keltner_breakout@v6 | sl_atr=2.5 | NAS100 | H4 | 5Y | 102 | -1.5 | -0.014 ±0.127 | 0.955 | 7.1 |  |
| keltner_breakout@v6 | sl_atr=2.5 | NAS100 | H4 | 10Y | 196 | -8.7 | -0.044 ±0.091 | 0.868 | 10.5 |  |
| keltner_breakout@v6 | sl_atr=2.5 | XTIUSD | H1 | 5Y | 265 | -24.1 | -0.091 ±0.091 | 0.763 | 30.1 |  |
| keltner_breakout@v6 | sl_atr=2.5 | XTIUSD | H1 | 10Y | 458 | -30.8 | -0.067 ±0.074 | 0.828 | 41.4 | ! |
| keltner_breakout@v6 | sl_atr=2.5 | XTIUSD | H4 | 5Y | 65 | -0.1 | -0.002 ±0.226 | 0.995 | 9.3 | n<100 |
| keltner_breakout@v6 | sl_atr=2.5 | XTIUSD | H4 | 10Y | 130 | +0.7 | +0.005 ±0.137 | 1.017 | 11.9 | ! |
| keltner_breakout@v6 | sl_atr=2.5 | GER40 | H1 | 5Y | 237 | +21.5 | +0.091 ±0.123 | 1.247 | 11.3 |  |
| keltner_breakout@v6 | sl_atr=2.5 | GER40 | H1 | 10Y | 486 | +11.8 | +0.024 ±0.084 | 1.058 | 21.3 |  |
| keltner_breakout@v6 | sl_atr=2.5 | GER40 | H4 | 5Y | 83 | +5.9 | +0.071 ±0.158 | 1.226 | 7.8 | n<100 |
| keltner_breakout@v6 | sl_atr=2.5 | GER40 | H4 | 10Y | 154 | +13.5 | +0.088 ±0.114 | 1.294 | 12.7 |  |
| keltner_breakout@v6 | sl_atr=3.0 | BTCUSD | H1 | 5Y | 254 | +30.8 | +0.121 ±0.115 | 1.387 | 7.6 |  |
| keltner_breakout@v6 | sl_atr=3.0 | BTCUSD | H1 | 10Y | 420 | +63.2 | +0.150 ±0.102 | 1.471 | 7.6 | ! |
| keltner_breakout@v6 | sl_atr=3.0 | BTCUSD | H4 | 5Y | 79 | +16.2 | +0.205 ±0.237 | 1.585 | 4.5 | n<100 |
| keltner_breakout@v6 | sl_atr=3.0 | BTCUSD | H4 | 10Y | 153 | +29.2 | +0.191 ±0.168 | 1.552 | 6.0 | ! |
| keltner_breakout@v6 | sl_atr=3.0 | XAUUSD | H1 | 5Y | 285 | +8.6 | +0.030 ±0.090 | 1.091 | 17.1 |  |
| keltner_breakout@v6 | sl_atr=3.0 | XAUUSD | H1 | 10Y | 529 | +21.7 | +0.041 ±0.069 | 1.122 | 20.0 |  |
| keltner_breakout@v6 | sl_atr=3.0 | XAUUSD | H4 | 5Y | 108 | +4.7 | +0.043 ±0.113 | 1.178 | 4.9 |  |
| keltner_breakout@v6 | sl_atr=3.0 | XAUUSD | H4 | 10Y | 192 | +6.1 | +0.032 ±0.092 | 1.117 | 6.2 |  |
| keltner_breakout@v6 | sl_atr=3.0 | NAS100 | H1 | 5Y | 288 | +20.9 | +0.073 ±0.098 | 1.22 | 18.0 |  |
| keltner_breakout@v6 | sl_atr=3.0 | NAS100 | H1 | 10Y | 571 | +6.3 | +0.011 ±0.063 | 1.033 | 18.7 |  |
| keltner_breakout@v6 | sl_atr=3.0 | NAS100 | H4 | 5Y | 102 | -3.2 | -0.031 ±0.111 | 0.89 | 6.6 |  |
| keltner_breakout@v6 | sl_atr=3.0 | NAS100 | H4 | 10Y | 196 | -11.0 | -0.056 ±0.080 | 0.814 | 11.4 |  |
| keltner_breakout@v6 | sl_atr=3.0 | XTIUSD | H1 | 5Y | 262 | -18.6 | -0.071 ±0.078 | 0.78 | 24.5 |  |
| keltner_breakout@v6 | sl_atr=3.0 | XTIUSD | H1 | 10Y | 455 | -24.5 | -0.054 ±0.063 | 0.837 | 33.9 | ! |
| keltner_breakout@v6 | sl_atr=3.0 | XTIUSD | H4 | 5Y | 65 | +0.2 | +0.003 ±0.189 | 1.01 | 7.1 | n<100 |
| keltner_breakout@v6 | sl_atr=3.0 | XTIUSD | H4 | 10Y | 130 | +0.1 | +0.001 ±0.116 | 1.004 | 9.7 | ! |
| keltner_breakout@v6 | sl_atr=3.0 | GER40 | H1 | 5Y | 236 | +15.8 | +0.067 ±0.105 | 1.21 | 10.5 |  |
| keltner_breakout@v6 | sl_atr=3.0 | GER40 | H1 | 10Y | 482 | +4.6 | +0.010 ±0.072 | 1.027 | 21.1 |  |
| keltner_breakout@v6 | sl_atr=3.0 | GER40 | H4 | 5Y | 83 | +4.4 | +0.053 ±0.134 | 1.198 | 6.7 | n<100 |
| keltner_breakout@v6 | sl_atr=3.0 | GER40 | H4 | 10Y | 154 | +9.8 | +0.063 ±0.097 | 1.245 | 11.7 |  |

Data warnings:
- keltner_breakout@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|sl_atr=2.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|sl_atr=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|sl_atr=2.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|sl_atr=2.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|sl_atr=2.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|sl_atr=2.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|sl_atr=2.5|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|sl_atr=2.5|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|sl_atr=3.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|sl_atr=3.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|sl_atr=3.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|sl_atr=3.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
