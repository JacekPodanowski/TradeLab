# JOB execution-tokyo-fix-v1 | execution | tokyo_fix_gotobi@v1 | 2026-10-18 08:36 UTC | 81 runs in 274s
Q: Does tokyo_fix_gotobi@v1 (on the demo, thin: 3x slippage 10Y +0.026) pay less with a limit at the signal price than with its market sell?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
execution: each variant is the version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better than the market order would pay, waiting n bars, then a market order or no trade); a touch is no fill. Its trades pair with the version's by signal: `saved` = the R a trade saved on the signals both traded, `missed` = the version's R on the signals the variant never traded. Every variant is counted for the evolver's FDR (8 here); a winner becomes a version only by the better-version switch (results/EXECUTION.md).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | 3Y | 492 | +87.9 | +0.179 ±0.051 | +3.33 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 5Y | 813 | +134.9 | +0.166 ±0.036 | +4.41 | screen ✓ |
| tokyo_fix_gotobi@v1 | base | 10Y | 1629 | +126.4 | +0.078 ±0.023 | +3.35 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | 3Y | 492 | +56.8 | +0.115 ±0.050 | +2.27 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | 5Y | 813 | +97.7 | +0.120 ±0.035 | +3.37 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | 10Y | 1629 | +69.7 | +0.043 ±0.022 | +1.94 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | 3Y | 418 | +53.5 | +0.128 ±0.058 | +2.20 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | 5Y | 727 | +95.0 | +0.131 ±0.039 | +3.36 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | 10Y | 1452 | +76.4 | +0.053 ±0.025 | +2.18 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | 3Y | 492 | +54.4 | +0.111 ±0.049 | +2.20 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | 5Y | 813 | +94.3 | +0.116 ±0.035 | +3.29 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | 10Y | 1629 | +67.1 | +0.041 ±0.022 | +1.88 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | 3Y | 439 | +54.7 | +0.125 ±0.055 | +2.24 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | 5Y | 750 | +96.2 | +0.128 ±0.038 | +3.39 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | 10Y | 1499 | +74.5 | +0.050 ±0.024 | +2.11 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | 3Y | 492 | +51.3 | +0.104 ±0.049 | +2.07 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | 5Y | 813 | +93.1 | +0.115 ±0.035 | +3.24 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | 10Y | 1629 | +60.6 | +0.037 ±0.022 | +1.70 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | 3Y | 390 | +48.8 | +0.125 ±0.061 | +2.06 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | 5Y | 691 | +90.1 | +0.130 ±0.040 | +3.25 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | 10Y | 1367 | +68.2 | +0.050 ±0.026 | +1.99 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | 3Y | 492 | +49.2 | +0.100 ±0.049 | +2.04 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | 5Y | 813 | +88.9 | +0.109 ±0.035 | +3.15 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | 10Y | 1629 | +55.5 | +0.034 ±0.022 | +1.58 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | 3Y | 422 | +49.2 | +0.117 ±0.056 | +2.07 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | 5Y | 727 | +90.7 | +0.125 ±0.038 | +3.26 | screen ✓ |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | 10Y | 1443 | +64.0 | +0.044 ±0.025 | +1.85 | screen ✓ |

## Execution: each limit entry against the version's own (tracks pooled)
| strategy | variant | period | paired | saved R/tr ±90% | missed | missed mean R ±90% | extra | limits filled / to market / missed | score vs base |
|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | limit 0t 1b market | 3Y | 492 | -0.063 ±0.015 | 0 | - | 0 | 418 / 74 / 0 | -1.06 |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | 5Y | 813 | -0.046 ±0.010 | 0 | - | 0 | 727 / 86 / 0 | -1.04 |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | 10Y | 1629 | -0.035 ±0.006 | 0 | - | 0 | 1452 / 177 / 0 | -1.41 |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | 3Y | 418 | +0.002 ±0.005 | 74 | +0.474 ±0.091 | 0 | 418 / 0 / 74 | -1.13 |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | 5Y | 727 | -0.001 ±0.003 | 86 | +0.451 ±0.086 | 0 | 727 / 0 / 86 | -1.05 |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | 10Y | 1452 | -0.001 ±0.002 | 177 | +0.278 ±0.056 | 0 | 1452 / 0 / 177 | -1.17 |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | 3Y | 492 | -0.068 ±0.018 | 0 | - | 0 | 439 / 53 / 0 | -1.13 |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | 5Y | 813 | -0.050 ±0.012 | 0 | - | 0 | 750 / 63 / 0 | -1.12 |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | 10Y | 1629 | -0.036 ±0.007 | 0 | - | 0 | 1499 / 130 / 0 | -1.47 |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | 3Y | 439 | +0.004 ±0.004 | 53 | +0.660 ±0.094 | 0 | 439 / 0 / 53 | -1.09 |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | 5Y | 750 | +0.000 ±0.003 | 63 | +0.614 ±0.093 | 0 | 750 / 0 / 63 | -1.02 |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | 10Y | 1499 | +0.001 ±0.002 | 130 | +0.406 ±0.062 | 0 | 1499 / 0 / 130 | -1.24 |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | 3Y | 492 | -0.074 ±0.017 | 0 | - | 0 | 390 / 102 / 0 | -1.26 |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | 5Y | 813 | -0.051 ±0.011 | 0 | - | 0 | 691 / 122 / 0 | -1.17 |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | 10Y | 1629 | -0.040 ±0.006 | 0 | - | 0 | 1367 / 262 / 0 | -1.65 |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | 3Y | 390 | +0.012 ±0.005 | 102 | +0.428 ±0.085 | 0 | 390 / 0 / 102 | -1.27 |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | 5Y | 691 | +0.009 ±0.004 | 122 | +0.417 ±0.077 | 0 | 691 / 0 / 122 | -1.16 |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | 10Y | 1367 | +0.009 ±0.002 | 262 | +0.268 ±0.047 | 0 | 1367 / 0 / 262 | -1.36 |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | 3Y | 492 | -0.079 ±0.021 | 0 | - | 0 | 422 / 70 / 0 | -1.29 |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | 5Y | 813 | -0.057 ±0.014 | 0 | - | 0 | 727 / 86 / 0 | -1.26 |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | 10Y | 1629 | -0.043 ±0.008 | 0 | - | 0 | 1443 / 186 / 0 | -1.77 |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | 3Y | 422 | +0.015 ±0.005 | 70 | +0.641 ±0.092 | 0 | 422 / 0 / 70 | -1.26 |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | 5Y | 727 | +0.011 ±0.004 | 86 | +0.605 ±0.087 | 0 | 727 / 0 / 86 | -1.15 |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | 10Y | 1443 | +0.010 ±0.002 | 186 | +0.415 ±0.053 | 0 | 1443 / 0 / 186 | -1.50 |

best for tokyo_fix_gotobi@v1: none: no limit entry beats the version's own in every period

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 3Y | 164 | +35.2 | +0.214 ±0.091 | 2.209 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 5Y | 271 | +53.0 | +0.196 ±0.064 | 2.268 | 3.7 |  |
| tokyo_fix_gotobi@v1 | base | USDJPY | M5 | 10Y | 543 | +55.8 | +0.103 ±0.038 | 1.688 | 6.4 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 3Y | 164 | +30.5 | +0.186 ±0.081 | 2.239 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 5Y | 271 | +45.6 | +0.168 ±0.057 | 2.24 | 3.5 |  |
| tokyo_fix_gotobi@v1 | base | EURJPY | M5 | 10Y | 543 | +41.7 | +0.077 ±0.037 | 1.491 | 8.2 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.095 | 1.637 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 5Y | 271 | +36.3 | +0.134 ±0.067 | 1.707 | 8.1 |  |
| tokyo_fix_gotobi@v1 | base | GBPJPY | M5 | 10Y | 543 | +28.9 | +0.053 ±0.045 | 1.254 | 13.6 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | USDJPY | M5 | 3Y | 164 | +23.3 | +0.142 ±0.088 | 1.759 | 4.5 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | USDJPY | M5 | 5Y | 271 | +38.8 | +0.143 ±0.062 | 1.888 | 4.5 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | USDJPY | M5 | 10Y | 543 | +34.2 | +0.063 ±0.037 | 1.401 | 9.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | EURJPY | M5 | 3Y | 164 | +19.6 | +0.120 ±0.077 | 1.759 | 3.7 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | EURJPY | M5 | 5Y | 271 | +33.0 | +0.122 ±0.055 | 1.865 | 3.7 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | EURJPY | M5 | 10Y | 543 | +22.6 | +0.042 ±0.036 | 1.258 | 11.4 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | GBPJPY | M5 | 3Y | 164 | +13.9 | +0.084 ±0.094 | 1.383 | 8.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | GBPJPY | M5 | 5Y | 271 | +25.9 | +0.095 ±0.066 | 1.489 | 8.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b market | GBPJPY | M5 | 10Y | 543 | +13.0 | +0.024 ±0.044 | 1.111 | 16.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | USDJPY | M5 | 3Y | 137 | +21.1 | +0.154 ±0.103 | 1.747 | 4.0 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | USDJPY | M5 | 5Y | 239 | +37.3 | +0.156 ±0.069 | 1.923 | 4.0 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | USDJPY | M5 | 10Y | 470 | +37.5 | +0.080 ±0.042 | 1.499 | 7.2 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | EURJPY | M5 | 3Y | 139 | +17.9 | +0.129 ±0.089 | 1.757 | 3.5 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | EURJPY | M5 | 5Y | 243 | +31.1 | +0.128 ±0.060 | 1.874 | 3.5 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | EURJPY | M5 | 10Y | 484 | +22.2 | +0.046 ±0.039 | 1.272 | 9.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | GBPJPY | M5 | 3Y | 142 | +14.6 | +0.103 ±0.107 | 1.435 | 8.2 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | GBPJPY | M5 | 5Y | 245 | +26.6 | +0.109 ±0.073 | 1.534 | 8.2 |  |
| tokyo_fix_gotobi@v1 | limit 0t 1b skip | GBPJPY | M5 | 10Y | 498 | +16.7 | +0.034 ±0.047 | 1.152 | 14.1 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | USDJPY | M5 | 3Y | 164 | +22.3 | +0.136 ±0.087 | 1.738 | 4.3 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | USDJPY | M5 | 5Y | 271 | +37.5 | +0.138 ±0.061 | 1.865 | 4.3 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | USDJPY | M5 | 10Y | 543 | +33.6 | +0.062 ±0.037 | 1.399 | 9.1 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | EURJPY | M5 | 3Y | 164 | +18.1 | +0.110 ±0.076 | 1.706 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | EURJPY | M5 | 5Y | 271 | +31.2 | +0.115 ±0.054 | 1.824 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | EURJPY | M5 | 10Y | 543 | +21.3 | +0.039 ±0.035 | 1.245 | 10.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | GBPJPY | M5 | 3Y | 164 | +14.1 | +0.086 ±0.094 | 1.394 | 8.4 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | GBPJPY | M5 | 5Y | 271 | +25.6 | +0.094 ±0.066 | 1.486 | 8.4 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b market | GBPJPY | M5 | 10Y | 543 | +12.2 | +0.023 ±0.044 | 1.105 | 17.2 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | USDJPY | M5 | 3Y | 146 | +21.3 | +0.146 ±0.097 | 1.734 | 4.5 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | USDJPY | M5 | 5Y | 249 | +37.5 | +0.151 ±0.066 | 1.91 | 4.5 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | USDJPY | M5 | 10Y | 492 | +36.1 | +0.073 ±0.040 | 1.459 | 7.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | EURJPY | M5 | 3Y | 144 | +18.3 | +0.127 ±0.086 | 1.765 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | EURJPY | M5 | 5Y | 249 | +31.5 | +0.127 ±0.058 | 1.879 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | EURJPY | M5 | 10Y | 499 | +22.6 | +0.045 ±0.038 | 1.273 | 9.8 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | GBPJPY | M5 | 3Y | 149 | +15.1 | +0.101 ±0.102 | 1.443 | 8.4 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | GBPJPY | M5 | 5Y | 252 | +27.2 | +0.108 ±0.071 | 1.539 | 8.4 |  |
| tokyo_fix_gotobi@v1 | limit 0t 3b skip | GBPJPY | M5 | 10Y | 508 | +15.7 | +0.031 ±0.046 | 1.141 | 15.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | USDJPY | M5 | 3Y | 164 | +20.2 | +0.123 ±0.087 | 1.648 | 4.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | USDJPY | M5 | 5Y | 271 | +35.9 | +0.132 ±0.061 | 1.815 | 4.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | USDJPY | M5 | 10Y | 543 | +28.4 | +0.052 ±0.037 | 1.331 | 10.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | EURJPY | M5 | 3Y | 164 | +18.4 | +0.112 ±0.078 | 1.693 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | EURJPY | M5 | 5Y | 271 | +31.9 | +0.118 ±0.055 | 1.822 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | EURJPY | M5 | 10Y | 543 | +19.9 | +0.037 ±0.036 | 1.224 | 12.9 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | GBPJPY | M5 | 3Y | 164 | +12.7 | +0.077 ±0.092 | 1.352 | 9.0 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | GBPJPY | M5 | 5Y | 271 | +25.4 | +0.094 ±0.065 | 1.483 | 9.0 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b market | GBPJPY | M5 | 10Y | 543 | +12.3 | +0.023 ±0.043 | 1.106 | 16.8 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | USDJPY | M5 | 3Y | 125 | +18.2 | +0.146 ±0.111 | 1.679 | 3.8 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | USDJPY | M5 | 5Y | 224 | +34.3 | +0.153 ±0.072 | 1.884 | 3.8 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | USDJPY | M5 | 10Y | 428 | +31.5 | +0.073 ±0.045 | 1.44 | 8.0 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | EURJPY | M5 | 3Y | 128 | +17.9 | +0.140 ±0.097 | 1.787 | 3.4 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | EURJPY | M5 | 5Y | 228 | +31.1 | +0.136 ±0.064 | 1.903 | 3.4 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | EURJPY | M5 | 10Y | 455 | +21.8 | +0.048 ±0.041 | 1.278 | 10.2 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | GBPJPY | M5 | 3Y | 137 | +12.6 | +0.092 ±0.108 | 1.386 | 8.9 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | GBPJPY | M5 | 5Y | 239 | +24.8 | +0.104 ±0.073 | 1.507 | 8.9 |  |
| tokyo_fix_gotobi@v1 | limit 2t 1b skip | GBPJPY | M5 | 10Y | 484 | +14.9 | +0.031 ±0.048 | 1.139 | 13.9 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | USDJPY | M5 | 3Y | 164 | +19.3 | +0.118 ±0.086 | 1.642 | 4.2 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | USDJPY | M5 | 5Y | 271 | +34.5 | +0.127 ±0.060 | 1.799 | 4.2 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | USDJPY | M5 | 10Y | 543 | +26.3 | +0.048 ±0.036 | 1.312 | 10.8 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | EURJPY | M5 | 3Y | 164 | +18.0 | +0.109 ±0.077 | 1.699 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | EURJPY | M5 | 5Y | 271 | +30.6 | +0.113 ±0.054 | 1.804 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | EURJPY | M5 | 10Y | 543 | +19.3 | +0.036 ±0.035 | 1.222 | 12.2 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | GBPJPY | M5 | 3Y | 164 | +11.9 | +0.073 ±0.091 | 1.335 | 9.3 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | GBPJPY | M5 | 5Y | 271 | +23.7 | +0.087 ±0.065 | 1.454 | 9.3 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b market | GBPJPY | M5 | 10Y | 543 | +9.9 | +0.018 ±0.043 | 1.086 | 17.3 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | USDJPY | M5 | 3Y | 138 | +17.8 | +0.129 ±0.101 | 1.623 | 4.4 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | USDJPY | M5 | 5Y | 239 | +33.9 | +0.142 ±0.068 | 1.836 | 4.4 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | USDJPY | M5 | 10Y | 462 | +28.7 | +0.062 ±0.042 | 1.373 | 9.2 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | EURJPY | M5 | 3Y | 139 | +18.7 | +0.134 ±0.089 | 1.802 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | EURJPY | M5 | 5Y | 241 | +31.9 | +0.133 ±0.060 | 1.916 | 3.6 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | EURJPY | M5 | 10Y | 483 | +21.9 | +0.045 ±0.039 | 1.27 | 11.0 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | GBPJPY | M5 | 3Y | 145 | +12.8 | +0.088 ±0.103 | 1.379 | 9.3 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | GBPJPY | M5 | 5Y | 247 | +24.9 | +0.101 ±0.071 | 1.5 | 9.3 |  |
| tokyo_fix_gotobi@v1 | limit 2t 3b skip | GBPJPY | M5 | 10Y | 498 | +13.4 | +0.027 ±0.047 | 1.121 | 15.5 |  |
