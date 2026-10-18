# EXECUTION 2026-10-18T06:43Z (the Execution Lab: what each version pays, and with which entry it would pay less)

From the answered `job: execution` files (research/execution.py; docs/RESEARCH.md → Research jobs). `cost` = the model's round trip a trade in R (config/costs.yaml); `demo slip` = the demo's measured market-entry slippage against the model (results/COSTS.md, n < 30 descriptive). A variant is the version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better, waiting n bars, then market or skip). `saved` = the R a trade the limit saves on the signals both took; `missed` = the version's mean R on the signals the variant never traded (often the best breakouts). **best** = the variant whose swing score beats the version's in every period: a candidate for a new version, which only the better-version switch (placebo, 3x slippage) makes one; it trades only once the Trader places such entries (T-160).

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
