# JOB trend-strong-new-markets-keltner | filter | keltner_breakout@v9 | 2026-10-17 14:53 UTC | 200 runs in 2342s
Q: Do keltner_breakout v9's breaks in a strong year earn on markets it never traded?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 5Y | 2201 | -11.4 | -0.005 ±0.055 | -0.11 |  |
| keltner_breakout@v9 | base | 10Y | 3734 | -75.5 | -0.020 ±0.042 | -0.60 |  |
| keltner_breakout@v9 | +mom12_very | 5Y | 513 | +25.1 | +0.049 ±0.120 | +0.58 |  |
| keltner_breakout@v9 | +mom12_very | 10Y | 777 | +25.2 | +0.032 ±0.096 | +0.49 |  |
| keltner_breakout@v9 | -mom12_very | 5Y | 1723 | -26.3 | -0.015 ±0.061 | -0.30 |  |
| keltner_breakout@v9 | -mom12_very | 10Y | 2988 | -99.8 | -0.033 ±0.046 | -0.90 |  |
| keltner_breakout@v9 | +volk10 | 5Y | 679 | +12.5 | +0.018 | +0.27 |  |
| keltner_breakout@v9 | +volk10 | 10Y | 1143 | +1.4 | +0.001 ±0.075 | +0.02 |  |
| keltner_breakout@v9 | -volk10 | 5Y | 1553 | -46.7 | -0.030 ±0.065 | -0.58 |  |
| keltner_breakout@v9 | -volk10 | 10Y | 2629 | -90.1 | -0.034 ±0.050 | -0.89 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | US500 | H1 | 5Y | 188 | -24.3 | -0.129 ±0.168 | 0.763 | 31.0 |  |
| keltner_breakout@v9 | base | US500 | H1 | 10Y | 453 | -53.2 | -0.117 ±0.103 | 0.78 | 55.9 |  |
| keltner_breakout@v9 | base | US500 | H4 | 5Y | 52 | +6.1 | +0.118 ±0.305 | 1.256 | 3.4 | n<100 |
| keltner_breakout@v9 | base | US500 | H4 | 10Y | 137 | -6.5 | -0.047 ±0.164 | 0.903 | 16.5 |  |
| keltner_breakout@v9 | base | XAGUSD | H1 | 5Y | 181 | -32.7 | -0.181 ±0.180 | 0.718 | 36.6 |  |
| keltner_breakout@v9 | base | XAGUSD | H1 | 10Y | 288 | -32.9 | -0.114 ±0.166 | 0.822 | 53.7 |  |
| keltner_breakout@v9 | base | XAGUSD | H4 | 5Y | 59 | +17.2 | +0.291 ±0.313 | 1.719 | 5.9 | n<100 |
| keltner_breakout@v9 | base | XAGUSD | H4 | 10Y | 101 | +20.0 | +0.198 ±0.276 | 1.414 | 7.5 |  |
| keltner_breakout@v9 | base | ETHUSD | H1 | 5Y | 140 | +17.8 | +0.127 ±0.235 | 1.226 | 20.0 |  |
| keltner_breakout@v9 | base | ETHUSD | H1 | 10Y | 236 | +16.9 | +0.072 ±0.175 | 1.125 | 20.0 | ! |
| keltner_breakout@v9 | base | ETHUSD | H4 | 5Y | 51 | +10.7 | +0.209 ±0.338 | 1.438 | 7.0 | n<100 |
| keltner_breakout@v9 | base | ETHUSD | H4 | 10Y | 100 | +21.3 | +0.213 ±0.263 | 1.43 | 7.0 | ! |
| keltner_breakout@v9 | base | SOLUSD | H1 | 5Y | 98 | -23.5 | -0.240 ±0.239 | 0.629 | 23.5 | n<100 ! |
| keltner_breakout@v9 | base | SOLUSD | H1 | 10Y | 98 | -23.5 | -0.240 ±0.239 | 0.629 | 23.5 | n<100 ! |
| keltner_breakout@v9 | base | SOLUSD | H4 | 5Y | 31 | -3.2 | -0.103 ±0.331 | 0.819 | 9.0 | n<100 ! |
| keltner_breakout@v9 | base | SOLUSD | H4 | 10Y | 31 | -3.2 | -0.103 ±0.331 | 0.819 | 9.0 | n<100 ! |
| keltner_breakout@v9 | base | JP225 | H1 | 5Y | 158 | +18.8 | +0.119 ±0.217 | 1.218 | 19.4 |  |
| keltner_breakout@v9 | base | JP225 | H1 | 10Y | 339 | +9.1 | +0.027 ±0.143 | 1.048 | 22.8 |  |
| keltner_breakout@v9 | base | JP225 | H4 | 5Y | 61 | +8.1 | +0.133 ±0.267 | 1.326 | 5.4 | n<100 |
| keltner_breakout@v9 | base | JP225 | H4 | 10Y | 116 | +21.9 | +0.189 ±0.209 | 1.456 | 5.4 |  |
| keltner_breakout@v9 | base | UK100 | H1 | 5Y | 175 | -26.4 | -0.151 ±0.195 | 0.755 | 29.2 |  |
| keltner_breakout@v9 | base | UK100 | H1 | 10Y | 319 | -66.6 | -0.209 ±0.129 | 0.665 | 68.7 |  |
| keltner_breakout@v9 | base | UK100 | H4 | 5Y | 53 | -12.2 | -0.230 ±0.246 | 0.61 | 12.7 | n<100 |
| keltner_breakout@v9 | base | UK100 | H4 | 10Y | 84 | -15.5 | -0.185 ±0.184 | 0.644 | 19.0 | n<100 |
| keltner_breakout@v9 | base | USDJPY | H1 | 5Y | 238 | +48.4 | +0.204 ±0.205 | 1.384 | 22.6 |  |
| keltner_breakout@v9 | base | USDJPY | H1 | 10Y | 312 | +52.3 | +0.168 ±0.173 | 1.317 | 22.6 |  |
| keltner_breakout@v9 | base | USDJPY | H4 | 5Y | 81 | +12.3 | +0.152 ±0.260 | 1.337 | 9.2 | n<100 |
| keltner_breakout@v9 | base | USDJPY | H4 | 10Y | 107 | +8.2 | +0.077 ±0.217 | 1.16 | 13.4 |  |
| keltner_breakout@v9 | base | EURJPY | H1 | 5Y | 221 | -3.0 | -0.014 ±0.173 | 0.974 | 25.4 |  |
| keltner_breakout@v9 | base | EURJPY | H1 | 10Y | 314 | +1.8 | +0.006 ±0.143 | 1.011 | 25.4 |  |
| keltner_breakout@v9 | base | EURJPY | H4 | 5Y | 66 | -5.4 | -0.081 ±0.298 | 0.856 | 15.4 | n<100 |
| keltner_breakout@v9 | base | EURJPY | H4 | 10Y | 94 | -14.1 | -0.150 ±0.231 | 0.737 | 16.9 | n<100 |
| keltner_breakout@v9 | base | GBPJPY | H1 | 5Y | 228 | -11.1 | -0.049 ±0.183 | 0.916 | 36.2 |  |
| keltner_breakout@v9 | base | GBPJPY | H1 | 10Y | 313 | -6.3 | -0.020 ±0.156 | 0.965 | 36.2 |  |
| keltner_breakout@v9 | base | GBPJPY | H4 | 5Y | 64 | +0.3 | +0.005 ±0.310 | 1.009 | 14.9 | n<100 |
| keltner_breakout@v9 | base | GBPJPY | H4 | 10Y | 87 | +4.7 | +0.054 ±0.310 | 1.101 | 14.9 | n<100 |
| keltner_breakout@v9 | base | AUDUSD | H1 | 5Y | 43 | -7.1 | -0.166 ±0.438 | 0.77 | 14.3 | n<100 |
| keltner_breakout@v9 | base | AUDUSD | H1 | 10Y | 161 | -6.8 | -0.042 ±0.255 | 0.934 | 33.2 |  |
| keltner_breakout@v9 | base | AUDUSD | H4 | 5Y | 13 | -2.2 | -0.173 ±0.663 | 0.714 | 6.7 | n<100 |
| keltner_breakout@v9 | base | AUDUSD | H4 | 10Y | 44 | -3.2 | -0.072 ±0.319 | 0.851 | 11.6 | n<100 |
| keltner_breakout@v9 | +mom12_very | US500 | H1 | 5Y | 35 | -1.9 | -0.054 ±0.597 | 0.912 | 9.5 | n<100 |
| keltner_breakout@v9 | +mom12_very | US500 | H1 | 10Y | 90 | +3.3 | +0.036 ±0.316 | 1.065 | 9.5 | n<100 |
| keltner_breakout@v9 | +mom12_very | US500 | H4 | 5Y | 10 | +2.8 | +0.276 ±0.858 | 1.704 | 2.9 | n<100 |
| keltner_breakout@v9 | +mom12_very | US500 | H4 | 10Y | 31 | +4.9 | +0.160 ±0.353 | 1.432 | 2.9 | n<100 |
| keltner_breakout@v9 | +mom12_very | XAGUSD | H1 | 5Y | 97 | -16.0 | -0.165 ±0.222 | 0.734 | 27.3 | n<100 |
| keltner_breakout@v9 | +mom12_very | XAGUSD | H1 | 10Y | 135 | -15.2 | -0.112 ±0.217 | 0.819 | 32.6 |  |
| keltner_breakout@v9 | +mom12_very | XAGUSD | H4 | 5Y | 34 | +2.6 | +0.078 ±0.406 | 1.158 | 6.2 | n<100 |
| keltner_breakout@v9 | +mom12_very | XAGUSD | H4 | 10Y | 49 | -2.5 | -0.050 ±0.309 | 0.902 | 11.5 | n<100 |
| keltner_breakout@v9 | +mom12_very | ETHUSD | H1 | 5Y | 84 | +11.1 | +0.132 ±0.303 | 1.24 | 15.1 | n<100 |
| keltner_breakout@v9 | +mom12_very | ETHUSD | H1 | 10Y | 169 | +7.6 | +0.045 ±0.203 | 1.079 | 15.1 | ! |
| keltner_breakout@v9 | +mom12_very | ETHUSD | H4 | 5Y | 29 | +10.2 | +0.352 ±0.506 | 1.694 | 5.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | ETHUSD | H4 | 10Y | 68 | +23.6 | +0.348 ±0.351 | 1.705 | 5.0 | n<100 ! |
| keltner_breakout@v9 | +mom12_very | SOLUSD | H1 | 5Y | 77 | -19.6 | -0.254 ±0.270 | 0.616 | 21.2 | n<100 ! |
| keltner_breakout@v9 | +mom12_very | SOLUSD | H1 | 10Y | 77 | -19.6 | -0.254 ±0.270 | 0.616 | 21.2 | n<100 ! |
| keltner_breakout@v9 | +mom12_very | SOLUSD | H4 | 5Y | 27 | -5.5 | -0.202 ±0.350 | 0.67 | 10.2 | n<100 ! |
| keltner_breakout@v9 | +mom12_very | SOLUSD | H4 | 10Y | 27 | -5.5 | -0.202 ±0.350 | 0.67 | 10.2 | n<100 ! |
| keltner_breakout@v9 | +mom12_very | JP225 | H1 | 5Y | 49 | +14.7 | +0.301 ±0.432 | 1.569 | 5.1 | n<100 |
| keltner_breakout@v9 | +mom12_very | JP225 | H1 | 10Y | 78 | +12.6 | +0.162 ±0.323 | 1.302 | 8.5 | n<100 |
| keltner_breakout@v9 | +mom12_very | JP225 | H4 | 5Y | 21 | +6.7 | +0.317 ±0.477 | 2.043 | 1.8 | n<100 |
| keltner_breakout@v9 | +mom12_very | JP225 | H4 | 10Y | 32 | +2.3 | +0.073 ±0.377 | 1.164 | 5.6 | n<100 |
| keltner_breakout@v9 | +mom12_very | UK100 | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | UK100 | H1 | 10Y | 3 | -0.1 | -0.041 ±1.236 | 0.922 | 1.6 | n<100 |
| keltner_breakout@v9 | +mom12_very | UK100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | UK100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | USDJPY | H1 | 5Y | 10 | +10.5 | +1.053 ±2.120 | 3.492 | 2.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | USDJPY | H1 | 10Y | 10 | +10.5 | +1.053 ±2.120 | 3.492 | 2.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | USDJPY | H4 | 5Y | 6 | +4.2 | +0.702 ±1.224 | 3.9 | 1.5 | n<100 |
| keltner_breakout@v9 | +mom12_very | USDJPY | H4 | 10Y | 6 | +4.2 | +0.702 ±1.224 | 3.9 | 1.5 | n<100 |
| keltner_breakout@v9 | +mom12_very | EURJPY | H1 | 5Y | 32 | +5.3 | +0.166 ±0.460 | 1.321 | 5.7 | n<100 |
| keltner_breakout@v9 | +mom12_very | EURJPY | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | EURJPY | H4 | 5Y | 2 | -0.1 | -0.036 ±0.033 | 0.0 | 0.1 | n<100 |
| keltner_breakout@v9 | +mom12_very | EURJPY | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | GBPJPY | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | GBPJPY | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | GBPJPY | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | GBPJPY | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | AUDUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | AUDUSD | H1 | 10Y | 2 | -1.1 | -0.554 ±0.801 | 0.0 | 1.1 | n<100 |
| keltner_breakout@v9 | +mom12_very | AUDUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | +mom12_very | AUDUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v9 | -mom12_very | US500 | H1 | 5Y | 158 | -24.7 | -0.156 ±0.154 | 0.71 | 30.1 |  |
| keltner_breakout@v9 | -mom12_very | US500 | H1 | 10Y | 371 | -56.0 | -0.151 ±0.102 | 0.716 | 58.7 |  |
| keltner_breakout@v9 | -mom12_very | US500 | H4 | 5Y | 43 | +2.4 | +0.055 ±0.318 | 1.112 | 3.7 | n<100 |
| keltner_breakout@v9 | -mom12_very | US500 | H4 | 10Y | 107 | -12.5 | -0.117 ±0.184 | 0.78 | 18.6 |  |
| keltner_breakout@v9 | -mom12_very | XAGUSD | H1 | 5Y | 86 | -10.0 | -0.116 ±0.301 | 0.822 | 18.0 | n<100 |
| keltner_breakout@v9 | -mom12_very | XAGUSD | H1 | 10Y | 158 | -14.3 | -0.091 ±0.247 | 0.862 | 23.0 |  |
| keltner_breakout@v9 | -mom12_very | XAGUSD | H4 | 5Y | 26 | +15.6 | +0.599 ±0.465 | 3.199 | 1.8 | n<100 |
| keltner_breakout@v9 | -mom12_very | XAGUSD | H4 | 10Y | 53 | +23.6 | +0.445 ±0.438 | 2.016 | 3.9 | n<100 |
| keltner_breakout@v9 | -mom12_very | ETHUSD | H1 | 5Y | 62 | +6.0 | +0.096 ±0.343 | 1.168 | 13.8 | n<100 |
| keltner_breakout@v9 | -mom12_very | ETHUSD | H1 | 10Y | 73 | +8.6 | +0.118 ±0.324 | 1.204 | 13.8 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | ETHUSD | H4 | 5Y | 25 | -0.2 | -0.009 ±0.385 | 0.982 | 7.9 | n<100 |
| keltner_breakout@v9 | -mom12_very | ETHUSD | H4 | 10Y | 35 | -3.0 | -0.086 ±0.324 | 0.833 | 9.5 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | SOLUSD | H1 | 5Y | 21 | -3.9 | -0.187 ±0.530 | 0.682 | 7.2 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | SOLUSD | H1 | 10Y | 21 | -3.9 | -0.187 ±0.530 | 0.682 | 7.2 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | SOLUSD | H4 | 5Y | 4 | +2.3 | +0.568 ±0.941 | 3.088 | 1.1 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | SOLUSD | H4 | 10Y | 4 | +2.3 | +0.568 ±0.941 | 3.088 | 1.1 | n<100 ! |
| keltner_breakout@v9 | -mom12_very | JP225 | H1 | 5Y | 111 | +2.1 | +0.019 ±0.245 | 1.033 | 16.4 |  |
| keltner_breakout@v9 | -mom12_very | JP225 | H1 | 10Y | 264 | -4.6 | -0.017 ±0.158 | 0.97 | 22.7 |  |
| keltner_breakout@v9 | -mom12_very | JP225 | H4 | 5Y | 41 | +0.5 | +0.011 ±0.317 | 1.024 | 8.2 | n<100 |
| keltner_breakout@v9 | -mom12_very | JP225 | H4 | 10Y | 86 | +17.5 | +0.203 ±0.248 | 1.486 | 8.2 | n<100 |
| keltner_breakout@v9 | -mom12_very | UK100 | H1 | 5Y | 175 | -26.4 | -0.151 ±0.195 | 0.755 | 29.2 |  |
| keltner_breakout@v9 | -mom12_very | UK100 | H1 | 10Y | 317 | -65.0 | -0.205 ±0.129 | 0.671 | 67.1 |  |
| keltner_breakout@v9 | -mom12_very | UK100 | H4 | 5Y | 53 | -12.2 | -0.230 ±0.246 | 0.61 | 12.7 | n<100 |
| keltner_breakout@v9 | -mom12_very | UK100 | H4 | 10Y | 84 | -15.5 | -0.185 ±0.184 | 0.644 | 19.0 | n<100 |
| keltner_breakout@v9 | -mom12_very | USDJPY | H1 | 5Y | 228 | +37.9 | +0.166 ±0.194 | 1.311 | 22.6 |  |
| keltner_breakout@v9 | -mom12_very | USDJPY | H1 | 10Y | 302 | +41.8 | +0.138 ±0.165 | 1.26 | 22.6 |  |
| keltner_breakout@v9 | -mom12_very | USDJPY | H4 | 5Y | 76 | +8.2 | +0.108 ±0.261 | 1.234 | 9.1 | n<100 |
| keltner_breakout@v9 | -mom12_very | USDJPY | H4 | 10Y | 102 | +4.1 | +0.040 ±0.216 | 1.083 | 13.4 |  |
| keltner_breakout@v9 | -mom12_very | EURJPY | H1 | 5Y | 202 | +0.8 | +0.004 ±0.184 | 1.007 | 25.4 |  |
| keltner_breakout@v9 | -mom12_very | EURJPY | H1 | 10Y | 314 | +1.8 | +0.006 ±0.143 | 1.011 | 25.4 |  |
| keltner_breakout@v9 | -mom12_very | EURJPY | H4 | 5Y | 63 | -4.8 | -0.076 ±0.312 | 0.869 | 15.4 | n<100 |
| keltner_breakout@v9 | -mom12_very | EURJPY | H4 | 10Y | 94 | -14.1 | -0.150 ±0.231 | 0.737 | 16.9 | n<100 |
| keltner_breakout@v9 | -mom12_very | GBPJPY | H1 | 5Y | 228 | -11.1 | -0.049 ±0.183 | 0.916 | 36.2 |  |
| keltner_breakout@v9 | -mom12_very | GBPJPY | H1 | 10Y | 313 | -6.3 | -0.020 ±0.156 | 0.965 | 36.2 |  |
| keltner_breakout@v9 | -mom12_very | GBPJPY | H4 | 5Y | 65 | +0.7 | +0.011 ±0.308 | 1.023 | 14.9 | n<100 |
| keltner_breakout@v9 | -mom12_very | GBPJPY | H4 | 10Y | 87 | +4.7 | +0.054 ±0.310 | 1.101 | 14.9 | n<100 |
| keltner_breakout@v9 | -mom12_very | AUDUSD | H1 | 5Y | 43 | -7.1 | -0.166 ±0.438 | 0.77 | 14.3 | n<100 |
| keltner_breakout@v9 | -mom12_very | AUDUSD | H1 | 10Y | 159 | -5.7 | -0.036 ±0.258 | 0.944 | 32.1 |  |
| keltner_breakout@v9 | -mom12_very | AUDUSD | H4 | 5Y | 13 | -2.2 | -0.173 ±0.663 | 0.714 | 6.7 | n<100 |
| keltner_breakout@v9 | -mom12_very | AUDUSD | H4 | 10Y | 44 | -3.2 | -0.072 ±0.319 | 0.851 | 11.6 | n<100 |
| keltner_breakout@v9 | +volk10 | US500 | H1 | 5Y | 88 | -7.3 | -0.083 ±0.280 | 0.845 | 12.5 | n<100 |
| keltner_breakout@v9 | +volk10 | US500 | H1 | 10Y | 221 | -5.0 | -0.023 ±0.172 | 0.957 | 14.3 |  |
| keltner_breakout@v9 | +volk10 | US500 | H4 | 5Y | 24 | +4.2 | +0.173 ±0.453 | 1.424 | 3.4 | n<100 |
| keltner_breakout@v9 | +volk10 | US500 | H4 | 10Y | 71 | +3.9 | +0.055 ±0.226 | 1.135 | 7.0 | n<100 |
| keltner_breakout@v9 | +volk10 | XAGUSD | H1 | 5Y | 59 | -14.2 | -0.240 ±0.247 | 0.61 | 18.1 | n<100 |
| keltner_breakout@v9 | +volk10 | XAGUSD | H1 | 10Y | 76 | -8.9 | -0.117 ±0.281 | 0.8 | 23.1 | n<100 |
| keltner_breakout@v9 | +volk10 | XAGUSD | H4 | 5Y | 26 | -1.5 | -0.057 ±0.497 | 0.903 | 9.2 | n<100 |
| keltner_breakout@v9 | +volk10 | XAGUSD | H4 | 10Y | 34 | -4.1 | -0.120 ±0.411 | 0.8 | 13.1 | n<100 |
| keltner_breakout@v9 | +volk10 | ETHUSD | H1 | 5Y | 20 | +3.7 | +0.185 ±0.625 | 1.351 | 6.2 | n<100 |
| keltner_breakout@v9 | +volk10 | ETHUSD | H1 | 10Y | 88 | +8.0 | +0.091 ±0.281 | 1.165 | 6.2 | n<100 ! |
| keltner_breakout@v9 | +volk10 | ETHUSD | H4 | 5Y | 13 | -1.2 | -0.095 ±0.627 | 0.841 | 3.9 | n<100 |
| keltner_breakout@v9 | +volk10 | ETHUSD | H4 | 10Y | 46 | +9.1 | +0.197 ±0.422 | 1.392 | 5.9 | n<100 ! |
| keltner_breakout@v9 | +volk10 | SOLUSD | H1 | 5Y | 47 | -16.8 | -0.357 ±0.272 | 0.447 | 16.8 | n<100 ! |
| keltner_breakout@v9 | +volk10 | SOLUSD | H1 | 10Y | 47 | -16.8 | -0.357 ±0.272 | 0.447 | 16.8 | n<100 ! |
| keltner_breakout@v9 | +volk10 | SOLUSD | H4 | 5Y | 16 | -6.4 | -0.400 ±0.390 | 0.402 | 6.6 | n<100 ! |
| keltner_breakout@v9 | +volk10 | SOLUSD | H4 | 10Y | 16 | -6.4 | -0.400 ±0.390 | 0.402 | 6.6 | n<100 ! |
| keltner_breakout@v9 | +volk10 | JP225 | H1 | 5Y | 51 | +18.8 | +0.368 ±0.415 | 1.764 | 4.4 | n<100 |
| keltner_breakout@v9 | +volk10 | JP225 | H1 | 10Y | 110 | +11.8 | +0.107 ±0.280 | 1.195 | 11.9 |  |
| keltner_breakout@v9 | +volk10 | JP225 | H4 | 5Y | 23 | +6.7 | +0.292 ±0.450 | 1.901 | 2.4 | n<100 |
| keltner_breakout@v9 | +volk10 | JP225 | H4 | 10Y | 43 | +9.5 | +0.221 ±0.343 | 1.54 | 4.7 | n<100 |
| keltner_breakout@v9 | +volk10 | UK100 | H1 | 5Y | 29 | -8.5 | -0.294 ±0.261 | 0.425 | 9.8 | n<100 |
| keltner_breakout@v9 | +volk10 | UK100 | H1 | 10Y | 49 | -13.2 | -0.270 ±0.213 | 0.486 | 14.1 | n<100 |
| keltner_breakout@v9 | +volk10 | UK100 | H4 | 5Y | 12 | -5.8 | -0.479 ±0.408 | 0.292 | 7.1 | n<100 |
| keltner_breakout@v9 | +volk10 | UK100 | H4 | 10Y | 18 | -5.7 | -0.315 ±0.355 | 0.443 | 7.3 | n<100 |
| keltner_breakout@v9 | +volk10 | USDJPY | H1 | 5Y | 70 | +31.1 | +0.444 ±0.447 | 1.904 | 6.9 | n<100 |
| keltner_breakout@v9 | +volk10 | USDJPY | H1 | 10Y | 70 | +31.1 | +0.444 ±0.447 | 1.904 | 6.9 | n<100 |
| keltner_breakout@v9 | +volk10 | USDJPY | H4 | 5Y | 29 | +17.5 | +0.602 ±0.471 | 3.222 | 2.3 | n<100 |
| keltner_breakout@v9 | +volk10 | USDJPY | H4 | 10Y | 29 | +17.5 | +0.602 ±0.471 | 3.222 | 2.3 | n<100 |
| keltner_breakout@v9 | +volk10 | EURJPY | H1 | 5Y | 68 | -6.3 | -0.092 ±0.246 | 0.827 | 8.2 | n<100 |
| keltner_breakout@v9 | +volk10 | EURJPY | H1 | 10Y | 82 | -17.1 | -0.209 ±0.212 | 0.64 | 18.6 | n<100 |
| keltner_breakout@v9 | +volk10 | EURJPY | H4 | 5Y | 21 | -8.9 | -0.425 ±0.285 | 0.294 | 8.9 | n<100 |
| keltner_breakout@v9 | +volk10 | EURJPY | H4 | 10Y | 30 | -11.0 | -0.367 ±0.237 | 0.347 | 11.7 | n<100 |
| keltner_breakout@v9 | +volk10 | GBPJPY | H1 | 5Y | 57 | +11.2 | +0.196 ±0.438 | 1.36 | 7.0 | n<100 |
| keltner_breakout@v9 | +volk10 | GBPJPY | H1 | 10Y | 65 | +10.4 | +0.160 ±0.391 | 1.295 | 7.0 | n<100 |
| keltner_breakout@v9 | +volk10 | GBPJPY | H4 | 5Y | 23 | -1.6 | -0.069 ±0.538 | 0.872 | 7.9 | n<100 |
| keltner_breakout@v9 | +volk10 | GBPJPY | H4 | 10Y | 24 | -2.6 | -0.108 ±0.519 | 0.805 | 7.9 | n<100 |
| keltner_breakout@v9 | +volk10 | AUDUSD | H1 | 5Y | 2 | -2.1 | -1.034 ±0.003 | 0.0 | 2.1 | n<100 |
| keltner_breakout@v9 | +volk10 | AUDUSD | H1 | 10Y | 18 | -8.7 | -0.481 ±0.410 | 0.34 | 9.1 | n<100 |
| keltner_breakout@v9 | +volk10 | AUDUSD | H4 | 5Y | 1 | -0.0 | -0.026 | 0.0 | 0.0 | n<100 |
| keltner_breakout@v9 | +volk10 | AUDUSD | H4 | 10Y | 6 | -0.4 | -0.062 ±0.330 | 0.658 | 1.0 | n<100 |
| keltner_breakout@v9 | -volk10 | US500 | H1 | 5Y | 102 | -18.8 | -0.184 ±0.195 | 0.67 | 23.2 |  |
| keltner_breakout@v9 | -volk10 | US500 | H1 | 10Y | 234 | -49.9 | -0.213 ±0.115 | 0.607 | 53.4 |  |
| keltner_breakout@v9 | -volk10 | US500 | H4 | 5Y | 28 | +2.0 | +0.071 ±0.420 | 1.14 | 3.3 | n<100 |
| keltner_breakout@v9 | -volk10 | US500 | H4 | 10Y | 66 | -10.4 | -0.158 ±0.238 | 0.726 | 15.7 | n<100 |
| keltner_breakout@v9 | -volk10 | XAGUSD | H1 | 5Y | 124 | -20.4 | -0.165 ±0.236 | 0.75 | 24.1 |  |
| keltner_breakout@v9 | -volk10 | XAGUSD | H1 | 10Y | 216 | -28.1 | -0.130 ±0.200 | 0.805 | 37.2 |  |
| keltner_breakout@v9 | -volk10 | XAGUSD | H4 | 5Y | 35 | +16.5 | +0.470 ±0.381 | 2.532 | 2.2 | n<100 |
| keltner_breakout@v9 | -volk10 | XAGUSD | H4 | 10Y | 69 | +22.0 | +0.318 ±0.350 | 1.727 | 3.9 | n<100 |
| keltner_breakout@v9 | -volk10 | ETHUSD | H1 | 5Y | 120 | +14.1 | +0.117 ±0.254 | 1.206 | 17.5 |  |
| keltner_breakout@v9 | -volk10 | ETHUSD | H1 | 10Y | 148 | +8.9 | +0.060 ±0.225 | 1.103 | 17.5 | ! |
| keltner_breakout@v9 | -volk10 | ETHUSD | H4 | 5Y | 42 | +8.5 | +0.201 ±0.373 | 1.421 | 7.0 | n<100 |
| keltner_breakout@v9 | -volk10 | ETHUSD | H4 | 10Y | 58 | +8.8 | +0.151 ±0.316 | 1.294 | 7.0 | n<100 ! |
| keltner_breakout@v9 | -volk10 | SOLUSD | H1 | 5Y | 52 | -7.9 | -0.151 ±0.380 | 0.769 | 10.6 | n<100 ! |
| keltner_breakout@v9 | -volk10 | SOLUSD | H1 | 10Y | 52 | -7.9 | -0.151 ±0.380 | 0.769 | 10.6 | n<100 ! |
| keltner_breakout@v9 | -volk10 | SOLUSD | H4 | 5Y | 15 | +3.2 | +0.214 ±0.524 | 1.465 | 2.6 | n<100 ! |
| keltner_breakout@v9 | -volk10 | SOLUSD | H4 | 10Y | 15 | +3.2 | +0.214 ±0.524 | 1.465 | 2.6 | n<100 ! |
| keltner_breakout@v9 | -volk10 | JP225 | H1 | 5Y | 110 | +0.6 | +0.006 ±0.247 | 1.01 | 18.4 |  |
| keltner_breakout@v9 | -volk10 | JP225 | H1 | 10Y | 233 | -2.2 | -0.009 ±0.162 | 0.983 | 20.2 |  |
| keltner_breakout@v9 | -volk10 | JP225 | H4 | 5Y | 39 | +0.4 | +0.010 ±0.327 | 1.021 | 8.3 | n<100 |
| keltner_breakout@v9 | -volk10 | JP225 | H4 | 10Y | 75 | +10.2 | +0.137 ±0.261 | 1.315 | 8.3 | n<100 |
| keltner_breakout@v9 | -volk10 | UK100 | H1 | 5Y | 146 | -17.9 | -0.123 ±0.228 | 0.808 | 24.5 |  |
| keltner_breakout@v9 | -volk10 | UK100 | H1 | 10Y | 272 | -52.9 | -0.195 ±0.147 | 0.696 | 61.5 |  |
| keltner_breakout@v9 | -volk10 | UK100 | H4 | 5Y | 41 | -6.4 | -0.157 ±0.295 | 0.722 | 8.3 | n<100 |
| keltner_breakout@v9 | -volk10 | UK100 | H4 | 10Y | 68 | -10.8 | -0.158 ±0.209 | 0.686 | 13.9 | n<100 |
| keltner_breakout@v9 | -volk10 | USDJPY | H1 | 5Y | 170 | +18.2 | +0.107 ±0.221 | 1.196 | 22.6 |  |
| keltner_breakout@v9 | -volk10 | USDJPY | H1 | 10Y | 244 | +22.0 | +0.090 ±0.180 | 1.168 | 22.6 |  |
| keltner_breakout@v9 | -volk10 | USDJPY | H4 | 5Y | 54 | -3.5 | -0.065 ±0.290 | 0.879 | 12.0 | n<100 |
| keltner_breakout@v9 | -volk10 | USDJPY | H4 | 10Y | 80 | -7.6 | -0.095 ±0.230 | 0.825 | 13.4 | n<100 |
| keltner_breakout@v9 | -volk10 | EURJPY | H1 | 5Y | 165 | -8.4 | -0.051 ±0.206 | 0.906 | 25.4 |  |
| keltner_breakout@v9 | -volk10 | EURJPY | H1 | 10Y | 235 | +16.0 | +0.068 ±0.176 | 1.131 | 25.4 |  |
| keltner_breakout@v9 | -volk10 | EURJPY | H4 | 5Y | 40 | -2.6 | -0.065 ±0.386 | 0.885 | 9.1 | n<100 |
| keltner_breakout@v9 | -volk10 | EURJPY | H4 | 10Y | 67 | -3.1 | -0.047 ±0.307 | 0.917 | 11.3 | n<100 |
| keltner_breakout@v9 | -volk10 | GBPJPY | H1 | 5Y | 173 | -19.0 | -0.110 ±0.197 | 0.814 | 34.6 |  |
| keltner_breakout@v9 | -volk10 | GBPJPY | H1 | 10Y | 250 | -13.4 | -0.053 ±0.169 | 0.909 | 36.7 |  |
| keltner_breakout@v9 | -volk10 | GBPJPY | H4 | 5Y | 43 | +2.1 | +0.050 ±0.371 | 1.105 | 8.0 | n<100 |
| keltner_breakout@v9 | -volk10 | GBPJPY | H4 | 10Y | 64 | +7.1 | +0.112 ±0.375 | 1.212 | 9.2 | n<100 |
| keltner_breakout@v9 | -volk10 | AUDUSD | H1 | 5Y | 41 | -5.1 | -0.124 ±0.457 | 0.825 | 14.3 | n<100 |
| keltner_breakout@v9 | -volk10 | AUDUSD | H1 | 10Y | 144 | +0.8 | +0.005 ±0.280 | 1.008 | 27.6 |  |
| keltner_breakout@v9 | -volk10 | AUDUSD | H4 | 5Y | 13 | -2.2 | -0.173 ±0.663 | 0.714 | 6.7 | n<100 |
| keltner_breakout@v9 | -volk10 | AUDUSD | H4 | 10Y | 39 | -2.8 | -0.073 ±0.357 | 0.861 | 11.3 | n<100 |

Data warnings:
- keltner_breakout@v9|base|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|base|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|base|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+mom12_very|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|+mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|+mom12_very|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+mom12_very|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+mom12_very|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+mom12_very|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-mom12_very|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|-mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|-mom12_very|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-mom12_very|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-mom12_very|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-mom12_very|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+volk10|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|+volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|+volk10|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+volk10|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+volk10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|+volk10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-volk10|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|-volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_breakout@v9|-volk10|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-volk10|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-volk10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- keltner_breakout@v9|-volk10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
