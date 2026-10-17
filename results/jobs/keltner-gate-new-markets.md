# JOB keltner-gate-new-markets | filter | keltner_breakout@v6 | 2026-10-17 01:15 UTC | 96 runs in 933s
Q: Do keltner_breakout v6's breaks with the 12-month trend earn on US500, silver, ether, JP225, UK100 and the yen pairs?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | 5Y | 2759 | +54.9 | +0.020 ±0.050 | +0.48 |  |
| keltner_breakout@v6 | base | 10Y | 5193 | -53.7 | -0.010 ±0.036 | -0.34 |  |
| keltner_breakout@v6 | +d1_mom12_with | 5Y | 1917 | +1.0 | +0.001 ±0.059 | +0.01 |  |
| keltner_breakout@v6 | +d1_mom12_with | 10Y | 3400 | -38.8 | -0.011 ±0.044 | -0.33 |  |
| keltner_breakout@v6 | -d1_mom12_with | 5Y | 480 | +38.7 | +0.081 ±0.129 | +0.82 | screen ✓ |
| keltner_breakout@v6 | -d1_mom12_with | 10Y | 1317 | -53.4 | -0.041 ±0.072 | -0.70 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | US500 | H1 | 5Y | 300 | -3.5 | -0.012 ±0.139 | 0.977 | 31.4 |  |
| keltner_breakout@v6 | base | US500 | H1 | 10Y | 586 | -50.3 | -0.086 ±0.092 | 0.839 | 51.3 |  |
| keltner_breakout@v6 | base | US500 | H4 | 5Y | 92 | +4.1 | +0.045 ±0.198 | 1.103 | 10.5 | n<100 |
| keltner_breakout@v6 | base | US500 | H4 | 10Y | 176 | -10.8 | -0.061 ±0.140 | 0.875 | 23.5 |  |
| keltner_breakout@v6 | base | XAGUSD | H1 | 5Y | 284 | -71.4 | -0.252 ±0.133 | 0.614 | 75.3 |  |
| keltner_breakout@v6 | base | XAGUSD | H1 | 10Y | 521 | -126.5 | -0.243 ±0.111 | 0.637 | 137.5 |  |
| keltner_breakout@v6 | base | XAGUSD | H4 | 5Y | 88 | +7.6 | +0.087 ±0.236 | 1.188 | 9.4 | n<100 |
| keltner_breakout@v6 | base | XAGUSD | H4 | 10Y | 155 | +15.7 | +0.101 ±0.200 | 1.212 | 12.9 |  |
| keltner_breakout@v6 | base | ETHUSD | H1 | 5Y | 259 | +55.2 | +0.213 ±0.195 | 1.401 | 20.0 |  |
| keltner_breakout@v6 | base | ETHUSD | H1 | 10Y | 414 | +33.9 | +0.082 ±0.149 | 1.136 | 49.1 | ! |
| keltner_breakout@v6 | base | ETHUSD | H4 | 5Y | 88 | +33.8 | +0.384 ±0.305 | 1.846 | 6.4 | n<100 |
| keltner_breakout@v6 | base | ETHUSD | H4 | 10Y | 156 | +51.3 | +0.329 ±0.234 | 1.686 | 7.7 | ! |
| keltner_breakout@v6 | base | JP225 | H1 | 5Y | 266 | +3.6 | +0.013 ±0.162 | 1.023 | 25.2 |  |
| keltner_breakout@v6 | base | JP225 | H1 | 10Y | 520 | -13.2 | -0.025 ±0.114 | 0.956 | 44.0 |  |
| keltner_breakout@v6 | base | JP225 | H4 | 5Y | 79 | +12.2 | +0.154 ±0.261 | 1.36 | 6.4 | n<100 |
| keltner_breakout@v6 | base | JP225 | H4 | 10Y | 164 | +16.1 | +0.098 ±0.173 | 1.214 | 8.3 |  |
| keltner_breakout@v6 | base | UK100 | H1 | 5Y | 228 | -21.0 | -0.092 ±0.168 | 0.845 | 30.8 |  |
| keltner_breakout@v6 | base | UK100 | H1 | 10Y | 466 | -64.2 | -0.138 ±0.112 | 0.775 | 70.1 |  |
| keltner_breakout@v6 | base | UK100 | H4 | 5Y | 66 | -17.2 | -0.261 ±0.204 | 0.542 | 18.3 | n<100 |
| keltner_breakout@v6 | base | UK100 | H4 | 10Y | 126 | -22.9 | -0.181 ±0.137 | 0.616 | 26.0 |  |
| keltner_breakout@v6 | base | USDJPY | H1 | 5Y | 280 | +55.1 | +0.197 ±0.185 | 1.376 | 24.5 |  |
| keltner_breakout@v6 | base | USDJPY | H1 | 10Y | 529 | +62.3 | +0.118 ±0.134 | 1.211 | 31.8 |  |
| keltner_breakout@v6 | base | USDJPY | H4 | 5Y | 93 | +10.9 | +0.117 ±0.239 | 1.251 | 12.3 | n<100 |
| keltner_breakout@v6 | base | USDJPY | H4 | 10Y | 163 | +16.2 | +0.099 ±0.173 | 1.217 | 14.8 |  |
| keltner_breakout@v6 | base | EURJPY | H1 | 5Y | 246 | +3.6 | +0.015 ±0.166 | 1.028 | 22.3 |  |
| keltner_breakout@v6 | base | EURJPY | H1 | 10Y | 473 | +23.2 | +0.049 ±0.126 | 1.09 | 33.2 |  |
| keltner_breakout@v6 | base | EURJPY | H4 | 5Y | 71 | -8.1 | -0.114 ±0.279 | 0.796 | 18.2 | n<100 |
| keltner_breakout@v6 | base | EURJPY | H4 | 10Y | 135 | -3.6 | -0.027 ±0.200 | 0.949 | 18.2 |  |
| keltner_breakout@v6 | base | GBPJPY | H1 | 5Y | 247 | -3.9 | -0.016 ±0.175 | 0.972 | 34.0 |  |
| keltner_breakout@v6 | base | GBPJPY | H1 | 10Y | 476 | +7.8 | +0.016 ±0.126 | 1.029 | 34.0 |  |
| keltner_breakout@v6 | base | GBPJPY | H4 | 5Y | 72 | -5.8 | -0.081 ±0.284 | 0.851 | 21.5 | n<100 |
| keltner_breakout@v6 | base | GBPJPY | H4 | 10Y | 133 | +11.2 | +0.084 ±0.239 | 1.161 | 21.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | US500 | H1 | 5Y | 188 | -24.3 | -0.129 ±0.168 | 0.763 | 31.0 |  |
| keltner_breakout@v6 | +d1_mom12_with | US500 | H1 | 10Y | 453 | -53.2 | -0.117 ±0.103 | 0.78 | 55.9 |  |
| keltner_breakout@v6 | +d1_mom12_with | US500 | H4 | 5Y | 52 | +6.1 | +0.118 ±0.305 | 1.256 | 3.4 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | US500 | H4 | 10Y | 137 | -6.5 | -0.047 ±0.164 | 0.903 | 16.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAGUSD | H1 | 5Y | 181 | -32.7 | -0.181 ±0.180 | 0.718 | 36.6 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAGUSD | H1 | 10Y | 288 | -32.9 | -0.114 ±0.166 | 0.822 | 53.7 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAGUSD | H4 | 5Y | 59 | +17.2 | +0.291 ±0.313 | 1.719 | 5.9 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XAGUSD | H4 | 10Y | 101 | +20.0 | +0.198 ±0.276 | 1.414 | 7.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | ETHUSD | H1 | 5Y | 140 | +17.8 | +0.127 ±0.235 | 1.226 | 20.0 |  |
| keltner_breakout@v6 | +d1_mom12_with | ETHUSD | H1 | 10Y | 236 | +16.9 | +0.072 ±0.175 | 1.125 | 20.0 | ! |
| keltner_breakout@v6 | +d1_mom12_with | ETHUSD | H4 | 5Y | 51 | +10.7 | +0.209 ±0.338 | 1.438 | 7.0 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | ETHUSD | H4 | 10Y | 100 | +21.3 | +0.213 ±0.263 | 1.43 | 7.0 | ! |
| keltner_breakout@v6 | +d1_mom12_with | JP225 | H1 | 5Y | 158 | +18.8 | +0.119 ±0.217 | 1.218 | 19.4 |  |
| keltner_breakout@v6 | +d1_mom12_with | JP225 | H1 | 10Y | 339 | +9.1 | +0.027 ±0.143 | 1.048 | 22.8 |  |
| keltner_breakout@v6 | +d1_mom12_with | JP225 | H4 | 5Y | 61 | +8.1 | +0.133 ±0.267 | 1.326 | 5.4 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | JP225 | H4 | 10Y | 116 | +21.9 | +0.189 ±0.209 | 1.456 | 5.4 |  |
| keltner_breakout@v6 | +d1_mom12_with | UK100 | H1 | 5Y | 175 | -26.4 | -0.151 ±0.195 | 0.755 | 29.2 |  |
| keltner_breakout@v6 | +d1_mom12_with | UK100 | H1 | 10Y | 319 | -66.6 | -0.209 ±0.129 | 0.665 | 68.7 |  |
| keltner_breakout@v6 | +d1_mom12_with | UK100 | H4 | 5Y | 53 | -12.2 | -0.230 ±0.246 | 0.61 | 12.7 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | UK100 | H4 | 10Y | 84 | -15.5 | -0.185 ±0.184 | 0.644 | 19.0 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | USDJPY | H1 | 5Y | 238 | +48.4 | +0.204 ±0.205 | 1.384 | 22.6 |  |
| keltner_breakout@v6 | +d1_mom12_with | USDJPY | H1 | 10Y | 312 | +52.3 | +0.168 ±0.173 | 1.317 | 22.6 |  |
| keltner_breakout@v6 | +d1_mom12_with | USDJPY | H4 | 5Y | 81 | +12.3 | +0.152 ±0.260 | 1.337 | 9.2 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | USDJPY | H4 | 10Y | 107 | +8.2 | +0.077 ±0.217 | 1.16 | 13.4 |  |
| keltner_breakout@v6 | +d1_mom12_with | EURJPY | H1 | 5Y | 182 | -4.2 | -0.023 ±0.192 | 0.955 | 25.4 |  |
| keltner_breakout@v6 | +d1_mom12_with | EURJPY | H1 | 10Y | 314 | +1.8 | +0.006 ±0.143 | 1.011 | 25.4 |  |
| keltner_breakout@v6 | +d1_mom12_with | EURJPY | H4 | 5Y | 64 | -5.3 | -0.083 ±0.308 | 0.857 | 15.4 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | EURJPY | H4 | 10Y | 94 | -14.1 | -0.150 ±0.231 | 0.737 | 16.9 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | GBPJPY | H1 | 5Y | 182 | -20.2 | -0.111 ±0.203 | 0.815 | 36.2 |  |
| keltner_breakout@v6 | +d1_mom12_with | GBPJPY | H1 | 10Y | 313 | -6.3 | -0.020 ±0.156 | 0.965 | 36.2 |  |
| keltner_breakout@v6 | +d1_mom12_with | GBPJPY | H4 | 5Y | 52 | -13.2 | -0.254 ±0.273 | 0.547 | 14.9 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | GBPJPY | H4 | 10Y | 87 | +4.7 | +0.054 ±0.310 | 1.101 | 14.9 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | US500 | H1 | 5Y | 61 | +7.7 | +0.127 ±0.308 | 1.257 | 4.9 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | US500 | H1 | 10Y | 82 | +12.6 | +0.154 ±0.258 | 1.329 | 4.9 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | US500 | H4 | 5Y | 24 | -5.2 | -0.216 ±0.279 | 0.553 | 8.2 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | US500 | H4 | 10Y | 26 | -6.5 | -0.249 ±0.262 | 0.498 | 8.2 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAGUSD | H1 | 5Y | 55 | -21.0 | -0.382 ±0.293 | 0.474 | 21.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAGUSD | H1 | 10Y | 184 | -85.2 | -0.463 ±0.130 | 0.359 | 85.2 |  |
| keltner_breakout@v6 | -d1_mom12_with | XAGUSD | H4 | 5Y | 14 | -2.4 | -0.174 ±0.503 | 0.674 | 4.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAGUSD | H4 | 10Y | 42 | -9.7 | -0.232 ±0.242 | 0.549 | 10.2 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | ETHUSD | H1 | 5Y | 82 | +39.0 | +0.475 ±0.440 | 1.959 | 6.3 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | ETHUSD | H1 | 10Y | 148 | +2.7 | +0.018 ±0.271 | 1.029 | 39.8 | ! |
| keltner_breakout@v6 | -d1_mom12_with | ETHUSD | H4 | 5Y | 24 | +22.2 | +0.924 ±0.780 | 3.308 | 3.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | ETHUSD | H4 | 10Y | 44 | +19.2 | +0.436 ±0.487 | 1.933 | 5.4 | n<100 ! |
| keltner_breakout@v6 | -d1_mom12_with | JP225 | H1 | 5Y | 64 | -15.0 | -0.235 ±0.293 | 0.62 | 20.8 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | JP225 | H1 | 10Y | 128 | -21.9 | -0.171 ±0.209 | 0.718 | 27.7 |  |
| keltner_breakout@v6 | -d1_mom12_with | JP225 | H4 | 5Y | 9 | -3.6 | -0.399 ±0.770 | 0.5 | 7.2 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | JP225 | H4 | 10Y | 27 | -1.5 | -0.056 ±0.435 | 0.894 | 7.3 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | UK100 | H1 | 5Y | 22 | +11.0 | +0.500 ±0.607 | 2.165 | 2.7 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | UK100 | H1 | 10Y | 98 | +8.1 | +0.083 ±0.252 | 1.154 | 10.5 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | UK100 | H4 | 5Y | 8 | -3.1 | -0.382 ±0.353 | 0.195 | 3.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | UK100 | H4 | 10Y | 28 | -7.0 | -0.251 ±0.220 | 0.414 | 7.5 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | USDJPY | H1 | 5Y | 44 | +10.1 | +0.229 ±0.420 | 1.487 | 5.4 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | USDJPY | H1 | 10Y | 168 | +2.7 | +0.016 ±0.237 | 1.027 | 22.8 |  |
| keltner_breakout@v6 | -d1_mom12_with | USDJPY | H4 | 5Y | 13 | -2.5 | -0.190 ±0.565 | 0.677 | 7.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | USDJPY | H4 | 10Y | 44 | +1.9 | +0.044 ±0.324 | 1.094 | 7.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | EURJPY | H1 | 5Y | 25 | +6.6 | +0.264 ±0.592 | 1.525 | 3.9 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | EURJPY | H1 | 10Y | 117 | +10.3 | +0.088 ±0.289 | 1.143 | 20.2 |  |
| keltner_breakout@v6 | -d1_mom12_with | EURJPY | H4 | 5Y | 7 | -3.7 | -0.522 ±0.327 | 0.037 | 3.8 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | EURJPY | H4 | 10Y | 29 | +10.3 | +0.354 ±0.493 | 1.965 | 4.3 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GBPJPY | H1 | 5Y | 21 | +5.1 | +0.243 ±0.574 | 1.564 | 4.4 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GBPJPY | H1 | 10Y | 118 | +9.2 | +0.078 ±0.254 | 1.155 | 14.2 |  |
| keltner_breakout@v6 | -d1_mom12_with | GBPJPY | H4 | 5Y | 7 | -6.6 | -0.940 ±0.098 | 0.0 | 6.6 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GBPJPY | H4 | 10Y | 34 | +1.4 | +0.041 ±0.421 | 1.079 | 8.0 | n<100 |

Data warnings:
- keltner_breakout@v6|base|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v6|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v6|+d1_mom12_with|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v6|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v6|-d1_mom12_with|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v6|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
