# JOB auto-regime-eu_close_selloff_continuation_f-v6 | filter | eu_close_selloff_continuation_f@v6 | 2026-10-27 07:47 UTC | 36 runs in 341s
Q: Does eu_close_selloff_continuation_f@v6 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | 5Y | 258 | +25.5 | +0.099 ±0.114 | +1.21 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | base | 10Y | 438 | +67.9 | +0.155 ±0.090 | +2.42 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | +vol_calm | 5Y | 0 | +0.0 | - | - | n<100 |
| eu_close_selloff_continuation_f@v6 | +vol_calm | 10Y | 3 | +3.5 | +1.153 ±0.811 | +1.48 | n<100 |
| eu_close_selloff_continuation_f@v6 | -vol_calm | 5Y | 258 | +25.5 | +0.099 ±0.114 | +1.21 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -vol_calm | 10Y | 434 | +63.2 | +0.146 ±0.090 | +2.27 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | +vol_expanding | 5Y | 234 | +29.3 | +0.125 ±0.120 | +1.45 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | +vol_expanding | 10Y | 397 | +64.6 | +0.163 ±0.095 | +2.44 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -vol_expanding | 5Y | 25 | -4.8 | -0.192 ±0.334 | -0.77 | n<100 |
| eu_close_selloff_continuation_f@v6 | -vol_expanding | 10Y | 41 | +1.1 | +0.027 ±0.285 | +0.13 | n<100 |
| eu_close_selloff_continuation_f@v6 | +d1_uptrend | 5Y | 128 | -4.4 | -0.035 ±0.151 | -0.33 |  |
| eu_close_selloff_continuation_f@v6 | +d1_uptrend | 10Y | 273 | +29.2 | +0.107 ±0.112 | +1.36 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -d1_uptrend | 5Y | 126 | +31.9 | +0.253 ±0.172 | +1.97 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -d1_uptrend | 10Y | 153 | +35.9 | +0.235 ±0.156 | +2.08 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | +d1_mom12_with | 5Y | 117 | +8.0 | +0.068 ±0.156 | +0.60 |  |
| eu_close_selloff_continuation_f@v6 | +d1_mom12_with | 10Y | 193 | +13.2 | +0.068 ±0.124 | +0.77 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -d1_mom12_with | 5Y | 130 | +17.2 | +0.132 ±0.171 | +1.10 | screen ✓ |
| eu_close_selloff_continuation_f@v6 | -d1_mom12_with | 10Y | 230 | +50.2 | +0.218 ±0.132 | +2.33 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 5Y | 180 | +10.6 | +0.059 ±0.133 | 1.131 | 7.2 |  |
| eu_close_selloff_continuation_f@v6 | base | NAS100 | M15 | 10Y | 306 | +36.0 | +0.118 ±0.106 | 1.269 | 8.8 |  |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 5Y | 78 | +14.9 | +0.191 ±0.215 | 1.456 | 5.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | base | US500 | M15 | 10Y | 132 | +31.9 | +0.241 ±0.169 | 1.582 | 5.1 |  |
| eu_close_selloff_continuation_f@v6 | +vol_calm | NAS100 | M15 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | +vol_calm | NAS100 | M15 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | +vol_calm | US500 | M15 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | +vol_calm | US500 | M15 | 10Y | 3 | +3.5 | +1.153 ±0.811 | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -vol_calm | NAS100 | M15 | 5Y | 180 | +10.6 | +0.059 ±0.133 | 1.131 | 7.2 |  |
| eu_close_selloff_continuation_f@v6 | -vol_calm | NAS100 | M15 | 10Y | 305 | +34.8 | +0.114 ±0.106 | 1.26 | 8.8 |  |
| eu_close_selloff_continuation_f@v6 | -vol_calm | US500 | M15 | 5Y | 78 | +14.9 | +0.191 ±0.215 | 1.456 | 5.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | -vol_calm | US500 | M15 | 10Y | 129 | +28.4 | +0.220 ±0.172 | 1.519 | 5.1 |  |
| eu_close_selloff_continuation_f@v6 | +vol_expanding | NAS100 | M15 | 5Y | 163 | +14.2 | +0.087 ±0.141 | 1.196 | 6.8 |  |
| eu_close_selloff_continuation_f@v6 | +vol_expanding | NAS100 | M15 | 10Y | 280 | +36.7 | +0.131 ±0.112 | 1.299 | 11.0 |  |
| eu_close_selloff_continuation_f@v6 | +vol_expanding | US500 | M15 | 5Y | 71 | +15.2 | +0.213 ±0.227 | 1.519 | 5.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | +vol_expanding | US500 | M15 | 10Y | 117 | +27.9 | +0.238 ±0.179 | 1.578 | 5.1 |  |
| eu_close_selloff_continuation_f@v6 | -vol_expanding | NAS100 | M15 | 5Y | 17 | -3.5 | -0.209 ±0.395 | 0.603 | 5.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -vol_expanding | NAS100 | M15 | 10Y | 25 | -1.9 | -0.075 ±0.330 | 0.836 | 5.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -vol_expanding | US500 | M15 | 5Y | 8 | -1.3 | -0.158 ±0.660 | 0.719 | 3.6 | n<100 |
| eu_close_selloff_continuation_f@v6 | -vol_expanding | US500 | M15 | 10Y | 16 | +3.0 | +0.185 ±0.526 | 1.393 | 4.6 | n<100 |
| eu_close_selloff_continuation_f@v6 | +d1_uptrend | NAS100 | M15 | 5Y | 103 | -7.0 | -0.068 ±0.165 | 0.857 | 11.3 |  |
| eu_close_selloff_continuation_f@v6 | +d1_uptrend | NAS100 | M15 | 10Y | 206 | +14.6 | +0.071 ±0.127 | 1.159 | 12.5 |  |
| eu_close_selloff_continuation_f@v6 | +d1_uptrend | US500 | M15 | 5Y | 25 | +2.6 | +0.104 ±0.374 | 1.233 | 4.3 | n<100 |
| eu_close_selloff_continuation_f@v6 | +d1_uptrend | US500 | M15 | 10Y | 67 | +14.6 | +0.217 ±0.236 | 1.52 | 6.4 | n<100 |
| eu_close_selloff_continuation_f@v6 | -d1_uptrend | NAS100 | M15 | 5Y | 77 | +17.7 | +0.229 ±0.218 | 1.558 | 4.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -d1_uptrend | NAS100 | M15 | 10Y | 88 | +18.5 | +0.210 ±0.203 | 1.501 | 4.0 | n<100 |
| eu_close_selloff_continuation_f@v6 | -d1_uptrend | US500 | M15 | 5Y | 49 | +14.2 | +0.291 ±0.282 | 1.728 | 3.4 | n<100 |
| eu_close_selloff_continuation_f@v6 | -d1_uptrend | US500 | M15 | 10Y | 65 | +17.5 | +0.269 ±0.245 | 1.652 | 3.4 | n<100 |
| eu_close_selloff_continuation_f@v6 | +d1_mom12_with | NAS100 | M15 | 5Y | 82 | +3.0 | +0.036 ±0.182 | 1.088 | 8.8 | n<100 |
| eu_close_selloff_continuation_f@v6 | +d1_mom12_with | NAS100 | M15 | 10Y | 134 | +5.2 | +0.039 ±0.146 | 1.091 | 8.8 |  |
| eu_close_selloff_continuation_f@v6 | +d1_mom12_with | US500 | M15 | 5Y | 35 | +5.0 | +0.143 ±0.304 | 1.361 | 3.1 | n<100 |
| eu_close_selloff_continuation_f@v6 | +d1_mom12_with | US500 | M15 | 10Y | 59 | +8.0 | +0.135 ±0.236 | 1.323 | 3.9 | n<100 |
| eu_close_selloff_continuation_f@v6 | -d1_mom12_with | NAS100 | M15 | 5Y | 98 | +7.6 | +0.078 ±0.193 | 1.161 | 9.8 | n<100 |
| eu_close_selloff_continuation_f@v6 | -d1_mom12_with | NAS100 | M15 | 10Y | 159 | +26.0 | +0.163 ±0.156 | 1.361 | 9.8 |  |
| eu_close_selloff_continuation_f@v6 | -d1_mom12_with | US500 | M15 | 5Y | 32 | +9.5 | +0.298 ±0.365 | 1.691 | 2.6 | n<100 |
| eu_close_selloff_continuation_f@v6 | -d1_mom12_with | US500 | M15 | 10Y | 71 | +24.2 | +0.341 ±0.244 | 1.834 | 3.7 | n<100 |
