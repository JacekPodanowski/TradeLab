# JOB auto-regime-eu_close_selloff_continuation_f-v5 | filter | eu_close_selloff_continuation_f@v5 | 2026-10-26 19:54 UTC | 36 runs in 322s
Q: Does eu_close_selloff_continuation_f@v5 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 | base | 5Y | 140 | +31.0 | +0.221 ±0.166 | +1.82 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | base | 10Y | 237 | +59.3 | +0.250 ±0.131 | +2.66 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | +vol_calm | 5Y | 0 | +0.0 | - | - | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_calm | 10Y | 0 | +0.0 | - | - | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_calm | 5Y | 140 | +31.0 | +0.221 ±0.166 | +1.82 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | -vol_calm | 10Y | 237 | +59.3 | +0.250 ±0.131 | +2.66 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | +vol_expanding | 5Y | 135 | +28.9 | +0.214 ±0.168 | +1.76 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | +vol_expanding | 10Y | 230 | +56.3 | +0.245 ±0.132 | +2.61 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | -vol_expanding | 5Y | 6 | +1.0 | +0.175 ±0.973 | +0.24 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_expanding | 10Y | 8 | +2.0 | +0.253 ±0.856 | +0.41 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_uptrend | 5Y | 69 | +5.4 | +0.079 ±0.231 | +0.49 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_uptrend | 10Y | 148 | +36.3 | +0.245 ±0.166 | +2.09 | screen ✓ |
| eu_close_selloff_continuation_f@v5 | -d1_uptrend | 5Y | 68 | +26.2 | +0.385 ±0.244 | +2.05 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v5 | -d1_uptrend | 10Y | 83 | +24.4 | +0.294 ±0.221 | +1.81 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v5 | +d1_mom12_with | 5Y | 47 | +10.4 | +0.221 ±0.274 | +1.05 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v5 | +d1_mom12_with | 10Y | 50 | +9.0 | +0.181 ±0.264 | +0.90 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v5 | -d1_mom12_with | 5Y | 87 | +21.4 | +0.245 ±0.217 | +1.62 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v5 | -d1_mom12_with | 10Y | 179 | +50.8 | +0.284 ±0.153 | +2.58 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v5 | base | NAS100 | M15 | 5Y | 95 | +20.1 | +0.211 ±0.196 | 1.505 | 4.6 | n<100 |
| eu_close_selloff_continuation_f@v5 | base | NAS100 | M15 | 10Y | 159 | +38.0 | +0.239 ±0.157 | 1.563 | 5.2 |  |
| eu_close_selloff_continuation_f@v5 | base | US500 | M15 | 5Y | 45 | +10.9 | +0.242 ±0.310 | 1.545 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | base | US500 | M15 | 10Y | 78 | +21.4 | +0.274 ±0.236 | 1.622 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_calm | NAS100 | M15 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_calm | NAS100 | M15 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_calm | US500 | M15 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_calm | US500 | M15 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_calm | NAS100 | M15 | 5Y | 95 | +20.1 | +0.211 ±0.196 | 1.505 | 4.6 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_calm | NAS100 | M15 | 10Y | 159 | +38.0 | +0.239 ±0.157 | 1.563 | 5.2 |  |
| eu_close_selloff_continuation_f@v5 | -vol_calm | US500 | M15 | 5Y | 45 | +10.9 | +0.242 ±0.310 | 1.545 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_calm | US500 | M15 | 10Y | 78 | +21.4 | +0.274 ±0.236 | 1.622 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_expanding | NAS100 | M15 | 5Y | 92 | +19.6 | +0.213 ±0.198 | 1.514 | 4.6 | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_expanding | NAS100 | M15 | 10Y | 156 | +37.5 | +0.241 ±0.159 | 1.57 | 5.2 |  |
| eu_close_selloff_continuation_f@v5 | +vol_expanding | US500 | M15 | 5Y | 43 | +9.3 | +0.216 ±0.315 | 1.475 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | +vol_expanding | US500 | M15 | 10Y | 74 | +18.8 | +0.254 ±0.241 | 1.571 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_expanding | NAS100 | M15 | 5Y | 3 | +0.5 | +0.152 ±1.536 | 1.296 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_expanding | NAS100 | M15 | 10Y | 3 | +0.5 | +0.152 ±1.536 | 1.296 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_expanding | US500 | M15 | 5Y | 3 | +0.6 | +0.198 ±1.540 | 1.41 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -vol_expanding | US500 | M15 | 10Y | 5 | +1.6 | +0.313 ±1.155 | 1.637 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_uptrend | NAS100 | M15 | 5Y | 55 | +3.2 | +0.058 ±0.252 | 1.121 | 5.7 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_uptrend | NAS100 | M15 | 10Y | 108 | +21.3 | +0.197 ±0.192 | 1.445 | 7.8 |  |
| eu_close_selloff_continuation_f@v5 | +d1_uptrend | US500 | M15 | 5Y | 14 | +2.3 | +0.161 ±0.578 | 1.317 | 3.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_uptrend | US500 | M15 | 10Y | 40 | +15.0 | +0.376 ±0.333 | 1.927 | 4.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -d1_uptrend | NAS100 | M15 | 5Y | 40 | +16.9 | +0.422 ±0.306 | 2.267 | 3.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -d1_uptrend | NAS100 | M15 | 10Y | 45 | +18.1 | +0.402 ±0.291 | 2.163 | 3.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -d1_uptrend | US500 | M15 | 5Y | 28 | +9.3 | +0.333 ±0.407 | 1.78 | 3.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -d1_uptrend | US500 | M15 | 10Y | 38 | +6.3 | +0.166 ±0.338 | 1.349 | 5.4 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_mom12_with | NAS100 | M15 | 5Y | 25 | +7.9 | +0.317 ±0.353 | 2.022 | 3.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_mom12_with | NAS100 | M15 | 10Y | 25 | +7.9 | +0.317 ±0.353 | 2.022 | 3.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_mom12_with | US500 | M15 | 5Y | 22 | +2.5 | +0.112 ±0.432 | 1.233 | 3.1 | n<100 |
| eu_close_selloff_continuation_f@v5 | +d1_mom12_with | US500 | M15 | 10Y | 25 | +1.1 | +0.044 ±0.395 | 1.087 | 3.4 | n<100 |
| eu_close_selloff_continuation_f@v5 | -d1_mom12_with | NAS100 | M15 | 5Y | 70 | +12.1 | +0.173 ±0.236 | 1.38 | 3.5 | n<100 |
| eu_close_selloff_continuation_f@v5 | -d1_mom12_with | NAS100 | M15 | 10Y | 127 | +29.5 | +0.232 ±0.179 | 1.531 | 5.2 |  |
| eu_close_selloff_continuation_f@v5 | -d1_mom12_with | US500 | M15 | 5Y | 17 | +9.2 | +0.543 ±0.541 | 2.417 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v5 | -d1_mom12_with | US500 | M15 | 10Y | 52 | +21.3 | +0.410 ±0.295 | 2.027 | 3.7 | n<100 |
