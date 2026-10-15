# JOB auto-regime-ger40_late_lunch_long-v1 | filter | ger40_late_lunch_long@v1 | 2026-10-15 12:46 UTC | 14 runs in 103s
Q: Does ger40_late_lunch_long@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 | base | 5Y | 425 | +25.3 | +0.059 ±0.077 | screen ✓ |
| ger40_late_lunch_long@v1 | base | 10Y | 808 | +29.0 | +0.036 ±0.056 | screen ✓ |
| ger40_late_lunch_long@v1 | +vol_calm | 5Y | 81 | +13.0 | +0.160 ±0.203 | n<100 screen ✓ |
| ger40_late_lunch_long@v1 | +vol_calm | 10Y | 139 | +23.3 | +0.168 ±0.156 | screen ✓ |
| ger40_late_lunch_long@v1 | -vol_calm | 5Y | 344 | +12.3 | +0.036 ±0.083 |  |
| ger40_late_lunch_long@v1 | -vol_calm | 10Y | 668 | +6.6 | +0.010 ±0.059 |  |
| ger40_late_lunch_long@v1 | +vol_expanding | 5Y | 128 | +3.3 | +0.026 ±0.135 |  |
| ger40_late_lunch_long@v1 | +vol_expanding | 10Y | 270 | +2.6 | +0.009 ±0.089 |  |
| ger40_late_lunch_long@v1 | -vol_expanding | 5Y | 297 | +21.9 | +0.074 ±0.094 | screen ✓ |
| ger40_late_lunch_long@v1 | -vol_expanding | 10Y | 537 | +27.4 | +0.051 ±0.071 | screen ✓ |
| ger40_late_lunch_long@v1 | +d1_uptrend | 5Y | 331 | +6.2 | +0.019 ±0.088 |  |
| ger40_late_lunch_long@v1 | +d1_uptrend | 10Y | 552 | +15.5 | +0.028 ±0.067 |  |
| ger40_late_lunch_long@v1 | -d1_uptrend | 5Y | 94 | +19.0 | +0.202 ±0.163 | n<100 screen ✓ |
| ger40_late_lunch_long@v1 | -d1_uptrend | 10Y | 199 | +9.7 | +0.049 ±0.114 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 | base | GER40 | M30 | 5Y | 425 | +25.3 | +0.059 ±0.077 | 1.156 | 12.7 |  |
| ger40_late_lunch_long@v1 | base | GER40 | M30 | 10Y | 808 | +29.0 | +0.036 ±0.056 | 1.093 | 20.2 |  |
| ger40_late_lunch_long@v1 | +vol_calm | GER40 | M30 | 5Y | 81 | +13.0 | +0.160 ±0.203 | 1.405 | 4.3 | n<100 |
| ger40_late_lunch_long@v1 | +vol_calm | GER40 | M30 | 10Y | 139 | +23.3 | +0.168 ±0.156 | 1.431 | 5.0 |  |
| ger40_late_lunch_long@v1 | -vol_calm | GER40 | M30 | 5Y | 344 | +12.3 | +0.036 ±0.083 | 1.095 | 11.3 |  |
| ger40_late_lunch_long@v1 | -vol_calm | GER40 | M30 | 10Y | 668 | +6.6 | +0.010 ±0.059 | 1.026 | 23.7 |  |
| ger40_late_lunch_long@v1 | +vol_expanding | GER40 | M30 | 5Y | 128 | +3.3 | +0.026 ±0.135 | 1.067 | 10.9 |  |
| ger40_late_lunch_long@v1 | +vol_expanding | GER40 | M30 | 10Y | 270 | +2.6 | +0.009 ±0.089 | 1.025 | 11.9 |  |
| ger40_late_lunch_long@v1 | -vol_expanding | GER40 | M30 | 5Y | 297 | +21.9 | +0.074 ±0.094 | 1.194 | 12.0 |  |
| ger40_late_lunch_long@v1 | -vol_expanding | GER40 | M30 | 10Y | 537 | +27.4 | +0.051 ±0.071 | 1.13 | 14.6 |  |
| ger40_late_lunch_long@v1 | +d1_uptrend | GER40 | M30 | 5Y | 331 | +6.2 | +0.019 ±0.088 | 1.047 | 12.4 |  |
| ger40_late_lunch_long@v1 | +d1_uptrend | GER40 | M30 | 10Y | 552 | +15.5 | +0.028 ±0.067 | 1.073 | 12.4 |  |
| ger40_late_lunch_long@v1 | -d1_uptrend | GER40 | M30 | 5Y | 94 | +19.0 | +0.202 ±0.163 | 1.634 | 4.5 | n<100 |
| ger40_late_lunch_long@v1 | -d1_uptrend | GER40 | M30 | 10Y | 199 | +9.7 | +0.049 ±0.114 | 1.123 | 20.0 |  |
