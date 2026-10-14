# JOB keltner-v4-len-sweep | sweep | keltner_breakout@v4 | 2026-10-14 00:41 UTC | 60 runs in 145s
Q: Does keltner_breakout@v4 earn more with a 10, 20 or 50-bar channel?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base (kc_len=20) | 5Y | 2837 | +209.8 | +0.074 ±0.050 | screen ✓ |
| keltner_breakout@v4 | base (kc_len=20) | 10Y | 5220 | +276.8 | +0.053 ±0.037 | screen ✓ |
| keltner_breakout@v4 | kc_len=10 | 5Y | 1543 | +123.8 | +0.080 ±0.059 | screen ✓ |
| keltner_breakout@v4 | kc_len=10 | 10Y | 2903 | +194.9 | +0.067 ±0.043 | screen ✓ |
| keltner_breakout@v4 | kc_len=50 | 5Y | 3073 | +241.0 | +0.078 ±0.059 | screen ✓ |
| keltner_breakout@v4 | kc_len=50 | 10Y | 5646 | +305.5 | +0.054 ±0.045 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base (kc_len=20) | BTCUSD | H1 | 5Y | 400 | +28.1 | +0.070 ±0.149 | 1.127 | 18.0 |  |
| keltner_breakout@v4 | base (kc_len=20) | BTCUSD | H1 | 10Y | 639 | +65.9 | +0.103 ±0.130 | 1.185 | 18.0 | ! |
| keltner_breakout@v4 | base (kc_len=20) | BTCUSD | H4 | 5Y | 117 | +45.7 | +0.391 ±0.347 | 1.771 | 8.6 |  |
| keltner_breakout@v4 | base (kc_len=20) | BTCUSD | H4 | 10Y | 222 | +77.7 | +0.350 ±0.241 | 1.672 | 9.3 | ! |
| keltner_breakout@v4 | base (kc_len=20) | XAUUSD | H1 | 5Y | 454 | +31.8 | +0.070 ±0.127 | 1.127 | 53.4 |  |
| keltner_breakout@v4 | base (kc_len=20) | XAUUSD | H1 | 10Y | 822 | +70.5 | +0.086 ±0.097 | 1.156 | 53.4 |  |
| keltner_breakout@v4 | base (kc_len=20) | XAUUSD | H4 | 5Y | 155 | +27.2 | +0.176 ±0.190 | 1.409 | 17.8 |  |
| keltner_breakout@v4 | base (kc_len=20) | XAUUSD | H4 | 10Y | 289 | +29.1 | +0.101 ±0.144 | 1.216 | 22.7 |  |
| keltner_breakout@v4 | base (kc_len=20) | NAS100 | H1 | 5Y | 447 | +39.0 | +0.087 ±0.126 | 1.165 | 39.1 |  |
| keltner_breakout@v4 | base (kc_len=20) | NAS100 | H1 | 10Y | 908 | -2.7 | -0.003 ±0.080 | 0.994 | 50.0 |  |
| keltner_breakout@v4 | base (kc_len=20) | NAS100 | H4 | 5Y | 168 | +22.4 | +0.133 ±0.153 | 1.334 | 14.1 |  |
| keltner_breakout@v4 | base (kc_len=20) | NAS100 | H4 | 10Y | 340 | +1.6 | +0.005 ±0.102 | 1.01 | 28.1 |  |
| keltner_breakout@v4 | base (kc_len=20) | XTIUSD | H1 | 5Y | 448 | -55.1 | -0.123 ±0.104 | 0.786 | 68.6 |  |
| keltner_breakout@v4 | base (kc_len=20) | XTIUSD | H1 | 10Y | 751 | -64.2 | -0.085 ±0.086 | 0.85 | 82.1 | ! |
| keltner_breakout@v4 | base (kc_len=20) | XTIUSD | H4 | 5Y | 135 | -8.4 | -0.062 ±0.211 | 0.884 | 23.9 |  |
| keltner_breakout@v4 | base (kc_len=20) | XTIUSD | H4 | 10Y | 241 | -15.8 | -0.065 ±0.144 | 0.878 | 33.6 | ! |
| keltner_breakout@v4 | base (kc_len=20) | GER40 | H1 | 5Y | 385 | +54.7 | +0.142 ±0.145 | 1.274 | 15.3 |  |
| keltner_breakout@v4 | base (kc_len=20) | GER40 | H1 | 10Y | 760 | +60.0 | +0.079 ±0.101 | 1.142 | 44.6 |  |
| keltner_breakout@v4 | base (kc_len=20) | GER40 | H4 | 5Y | 128 | +24.4 | +0.191 ±0.202 | 1.441 | 10.1 |  |
| keltner_breakout@v4 | base (kc_len=20) | GER40 | H4 | 10Y | 248 | +54.5 | +0.220 ±0.144 | 1.529 | 11.6 |  |
| keltner_breakout@v4 | kc_len=10 | BTCUSD | H1 | 5Y | 239 | +51.7 | +0.216 ±0.186 | 1.459 | 12.8 |  |
| keltner_breakout@v4 | kc_len=10 | BTCUSD | H1 | 10Y | 403 | +64.0 | +0.159 ±0.145 | 1.338 | 12.8 | ! |
| keltner_breakout@v4 | kc_len=10 | BTCUSD | H4 | 5Y | 77 | +36.2 | +0.470 ±0.372 | 2.101 | 4.3 | n<100 |
| keltner_breakout@v4 | kc_len=10 | BTCUSD | H4 | 10Y | 138 | +66.1 | +0.479 ±0.261 | 2.229 | 4.3 | ! |
| keltner_breakout@v4 | kc_len=10 | XAUUSD | H1 | 5Y | 253 | +16.8 | +0.066 ±0.161 | 1.131 | 23.9 |  |
| keltner_breakout@v4 | kc_len=10 | XAUUSD | H1 | 10Y | 466 | +33.6 | +0.072 ±0.119 | 1.139 | 25.1 |  |
| keltner_breakout@v4 | kc_len=10 | XAUUSD | H4 | 5Y | 82 | -4.8 | -0.058 ±0.227 | 0.877 | 13.1 | n<100 |
| keltner_breakout@v4 | kc_len=10 | XAUUSD | H4 | 10Y | 146 | -2.7 | -0.019 ±0.184 | 0.961 | 13.1 |  |
| keltner_breakout@v4 | kc_len=10 | NAS100 | H1 | 5Y | 285 | +47.3 | +0.166 ±0.129 | 1.396 | 14.0 |  |
| keltner_breakout@v4 | kc_len=10 | NAS100 | H1 | 10Y | 550 | +44.5 | +0.081 ±0.088 | 1.184 | 21.4 |  |
| keltner_breakout@v4 | kc_len=10 | NAS100 | H4 | 5Y | 73 | +2.7 | +0.037 ±0.198 | 1.093 | 5.5 | n<100 |
| keltner_breakout@v4 | kc_len=10 | NAS100 | H4 | 10Y | 143 | -7.1 | -0.050 ±0.135 | 0.883 | 15.4 |  |
| keltner_breakout@v4 | kc_len=10 | XTIUSD | H1 | 5Y | 208 | -17.0 | -0.082 ±0.142 | 0.834 | 27.8 |  |
| keltner_breakout@v4 | kc_len=10 | XTIUSD | H1 | 10Y | 388 | -40.0 | -0.103 ±0.098 | 0.793 | 57.6 | ! |
| keltner_breakout@v4 | kc_len=10 | XTIUSD | H4 | 5Y | 55 | -12.8 | -0.232 ±0.178 | 0.493 | 18.1 | n<100 |
| keltner_breakout@v4 | kc_len=10 | XTIUSD | H4 | 10Y | 112 | -15.9 | -0.142 ±0.143 | 0.677 | 26.0 | ! |
| keltner_breakout@v4 | kc_len=10 | GER40 | H1 | 5Y | 219 | -7.6 | -0.035 ±0.121 | 0.926 | 21.4 |  |
| keltner_breakout@v4 | kc_len=10 | GER40 | H1 | 10Y | 444 | +27.3 | +0.061 ±0.105 | 1.125 | 21.4 |  |
| keltner_breakout@v4 | kc_len=10 | GER40 | H4 | 5Y | 52 | +11.2 | +0.216 ±0.297 | 1.529 | 6.9 | n<100 |
| keltner_breakout@v4 | kc_len=10 | GER40 | H4 | 10Y | 113 | +25.2 | +0.223 ±0.190 | 1.596 | 10.4 |  |
| keltner_breakout@v4 | kc_len=50 | BTCUSD | H1 | 5Y | 402 | +47.9 | +0.119 ±0.245 | 1.19 | 24.3 |  |
| keltner_breakout@v4 | kc_len=50 | BTCUSD | H1 | 10Y | 662 | +54.7 | +0.083 ±0.174 | 1.124 | 47.0 | ! |
| keltner_breakout@v4 | kc_len=50 | BTCUSD | H4 | 5Y | 139 | +23.8 | +0.171 ±0.281 | 1.31 | 13.2 |  |
| keltner_breakout@v4 | kc_len=50 | BTCUSD | H4 | 10Y | 238 | +26.3 | +0.110 ±0.202 | 1.192 | 27.9 | ! |
| keltner_breakout@v4 | kc_len=50 | XAUUSD | H1 | 5Y | 438 | +100.7 | +0.230 ±0.162 | 1.41 | 27.9 |  |
| keltner_breakout@v4 | kc_len=50 | XAUUSD | H1 | 10Y | 824 | +121.2 | +0.147 ±0.124 | 1.252 | 50.1 |  |
| keltner_breakout@v4 | kc_len=50 | XAUUSD | H4 | 5Y | 171 | +14.4 | +0.084 ±0.175 | 1.172 | 23.2 |  |
| keltner_breakout@v4 | kc_len=50 | XAUUSD | H4 | 10Y | 315 | +13.6 | +0.043 ±0.138 | 1.083 | 26.9 |  |
| keltner_breakout@v4 | kc_len=50 | NAS100 | H1 | 5Y | 481 | +25.8 | +0.054 ±0.142 | 1.09 | 53.0 |  |
| keltner_breakout@v4 | kc_len=50 | NAS100 | H1 | 10Y | 964 | +0.7 | +0.001 ±0.096 | 1.001 | 54.2 |  |
| keltner_breakout@v4 | kc_len=50 | NAS100 | H4 | 5Y | 189 | +24.0 | +0.127 ±0.163 | 1.266 | 11.5 |  |
| keltner_breakout@v4 | kc_len=50 | NAS100 | H4 | 10Y | 372 | +29.7 | +0.080 ±0.108 | 1.168 | 11.5 |  |
| keltner_breakout@v4 | kc_len=50 | XTIUSD | H1 | 5Y | 487 | -41.2 | -0.085 ±0.127 | 0.859 | 55.4 |  |
| keltner_breakout@v4 | kc_len=50 | XTIUSD | H1 | 10Y | 813 | -50.2 | -0.062 ±0.101 | 0.9 | 77.9 | ! |
| keltner_breakout@v4 | kc_len=50 | XTIUSD | H4 | 5Y | 167 | -9.8 | -0.059 ±0.157 | 0.884 | 19.9 |  |
| keltner_breakout@v4 | kc_len=50 | XTIUSD | H4 | 10Y | 285 | -2.8 | -0.010 ±0.121 | 0.981 | 19.9 | ! |
| keltner_breakout@v4 | kc_len=50 | GER40 | H1 | 5Y | 439 | +43.2 | +0.098 ±0.157 | 1.16 | 22.8 |  |
| keltner_breakout@v4 | kc_len=50 | GER40 | H1 | 10Y | 853 | +47.1 | +0.055 ±0.112 | 1.088 | 45.2 |  |
| keltner_breakout@v4 | kc_len=50 | GER40 | H4 | 5Y | 160 | +12.3 | +0.077 ±0.198 | 1.152 | 18.5 |  |
| keltner_breakout@v4 | kc_len=50 | GER40 | H4 | 10Y | 320 | +64.9 | +0.203 ±0.291 | 1.421 | 18.5 |  |

Data warnings:
- keltner_breakout@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|kc_len=10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|kc_len=10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|kc_len=10|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|kc_len=10|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|kc_len=50|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|kc_len=50|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|kc_len=50|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|kc_len=50|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
