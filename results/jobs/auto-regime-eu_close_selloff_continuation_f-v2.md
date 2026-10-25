# JOB auto-regime-eu_close_selloff_continuation_f-v2 | filter | eu_close_selloff_continuation_f@v2 | 2026-10-25 07:36 UTC | 36 runs in 343s
Q: Does eu_close_selloff_continuation_f@v2 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 | base | 5Y | 516 | +22.5 | +0.044 ±0.083 | +0.68 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | base | 10Y | 881 | +53.4 | +0.061 ±0.067 | +1.19 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | +vol_calm | 5Y | 3 | -0.0 | -0.010 | -0.01 | n<100 |
| eu_close_selloff_continuation_f@v2 | +vol_calm | 10Y | 5 | +0.9 | +0.179 | +0.27 | n<100 |
| eu_close_selloff_continuation_f@v2 | -vol_calm | 5Y | 514 | +21.5 | +0.042 ±0.083 | +0.65 |  |
| eu_close_selloff_continuation_f@v2 | -vol_calm | 10Y | 877 | +51.5 | +0.059 ±0.067 | +1.15 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | +vol_expanding | 5Y | 506 | +17.8 | +0.035 ±0.084 | +0.54 |  |
| eu_close_selloff_continuation_f@v2 | +vol_expanding | 10Y | 851 | +45.5 | +0.053 ±0.067 | +1.04 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | -vol_expanding | 5Y | 12 | +3.8 | +0.321 ±0.642 | +0.61 | n<100 |
| eu_close_selloff_continuation_f@v2 | -vol_expanding | 10Y | 34 | +8.1 | +0.237 ±0.379 | +0.86 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v2 | +d1_uptrend | 5Y | 306 | -5.0 | -0.016 ±0.105 | -0.21 |  |
| eu_close_selloff_continuation_f@v2 | +d1_uptrend | 10Y | 589 | +32.9 | +0.056 ±0.081 | +0.92 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | -d1_uptrend | 5Y | 188 | +36.3 | +0.193 ±0.147 | +1.64 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | -d1_uptrend | 10Y | 261 | +31.9 | +0.122 ±0.124 | +1.26 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | +d1_mom12_with | 5Y | 131 | +7.5 | +0.057 ±0.160 | +0.47 |  |
| eu_close_selloff_continuation_f@v2 | +d1_mom12_with | 10Y | 166 | +7.1 | +0.043 ±0.147 | +0.39 |  |
| eu_close_selloff_continuation_f@v2 | -d1_mom12_with | 5Y | 347 | +24.7 | +0.071 ±0.103 | +0.92 | screen ✓ |
| eu_close_selloff_continuation_f@v2 | -d1_mom12_with | 10Y | 677 | +59.4 | +0.088 ±0.077 | +1.49 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v2 | base | NAS100 | M15 | 5Y | 309 | +15.4 | +0.050 ±0.105 | 1.108 | 15.1 |  |
| eu_close_selloff_continuation_f@v2 | base | NAS100 | M15 | 10Y | 527 | +38.2 | +0.072 ±0.084 | 1.152 | 15.1 |  |
| eu_close_selloff_continuation_f@v2 | base | US500 | M15 | 5Y | 207 | +7.1 | +0.034 ±0.137 | 1.066 | 12.6 |  |
| eu_close_selloff_continuation_f@v2 | base | US500 | M15 | 10Y | 354 | +15.2 | +0.043 ±0.109 | 1.08 | 15.6 |  |
| eu_close_selloff_continuation_f@v2 | +vol_calm | NAS100 | M15 | 5Y | 1 | +2.0 | +1.999 | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v2 | +vol_calm | NAS100 | M15 | 10Y | 1 | +2.0 | +1.999 | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v2 | +vol_calm | US500 | M15 | 5Y | 2 | -2.0 | -1.014 ±0.009 | 0.0 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v2 | +vol_calm | US500 | M15 | 10Y | 4 | -1.1 | -0.276 ±1.221 | 0.639 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v2 | -vol_calm | NAS100 | M15 | 5Y | 308 | +13.4 | +0.044 ±0.105 | 1.094 | 15.1 |  |
| eu_close_selloff_continuation_f@v2 | -vol_calm | NAS100 | M15 | 10Y | 526 | +36.2 | +0.069 ±0.084 | 1.144 | 15.1 |  |
| eu_close_selloff_continuation_f@v2 | -vol_calm | US500 | M15 | 5Y | 206 | +8.1 | +0.039 ±0.138 | 1.076 | 12.6 |  |
| eu_close_selloff_continuation_f@v2 | -vol_calm | US500 | M15 | 10Y | 351 | +15.3 | +0.044 ±0.109 | 1.081 | 15.6 |  |
| eu_close_selloff_continuation_f@v2 | +vol_expanding | NAS100 | M15 | 5Y | 304 | +12.3 | +0.041 ±0.105 | 1.088 | 14.7 |  |
| eu_close_selloff_continuation_f@v2 | +vol_expanding | NAS100 | M15 | 10Y | 515 | +34.4 | +0.067 ±0.085 | 1.14 | 14.7 |  |
| eu_close_selloff_continuation_f@v2 | +vol_expanding | US500 | M15 | 5Y | 202 | +5.5 | +0.027 ±0.138 | 1.053 | 14.0 |  |
| eu_close_selloff_continuation_f@v2 | +vol_expanding | US500 | M15 | 10Y | 336 | +11.0 | +0.033 ±0.111 | 1.061 | 15.6 |  |
| eu_close_selloff_continuation_f@v2 | -vol_expanding | NAS100 | M15 | 5Y | 6 | +3.3 | +0.549 ±0.858 | 3.136 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v2 | -vol_expanding | NAS100 | M15 | 10Y | 14 | +5.9 | +0.421 ±0.600 | 2.041 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v2 | -vol_expanding | US500 | M15 | 5Y | 6 | +0.6 | +0.092 ±1.011 | 1.159 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v2 | -vol_expanding | US500 | M15 | 10Y | 20 | +2.2 | +0.108 ±0.496 | 1.198 | 4.5 | n<100 |
| eu_close_selloff_continuation_f@v2 | +d1_uptrend | NAS100 | M15 | 5Y | 203 | +2.1 | +0.010 ±0.126 | 1.022 | 21.9 |  |
| eu_close_selloff_continuation_f@v2 | +d1_uptrend | NAS100 | M15 | 10Y | 367 | +28.2 | +0.077 ±0.101 | 1.161 | 21.9 |  |
| eu_close_selloff_continuation_f@v2 | +d1_uptrend | US500 | M15 | 5Y | 103 | -7.1 | -0.069 ±0.188 | 0.874 | 16.2 |  |
| eu_close_selloff_continuation_f@v2 | +d1_uptrend | US500 | M15 | 10Y | 222 | +4.7 | +0.021 ±0.136 | 1.039 | 22.1 |  |
| eu_close_selloff_continuation_f@v2 | -d1_uptrend | NAS100 | M15 | 5Y | 106 | +13.3 | +0.126 ±0.187 | 1.276 | 8.4 |  |
| eu_close_selloff_continuation_f@v2 | -d1_uptrend | NAS100 | M15 | 10Y | 138 | +13.1 | +0.095 ±0.163 | 1.205 | 10.0 |  |
| eu_close_selloff_continuation_f@v2 | -d1_uptrend | US500 | M15 | 5Y | 82 | +23.0 | +0.281 ±0.235 | 1.626 | 5.1 | n<100 |
| eu_close_selloff_continuation_f@v2 | -d1_uptrend | US500 | M15 | 10Y | 123 | +18.7 | +0.152 ±0.190 | 1.304 | 9.2 |  |
| eu_close_selloff_continuation_f@v2 | +d1_mom12_with | NAS100 | M15 | 5Y | 76 | +0.2 | +0.002 ±0.196 | 1.005 | 7.8 | n<100 |
| eu_close_selloff_continuation_f@v2 | +d1_mom12_with | NAS100 | M15 | 10Y | 88 | -1.4 | -0.016 ±0.189 | 0.967 | 8.2 | n<100 |
| eu_close_selloff_continuation_f@v2 | +d1_mom12_with | US500 | M15 | 5Y | 55 | +7.3 | +0.133 ±0.270 | 1.289 | 5.2 | n<100 |
| eu_close_selloff_continuation_f@v2 | +d1_mom12_with | US500 | M15 | 10Y | 78 | +8.6 | +0.110 ±0.229 | 1.226 | 5.6 | n<100 |
| eu_close_selloff_continuation_f@v2 | -d1_mom12_with | NAS100 | M15 | 5Y | 233 | +15.3 | +0.066 ±0.123 | 1.142 | 13.3 |  |
| eu_close_selloff_continuation_f@v2 | -d1_mom12_with | NAS100 | M15 | 10Y | 414 | +42.9 | +0.104 ±0.096 | 1.221 | 13.3 |  |
| eu_close_selloff_continuation_f@v2 | -d1_mom12_with | US500 | M15 | 5Y | 114 | +9.5 | +0.083 ±0.189 | 1.164 | 11.5 |  |
| eu_close_selloff_continuation_f@v2 | -d1_mom12_with | US500 | M15 | 10Y | 263 | +16.5 | +0.063 ±0.128 | 1.117 | 15.6 |  |
