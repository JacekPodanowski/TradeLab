# JOB supertrend-gate-new-markets | filter | supertrend_ema200_trend@v9 | 2026-10-16 11:46 UTC | 72 runs in 606s
Q: Do supertrend v9's flips with the 12-month trend earn on ether, silver, the indices and USDJPY?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | 5Y | 3658 | +40.0 | +0.011 ±0.032 | +0.46 |  |
| supertrend_ema200_trend@v9 | base | 10Y | 6977 | -283.6 | -0.041 ±0.023 | -2.41 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | 5Y | 1910 | +84.6 | +0.044 ±0.048 | +1.37 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom12_with | 10Y | 3766 | -110.0 | -0.029 ±0.032 | -1.33 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | 5Y | 1313 | -30.4 | -0.023 ±0.052 | -0.59 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | 10Y | 2594 | -65.7 | -0.025 ±0.037 | -0.92 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | ETHUSD | H1 | 5Y | 446 | +42.7 | +0.096 ±0.116 | 1.226 | 16.3 |  |
| supertrend_ema200_trend@v9 | base | ETHUSD | H1 | 10Y | 703 | +17.1 | +0.024 ±0.095 | 1.05 | 44.4 | ! |
| supertrend_ema200_trend@v9 | base | ETHUSD | H4 | 5Y | 192 | +39.8 | +0.207 ±0.191 | 1.565 | 14.0 |  |
| supertrend_ema200_trend@v9 | base | ETHUSD | H4 | 10Y | 298 | +50.2 | +0.168 ±0.161 | 1.388 | 24.4 | ! |
| supertrend_ema200_trend@v9 | base | XAGUSD | H1 | 5Y | 431 | -42.0 | -0.097 ±0.089 | 0.791 | 67.4 |  |
| supertrend_ema200_trend@v9 | base | XAGUSD | H1 | 10Y | 823 | -82.5 | -0.100 ±0.068 | 0.792 | 120.4 |  |
| supertrend_ema200_trend@v9 | base | XAGUSD | H4 | 5Y | 171 | -13.3 | -0.078 ±0.139 | 0.826 | 33.5 |  |
| supertrend_ema200_trend@v9 | base | XAGUSD | H4 | 10Y | 331 | -46.8 | -0.141 ±0.098 | 0.712 | 68.7 |  |
| supertrend_ema200_trend@v9 | base | NAS100 | H1 | 5Y | 413 | -14.3 | -0.035 ±0.086 | 0.916 | 29.6 |  |
| supertrend_ema200_trend@v9 | base | NAS100 | H1 | 10Y | 835 | -60.3 | -0.072 ±0.058 | 0.831 | 62.2 |  |
| supertrend_ema200_trend@v9 | base | NAS100 | H4 | 5Y | 196 | -6.1 | -0.031 ±0.106 | 0.917 | 12.8 |  |
| supertrend_ema200_trend@v9 | base | NAS100 | H4 | 10Y | 375 | -21.7 | -0.058 ±0.080 | 0.857 | 22.3 |  |
| supertrend_ema200_trend@v9 | base | US500 | H1 | 5Y | 414 | -14.3 | -0.035 ±0.081 | 0.915 | 24.6 |  |
| supertrend_ema200_trend@v9 | base | US500 | H1 | 10Y | 824 | -84.2 | -0.102 ±0.056 | 0.765 | 89.9 |  |
| supertrend_ema200_trend@v9 | base | US500 | H4 | 5Y | 199 | -5.3 | -0.026 ±0.106 | 0.93 | 9.5 |  |
| supertrend_ema200_trend@v9 | base | US500 | H4 | 10Y | 409 | -53.5 | -0.131 ±0.074 | 0.7 | 54.6 |  |
| supertrend_ema200_trend@v9 | base | GER40 | H1 | 5Y | 383 | +27.2 | +0.071 ±0.101 | 1.182 | 19.1 |  |
| supertrend_ema200_trend@v9 | base | GER40 | H1 | 10Y | 806 | -7.7 | -0.010 ±0.067 | 0.978 | 55.7 |  |
| supertrend_ema200_trend@v9 | base | GER40 | H4 | 5Y | 183 | -18.0 | -0.098 ±0.118 | 0.76 | 21.2 |  |
| supertrend_ema200_trend@v9 | base | GER40 | H4 | 10Y | 358 | -30.6 | -0.085 ±0.086 | 0.798 | 36.2 |  |
| supertrend_ema200_trend@v9 | base | USDJPY | H1 | 5Y | 434 | +34.3 | +0.079 ±0.104 | 1.197 | 17.8 |  |
| supertrend_ema200_trend@v9 | base | USDJPY | H1 | 10Y | 858 | +28.7 | +0.033 ±0.071 | 1.082 | 30.6 |  |
| supertrend_ema200_trend@v9 | base | USDJPY | H4 | 5Y | 196 | +9.1 | +0.046 ±0.139 | 1.125 | 15.5 |  |
| supertrend_ema200_trend@v9 | base | USDJPY | H4 | 10Y | 357 | +7.9 | +0.022 ±0.096 | 1.06 | 15.5 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | ETHUSD | H1 | 5Y | 201 | +16.1 | +0.080 ±0.168 | 1.185 | 13.4 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | ETHUSD | H1 | 10Y | 357 | +7.7 | +0.022 ±0.134 | 1.044 | 37.4 | ! |
| supertrend_ema200_trend@v9 | +d1_mom12_with | ETHUSD | H4 | 5Y | 88 | +14.1 | +0.161 ±0.314 | 1.436 | 9.9 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom12_with | ETHUSD | H4 | 10Y | 155 | +24.3 | +0.157 ±0.243 | 1.363 | 17.0 | ! |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAGUSD | H1 | 5Y | 197 | +1.3 | +0.006 ±0.150 | 1.014 | 22.4 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAGUSD | H1 | 10Y | 424 | -49.9 | -0.118 ±0.095 | 0.762 | 71.1 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAGUSD | H4 | 5Y | 96 | +2.0 | +0.020 ±0.210 | 1.047 | 18.8 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAGUSD | H4 | 10Y | 199 | -28.4 | -0.143 ±0.131 | 0.713 | 47.9 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | NAS100 | H1 | 5Y | 260 | -7.8 | -0.030 ±0.110 | 0.928 | 17.8 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | NAS100 | H1 | 10Y | 475 | -8.5 | -0.018 ±0.079 | 0.957 | 17.8 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | NAS100 | H4 | 5Y | 127 | -9.4 | -0.074 ±0.137 | 0.824 | 9.4 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | NAS100 | H4 | 10Y | 240 | -4.7 | -0.020 ±0.103 | 0.951 | 13.3 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | US500 | H1 | 5Y | 189 | +3.2 | +0.017 ±0.123 | 1.043 | 10.3 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | US500 | H1 | 10Y | 454 | -34.2 | -0.075 ±0.074 | 0.818 | 44.0 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | US500 | H4 | 5Y | 112 | -8.1 | -0.072 ±0.147 | 0.828 | 8.2 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | US500 | H4 | 10Y | 258 | -25.6 | -0.099 ±0.097 | 0.768 | 25.6 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | GER40 | H1 | 5Y | 165 | +26.0 | +0.158 ±0.177 | 1.393 | 10.5 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | GER40 | H1 | 10Y | 378 | -3.7 | -0.010 ±0.102 | 0.978 | 41.7 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | GER40 | H4 | 5Y | 102 | -6.8 | -0.067 ±0.170 | 0.83 | 12.3 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | GER40 | H4 | 10Y | 211 | -21.6 | -0.103 ±0.113 | 0.758 | 30.0 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | USDJPY | H1 | 5Y | 242 | +38.3 | +0.158 ±0.155 | 1.417 | 15.2 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | USDJPY | H1 | 10Y | 415 | +30.3 | +0.073 ±0.112 | 1.183 | 25.9 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | USDJPY | H4 | 5Y | 131 | +15.9 | +0.121 ±0.189 | 1.337 | 12.0 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | USDJPY | H4 | 10Y | 200 | +4.2 | +0.021 ±0.138 | 1.054 | 20.5 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | ETHUSD | H1 | 5Y | 177 | +17.4 | +0.098 ±0.206 | 1.218 | 11.8 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | ETHUSD | H1 | 10Y | 288 | +10.8 | +0.037 ±0.154 | 1.077 | 24.4 | ! |
| supertrend_ema200_trend@v9 | -d1_mom12_with | ETHUSD | H4 | 5Y | 75 | +18.9 | +0.252 ±0.292 | 1.675 | 7.1 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | ETHUSD | H4 | 10Y | 124 | +14.8 | +0.119 ±0.223 | 1.258 | 12.0 | ! |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAGUSD | H1 | 5Y | 144 | -19.3 | -0.134 ±0.141 | 0.715 | 27.7 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAGUSD | H1 | 10Y | 328 | -36.7 | -0.112 ±0.103 | 0.765 | 48.5 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAGUSD | H4 | 5Y | 49 | -9.0 | -0.184 ±0.204 | 0.587 | 10.3 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAGUSD | H4 | 10Y | 113 | -15.8 | -0.139 ±0.157 | 0.707 | 17.0 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | NAS100 | H1 | 5Y | 155 | -5.0 | -0.032 ±0.137 | 0.92 | 21.7 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | NAS100 | H1 | 10Y | 275 | -19.5 | -0.071 ±0.101 | 0.834 | 27.6 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | NAS100 | H4 | 5Y | 71 | +1.3 | +0.019 ±0.164 | 1.06 | 6.5 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | NAS100 | H4 | 10Y | 111 | -6.8 | -0.061 ±0.136 | 0.837 | 8.2 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | US500 | H1 | 5Y | 135 | -20.6 | -0.153 ±0.133 | 0.671 | 25.4 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | US500 | H1 | 10Y | 285 | -23.1 | -0.081 ±0.101 | 0.816 | 31.2 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | US500 | H4 | 5Y | 55 | -1.0 | -0.018 ±0.181 | 0.947 | 5.1 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | US500 | H4 | 10Y | 113 | -6.7 | -0.060 ±0.135 | 0.844 | 9.7 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | GER40 | H1 | 5Y | 148 | +0.1 | +0.001 ±0.135 | 1.002 | 17.2 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | GER40 | H1 | 10Y | 344 | +16.2 | +0.047 ±0.098 | 1.125 | 17.2 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | GER40 | H4 | 5Y | 43 | -2.5 | -0.058 ±0.230 | 0.849 | 6.9 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | GER40 | H4 | 10Y | 118 | -1.1 | -0.009 ±0.145 | 0.975 | 8.0 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | USDJPY | H1 | 5Y | 196 | -5.1 | -0.026 ±0.128 | 0.939 | 24.7 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | USDJPY | H1 | 10Y | 367 | -7.7 | -0.021 ±0.094 | 0.949 | 29.2 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | USDJPY | H4 | 5Y | 65 | -5.7 | -0.087 ±0.172 | 0.774 | 11.2 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | USDJPY | H4 | 10Y | 128 | +10.0 | +0.078 ±0.154 | 1.229 | 13.1 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v9|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v9|+d1_mom12_with|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v9|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v9|-d1_mom12_with|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- supertrend_ema200_trend@v9|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
