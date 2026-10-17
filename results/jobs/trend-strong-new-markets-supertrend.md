# JOB trend-strong-new-markets-supertrend | filter | supertrend_ema200_trend@v12 | 2026-10-17 15:44 UTC | 200 runs in 2757s
Q: Do supertrend v12's flips in a strong year earn on markets it never traded?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | 5Y | 3181 | -32.9 | -0.010 ±0.034 | -0.43 |  |
| supertrend_ema200_trend@v12 | base | 10Y | 5945 | -316.9 | -0.053 ±0.024 | -3.10 |  |
| supertrend_ema200_trend@v12 | +mom12_very | 5Y | 680 | +6.1 | +0.009 ±0.081 | +0.17 |  |
| supertrend_ema200_trend@v12 | +mom12_very | 10Y | 1012 | +17.3 | +0.017 | +0.38 |  |
| supertrend_ema200_trend@v12 | -mom12_very | 5Y | 2597 | -53.6 | -0.021 ±0.037 | -0.78 |  |
| supertrend_ema200_trend@v12 | -mom12_very | 10Y | 4933 | -334.2 | -0.068 ±0.026 | -3.66 |  |
| supertrend_ema200_trend@v12 | +volk10 | 5Y | 697 | +58.1 | +0.083 ±0.078 | +1.52 | screen ✓ |
| supertrend_ema200_trend@v12 | +volk10 | 10Y | 1231 | +32.2 | +0.026 ±0.056 | +0.70 |  |
| supertrend_ema200_trend@v12 | -volk10 | 5Y | 2516 | -117.8 | -0.047 ±0.037 | -1.85 |  |
| supertrend_ema200_trend@v12 | -volk10 | 10Y | 4714 | -349.1 | -0.074 ±0.027 | -4.03 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v12 | base | US500 | H1 | 5Y | 189 | +3.2 | +0.017 ±0.123 | 1.043 | 10.3 |  |
| supertrend_ema200_trend@v12 | base | US500 | H1 | 10Y | 454 | -34.2 | -0.075 ±0.074 | 0.818 | 44.0 |  |
| supertrend_ema200_trend@v12 | base | US500 | H4 | 5Y | 112 | -8.1 | -0.072 ±0.147 | 0.828 | 8.2 |  |
| supertrend_ema200_trend@v12 | base | US500 | H4 | 10Y | 258 | -25.6 | -0.099 ±0.097 | 0.768 | 25.6 |  |
| supertrend_ema200_trend@v12 | base | XAGUSD | H1 | 5Y | 197 | +1.3 | +0.006 ±0.150 | 1.014 | 22.4 |  |
| supertrend_ema200_trend@v12 | base | XAGUSD | H1 | 10Y | 424 | -49.9 | -0.118 ±0.095 | 0.762 | 71.1 |  |
| supertrend_ema200_trend@v12 | base | XAGUSD | H4 | 5Y | 96 | +2.0 | +0.020 ±0.210 | 1.047 | 18.8 | n<100 |
| supertrend_ema200_trend@v12 | base | XAGUSD | H4 | 10Y | 199 | -28.4 | -0.143 ±0.131 | 0.713 | 47.9 |  |
| supertrend_ema200_trend@v12 | base | ETHUSD | H1 | 5Y | 201 | +16.1 | +0.080 ±0.168 | 1.185 | 13.4 |  |
| supertrend_ema200_trend@v12 | base | ETHUSD | H1 | 10Y | 357 | +7.7 | +0.022 ±0.134 | 1.044 | 37.4 | ! |
| supertrend_ema200_trend@v12 | base | ETHUSD | H4 | 5Y | 88 | +14.1 | +0.161 ±0.314 | 1.436 | 9.9 | n<100 |
| supertrend_ema200_trend@v12 | base | ETHUSD | H4 | 10Y | 155 | +24.3 | +0.157 ±0.243 | 1.363 | 17.0 | ! |
| supertrend_ema200_trend@v12 | base | SOLUSD | H1 | 5Y | 153 | -25.7 | -0.168 ±0.174 | 0.713 | 28.0 | ! |
| supertrend_ema200_trend@v12 | base | SOLUSD | H1 | 10Y | 153 | -25.7 | -0.168 ±0.174 | 0.713 | 28.0 | ! |
| supertrend_ema200_trend@v12 | base | SOLUSD | H4 | 5Y | 76 | -10.2 | -0.134 ±0.229 | 0.73 | 15.0 | n<100 ! |
| supertrend_ema200_trend@v12 | base | SOLUSD | H4 | 10Y | 76 | -10.2 | -0.134 ±0.229 | 0.73 | 15.0 | n<100 ! |
| supertrend_ema200_trend@v12 | base | JP225 | H1 | 5Y | 200 | -13.5 | -0.068 ±0.116 | 0.839 | 23.1 |  |
| supertrend_ema200_trend@v12 | base | JP225 | H1 | 10Y | 428 | -28.5 | -0.067 ±0.088 | 0.852 | 37.9 |  |
| supertrend_ema200_trend@v12 | base | JP225 | H4 | 5Y | 107 | +3.0 | +0.028 ±0.194 | 1.072 | 9.0 |  |
| supertrend_ema200_trend@v12 | base | JP225 | H4 | 10Y | 227 | -15.4 | -0.068 ±0.125 | 0.844 | 27.5 |  |
| supertrend_ema200_trend@v12 | base | UK100 | H1 | 5Y | 207 | -31.1 | -0.150 ±0.095 | 0.637 | 34.8 |  |
| supertrend_ema200_trend@v12 | base | UK100 | H1 | 10Y | 462 | -55.7 | -0.120 ±0.069 | 0.707 | 64.3 |  |
| supertrend_ema200_trend@v12 | base | UK100 | H4 | 5Y | 106 | -26.4 | -0.249 ±0.128 | 0.481 | 26.9 |  |
| supertrend_ema200_trend@v12 | base | UK100 | H4 | 10Y | 215 | -46.2 | -0.215 ±0.092 | 0.521 | 46.7 |  |
| supertrend_ema200_trend@v12 | base | USDJPY | H1 | 5Y | 241 | +39.6 | +0.164 ±0.155 | 1.436 | 15.2 |  |
| supertrend_ema200_trend@v12 | base | USDJPY | H1 | 10Y | 415 | +30.3 | +0.073 ±0.112 | 1.183 | 25.9 |  |
| supertrend_ema200_trend@v12 | base | USDJPY | H4 | 5Y | 128 | +15.0 | +0.117 ±0.193 | 1.32 | 12.0 |  |
| supertrend_ema200_trend@v12 | base | USDJPY | H4 | 10Y | 200 | +4.2 | +0.021 ±0.138 | 1.054 | 20.5 |  |
| supertrend_ema200_trend@v12 | base | EURJPY | H1 | 5Y | 264 | -4.5 | -0.017 ±0.117 | 0.96 | 25.6 |  |
| supertrend_ema200_trend@v12 | base | EURJPY | H1 | 10Y | 461 | -12.5 | -0.027 ±0.083 | 0.934 | 25.6 |  |
| supertrend_ema200_trend@v12 | base | EURJPY | H4 | 5Y | 118 | +9.4 | +0.080 ±0.156 | 1.224 | 5.6 |  |
| supertrend_ema200_trend@v12 | base | EURJPY | H4 | 10Y | 207 | +8.8 | +0.042 ±0.126 | 1.11 | 13.9 |  |
| supertrend_ema200_trend@v12 | base | GBPJPY | H1 | 5Y | 250 | +0.6 | +0.003 ±0.109 | 1.006 | 18.3 |  |
| supertrend_ema200_trend@v12 | base | GBPJPY | H1 | 10Y | 443 | -6.1 | -0.014 ±0.085 | 0.966 | 19.1 |  |
| supertrend_ema200_trend@v12 | base | GBPJPY | H4 | 5Y | 105 | +1.1 | +0.010 ±0.149 | 1.029 | 10.3 |  |
| supertrend_ema200_trend@v12 | base | GBPJPY | H4 | 10Y | 194 | +1.1 | +0.006 ±0.122 | 1.016 | 10.3 |  |
| supertrend_ema200_trend@v12 | base | AUDUSD | H1 | 5Y | 231 | -15.7 | -0.068 ±0.107 | 0.834 | 27.3 |  |
| supertrend_ema200_trend@v12 | base | AUDUSD | H1 | 10Y | 430 | -44.1 | -0.103 ±0.076 | 0.755 | 55.7 |  |
| supertrend_ema200_trend@v12 | base | AUDUSD | H4 | 5Y | 112 | -3.1 | -0.027 ±0.156 | 0.927 | 12.2 |  |
| supertrend_ema200_trend@v12 | base | AUDUSD | H4 | 10Y | 187 | -10.8 | -0.058 ±0.123 | 0.854 | 21.8 |  |
| supertrend_ema200_trend@v12 | +mom12_very | US500 | H1 | 5Y | 35 | -2.5 | -0.073 ±0.267 | 0.829 | 4.6 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | US500 | H1 | 10Y | 102 | -5.6 | -0.055 ±0.153 | 0.851 | 12.0 |  |
| supertrend_ema200_trend@v12 | +mom12_very | US500 | H4 | 5Y | 14 | +1.0 | +0.071 ±0.443 | 1.198 | 2.1 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | US500 | H4 | 10Y | 40 | +1.2 | +0.030 ±0.272 | 1.078 | 4.5 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | XAGUSD | H1 | 5Y | 82 | +9.0 | +0.109 ±0.220 | 1.286 | 11.2 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | XAGUSD | H1 | 10Y | 119 | +3.6 | +0.030 ±0.167 | 1.077 | 17.3 |  |
| supertrend_ema200_trend@v12 | +mom12_very | XAGUSD | H4 | 5Y | 45 | +4.5 | +0.100 ±0.348 | 1.225 | 11.9 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | XAGUSD | H4 | 10Y | 61 | +5.6 | +0.092 ±0.266 | 1.234 | 12.1 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | ETHUSD | H1 | 5Y | 124 | +10.9 | +0.088 ±0.207 | 1.21 | 10.1 |  |
| supertrend_ema200_trend@v12 | +mom12_very | ETHUSD | H1 | 10Y | 252 | +14.4 | +0.057 ±0.161 | 1.121 | 26.5 | ! |
| supertrend_ema200_trend@v12 | +mom12_very | ETHUSD | H4 | 5Y | 54 | -8.1 | -0.150 ±0.191 | 0.639 | 12.7 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | ETHUSD | H4 | 10Y | 109 | +5.9 | +0.054 ±0.247 | 1.121 | 12.7 | ! |
| supertrend_ema200_trend@v12 | +mom12_very | SOLUSD | H1 | 5Y | 118 | -17.0 | -0.144 ±0.197 | 0.746 | 25.3 | ! |
| supertrend_ema200_trend@v12 | +mom12_very | SOLUSD | H1 | 10Y | 118 | -17.0 | -0.144 ±0.197 | 0.746 | 25.3 | ! |
| supertrend_ema200_trend@v12 | +mom12_very | SOLUSD | H4 | 5Y | 55 | -1.3 | -0.024 ±0.297 | 0.95 | 12.0 | n<100 ! |
| supertrend_ema200_trend@v12 | +mom12_very | SOLUSD | H4 | 10Y | 55 | -1.3 | -0.024 ±0.297 | 0.95 | 12.0 | n<100 ! |
| supertrend_ema200_trend@v12 | +mom12_very | JP225 | H1 | 5Y | 45 | +7.9 | +0.175 ±0.316 | 1.446 | 5.1 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | JP225 | H1 | 10Y | 76 | +14.1 | +0.185 ±0.237 | 1.499 | 10.2 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | JP225 | H4 | 5Y | 30 | -2.7 | -0.090 ±0.251 | 0.77 | 6.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | JP225 | H4 | 10Y | 43 | -7.3 | -0.170 ±0.213 | 0.619 | 9.4 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | UK100 | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | UK100 | H1 | 10Y | 9 | -2.9 | -0.325 ±0.293 | 0.256 | 3.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | UK100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | UK100 | H4 | 10Y | 1 | -0.4 | -0.373 | 0.0 | 0.4 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | USDJPY | H1 | 5Y | 18 | +10.2 | +0.565 ±1.025 | 2.347 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | USDJPY | H1 | 10Y | 18 | +10.2 | +0.565 ±1.025 | 2.347 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | USDJPY | H4 | 5Y | 6 | -1.1 | -0.181 ±0.728 | 0.636 | 2.2 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | USDJPY | H4 | 10Y | 6 | -1.1 | -0.181 ±0.728 | 0.636 | 2.2 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | EURJPY | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | EURJPY | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | EURJPY | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | EURJPY | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | GBPJPY | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | GBPJPY | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | GBPJPY | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | GBPJPY | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | AUDUSD | H1 | 5Y | 42 | -8.0 | -0.189 ±0.215 | 0.578 | 8.0 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | AUDUSD | H1 | 10Y | 2 | -1.5 | -0.747 ±0.049 | 0.0 | 1.5 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | AUDUSD | H4 | 5Y | 12 | +3.3 | +0.276 ±0.586 | 1.797 | 2.8 | n<100 |
| supertrend_ema200_trend@v12 | +mom12_very | AUDUSD | H4 | 10Y | 1 | -0.5 | -0.538 | 0.0 | 0.5 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | US500 | H1 | 5Y | 154 | +5.7 | +0.037 ±0.139 | 1.098 | 6.6 |  |
| supertrend_ema200_trend@v12 | -mom12_very | US500 | H1 | 10Y | 352 | -28.6 | -0.081 ±0.084 | 0.81 | 40.9 |  |
| supertrend_ema200_trend@v12 | -mom12_very | US500 | H4 | 5Y | 98 | -9.1 | -0.093 ±0.156 | 0.784 | 9.2 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | US500 | H4 | 10Y | 218 | -26.8 | -0.123 ±0.103 | 0.718 | 26.8 |  |
| supertrend_ema200_trend@v12 | -mom12_very | XAGUSD | H1 | 5Y | 134 | -16.5 | -0.124 ±0.179 | 0.755 | 24.6 |  |
| supertrend_ema200_trend@v12 | -mom12_very | XAGUSD | H1 | 10Y | 305 | -53.4 | -0.175 ±0.115 | 0.673 | 62.5 |  |
| supertrend_ema200_trend@v12 | -mom12_very | XAGUSD | H4 | 5Y | 72 | -6.6 | -0.091 ±0.205 | 0.798 | 13.2 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | XAGUSD | H4 | 10Y | 138 | -34.0 | -0.246 ±0.147 | 0.547 | 39.1 |  |
| supertrend_ema200_trend@v12 | -mom12_very | ETHUSD | H1 | 5Y | 77 | +5.1 | +0.066 ±0.287 | 1.148 | 13.9 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | ETHUSD | H1 | 10Y | 105 | -6.7 | -0.064 ±0.242 | 0.881 | 16.7 | ! |
| supertrend_ema200_trend@v12 | -mom12_very | ETHUSD | H4 | 5Y | 34 | +22.2 | +0.654 ±0.739 | 3.229 | 2.2 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | ETHUSD | H4 | 10Y | 46 | +18.4 | +0.401 ±0.575 | 2.002 | 5.3 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_very | SOLUSD | H1 | 5Y | 35 | -8.7 | -0.250 ±0.378 | 0.616 | 9.0 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_very | SOLUSD | H1 | 10Y | 35 | -8.7 | -0.250 ±0.378 | 0.616 | 9.0 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_very | SOLUSD | H4 | 5Y | 21 | -8.9 | -0.423 ±0.267 | 0.242 | 8.9 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_very | SOLUSD | H4 | 10Y | 21 | -8.9 | -0.423 ±0.267 | 0.242 | 8.9 | n<100 ! |
| supertrend_ema200_trend@v12 | -mom12_very | JP225 | H1 | 5Y | 155 | -21.4 | -0.138 ±0.117 | 0.677 | 27.4 |  |
| supertrend_ema200_trend@v12 | -mom12_very | JP225 | H1 | 10Y | 352 | -42.6 | -0.121 ±0.093 | 0.74 | 48.4 |  |
| supertrend_ema200_trend@v12 | -mom12_very | JP225 | H4 | 5Y | 77 | +5.7 | +0.074 ±0.252 | 1.189 | 7.9 | n<100 |
| supertrend_ema200_trend@v12 | -mom12_very | JP225 | H4 | 10Y | 184 | -8.1 | -0.044 ±0.147 | 0.898 | 21.8 |  |
| supertrend_ema200_trend@v12 | -mom12_very | UK100 | H1 | 5Y | 207 | -31.1 | -0.150 ±0.095 | 0.637 | 34.8 |  |
| supertrend_ema200_trend@v12 | -mom12_very | UK100 | H1 | 10Y | 453 | -52.7 | -0.116 ±0.070 | 0.717 | 61.8 |  |
| supertrend_ema200_trend@v12 | -mom12_very | UK100 | H4 | 5Y | 106 | -26.4 | -0.249 ±0.128 | 0.481 | 26.9 |  |
| supertrend_ema200_trend@v12 | -mom12_very | UK100 | H4 | 10Y | 214 | -45.9 | -0.214 ±0.093 | 0.523 | 46.3 |  |
| supertrend_ema200_trend@v12 | -mom12_very | USDJPY | H1 | 5Y | 223 | +29.4 | +0.132 ±0.146 | 1.354 | 15.2 |  |
| supertrend_ema200_trend@v12 | -mom12_very | USDJPY | H1 | 10Y | 397 | +20.1 | +0.051 ±0.107 | 1.127 | 25.9 |  |
| supertrend_ema200_trend@v12 | -mom12_very | USDJPY | H4 | 5Y | 122 | +16.1 | +0.132 ±0.200 | 1.366 | 12.0 |  |
| supertrend_ema200_trend@v12 | -mom12_very | USDJPY | H4 | 10Y | 194 | +5.3 | +0.027 ±0.140 | 1.071 | 20.5 |  |
| supertrend_ema200_trend@v12 | -mom12_very | EURJPY | H1 | 5Y | 264 | -4.5 | -0.017 ±0.117 | 0.96 | 25.6 |  |
| supertrend_ema200_trend@v12 | -mom12_very | EURJPY | H1 | 10Y | 461 | -12.5 | -0.027 ±0.083 | 0.934 | 25.6 |  |
| supertrend_ema200_trend@v12 | -mom12_very | EURJPY | H4 | 5Y | 120 | +12.4 | +0.103 ±0.153 | 1.303 | 5.4 |  |
| supertrend_ema200_trend@v12 | -mom12_very | EURJPY | H4 | 10Y | 207 | +8.8 | +0.042 ±0.126 | 1.11 | 13.9 |  |
| supertrend_ema200_trend@v12 | -mom12_very | GBPJPY | H1 | 5Y | 250 | +0.6 | +0.003 ±0.109 | 1.006 | 18.3 |  |
| supertrend_ema200_trend@v12 | -mom12_very | GBPJPY | H1 | 10Y | 443 | -6.1 | -0.014 ±0.085 | 0.966 | 19.1 |  |
| supertrend_ema200_trend@v12 | -mom12_very | GBPJPY | H4 | 5Y | 105 | +1.1 | +0.010 ±0.149 | 1.029 | 10.3 |  |
| supertrend_ema200_trend@v12 | -mom12_very | GBPJPY | H4 | 10Y | 194 | +1.1 | +0.006 ±0.122 | 1.016 | 10.3 |  |
| supertrend_ema200_trend@v12 | -mom12_very | AUDUSD | H1 | 5Y | 231 | -15.7 | -0.068 ±0.107 | 0.834 | 27.3 |  |
| supertrend_ema200_trend@v12 | -mom12_very | AUDUSD | H1 | 10Y | 428 | -42.7 | -0.100 ±0.077 | 0.761 | 54.2 |  |
| supertrend_ema200_trend@v12 | -mom12_very | AUDUSD | H4 | 5Y | 112 | -3.1 | -0.027 ±0.156 | 0.927 | 12.2 |  |
| supertrend_ema200_trend@v12 | -mom12_very | AUDUSD | H4 | 10Y | 186 | -10.3 | -0.055 ±0.124 | 0.86 | 21.3 |  |
| supertrend_ema200_trend@v12 | +volk10 | US500 | H1 | 5Y | 72 | +2.7 | +0.037 ±0.222 | 1.089 | 9.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | US500 | H1 | 10Y | 212 | -16.3 | -0.077 ±0.113 | 0.818 | 20.3 |  |
| supertrend_ema200_trend@v12 | +volk10 | US500 | H4 | 5Y | 34 | -0.7 | -0.022 ±0.263 | 0.944 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | US500 | H4 | 10Y | 101 | -5.7 | -0.056 ±0.167 | 0.869 | 7.9 |  |
| supertrend_ema200_trend@v12 | +volk10 | XAGUSD | H1 | 5Y | 60 | +12.8 | +0.214 ±0.258 | 1.646 | 7.4 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | XAGUSD | H1 | 10Y | 67 | +9.7 | +0.145 ±0.236 | 1.418 | 10.5 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | XAGUSD | H4 | 5Y | 28 | +11.3 | +0.405 ±0.501 | 2.137 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | XAGUSD | H4 | 10Y | 31 | +11.9 | +0.383 ±0.461 | 2.074 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | ETHUSD | H1 | 5Y | 26 | -4.0 | -0.153 ±0.331 | 0.67 | 4.4 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | ETHUSD | H1 | 10Y | 102 | +6.1 | +0.060 ±0.221 | 1.137 | 8.5 | ! |
| supertrend_ema200_trend@v12 | +volk10 | ETHUSD | H4 | 5Y | 12 | -5.1 | -0.426 ±0.252 | 0.17 | 5.1 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | ETHUSD | H4 | 10Y | 47 | +8.7 | +0.186 ±0.311 | 1.546 | 7.6 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk10 | SOLUSD | H1 | 5Y | 46 | +3.0 | +0.065 ±0.271 | 1.163 | 4.1 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk10 | SOLUSD | H1 | 10Y | 46 | +3.0 | +0.065 ±0.271 | 1.163 | 4.1 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk10 | SOLUSD | H4 | 5Y | 23 | +4.7 | +0.206 ±0.425 | 1.588 | 3.1 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk10 | SOLUSD | H4 | 10Y | 23 | +4.7 | +0.206 ±0.425 | 1.588 | 3.1 | n<100 ! |
| supertrend_ema200_trend@v12 | +volk10 | JP225 | H1 | 5Y | 39 | +9.2 | +0.237 ±0.355 | 1.611 | 4.4 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | JP225 | H1 | 10Y | 98 | +5.0 | +0.051 ±0.204 | 1.12 | 9.5 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | JP225 | H4 | 5Y | 31 | +0.9 | +0.028 ±0.309 | 1.07 | 5.5 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | JP225 | H4 | 10Y | 60 | -6.1 | -0.102 ±0.220 | 0.78 | 9.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | UK100 | H1 | 5Y | 30 | -1.4 | -0.047 ±0.235 | 0.87 | 5.0 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | UK100 | H1 | 10Y | 53 | -2.0 | -0.039 ±0.204 | 0.895 | 5.0 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | UK100 | H4 | 5Y | 13 | -1.8 | -0.141 ±0.309 | 0.587 | 2.3 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | UK100 | H4 | 10Y | 24 | -6.6 | -0.276 ±0.190 | 0.303 | 7.1 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | USDJPY | H1 | 5Y | 70 | +33.4 | +0.477 ±0.378 | 2.355 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | USDJPY | H1 | 10Y | 70 | +33.4 | +0.477 ±0.378 | 2.355 | 4.9 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | USDJPY | H4 | 5Y | 29 | +11.4 | +0.392 ±0.535 | 2.007 | 2.1 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | USDJPY | H4 | 10Y | 29 | +11.4 | +0.392 ±0.535 | 2.007 | 2.1 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | EURJPY | H1 | 5Y | 58 | -8.8 | -0.152 ±0.248 | 0.707 | 11.5 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | EURJPY | H1 | 10Y | 104 | -8.4 | -0.080 ±0.173 | 0.82 | 13.7 |  |
| supertrend_ema200_trend@v12 | +volk10 | EURJPY | H4 | 5Y | 27 | -4.2 | -0.154 ±0.249 | 0.642 | 6.2 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | EURJPY | H4 | 10Y | 42 | -7.5 | -0.177 ±0.215 | 0.605 | 10.2 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | GBPJPY | H1 | 5Y | 60 | -5.0 | -0.084 ±0.231 | 0.827 | 7.9 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | GBPJPY | H1 | 10Y | 70 | -5.0 | -0.072 ±0.204 | 0.844 | 9.0 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | GBPJPY | H4 | 5Y | 29 | +4.1 | +0.140 ±0.316 | 1.417 | 3.4 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | GBPJPY | H4 | 10Y | 33 | +2.3 | +0.070 ±0.284 | 1.199 | 3.4 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | AUDUSD | H1 | 5Y | 5 | -2.7 | -0.543 ±0.799 | 0.154 | 2.8 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | AUDUSD | H1 | 10Y | 11 | -4.6 | -0.419 ±0.427 | 0.24 | 5.4 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | AUDUSD | H4 | 5Y | 5 | -1.7 | -0.332 ±0.458 | 0.264 | 1.8 | n<100 |
| supertrend_ema200_trend@v12 | +volk10 | AUDUSD | H4 | 10Y | 8 | -1.8 | -0.225 ±0.412 | 0.477 | 2.9 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | US500 | H1 | 5Y | 117 | +0.5 | +0.004 ±0.145 | 1.012 | 6.6 |  |
| supertrend_ema200_trend@v12 | -volk10 | US500 | H1 | 10Y | 242 | -17.8 | -0.074 ±0.097 | 0.819 | 26.6 |  |
| supertrend_ema200_trend@v12 | -volk10 | US500 | H4 | 5Y | 78 | -7.4 | -0.094 ±0.178 | 0.784 | 7.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | US500 | H4 | 10Y | 157 | -20.0 | -0.127 ±0.117 | 0.704 | 21.3 |  |
| supertrend_ema200_trend@v12 | -volk10 | XAGUSD | H1 | 5Y | 183 | -26.1 | -0.143 ±0.145 | 0.715 | 31.5 |  |
| supertrend_ema200_trend@v12 | -volk10 | XAGUSD | H1 | 10Y | 357 | -59.6 | -0.167 ±0.103 | 0.68 | 65.8 |  |
| supertrend_ema200_trend@v12 | -volk10 | XAGUSD | H4 | 5Y | 87 | -16.2 | -0.187 ±0.176 | 0.614 | 21.7 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | XAGUSD | H4 | 10Y | 168 | -40.2 | -0.240 ±0.127 | 0.542 | 43.5 |  |
| supertrend_ema200_trend@v12 | -volk10 | ETHUSD | H1 | 5Y | 175 | +20.0 | +0.115 ±0.187 | 1.269 | 11.4 |  |
| supertrend_ema200_trend@v12 | -volk10 | ETHUSD | H1 | 10Y | 255 | +1.7 | +0.007 ±0.166 | 1.013 | 37.4 | ! |
| supertrend_ema200_trend@v12 | -volk10 | ETHUSD | H4 | 5Y | 76 | +19.2 | +0.253 ±0.358 | 1.732 | 8.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | ETHUSD | H4 | 10Y | 108 | +15.6 | +0.144 ±0.323 | 1.305 | 16.4 | ! |
| supertrend_ema200_trend@v12 | -volk10 | SOLUSD | H1 | 5Y | 107 | -28.7 | -0.268 ±0.219 | 0.598 | 31.0 | ! |
| supertrend_ema200_trend@v12 | -volk10 | SOLUSD | H1 | 10Y | 107 | -28.7 | -0.268 ±0.219 | 0.598 | 31.0 | ! |
| supertrend_ema200_trend@v12 | -volk10 | SOLUSD | H4 | 5Y | 53 | -14.9 | -0.282 ±0.267 | 0.497 | 19.7 | n<100 ! |
| supertrend_ema200_trend@v12 | -volk10 | SOLUSD | H4 | 10Y | 53 | -14.9 | -0.282 ±0.267 | 0.497 | 19.7 | n<100 ! |
| supertrend_ema200_trend@v12 | -volk10 | JP225 | H1 | 5Y | 161 | -22.8 | -0.141 ±0.114 | 0.669 | 27.8 |  |
| supertrend_ema200_trend@v12 | -volk10 | JP225 | H1 | 10Y | 330 | -33.6 | -0.102 ±0.096 | 0.777 | 38.3 |  |
| supertrend_ema200_trend@v12 | -volk10 | JP225 | H4 | 5Y | 76 | +2.2 | +0.028 ±0.244 | 1.073 | 11.0 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | JP225 | H4 | 10Y | 167 | -9.3 | -0.056 ±0.152 | 0.869 | 22.9 |  |
| supertrend_ema200_trend@v12 | -volk10 | UK100 | H1 | 5Y | 177 | -29.7 | -0.168 ±0.103 | 0.603 | 35.1 |  |
| supertrend_ema200_trend@v12 | -volk10 | UK100 | H1 | 10Y | 409 | -53.6 | -0.131 ±0.073 | 0.686 | 63.3 |  |
| supertrend_ema200_trend@v12 | -volk10 | UK100 | H4 | 5Y | 93 | -24.6 | -0.265 ±0.140 | 0.471 | 26.8 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | UK100 | H4 | 10Y | 191 | -39.6 | -0.207 ±0.101 | 0.545 | 43.6 |  |
| supertrend_ema200_trend@v12 | -volk10 | USDJPY | H1 | 5Y | 171 | +6.2 | +0.036 ±0.152 | 1.093 | 15.2 |  |
| supertrend_ema200_trend@v12 | -volk10 | USDJPY | H1 | 10Y | 345 | -3.1 | -0.009 ±0.109 | 0.978 | 25.9 |  |
| supertrend_ema200_trend@v12 | -volk10 | USDJPY | H4 | 5Y | 99 | +3.6 | +0.037 ±0.195 | 1.102 | 12.0 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | USDJPY | H4 | 10Y | 171 | -7.1 | -0.042 ±0.132 | 0.892 | 20.5 |  |
| supertrend_ema200_trend@v12 | -volk10 | EURJPY | H1 | 5Y | 193 | +12.0 | +0.062 ±0.144 | 1.158 | 19.9 |  |
| supertrend_ema200_trend@v12 | -volk10 | EURJPY | H1 | 10Y | 357 | -4.2 | -0.012 ±0.095 | 0.971 | 22.8 |  |
| supertrend_ema200_trend@v12 | -volk10 | EURJPY | H4 | 5Y | 89 | +9.4 | +0.106 ±0.193 | 1.289 | 6.5 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | EURJPY | H4 | 10Y | 165 | +16.2 | +0.098 ±0.147 | 1.265 | 12.1 |  |
| supertrend_ema200_trend@v12 | -volk10 | GBPJPY | H1 | 5Y | 190 | +5.7 | +0.030 ±0.123 | 1.082 | 14.4 |  |
| supertrend_ema200_trend@v12 | -volk10 | GBPJPY | H1 | 10Y | 373 | -1.1 | -0.003 ±0.093 | 0.993 | 17.8 |  |
| supertrend_ema200_trend@v12 | -volk10 | GBPJPY | H4 | 5Y | 76 | -3.0 | -0.039 ±0.167 | 0.89 | 10.3 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | GBPJPY | H4 | 10Y | 161 | -1.2 | -0.007 ±0.135 | 0.98 | 10.3 |  |
| supertrend_ema200_trend@v12 | -volk10 | AUDUSD | H1 | 5Y | 218 | -17.3 | -0.079 ±0.112 | 0.81 | 30.6 |  |
| supertrend_ema200_trend@v12 | -volk10 | AUDUSD | H1 | 10Y | 419 | -39.5 | -0.094 ±0.078 | 0.772 | 53.5 |  |
| supertrend_ema200_trend@v12 | -volk10 | AUDUSD | H4 | 5Y | 97 | -6.0 | -0.062 ±0.169 | 0.843 | 12.2 | n<100 |
| supertrend_ema200_trend@v12 | -volk10 | AUDUSD | H4 | 10Y | 179 | -9.0 | -0.050 ±0.127 | 0.872 | 20.0 |  |

Data warnings:
- supertrend_ema200_trend@v12|base|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|base|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|base|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+mom12_very|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|+mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|+mom12_very|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+mom12_very|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+mom12_very|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+mom12_very|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-mom12_very|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|-mom12_very|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|-mom12_very|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-mom12_very|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-mom12_very|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-mom12_very|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+volk10|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|+volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|+volk10|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+volk10|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+volk10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|+volk10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-volk10|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|-volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v12|-volk10|SOLUSD|H1|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-volk10|SOLUSD|H1|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-volk10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- supertrend_ema200_trend@v12|-volk10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
