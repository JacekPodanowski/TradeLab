# EXECUTION 2026-10-18T07:07Z (the Execution Lab: what each version pays, and with which entry it would pay less)

From the answered `job: execution` files (research/execution.py; docs/RESEARCH.md → Research jobs). `cost` = the model's round trip a trade in R (config/costs.yaml); `demo slip` = the demo's measured market-entry slippage against the model (results/COSTS.md, n < 30 descriptive). A variant is the version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better, waiting n bars, then market or skip). `saved` = the R a trade the limit saves on the signals both took; `missed` = the version's mean R on the signals the variant never traded (often the best breakouts). **best** = the variant whose swing score beats the version's in every period: a candidate for a new version, which only the better-version switch (placebo, 3x slippage) makes one; it trades only once the Trader places such entries (T-160).

## index_orb@v2 (job execution-index-orb-v2, 2026-10-18)
demo slip (market entries): NAS100 -0.1 vs 0.5 (x-0.20, n 21)
best: none beats its own entry in every period

| entry | period | N | mean R/tr ±90% | cost R/tr | score | paired | saved R/tr ±90% | missed (mean R) | filled / to market / missed |
|---|---|---|---|---|---|---|---|---|---|
| own (market) | 3Y | 508 | +0.130 ±0.157 | +0.047 | +1.36 | - | - | - | - |
| own (market) | 5Y | 860 | +0.154 ±0.123 | +0.048 | +2.06 | - | - | - | - |
| own (market) | 10Y | 1676 | +0.155 ±0.091 | +0.095 | +2.81 | - | - | - | - |
| limit 0t 1b market | 3Y | 508 | +0.124 ±0.159 | - | +1.28 | 508 | -0.006 ±0.017 | 0 (-) | 487 / 21 / 0 |
| limit 0t 1b market | 5Y | 860 | +0.140 ±0.124 | - | +1.86 | 860 | -0.014 ±0.015 | 0 (-) | 816 / 44 / 0 |
| limit 0t 1b market | 10Y | 1676 | +0.126 ±0.091 | - | +2.28 | 1676 | -0.029 ±0.016 | 0 (-) | 1555 / 121 / 0 |
| limit 0t 1b skip | 3Y | 487 | +0.129 ±0.165 | - | +1.29 | 487 | +0.021 ±0.007 | 21 (+0.619) | 487 / 0 / 21 |
| limit 0t 1b skip | 5Y | 816 | +0.145 ±0.129 | - | +1.84 | 816 | +0.020 ±0.006 | 44 (+0.690) | 816 / 0 / 44 |
| limit 0t 1b skip | 10Y | 1556 | +0.131 ±0.096 | - | +2.23 | 1555 | +0.029 ±0.005 | 121 (+0.831) | 1556 / 0 / 121 |
| limit 0t 3b market | 3Y | 508 | +0.128 ±0.160 | - | +1.32 | 508 | -0.001 ±0.017 | 0 (-) | 494 / 14 / 0 |
| limit 0t 3b market | 5Y | 860 | +0.142 ±0.124 | - | +1.88 | 860 | -0.012 ±0.016 | 0 (-) | 829 / 31 / 0 |
| limit 0t 3b market | 10Y | 1676 | +0.118 ±0.091 | - | +2.14 | 1676 | -0.037 ±0.019 | 0 (-) | 1595 / 81 / 0 |
| limit 0t 3b skip | 3Y | 494 | +0.141 ±0.164 | - | +1.42 | 494 | +0.021 ±0.007 | 14 (+0.474) | 494 / 0 / 14 |
| limit 0t 3b skip | 5Y | 829 | +0.157 ±0.129 | - | +2.01 | 829 | +0.021 ±0.006 | 31 (+0.613) | 829 / 0 / 31 |
| limit 0t 3b skip | 10Y | 1596 | +0.123 ±0.095 | - | +2.15 | 1595 | +0.029 ±0.005 | 81 (+1.337) | 1596 / 0 / 81 |
| limit 2t 1b market | 3Y | 508 | +0.129 ±0.160 | - | +1.33 | 508 | -0.001 ±0.017 | 0 (-) | 487 / 21 / 0 |
| limit 2t 1b market | 5Y | 860 | +0.143 ±0.124 | - | +1.90 | 860 | -0.010 ±0.015 | 0 (-) | 812 / 48 / 0 |
| limit 2t 1b market | 10Y | 1676 | +0.123 ±0.091 | - | +2.23 | 1676 | -0.032 ±0.018 | 0 (-) | 1525 / 151 / 0 |
| limit 2t 1b skip | 3Y | 487 | +0.135 ±0.165 | - | +1.34 | 487 | +0.026 ±0.007 | 21 (+0.619) | 487 / 0 / 21 |
| limit 2t 1b skip | 5Y | 812 | +0.152 ±0.131 | - | +1.92 | 812 | +0.026 ±0.007 | 48 (+0.614) | 812 / 0 / 48 |
| limit 2t 1b skip | 10Y | 1526 | +0.135 ±0.098 | - | +2.25 | 1525 | +0.039 ±0.007 | 151 (+0.746) | 1526 / 0 / 151 |
| limit 2t 3b market | 3Y | 508 | +0.134 ±0.161 | - | +1.37 | 508 | +0.004 ±0.017 | 0 (-) | 494 / 14 / 0 |
| limit 2t 3b market | 5Y | 860 | +0.146 ±0.125 | - | +1.92 | 860 | -0.008 ±0.017 | 0 (-) | 826 / 34 / 0 |
| limit 2t 3b market | 10Y | 1676 | +0.116 ±0.091 | - | +2.09 | 1676 | -0.039 ±0.020 | 0 (-) | 1577 / 99 / 0 |
| limit 2t 3b skip | 3Y | 494 | +0.147 ±0.165 | - | +1.46 | 494 | +0.027 ±0.007 | 14 (+0.474) | 494 / 0 / 14 |
| limit 2t 3b skip | 5Y | 826 | +0.163 ±0.130 | - | +2.07 | 826 | +0.026 ±0.007 | 34 (+0.564) | 826 / 0 / 34 |
| limit 2t 3b skip | 10Y | 1578 | +0.122 ±0.096 | - | +2.10 | 1577 | +0.039 ±0.006 | 99 (+1.282) | 1578 / 0 / 99 |

## ger40_h1_dual_ma_long_trend@v6 (job execution-ger40-dual-ma-v6, 2026-10-18)
demo slip (market entries): GER40 0.5 vs 0.6 (x0.83, n 3)
best: none beats its own entry in every period

| entry | period | N | mean R/tr ±90% | cost R/tr | score | paired | saved R/tr ±90% | missed (mean R) | filled / to market / missed |
|---|---|---|---|---|---|---|---|---|---|
| own (market) | 3Y | 283 | +0.312 ±0.147 | +0.049 | +3.57 | - | - | - | - |
| own (market) | 5Y | 477 | +0.192 ±0.108 | +0.049 | +3.03 | - | - | - | - |
| own (market) | 10Y | 950 | +0.126 ±0.071 | +0.049 | +3.01 | - | - | - | - |
| limit 0t 1b market | 3Y | 283 | +0.294 ±0.146 | - | +3.40 | 283 | -0.018 ±0.026 | 0 (-) | 261 / 22 / 0 |
| limit 0t 1b market | 5Y | 477 | +0.179 ±0.107 | - | +2.85 | 477 | -0.013 ±0.018 | 0 (-) | 447 / 30 / 0 |
| limit 0t 1b market | 10Y | 950 | +0.124 ±0.071 | - | +2.98 | 950 | -0.002 ±0.009 | 0 (-) | 905 / 45 / 0 |
| limit 0t 1b skip | 3Y | 261 | +0.312 ±0.155 | - | +3.40 | 261 | +0.027 ±0.005 | 22 (+0.635) | 261 / 0 / 22 |
| limit 0t 1b skip | 5Y | 447 | +0.187 ±0.112 | - | +2.85 | 447 | +0.023 ±0.003 | 30 (+0.609) | 447 / 0 / 30 |
| limit 0t 1b skip | 10Y | 905 | +0.131 ±0.073 | - | +3.02 | 905 | +0.021 ±0.002 | 45 (+0.442) | 905 / 0 / 45 |
| limit 0t 3b market | 3Y | 283 | +0.294 ±0.146 | - | +3.40 | 283 | -0.018 ±0.027 | 0 (-) | 266 / 17 / 0 |
| limit 0t 3b market | 5Y | 477 | +0.180 ±0.107 | - | +2.86 | 477 | -0.013 ±0.018 | 0 (-) | 455 / 22 / 0 |
| limit 0t 3b market | 10Y | 950 | +0.125 ±0.071 | - | +2.99 | 950 | -0.001 ±0.009 | 0 (-) | 919 / 31 / 0 |
| limit 0t 3b skip | 3Y | 266 | +0.307 ±0.153 | - | +3.40 | 266 | +0.027 ±0.004 | 17 (+0.812) | 266 / 0 / 17 |
| limit 0t 3b skip | 5Y | 455 | +0.181 ±0.110 | - | +2.78 | 455 | +0.023 ±0.003 | 22 (+0.899) | 455 / 0 / 22 |
| limit 0t 3b skip | 10Y | 919 | +0.123 ±0.072 | - | +2.89 | 919 | +0.020 ±0.002 | 31 (+0.807) | 919 / 0 / 31 |
| limit 2t 1b market | 3Y | 283 | +0.297 ±0.147 | - | +3.43 | 283 | -0.015 ±0.026 | 0 (-) | 261 / 22 / 0 |
| limit 2t 1b market | 5Y | 477 | +0.182 ±0.107 | - | +2.90 | 477 | -0.010 ±0.018 | 0 (-) | 447 / 30 / 0 |
| limit 2t 1b market | 10Y | 950 | +0.127 ±0.071 | - | +3.04 | 950 | +0.001 ±0.009 | 0 (-) | 904 / 46 / 0 |
| limit 2t 1b skip | 3Y | 261 | +0.316 ±0.155 | - | +3.43 | 261 | +0.031 ±0.005 | 22 (+0.635) | 261 / 0 / 22 |
| limit 2t 1b skip | 5Y | 447 | +0.191 ±0.112 | - | +2.89 | 447 | +0.026 ±0.003 | 30 (+0.609) | 447 / 0 / 30 |
| limit 2t 1b skip | 10Y | 904 | +0.133 ±0.073 | - | +3.08 | 904 | +0.024 ±0.002 | 46 (+0.444) | 904 / 0 / 46 |
| limit 2t 3b market | 3Y | 283 | +0.298 ±0.147 | - | +3.44 | 283 | -0.014 ±0.027 | 0 (-) | 266 / 17 / 0 |
| limit 2t 3b market | 5Y | 477 | +0.183 ±0.107 | - | +2.91 | 477 | -0.009 ±0.018 | 0 (-) | 455 / 22 / 0 |
| limit 2t 3b market | 10Y | 950 | +0.127 ±0.071 | - | +3.04 | 950 | +0.001 ±0.009 | 0 (-) | 918 / 32 / 0 |
| limit 2t 3b skip | 3Y | 266 | +0.311 ±0.153 | - | +3.43 | 266 | +0.031 ±0.005 | 17 (+0.812) | 266 / 0 / 17 |
| limit 2t 3b skip | 5Y | 455 | +0.184 ±0.111 | - | +2.83 | 455 | +0.026 ±0.003 | 22 (+0.899) | 455 / 0 / 22 |
| limit 2t 3b skip | 10Y | 918 | +0.126 ±0.073 | - | +2.94 | 918 | +0.024 ±0.002 | 32 (+0.798) | 918 / 0 / 32 |
