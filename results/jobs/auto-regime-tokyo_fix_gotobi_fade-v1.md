# JOB auto-regime-tokyo_fix_gotobi_fade-v1 | filter | tokyo_fix_gotobi_fade@v1 | 2026-10-28 14:50 UTC | 72 runs in 1068s
Q: Does tokyo_fix_gotobi_fade@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | 5Y | 1164 | +195.8 | +0.168 ±0.031 | +4.51 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | base | 10Y | 2340 | +213.8 | +0.091 ±0.019 | +4.04 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | 5Y | 103 | +14.2 | +0.138 ±0.097 | +1.91 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | 10Y | 204 | +15.4 | +0.075 ±0.060 | +1.70 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | 5Y | 1061 | +181.6 | +0.171 ±0.033 | +4.45 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | 10Y | 2136 | +198.5 | +0.093 ±0.020 | +3.98 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | 5Y | 798 | +136.1 | +0.171 ±0.039 | +3.99 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | 10Y | 1528 | +150.5 | +0.099 ±0.025 | +3.76 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | 5Y | 366 | +59.7 | +0.163 ±0.050 | +3.66 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | 10Y | 812 | +63.3 | +0.078 ±0.030 | +2.93 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | 5Y | 902 | +128.8 | +0.143 ±0.033 | +3.86 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | 10Y | 1386 | +145.5 | +0.105 ±0.024 | +3.85 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | 5Y | 262 | +67.0 | +0.256 ±0.078 | +3.02 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | 10Y | 778 | +68.8 | +0.088 ±0.034 | +2.43 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | 5Y | 128 | +52.0 | +0.406 ±0.108 | +3.17 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | 10Y | 670 | +62.5 | +0.093 ±0.034 | +2.59 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | 5Y | 1036 | +143.8 | +0.139 ±0.032 | +3.75 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | 10Y | 1446 | +146.0 | +0.101 ±0.025 | +3.58 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 5Y | 291 | +52.9 | +0.182 ±0.065 | 2.07 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 10Y | 585 | +63.0 | +0.108 ±0.039 | 1.683 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 5Y | 291 | +52.9 | +0.182 ±0.065 | 2.07 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 10Y | 585 | +63.0 | +0.108 ±0.039 | 1.683 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 5Y | 291 | +45.0 | +0.155 ±0.058 | 2.028 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 10Y | 585 | +44.0 | +0.075 ±0.037 | 1.452 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 5Y | 291 | +45.0 | +0.155 ±0.058 | 2.028 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 10Y | 585 | +44.0 | +0.075 ±0.037 | 1.452 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | USDJPY | M1 | 5Y | 2 | +0.0 | +0.003 ±0.041 | 1.235 | 0.0 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | USDJPY | M1 | 10Y | 8 | +0.0 | +0.000 ±0.140 | 1.006 | 0.6 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | USDJPY | M5 | 5Y | 39 | +5.1 | +0.131 ±0.167 | 1.754 | 3.2 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | USDJPY | M5 | 10Y | 62 | +6.0 | +0.096 ±0.127 | 1.571 | 3.2 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | EURJPY | M1 | 5Y | 5 | -0.3 | -0.070 ±0.462 | 0.706 | 1.2 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | EURJPY | M1 | 10Y | 16 | +1.3 | +0.082 ±0.165 | 1.807 | 1.2 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | EURJPY | M5 | 5Y | 57 | +9.5 | +0.166 ±0.128 | 2.664 | 1.2 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +vol_calm | EURJPY | M5 | 10Y | 118 | +8.1 | +0.069 ±0.077 | 1.529 | 3.0 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | USDJPY | M1 | 5Y | 289 | +52.9 | +0.183 ±0.066 | 2.071 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | USDJPY | M1 | 10Y | 577 | +63.0 | +0.109 ±0.040 | 1.688 | 5.2 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | USDJPY | M5 | 5Y | 252 | +47.8 | +0.190 ±0.071 | 2.121 | 3.4 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | USDJPY | M5 | 10Y | 523 | +57.0 | +0.109 ±0.041 | 1.698 | 3.9 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | EURJPY | M1 | 5Y | 286 | +45.3 | +0.158 ±0.058 | 2.065 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | EURJPY | M1 | 10Y | 569 | +42.6 | +0.075 ±0.038 | 1.446 | 7.8 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | EURJPY | M5 | 5Y | 234 | +35.5 | +0.152 ±0.065 | 1.933 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_calm | EURJPY | M5 | 10Y | 467 | +35.9 | +0.077 ±0.043 | 1.438 | 4.7 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | USDJPY | M1 | 5Y | 281 | +51.7 | +0.184 ±0.067 | 2.083 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | USDJPY | M1 | 10Y | 549 | +64.2 | +0.117 ±0.041 | 1.75 | 4.0 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | USDJPY | M5 | 5Y | 148 | +24.3 | +0.164 ±0.099 | 1.808 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | USDJPY | M5 | 10Y | 289 | +26.7 | +0.092 ±0.060 | 1.494 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | EURJPY | M1 | 5Y | 262 | +43.2 | +0.165 ±0.062 | 2.091 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | EURJPY | M1 | 10Y | 501 | +39.9 | +0.080 ±0.041 | 1.476 | 6.2 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | EURJPY | M5 | 5Y | 107 | +17.0 | +0.158 ±0.107 | 1.878 | 3.9 |  |
| tokyo_fix_gotobi_fade@v1 | +vol_expanding | EURJPY | M5 | 10Y | 189 | +19.7 | +0.104 ±0.074 | 1.56 | 3.9 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | USDJPY | M1 | 5Y | 10 | +1.3 | +0.128 ±0.360 | 1.726 | 1.8 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | USDJPY | M1 | 10Y | 36 | -1.3 | -0.036 ±0.137 | 0.801 | 5.3 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | USDJPY | M5 | 5Y | 143 | +28.7 | +0.201 ±0.086 | 2.476 | 2.7 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | USDJPY | M5 | 10Y | 296 | +36.3 | +0.123 ±0.052 | 1.952 | 2.9 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | EURJPY | M1 | 5Y | 29 | +1.7 | +0.060 ±0.142 | 1.426 | 1.9 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | EURJPY | M1 | 10Y | 84 | +4.0 | +0.048 ±0.091 | 1.3 | 3.5 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | EURJPY | M5 | 5Y | 184 | +28.0 | +0.152 ±0.067 | 2.147 | 4.0 |  |
| tokyo_fix_gotobi_fade@v1 | -vol_expanding | EURJPY | M5 | 10Y | 396 | +24.3 | +0.061 ±0.042 | 1.391 | 7.0 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | USDJPY | M1 | 5Y | 215 | +33.3 | +0.155 ±0.072 | 1.936 | 4.5 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | USDJPY | M1 | 10Y | 329 | +40.8 | +0.124 ±0.053 | 1.816 | 4.5 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | USDJPY | M5 | 5Y | 215 | +33.3 | +0.155 ±0.072 | 1.936 | 4.5 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | USDJPY | M5 | 10Y | 329 | +40.8 | +0.124 ±0.053 | 1.816 | 4.5 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | EURJPY | M1 | 5Y | 236 | +31.1 | +0.132 ±0.059 | 1.891 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | EURJPY | M1 | 10Y | 364 | +31.9 | +0.088 ±0.045 | 1.566 | 4.6 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | EURJPY | M5 | 5Y | 236 | +31.1 | +0.132 ±0.059 | 1.891 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_uptrend | EURJPY | M5 | 10Y | 364 | +31.9 | +0.088 ±0.045 | 1.566 | 4.6 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | USDJPY | M1 | 5Y | 76 | +19.7 | +0.259 ±0.145 | 2.414 | 2.0 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | USDJPY | M1 | 10Y | 212 | +21.8 | +0.103 ±0.064 | 1.667 | 3.9 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | USDJPY | M5 | 5Y | 76 | +19.7 | +0.259 ±0.145 | 2.414 | 2.0 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | USDJPY | M5 | 10Y | 212 | +21.8 | +0.103 ±0.064 | 1.667 | 3.9 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | EURJPY | M1 | 5Y | 55 | +13.8 | +0.252 ±0.173 | 2.57 | 2.5 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | EURJPY | M1 | 10Y | 177 | +12.6 | +0.071 ±0.075 | 1.406 | 4.7 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | EURJPY | M5 | 5Y | 55 | +13.8 | +0.252 ±0.173 | 2.57 | 2.5 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -d1_uptrend | EURJPY | M5 | 10Y | 177 | +12.6 | +0.071 ±0.075 | 1.406 | 4.7 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | USDJPY | M1 | 5Y | 39 | +16.9 | +0.434 ±0.209 | 3.884 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | USDJPY | M1 | 10Y | 186 | +24.5 | +0.132 ±0.066 | 1.978 | 3.9 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | USDJPY | M5 | 5Y | 39 | +16.9 | +0.434 ±0.209 | 3.884 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | USDJPY | M5 | 10Y | 186 | +24.5 | +0.132 ±0.066 | 1.978 | 3.9 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | EURJPY | M1 | 5Y | 25 | +9.1 | +0.364 ±0.224 | 3.69 | 1.3 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | EURJPY | M1 | 10Y | 149 | +6.8 | +0.045 ±0.071 | 1.262 | 4.4 |  |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | EURJPY | M5 | 5Y | 25 | +9.1 | +0.364 ±0.224 | 3.69 | 1.3 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +d1_mom12_with | EURJPY | M5 | 10Y | 149 | +6.8 | +0.045 ±0.071 | 1.262 | 4.4 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | USDJPY | M1 | 5Y | 252 | +36.0 | +0.143 ±0.068 | 1.826 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | USDJPY | M1 | 10Y | 343 | +35.5 | +0.103 ±0.052 | 1.637 | 4.9 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | USDJPY | M5 | 5Y | 252 | +36.0 | +0.143 ±0.068 | 1.826 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | USDJPY | M5 | 10Y | 343 | +35.5 | +0.103 ±0.052 | 1.637 | 4.9 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | EURJPY | M1 | 5Y | 266 | +35.9 | +0.135 ±0.059 | 1.889 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | EURJPY | M1 | 10Y | 380 | +37.6 | +0.099 ±0.047 | 1.634 | 4.6 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | EURJPY | M5 | 5Y | 266 | +35.9 | +0.135 ±0.059 | 1.889 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | -d1_mom12_with | EURJPY | M5 | 10Y | 380 | +37.6 | +0.099 ±0.047 | 1.634 | 4.6 |  |
