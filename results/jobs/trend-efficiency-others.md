# JOB trend-efficiency-others | filter | ger40_h1_dual_ma_long_trend@v6, keltner_d1_trend@v1, golden_master@v10, index_orb@v5 | 2026-10-26 08:37 UTC | 99 runs in 270s
Q: Does kama's efficiency ratio > 0.3 remove losing entries from the other trend rules?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | 3Y | 283 | +88.4 | +0.312 ±0.147 | +3.57 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | +3.03 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | +3.01 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +er03 | 3Y | 182 | +48.8 | +0.268 ±0.180 | +2.56 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +er03 | 5Y | 286 | +45.3 | +0.158 ±0.136 | +2.00 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +er03 | 10Y | 533 | +53.1 | +0.100 ±0.094 | +1.80 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -er03 | 3Y | 101 | +39.6 | +0.393 ±0.258 | +2.44 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -er03 | 5Y | 191 | +46.5 | +0.243 ±0.177 | +2.23 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -er03 | 10Y | 417 | +66.3 | +0.159 ±0.107 | +2.43 | screen ✓ |
| keltner_d1_trend@v1 | base | 3Y | 131 | +38.6 | +0.295 ±0.250 | +1.91 | screen ✓ |
| keltner_d1_trend@v1 | base | 5Y | 197 | +55.5 | +0.282 ±0.198 | +2.26 | screen ✓ |
| keltner_d1_trend@v1 | base | 10Y | 377 | +43.4 | +0.115 ±0.130 | +1.42 | screen ✓ |
| keltner_d1_trend@v1 | +er03 | 3Y | 130 | +37.7 | +0.290 ±0.252 | +1.87 | screen ✓ |
| keltner_d1_trend@v1 | +er03 | 5Y | 196 | +54.1 | +0.276 ±0.199 | +2.21 | screen ✓ |
| keltner_d1_trend@v1 | +er03 | 10Y | 375 | +42.7 | +0.114 ±0.131 | +1.39 | screen ✓ |
| keltner_d1_trend@v1 | -er03 | 3Y | 74 | +17.0 | +0.229 ±0.270 | +1.37 | n<100 screen ✓ |
| keltner_d1_trend@v1 | -er03 | 5Y | 116 | +16.5 | +0.143 ±0.193 | +1.19 | screen ✓ |
| keltner_d1_trend@v1 | -er03 | 10Y | 212 | +0.7 | +0.003 ±0.140 | +0.04 |  |
| golden_master@v10 | base | 3Y | 141 | +60.5 | +0.429 ±0.268 | +2.54 | screen ✓ |
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | +2.50 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | +1.68 | screen ✓ |
| golden_master@v10 | +er03 | 3Y | 32 | +2.4 | +0.074 ±0.517 | +0.24 | n<100 |
| golden_master@v10 | +er03 | 5Y | 40 | +10.5 | +0.264 ±0.497 | +0.87 | n<100 screen ✓ |
| golden_master@v10 | +er03 | 10Y | 64 | +3.5 | +0.055 ±0.363 | +0.25 | n<100 |
| golden_master@v10 | -er03 | 3Y | 115 | +60.3 | +0.524 ±0.303 | +2.72 | screen ✓ |
| golden_master@v10 | -er03 | 5Y | 151 | +58.1 | +0.385 ±0.255 | +2.40 | screen ✓ |
| golden_master@v10 | -er03 | 10Y | 255 | +54.3 | +0.213 ±0.191 | +1.81 | screen ✓ |
| index_orb@v5 | base | 3Y | 428 | +66.4 | +0.155 ±0.171 | +1.50 | screen ✓ |
| index_orb@v5 | base | 5Y | 628 | +120.3 | +0.192 ±0.143 | +2.19 | screen ✓ |
| index_orb@v5 | base | 10Y | 1116 | +247.6 | +0.222 ±0.114 | +3.21 | screen ✓ |
| index_orb@v5 | +er03 | 3Y | 257 | +89.7 | +0.349 ±0.234 | +2.44 | screen ✓ |
| index_orb@v5 | +er03 | 5Y | 400 | +127.8 | +0.319 ±0.184 | +2.84 | screen ✓ |
| index_orb@v5 | +er03 | 10Y | 706 | +229.2 | +0.325 ±0.146 | +3.63 | screen ✓ |
| index_orb@v5 | -er03 | 3Y | 171 | -23.3 | -0.136 ±0.238 | -0.94 |  |
| index_orb@v5 | -er03 | 5Y | 228 | -7.5 | -0.033 ±0.227 | -0.24 |  |
| index_orb@v5 | -er03 | 10Y | 410 | +18.4 | +0.045 ±0.179 | +0.41 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +er03 | GER40 | H1 | 3Y | 182 | +48.8 | +0.268 ±0.180 | 1.589 | 7.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +er03 | GER40 | H1 | 5Y | 286 | +45.3 | +0.158 ±0.136 | 1.33 | 19.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | +er03 | GER40 | H1 | 10Y | 533 | +53.1 | +0.100 ±0.094 | 1.211 | 21.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | -er03 | GER40 | H1 | 3Y | 101 | +39.6 | +0.393 ±0.258 | 1.889 | 8.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | -er03 | GER40 | H1 | 5Y | 191 | +46.5 | +0.243 ±0.177 | 1.518 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -er03 | GER40 | H1 | 10Y | 417 | +66.3 | +0.159 ±0.107 | 1.362 | 11.2 |  |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 3Y | 16 | +12.4 | +0.775 ±1.011 | 3.054 | 2.1 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 10Y | 45 | +29.4 | +0.653 ±0.522 | 2.667 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 3Y | 21 | +4.7 | +0.224 ±0.668 | 1.457 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 10Y | 49 | +9.7 | +0.199 ±0.365 | 1.456 | 5.4 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 3Y | 15 | +2.9 | +0.192 ±0.499 | 1.592 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 5Y | 24 | +1.9 | +0.078 ±0.334 | 1.242 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 10Y | 51 | -5.9 | -0.116 ±0.199 | 0.706 | 9.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 3Y | 15 | +1.5 | +0.102 ±0.567 | 1.232 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 5Y | 20 | +2.0 | +0.100 ±0.451 | 1.244 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 10Y | 45 | -5.4 | -0.119 ±0.242 | 0.74 | 9.8 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 3Y | 13 | +4.1 | +0.314 ±0.547 | 2.152 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 5Y | 21 | +2.2 | +0.106 ±0.364 | 1.345 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 10Y | 47 | -6.3 | -0.134 ±0.284 | 0.702 | 12.3 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 3Y | 15 | +12.6 | +0.842 ±1.125 | 3.532 | 2.5 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 3Y | 17 | +5.5 | +0.323 ±0.676 | 1.686 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 10Y | 49 | +8.8 | +0.179 ±0.332 | 1.396 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 3Y | 19 | -5.1 | -0.269 ±0.310 | 0.463 | 5.3 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 5Y | 30 | +5.1 | +0.169 ±0.629 | 1.356 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 10Y | 44 | +6.6 | +0.151 ±0.462 | 1.345 | 5.7 | n<100 |
| keltner_d1_trend@v1 | +er03 | BTCUSD | H4 | 3Y | 16 | +12.4 | +0.775 ±1.011 | 3.054 | 2.1 | n<100 |
| keltner_d1_trend@v1 | +er03 | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | +er03 | BTCUSD | H4 | 10Y | 45 | +29.4 | +0.653 ±0.522 | 2.667 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | +er03 | XAUUSD | H4 | 3Y | 21 | +4.6 | +0.221 ±0.668 | 1.448 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +er03 | XAUUSD | H4 | 5Y | 26 | +8.5 | +0.328 ±0.568 | 1.734 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +er03 | XAUUSD | H4 | 10Y | 49 | +8.4 | +0.172 ±0.368 | 1.373 | 5.7 | n<100 |
| keltner_d1_trend@v1 | +er03 | NAS100 | H4 | 3Y | 14 | +3.3 | +0.236 ±0.522 | 1.777 | 2.1 | n<100 |
| keltner_d1_trend@v1 | +er03 | NAS100 | H4 | 5Y | 24 | +1.7 | +0.070 ±0.331 | 1.218 | 2.1 | n<100 |
| keltner_d1_trend@v1 | +er03 | NAS100 | H4 | 10Y | 50 | -5.3 | -0.106 ±0.201 | 0.726 | 9.9 | n<100 |
| keltner_d1_trend@v1 | +er03 | GER40 | H4 | 3Y | 15 | +1.4 | +0.095 ±0.569 | 1.214 | 2.9 | n<100 |
| keltner_d1_trend@v1 | +er03 | GER40 | H4 | 5Y | 20 | +1.3 | +0.065 ±0.447 | 1.153 | 3.0 | n<100 |
| keltner_d1_trend@v1 | +er03 | GER40 | H4 | 10Y | 45 | -5.9 | -0.132 ±0.239 | 0.714 | 10.2 | n<100 |
| keltner_d1_trend@v1 | +er03 | US500 | H4 | 3Y | 13 | +4.1 | +0.314 ±0.547 | 2.152 | 2.2 | n<100 |
| keltner_d1_trend@v1 | +er03 | US500 | H4 | 5Y | 20 | +2.8 | +0.139 ±0.378 | 1.47 | 2.2 | n<100 |
| keltner_d1_trend@v1 | +er03 | US500 | H4 | 10Y | 46 | -5.9 | -0.128 ±0.290 | 0.716 | 11.9 | n<100 |
| keltner_d1_trend@v1 | +er03 | XAGUSD | H4 | 3Y | 15 | +11.5 | +0.765 ±1.137 | 3.03 | 2.5 | n<100 |
| keltner_d1_trend@v1 | +er03 | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | +er03 | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | +er03 | ETHUSD | H4 | 3Y | 17 | +5.5 | +0.323 ±0.676 | 1.686 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +er03 | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +er03 | ETHUSD | H4 | 10Y | 49 | +8.8 | +0.179 ±0.332 | 1.396 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | +er03 | USDJPY | H4 | 3Y | 19 | -5.1 | -0.269 ±0.310 | 0.463 | 5.3 | n<100 |
| keltner_d1_trend@v1 | +er03 | USDJPY | H4 | 5Y | 30 | +5.1 | +0.169 ±0.629 | 1.356 | 5.7 | n<100 |
| keltner_d1_trend@v1 | +er03 | USDJPY | H4 | 10Y | 44 | +6.7 | +0.153 ±0.463 | 1.35 | 5.7 | n<100 |
| keltner_d1_trend@v1 | -er03 | BTCUSD | H4 | 3Y | 11 | +2.2 | +0.204 ±0.738 | 1.465 | 2.1 | n<100 |
| keltner_d1_trend@v1 | -er03 | BTCUSD | H4 | 5Y | 14 | +5.4 | +0.389 ±0.595 | 2.139 | 2.1 | n<100 |
| keltner_d1_trend@v1 | -er03 | BTCUSD | H4 | 10Y | 26 | +11.5 | +0.442 ±0.521 | 2.1 | 3.4 | n<100 ! |
| keltner_d1_trend@v1 | -er03 | XAUUSD | H4 | 3Y | 12 | +5.2 | +0.433 ±0.750 | 2.174 | 2.6 | n<100 |
| keltner_d1_trend@v1 | -er03 | XAUUSD | H4 | 5Y | 16 | +8.3 | +0.519 ±0.589 | 2.733 | 2.6 | n<100 |
| keltner_d1_trend@v1 | -er03 | XAUUSD | H4 | 10Y | 30 | +5.9 | +0.197 ±0.374 | 1.564 | 3.7 | n<100 |
| keltner_d1_trend@v1 | -er03 | NAS100 | H4 | 3Y | 10 | -1.9 | -0.193 ±0.473 | 0.586 | 3.1 | n<100 |
| keltner_d1_trend@v1 | -er03 | NAS100 | H4 | 5Y | 16 | -4.8 | -0.299 ±0.302 | 0.364 | 4.8 | n<100 |
| keltner_d1_trend@v1 | -er03 | NAS100 | H4 | 10Y | 34 | -16.5 | -0.484 ±0.181 | 0.166 | 16.5 | n<100 |
| keltner_d1_trend@v1 | -er03 | GER40 | H4 | 3Y | 9 | -3.0 | -0.329 ±0.435 | 0.4 | 4.0 | n<100 |
| keltner_d1_trend@v1 | -er03 | GER40 | H4 | 5Y | 13 | -3.2 | -0.246 ±0.353 | 0.494 | 4.4 | n<100 |
| keltner_d1_trend@v1 | -er03 | GER40 | H4 | 10Y | 22 | -4.6 | -0.211 ±0.235 | 0.478 | 5.6 | n<100 |
| keltner_d1_trend@v1 | -er03 | US500 | H4 | 3Y | 9 | +1.6 | +0.181 ±0.724 | 1.552 | 2.6 | n<100 |
| keltner_d1_trend@v1 | -er03 | US500 | H4 | 5Y | 15 | -0.1 | -0.008 ±0.451 | 0.976 | 2.6 | n<100 |
| keltner_d1_trend@v1 | -er03 | US500 | H4 | 10Y | 25 | -3.1 | -0.125 ±0.327 | 0.696 | 4.8 | n<100 |
| keltner_d1_trend@v1 | -er03 | XAGUSD | H4 | 3Y | 7 | +11.4 | +1.634 ±1.559 | 8.229 | 1.0 | n<100 |
| keltner_d1_trend@v1 | -er03 | XAGUSD | H4 | 5Y | 12 | +7.8 | +0.647 ±1.054 | 2.479 | 3.7 | n<100 |
| keltner_d1_trend@v1 | -er03 | XAGUSD | H4 | 10Y | 23 | +10.9 | +0.475 ±0.678 | 2.084 | 4.5 | n<100 |
| keltner_d1_trend@v1 | -er03 | ETHUSD | H4 | 3Y | 6 | +2.8 | +0.463 ±0.703 | 3.124 | 1.3 | n<100 |
| keltner_d1_trend@v1 | -er03 | ETHUSD | H4 | 5Y | 15 | +3.5 | +0.237 ±0.447 | 1.75 | 2.4 | n<100 |
| keltner_d1_trend@v1 | -er03 | ETHUSD | H4 | 10Y | 28 | -3.0 | -0.108 ±0.298 | 0.757 | 8.4 | n<100 ! |
| keltner_d1_trend@v1 | -er03 | USDJPY | H4 | 3Y | 10 | -1.4 | -0.142 ±0.431 | 0.669 | 2.8 | n<100 |
| keltner_d1_trend@v1 | -er03 | USDJPY | H4 | 5Y | 15 | -0.4 | -0.028 ±0.460 | 0.936 | 3.2 | n<100 |
| keltner_d1_trend@v1 | -er03 | USDJPY | H4 | 10Y | 24 | -0.4 | -0.017 ±0.402 | 0.962 | 4.1 | n<100 |
| golden_master@v10 | base | XAUUSD | H1 | 3Y | 141 | +60.5 | +0.429 ±0.268 | 1.768 | 7.7 |  |
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | +er03 | XAUUSD | H1 | 3Y | 32 | +2.4 | +0.074 ±0.517 | 1.115 | 11.2 | n<100 |
| golden_master@v10 | +er03 | XAUUSD | H1 | 5Y | 40 | +10.5 | +0.264 ±0.497 | 1.431 | 11.2 | n<100 |
| golden_master@v10 | +er03 | XAUUSD | H1 | 10Y | 64 | +3.5 | +0.055 ±0.363 | 1.082 | 11.2 | n<100 |
| golden_master@v10 | -er03 | XAUUSD | H1 | 3Y | 115 | +60.3 | +0.524 ±0.303 | 1.969 | 9.3 |  |
| golden_master@v10 | -er03 | XAUUSD | H1 | 5Y | 151 | +58.1 | +0.385 ±0.255 | 1.68 | 9.3 |  |
| golden_master@v10 | -er03 | XAUUSD | H1 | 10Y | 255 | +54.3 | +0.213 ±0.191 | 1.343 | 28.3 |  |
| index_orb@v5 | base | NAS100 | M5 | 3Y | 428 | +66.4 | +0.155 ±0.171 | 1.222 | 23.5 |  |
| index_orb@v5 | base | NAS100 | M5 | 5Y | 628 | +120.3 | +0.192 ±0.143 | 1.273 | 23.5 |  |
| index_orb@v5 | base | NAS100 | M5 | 10Y | 1116 | +247.6 | +0.222 ±0.114 | 1.313 | 29.3 |  |
| index_orb@v5 | +er03 | NAS100 | M5 | 3Y | 257 | +89.7 | +0.349 ±0.234 | 1.531 | 21.5 |  |
| index_orb@v5 | +er03 | NAS100 | M5 | 5Y | 400 | +127.8 | +0.319 ±0.184 | 1.476 | 23.1 |  |
| index_orb@v5 | +er03 | NAS100 | M5 | 10Y | 706 | +229.2 | +0.325 ±0.146 | 1.475 | 23.1 |  |
| index_orb@v5 | -er03 | NAS100 | M5 | 3Y | 171 | -23.3 | -0.136 ±0.238 | 0.821 | 31.1 |  |
| index_orb@v5 | -er03 | NAS100 | M5 | 5Y | 228 | -7.5 | -0.033 ±0.227 | 0.957 | 31.1 |  |
| index_orb@v5 | -er03 | NAS100 | M5 | 10Y | 410 | +18.4 | +0.045 ±0.179 | 1.06 | 31.1 |  |

Data warnings:
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+er03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+er03|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-er03|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-er03|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
