# JOB auto-regime-eu_close_selloff_continuation_f-v4 | filter | eu_close_selloff_continuation_f@v4 | 2026-10-26 07:55 UTC | 36 runs in 447s
Q: Does eu_close_selloff_continuation_f@v4 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 | base | 5Y | 329 | +20.2 | +0.062 ±0.101 | +0.85 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | base | 10Y | 575 | +82.5 | +0.143 ±0.079 | +2.51 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | +vol_calm | 5Y | 1 | -1.0 | -1.008 | -1.00 | n<100 |
| eu_close_selloff_continuation_f@v4 | +vol_calm | 10Y | 6 | +0.4 | +0.072 | +0.18 | n<100 |
| eu_close_selloff_continuation_f@v4 | -vol_calm | 5Y | 328 | +21.2 | +0.065 ±0.101 | +0.89 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | -vol_calm | 10Y | 568 | +80.9 | +0.142 ±0.079 | +2.48 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | +vol_expanding | 5Y | 302 | +23.0 | +0.076 ±0.106 | +1.00 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | +vol_expanding | 10Y | 518 | +70.8 | +0.137 ±0.083 | +2.30 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | -vol_expanding | 5Y | 28 | -3.8 | -0.136 ±0.328 | -0.57 | n<100 |
| eu_close_selloff_continuation_f@v4 | -vol_expanding | 10Y | 58 | +8.5 | +0.146 ±0.253 | +0.80 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v4 | +d1_uptrend | 5Y | 155 | -7.3 | -0.047 ±0.137 | -0.50 |  |
| eu_close_selloff_continuation_f@v4 | +d1_uptrend | 10Y | 336 | +39.6 | +0.118 ±0.102 | +1.62 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | -d1_uptrend | 5Y | 169 | +28.9 | +0.171 ±0.149 | +1.55 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | -d1_uptrend | 10Y | 224 | +41.8 | +0.186 ±0.129 | +1.98 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | +d1_mom12_with | 5Y | 141 | +3.6 | +0.025 ±0.141 | +0.25 |  |
| eu_close_selloff_continuation_f@v4 | +d1_mom12_with | 10Y | 252 | +12.6 | +0.050 ±0.112 | +0.61 |  |
| eu_close_selloff_continuation_f@v4 | -d1_mom12_with | 5Y | 175 | +16.7 | +0.095 ±0.147 | +0.93 | screen ✓ |
| eu_close_selloff_continuation_f@v4 | -d1_mom12_with | 10Y | 305 | +67.0 | +0.220 ±0.114 | +2.67 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v4 | base | NAS100 | M15 | 5Y | 235 | +9.3 | +0.039 ±0.117 | 1.086 | 9.9 |  |
| eu_close_selloff_continuation_f@v4 | base | NAS100 | M15 | 10Y | 400 | +47.1 | +0.118 ±0.094 | 1.265 | 9.9 |  |
| eu_close_selloff_continuation_f@v4 | base | US500 | M15 | 5Y | 94 | +11.0 | +0.117 ±0.196 | 1.259 | 7.7 | n<100 |
| eu_close_selloff_continuation_f@v4 | base | US500 | M15 | 10Y | 175 | +35.4 | +0.202 ±0.147 | 1.47 | 7.7 |  |
| eu_close_selloff_continuation_f@v4 | +vol_calm | NAS100 | M15 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | +vol_calm | NAS100 | M15 | 10Y | 1 | -1.0 | -1.004 | 0.0 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | +vol_calm | US500 | M15 | 5Y | 1 | -1.0 | -1.008 | 0.0 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | +vol_calm | US500 | M15 | 10Y | 5 | +1.4 | +0.287 ±0.979 | 1.709 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | -vol_calm | NAS100 | M15 | 5Y | 235 | +9.3 | +0.039 ±0.117 | 1.086 | 9.9 |  |
| eu_close_selloff_continuation_f@v4 | -vol_calm | NAS100 | M15 | 10Y | 398 | +47.0 | +0.118 ±0.094 | 1.266 | 9.9 |  |
| eu_close_selloff_continuation_f@v4 | -vol_calm | US500 | M15 | 5Y | 93 | +12.0 | +0.129 ±0.197 | 1.29 | 7.7 | n<100 |
| eu_close_selloff_continuation_f@v4 | -vol_calm | US500 | M15 | 10Y | 170 | +33.9 | +0.200 ±0.149 | 1.464 | 7.7 |  |
| eu_close_selloff_continuation_f@v4 | +vol_expanding | NAS100 | M15 | 5Y | 217 | +12.8 | +0.059 ±0.123 | 1.129 | 10.8 |  |
| eu_close_selloff_continuation_f@v4 | +vol_expanding | NAS100 | M15 | 10Y | 366 | +41.5 | +0.113 ±0.098 | 1.253 | 14.5 |  |
| eu_close_selloff_continuation_f@v4 | +vol_expanding | US500 | M15 | 5Y | 85 | +10.2 | +0.120 ±0.205 | 1.271 | 7.7 | n<100 |
| eu_close_selloff_continuation_f@v4 | +vol_expanding | US500 | M15 | 10Y | 152 | +29.3 | +0.193 ±0.156 | 1.449 | 7.7 |  |
| eu_close_selloff_continuation_f@v4 | -vol_expanding | NAS100 | M15 | 5Y | 18 | -3.5 | -0.196 ±0.373 | 0.604 | 5.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | -vol_expanding | NAS100 | M15 | 10Y | 34 | +3.4 | +0.100 ±0.318 | 1.236 | 5.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | -vol_expanding | US500 | M15 | 5Y | 10 | -0.3 | -0.028 ±0.653 | 0.949 | 3.6 | n<100 |
| eu_close_selloff_continuation_f@v4 | -vol_expanding | US500 | M15 | 10Y | 24 | +5.0 | +0.210 ±0.421 | 1.463 | 4.6 | n<100 |
| eu_close_selloff_continuation_f@v4 | +d1_uptrend | NAS100 | M15 | 5Y | 125 | -5.6 | -0.045 ±0.151 | 0.904 | 12.7 |  |
| eu_close_selloff_continuation_f@v4 | +d1_uptrend | NAS100 | M15 | 10Y | 251 | +26.2 | +0.105 ±0.117 | 1.238 | 12.7 |  |
| eu_close_selloff_continuation_f@v4 | +d1_uptrend | US500 | M15 | 5Y | 30 | -1.8 | -0.059 ±0.332 | 0.887 | 5.3 | n<100 |
| eu_close_selloff_continuation_f@v4 | +d1_uptrend | US500 | M15 | 10Y | 85 | +13.4 | +0.157 ±0.211 | 1.35 | 7.1 | n<100 |
| eu_close_selloff_continuation_f@v4 | -d1_uptrend | NAS100 | M15 | 5Y | 110 | +14.8 | +0.135 ±0.182 | 1.298 | 6.0 |  |
| eu_close_selloff_continuation_f@v4 | -d1_uptrend | NAS100 | M15 | 10Y | 135 | +19.3 | +0.143 ±0.165 | 1.316 | 6.0 |  |
| eu_close_selloff_continuation_f@v4 | -d1_uptrend | US500 | M15 | 5Y | 59 | +14.1 | +0.238 ±0.259 | 1.559 | 4.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | -d1_uptrend | US500 | M15 | 10Y | 89 | +22.5 | +0.252 ±0.207 | 1.613 | 4.0 | n<100 |
| eu_close_selloff_continuation_f@v4 | +d1_mom12_with | NAS100 | M15 | 5Y | 103 | -0.6 | -0.006 ±0.162 | 0.987 | 10.8 |  |
| eu_close_selloff_continuation_f@v4 | +d1_mom12_with | NAS100 | M15 | 10Y | 174 | +5.7 | +0.033 ±0.133 | 1.073 | 10.8 |  |
| eu_close_selloff_continuation_f@v4 | +d1_mom12_with | US500 | M15 | 5Y | 38 | +4.2 | +0.110 ±0.289 | 1.275 | 3.1 | n<100 |
| eu_close_selloff_continuation_f@v4 | +d1_mom12_with | US500 | M15 | 10Y | 78 | +6.9 | +0.088 ±0.208 | 1.201 | 4.9 | n<100 |
| eu_close_selloff_continuation_f@v4 | -d1_mom12_with | NAS100 | M15 | 5Y | 132 | +9.9 | +0.075 ±0.167 | 1.156 | 9.7 |  |
| eu_close_selloff_continuation_f@v4 | -d1_mom12_with | NAS100 | M15 | 10Y | 211 | +37.9 | +0.180 ±0.135 | 1.405 | 9.7 |  |
| eu_close_selloff_continuation_f@v4 | -d1_mom12_with | US500 | M15 | 5Y | 43 | +6.8 | +0.159 ±0.315 | 1.318 | 5.9 | n<100 |
| eu_close_selloff_continuation_f@v4 | -d1_mom12_with | US500 | M15 | 10Y | 94 | +29.1 | +0.310 ±0.209 | 1.738 | 5.9 | n<100 |
