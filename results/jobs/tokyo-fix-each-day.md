# JOB tokyo-fix-each-day | filter | tokyo_fix_gotobi@v5 | 2026-10-16 12:09 UTC | 117 runs in 361s
Q: Which gotobi days carry tokyo_fix_gotobi@v5's unwind: the 5th, 10th, 15th, 20th, 25th or the month end?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | 3Y | 492 | +64.0 | +0.130 ±0.034 | +3.63 | screen ✓ |
| tokyo_fix_gotobi@v5 | base | 5Y | 813 | +94.6 | +0.116 ±0.024 | +4.60 | screen ✓ |
| tokyo_fix_gotobi@v5 | base | 10Y | 1629 | +95.4 | +0.059 ±0.015 | +3.79 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d05 | 3Y | 84 | +9.0 | +0.108 ±0.093 | +1.11 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | +d05 | 5Y | 129 | +10.7 | +0.083 ±0.073 | +1.11 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d05 | 10Y | 261 | +15.1 | +0.058 ±0.042 | +1.35 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d05 | 3Y | 408 | +54.9 | +0.135 ±0.036 | +3.51 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d05 | 5Y | 684 | +83.9 | +0.123 ±0.025 | +4.61 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d05 | 10Y | 1368 | +80.3 | +0.059 ±0.016 | +3.56 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d10 | 3Y | 78 | +5.7 | +0.073 ±0.055 | +1.28 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | +d10 | 5Y | 129 | +6.1 | +0.047 ±0.041 | +1.15 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d10 | 10Y | 255 | -3.7 | -0.014 ±0.030 | -0.48 |  |
| tokyo_fix_gotobi@v5 | -d10 | 3Y | 414 | +58.2 | +0.141 ±0.039 | +3.41 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d10 | 5Y | 684 | +88.5 | +0.129 ±0.028 | +4.45 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d10 | 10Y | 1374 | +99.1 | +0.072 ±0.017 | +4.14 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d15 | 3Y | 72 | +11.9 | +0.165 ±0.085 | +1.76 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | +d15 | 5Y | 126 | +16.1 | +0.128 ±0.062 | +1.93 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d15 | 10Y | 255 | +20.6 | +0.081 ±0.037 | +2.10 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d15 | 3Y | 420 | +52.1 | +0.124 ±0.037 | +3.19 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d15 | 5Y | 687 | +78.5 | +0.114 ±0.026 | +4.17 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d15 | 10Y | 1374 | +74.8 | +0.054 ±0.017 | +3.23 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d20 | 3Y | 78 | +16.6 | +0.213 ±0.101 | +1.92 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | +d20 | 5Y | 132 | +24.8 | +0.188 ±0.069 | +2.47 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d20 | 10Y | 264 | +33.9 | +0.129 ±0.041 | +2.97 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d20 | 3Y | 414 | +47.3 | +0.114 ±0.035 | +3.07 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d20 | 5Y | 681 | +69.8 | +0.103 ±0.025 | +3.88 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d20 | 10Y | 1365 | +61.5 | +0.045 ±0.016 | +2.74 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d25 | 3Y | 72 | +10.2 | +0.142 ±0.070 | +1.88 | n<100 screen ✓ |
| tokyo_fix_gotobi@v5 | +d25 | 5Y | 117 | +15.5 | +0.133 ±0.048 | +2.58 | screen ✓ |
| tokyo_fix_gotobi@v5 | +d25 | 10Y | 234 | +20.1 | +0.086 ±0.033 | +2.54 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d25 | 3Y | 420 | +53.7 | +0.128 ±0.038 | +3.20 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d25 | 5Y | 696 | +79.1 | +0.114 ±0.027 | +4.02 | screen ✓ |
| tokyo_fix_gotobi@v5 | -d25 | 10Y | 1395 | +75.4 | +0.054 ±0.017 | +3.15 | screen ✓ |
| tokyo_fix_gotobi@v5 | +month_end | 3Y | 108 | +10.4 | +0.096 ±0.079 | +1.19 | screen ✓ |
| tokyo_fix_gotobi@v5 | +month_end | 5Y | 180 | +21.3 | +0.119 ±0.053 | +2.14 | screen ✓ |
| tokyo_fix_gotobi@v5 | +month_end | 10Y | 360 | +9.4 | +0.026 ±0.036 | +0.74 | screen ✓ |
| tokyo_fix_gotobi@v5 | -month_end | 3Y | 384 | +53.5 | +0.139 ±0.037 | +3.49 | screen ✓ |
| tokyo_fix_gotobi@v5 | -month_end | 5Y | 633 | +73.3 | +0.116 ±0.027 | +4.06 | screen ✓ |
| tokyo_fix_gotobi@v5 | -month_end | 10Y | 1269 | +86.1 | +0.068 ±0.017 | +3.96 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 3Y | 164 | +25.0 | +0.152 ±0.060 | 2.392 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 5Y | 271 | +37.3 | +0.137 ±0.042 | 2.434 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | USDJPY | M5 | 10Y | 543 | +40.8 | +0.075 ±0.025 | 1.8 | 4.4 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 3Y | 164 | +21.0 | +0.128 ±0.054 | 2.327 | 2.7 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 5Y | 271 | +31.1 | +0.115 ±0.039 | 2.303 | 2.7 |  |
| tokyo_fix_gotobi@v5 | base | EURJPY | M5 | 10Y | 543 | +30.8 | +0.057 ±0.024 | 1.573 | 5.2 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 3Y | 164 | +18.0 | +0.109 ±0.062 | 1.867 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 5Y | 271 | +26.3 | +0.097 ±0.045 | 1.804 | 2.8 |  |
| tokyo_fix_gotobi@v5 | base | GBPJPY | M5 | 10Y | 543 | +23.8 | +0.044 ±0.030 | 1.331 | 8.5 |  |
| tokyo_fix_gotobi@v5 | +d05 | USDJPY | M5 | 3Y | 28 | +3.6 | +0.129 ±0.171 | 1.867 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | USDJPY | M5 | 5Y | 43 | +4.9 | +0.114 ±0.130 | 1.804 | 1.4 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | USDJPY | M5 | 10Y | 87 | +5.6 | +0.064 ±0.070 | 1.625 | 1.4 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | EURJPY | M5 | 3Y | 28 | +2.8 | +0.099 ±0.150 | 1.754 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | EURJPY | M5 | 5Y | 43 | +3.5 | +0.081 ±0.114 | 1.64 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | EURJPY | M5 | 10Y | 87 | +4.4 | +0.051 ±0.067 | 1.496 | 1.4 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | GBPJPY | M5 | 3Y | 28 | +2.7 | +0.095 ±0.165 | 1.644 | 1.2 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | GBPJPY | M5 | 5Y | 43 | +2.3 | +0.055 ±0.135 | 1.32 | 2.2 | n<100 |
| tokyo_fix_gotobi@v5 | +d05 | GBPJPY | M5 | 10Y | 87 | +5.1 | +0.059 ±0.083 | 1.429 | 2.2 | n<100 |
| tokyo_fix_gotobi@v5 | -d05 | USDJPY | M5 | 3Y | 136 | +21.4 | +0.157 ±0.063 | 2.551 | 2.5 |  |
| tokyo_fix_gotobi@v5 | -d05 | USDJPY | M5 | 5Y | 228 | +32.3 | +0.142 ±0.043 | 2.628 | 2.5 |  |
| tokyo_fix_gotobi@v5 | -d05 | USDJPY | M5 | 10Y | 456 | +35.2 | +0.077 ±0.027 | 1.837 | 4.6 |  |
| tokyo_fix_gotobi@v5 | -d05 | EURJPY | M5 | 3Y | 136 | +18.2 | +0.134 ±0.057 | 2.5 | 2.6 |  |
| tokyo_fix_gotobi@v5 | -d05 | EURJPY | M5 | 5Y | 228 | +27.6 | +0.121 ±0.040 | 2.498 | 2.6 |  |
| tokyo_fix_gotobi@v5 | -d05 | EURJPY | M5 | 10Y | 456 | +26.4 | +0.058 ±0.026 | 1.589 | 5.1 |  |
| tokyo_fix_gotobi@v5 | -d05 | GBPJPY | M5 | 3Y | 136 | +15.3 | +0.113 ±0.067 | 1.922 | 2.5 |  |
| tokyo_fix_gotobi@v5 | -d05 | GBPJPY | M5 | 5Y | 228 | +23.9 | +0.105 ±0.047 | 1.944 | 2.5 |  |
| tokyo_fix_gotobi@v5 | -d05 | GBPJPY | M5 | 10Y | 456 | +18.7 | +0.041 ±0.032 | 1.311 | 9.4 |  |
| tokyo_fix_gotobi@v5 | +d10 | USDJPY | M5 | 3Y | 26 | +2.3 | +0.087 ±0.090 | 2.275 | 0.6 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | USDJPY | M5 | 5Y | 43 | +3.3 | +0.076 ±0.068 | 2.043 | 0.8 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | USDJPY | M5 | 10Y | 85 | +1.2 | +0.014 ±0.050 | 1.14 | 2.9 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | EURJPY | M5 | 3Y | 26 | +2.0 | +0.077 ±0.094 | 2.108 | 0.7 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | EURJPY | M5 | 5Y | 43 | +2.0 | +0.047 ±0.067 | 1.59 | 1.2 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | EURJPY | M5 | 10Y | 85 | -1.8 | -0.021 ±0.052 | 0.822 | 4.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | GBPJPY | M5 | 3Y | 26 | +1.5 | +0.056 ±0.104 | 1.573 | 1.0 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | GBPJPY | M5 | 5Y | 43 | +0.8 | +0.019 ±0.079 | 1.165 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d10 | GBPJPY | M5 | 10Y | 85 | -3.1 | -0.036 ±0.057 | 0.738 | 6.1 | n<100 |
| tokyo_fix_gotobi@v5 | -d10 | USDJPY | M5 | 3Y | 138 | +22.7 | +0.165 ±0.069 | 2.405 | 2.3 |  |
| tokyo_fix_gotobi@v5 | -d10 | USDJPY | M5 | 5Y | 228 | +34.0 | +0.149 ±0.048 | 2.488 | 2.3 |  |
| tokyo_fix_gotobi@v5 | -d10 | USDJPY | M5 | 10Y | 458 | +39.6 | +0.086 ±0.028 | 1.932 | 4.0 |  |
| tokyo_fix_gotobi@v5 | -d10 | EURJPY | M5 | 3Y | 138 | +19.0 | +0.138 ±0.062 | 2.355 | 2.1 |  |
| tokyo_fix_gotobi@v5 | -d10 | EURJPY | M5 | 5Y | 228 | +29.1 | +0.127 ±0.044 | 2.422 | 2.1 |  |
| tokyo_fix_gotobi@v5 | -d10 | EURJPY | M5 | 10Y | 458 | +32.6 | +0.071 ±0.027 | 1.746 | 3.6 |  |
| tokyo_fix_gotobi@v5 | -d10 | GBPJPY | M5 | 3Y | 138 | +16.5 | +0.120 ±0.071 | 1.907 | 2.1 |  |
| tokyo_fix_gotobi@v5 | -d10 | GBPJPY | M5 | 5Y | 228 | +25.5 | +0.112 ±0.051 | 1.915 | 2.1 |  |
| tokyo_fix_gotobi@v5 | -d10 | GBPJPY | M5 | 10Y | 458 | +26.9 | +0.059 ±0.033 | 1.447 | 6.1 |  |
| tokyo_fix_gotobi@v5 | +d15 | USDJPY | M5 | 3Y | 24 | +4.3 | +0.180 ±0.158 | 2.628 | 1.0 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | USDJPY | M5 | 5Y | 42 | +5.6 | +0.134 ±0.109 | 2.298 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | USDJPY | M5 | 10Y | 85 | +8.1 | +0.095 ±0.062 | 2.146 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | EURJPY | M5 | 3Y | 24 | +3.7 | +0.153 ±0.142 | 2.467 | 1.0 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | EURJPY | M5 | 5Y | 42 | +5.2 | +0.124 ±0.106 | 2.238 | 1.4 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | EURJPY | M5 | 10Y | 85 | +6.3 | +0.075 ±0.061 | 1.813 | 1.8 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | GBPJPY | M5 | 3Y | 24 | +3.9 | +0.162 ±0.147 | 2.567 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | GBPJPY | M5 | 5Y | 42 | +5.3 | +0.126 ±0.109 | 2.207 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d15 | GBPJPY | M5 | 10Y | 85 | +6.2 | +0.073 ±0.071 | 1.599 | 2.4 | n<100 |
| tokyo_fix_gotobi@v5 | -d15 | USDJPY | M5 | 3Y | 140 | +20.7 | +0.148 ±0.065 | 2.351 | 1.9 |  |
| tokyo_fix_gotobi@v5 | -d15 | USDJPY | M5 | 5Y | 229 | +31.6 | +0.138 ±0.045 | 2.462 | 1.9 |  |
| tokyo_fix_gotobi@v5 | -d15 | USDJPY | M5 | 10Y | 458 | +32.7 | +0.071 ±0.028 | 1.744 | 3.9 |  |
| tokyo_fix_gotobi@v5 | -d15 | EURJPY | M5 | 3Y | 140 | +17.3 | +0.124 ±0.058 | 2.3 | 1.8 |  |
| tokyo_fix_gotobi@v5 | -d15 | EURJPY | M5 | 5Y | 229 | +25.9 | +0.113 ±0.041 | 2.317 | 1.8 |  |
| tokyo_fix_gotobi@v5 | -d15 | EURJPY | M5 | 10Y | 458 | +24.5 | +0.053 ±0.027 | 1.533 | 4.1 |  |
| tokyo_fix_gotobi@v5 | -d15 | GBPJPY | M5 | 3Y | 140 | +14.1 | +0.100 ±0.068 | 1.771 | 2.2 |  |
| tokyo_fix_gotobi@v5 | -d15 | GBPJPY | M5 | 5Y | 229 | +21.0 | +0.092 ±0.049 | 1.742 | 2.2 |  |
| tokyo_fix_gotobi@v5 | -d15 | GBPJPY | M5 | 10Y | 458 | +17.6 | +0.038 ±0.033 | 1.286 | 7.9 |  |
| tokyo_fix_gotobi@v5 | +d20 | USDJPY | M5 | 3Y | 26 | +5.5 | +0.211 ±0.187 | 2.82 | 0.9 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | USDJPY | M5 | 5Y | 44 | +7.7 | +0.175 ±0.125 | 2.659 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | USDJPY | M5 | 10Y | 88 | +10.7 | +0.121 ±0.072 | 2.366 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | EURJPY | M5 | 3Y | 26 | +5.5 | +0.210 ±0.161 | 3.457 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | EURJPY | M5 | 5Y | 44 | +8.1 | +0.184 ±0.111 | 3.134 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | EURJPY | M5 | 10Y | 88 | +11.3 | +0.129 ±0.065 | 2.652 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | GBPJPY | M5 | 3Y | 26 | +5.7 | +0.219 ±0.183 | 2.988 | 1.1 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | GBPJPY | M5 | 5Y | 44 | +9.0 | +0.205 ±0.126 | 2.945 | 1.2 | n<100 |
| tokyo_fix_gotobi@v5 | +d20 | GBPJPY | M5 | 10Y | 88 | +11.9 | +0.136 ±0.077 | 2.352 | 1.4 | n<100 |
| tokyo_fix_gotobi@v5 | -d20 | USDJPY | M5 | 3Y | 138 | +19.5 | +0.141 ±0.062 | 2.306 | 3.0 |  |
| tokyo_fix_gotobi@v5 | -d20 | USDJPY | M5 | 5Y | 227 | +29.6 | +0.130 ±0.044 | 2.386 | 3.0 |  |
| tokyo_fix_gotobi@v5 | -d20 | USDJPY | M5 | 10Y | 455 | +30.1 | +0.066 ±0.027 | 1.698 | 4.9 |  |
| tokyo_fix_gotobi@v5 | -d20 | EURJPY | M5 | 3Y | 138 | +15.6 | +0.113 ±0.056 | 2.142 | 3.2 |  |
| tokyo_fix_gotobi@v5 | -d20 | EURJPY | M5 | 5Y | 227 | +23.0 | +0.101 ±0.041 | 2.146 | 3.2 |  |
| tokyo_fix_gotobi@v5 | -d20 | EURJPY | M5 | 10Y | 455 | +19.5 | +0.043 ±0.026 | 1.415 | 6.8 |  |
| tokyo_fix_gotobi@v5 | -d20 | GBPJPY | M5 | 3Y | 138 | +12.3 | +0.089 ±0.065 | 1.687 | 3.5 |  |
| tokyo_fix_gotobi@v5 | -d20 | GBPJPY | M5 | 5Y | 227 | +17.3 | +0.076 ±0.048 | 1.616 | 3.5 |  |
| tokyo_fix_gotobi@v5 | -d20 | GBPJPY | M5 | 10Y | 455 | +11.9 | +0.026 ±0.032 | 1.188 | 9.7 |  |
| tokyo_fix_gotobi@v5 | +d25 | USDJPY | M5 | 3Y | 24 | +3.6 | +0.151 ±0.129 | 2.546 | 0.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | USDJPY | M5 | 5Y | 39 | +6.0 | +0.153 ±0.086 | 3.031 | 0.5 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | USDJPY | M5 | 10Y | 78 | +6.6 | +0.085 ±0.055 | 2.037 | 0.8 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | EURJPY | M5 | 3Y | 24 | +4.0 | +0.165 ±0.114 | 3.87 | 0.4 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | EURJPY | M5 | 5Y | 39 | +5.4 | +0.138 ±0.076 | 3.712 | 0.4 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | EURJPY | M5 | 10Y | 78 | +7.6 | +0.097 ±0.053 | 2.433 | 1.0 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | GBPJPY | M5 | 3Y | 24 | +2.6 | +0.110 ±0.124 | 2.193 | 0.7 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | GBPJPY | M5 | 5Y | 39 | +4.2 | +0.108 ±0.090 | 2.278 | 0.7 | n<100 |
| tokyo_fix_gotobi@v5 | +d25 | GBPJPY | M5 | 10Y | 78 | +5.9 | +0.075 ±0.063 | 1.797 | 1.7 | n<100 |
| tokyo_fix_gotobi@v5 | -d25 | USDJPY | M5 | 3Y | 140 | +21.4 | +0.153 ±0.067 | 2.369 | 2.7 |  |
| tokyo_fix_gotobi@v5 | -d25 | USDJPY | M5 | 5Y | 232 | +31.3 | +0.135 ±0.047 | 2.358 | 2.7 |  |
| tokyo_fix_gotobi@v5 | -d25 | USDJPY | M5 | 10Y | 465 | +34.2 | +0.074 ±0.028 | 1.766 | 4.3 |  |
| tokyo_fix_gotobi@v5 | -d25 | EURJPY | M5 | 3Y | 140 | +17.1 | +0.122 ±0.060 | 2.179 | 2.3 |  |
| tokyo_fix_gotobi@v5 | -d25 | EURJPY | M5 | 5Y | 232 | +25.7 | +0.111 ±0.043 | 2.175 | 2.3 |  |
| tokyo_fix_gotobi@v5 | -d25 | EURJPY | M5 | 10Y | 465 | +23.3 | +0.050 ±0.027 | 1.48 | 6.1 |  |
| tokyo_fix_gotobi@v5 | -d25 | GBPJPY | M5 | 3Y | 140 | +15.3 | +0.109 ±0.070 | 1.827 | 3.1 |  |
| tokyo_fix_gotobi@v5 | -d25 | GBPJPY | M5 | 5Y | 232 | +22.1 | +0.095 ±0.050 | 1.751 | 3.1 |  |
| tokyo_fix_gotobi@v5 | -d25 | GBPJPY | M5 | 10Y | 465 | +17.9 | +0.039 ±0.033 | 1.277 | 9.1 |  |
| tokyo_fix_gotobi@v5 | +month_end | USDJPY | M5 | 3Y | 36 | +5.7 | +0.158 ±0.132 | 2.422 | 1.2 | n<100 |
| tokyo_fix_gotobi@v5 | +month_end | USDJPY | M5 | 5Y | 60 | +9.8 | +0.163 ±0.088 | 3.031 | 1.2 | n<100 |
| tokyo_fix_gotobi@v5 | +month_end | USDJPY | M5 | 10Y | 120 | +8.6 | +0.072 ±0.056 | 1.703 | 3.6 |  |
| tokyo_fix_gotobi@v5 | +month_end | EURJPY | M5 | 3Y | 36 | +3.1 | +0.086 ±0.122 | 1.736 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +month_end | EURJPY | M5 | 5Y | 60 | +6.9 | +0.115 ±0.083 | 2.376 | 1.5 | n<100 |
| tokyo_fix_gotobi@v5 | +month_end | EURJPY | M5 | 10Y | 120 | +2.9 | +0.025 ±0.056 | 1.198 | 5.0 |  |
| tokyo_fix_gotobi@v5 | +month_end | GBPJPY | M5 | 3Y | 36 | +1.6 | +0.045 ±0.158 | 1.25 | 3.4 | n<100 |
| tokyo_fix_gotobi@v5 | +month_end | GBPJPY | M5 | 5Y | 60 | +4.6 | +0.077 ±0.105 | 1.564 | 3.4 | n<100 |
| tokyo_fix_gotobi@v5 | +month_end | GBPJPY | M5 | 10Y | 120 | -2.2 | -0.019 ±0.072 | 0.897 | 8.1 |  |
| tokyo_fix_gotobi@v5 | -month_end | USDJPY | M5 | 3Y | 128 | +19.3 | +0.151 ±0.067 | 2.383 | 2.4 |  |
| tokyo_fix_gotobi@v5 | -month_end | USDJPY | M5 | 5Y | 211 | +27.5 | +0.130 ±0.048 | 2.298 | 2.4 |  |
| tokyo_fix_gotobi@v5 | -month_end | USDJPY | M5 | 10Y | 423 | +32.2 | +0.076 ±0.028 | 1.831 | 2.4 |  |
| tokyo_fix_gotobi@v5 | -month_end | EURJPY | M5 | 3Y | 128 | +17.9 | +0.140 ±0.060 | 2.541 | 2.3 |  |
| tokyo_fix_gotobi@v5 | -month_end | EURJPY | M5 | 5Y | 211 | +24.2 | +0.115 ±0.044 | 2.283 | 2.3 |  |
| tokyo_fix_gotobi@v5 | -month_end | EURJPY | M5 | 10Y | 423 | +27.9 | +0.066 ±0.027 | 1.716 | 2.4 |  |
| tokyo_fix_gotobi@v5 | -month_end | GBPJPY | M5 | 3Y | 128 | +16.3 | +0.128 ±0.066 | 2.149 | 2.6 |  |
| tokyo_fix_gotobi@v5 | -month_end | GBPJPY | M5 | 5Y | 211 | +21.6 | +0.102 ±0.050 | 1.885 | 2.6 |  |
| tokyo_fix_gotobi@v5 | -month_end | GBPJPY | M5 | 10Y | 423 | +26.0 | +0.062 ±0.032 | 1.518 | 3.8 |  |
