# JOB auto-regime-ger40_four_ema_long-v2 | filter | ger40_four_ema_long@v2 | 2026-10-15 12:42 UTC | 28 runs in 607s
Q: Does ger40_four_ema_long@v2 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base | 5Y | 1734 | +28.4 | +0.016 ±0.010 | screen ✓ |
| ger40_four_ema_long@v2 | base | 10Y | 2910 | +24.3 | +0.008 ±0.007 | screen ✓ |
| ger40_four_ema_long@v2 | +vol_calm | 5Y | 839 | +6.5 | +0.008 ±0.012 | screen ✓ |
| ger40_four_ema_long@v2 | +vol_calm | 10Y | 1230 | +8.1 | +0.007 ±0.009 | screen ✓ |
| ger40_four_ema_long@v2 | -vol_calm | 5Y | 1663 | +28.7 | +0.017 ±0.010 | screen ✓ |
| ger40_four_ema_long@v2 | -vol_calm | 10Y | 2802 | +25.1 | +0.009 ±0.007 | screen ✓ |
| ger40_four_ema_long@v2 | +vol_expanding | 5Y | 1406 | +19.0 | +0.014 ±0.011 | screen ✓ |
| ger40_four_ema_long@v2 | +vol_expanding | 10Y | 2345 | +19.9 | +0.008 ±0.007 | screen ✓ |
| ger40_four_ema_long@v2 | -vol_expanding | 5Y | 1384 | +23.8 | +0.017 ±0.010 | screen ✓ |
| ger40_four_ema_long@v2 | -vol_expanding | 10Y | 2207 | +18.7 | +0.008 ±0.008 | screen ✓ |
| ger40_four_ema_long@v2 | +d1_uptrend | 5Y | 1284 | +25.5 | +0.020 ±0.011 | screen ✓ |
| ger40_four_ema_long@v2 | +d1_uptrend | 10Y | 1902 | +25.0 | +0.013 ±0.008 | screen ✓ |
| ger40_four_ema_long@v2 | -d1_uptrend | 5Y | 467 | +2.9 | +0.006 ±0.022 |  |
| ger40_four_ema_long@v2 | -d1_uptrend | 10Y | 880 | -1.0 | -0.001 ±0.015 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base | GER40 | M1 | 5Y | 722 | +10.2 | +0.014 ±0.016 | 1.145 | 4.4 |  |
| ger40_four_ema_long@v2 | base | GER40 | M1 | 10Y | 1046 | +11.1 | +0.011 ±0.013 | 1.114 | 4.4 |  |
| ger40_four_ema_long@v2 | base | GER40 | M5 | 5Y | 1012 | +18.2 | +0.018 ±0.012 | 1.234 | 5.1 |  |
| ger40_four_ema_long@v2 | base | GER40 | M5 | 10Y | 1864 | +13.3 | +0.007 ±0.008 | 1.099 | 9.9 |  |
| ger40_four_ema_long@v2 | +vol_calm | GER40 | M1 | 5Y | 249 | +4.5 | +0.018 ±0.031 | 1.178 | 4.9 |  |
| ger40_four_ema_long@v2 | +vol_calm | GER40 | M1 | 10Y | 323 | +4.2 | +0.013 ±0.027 | 1.126 | 5.3 |  |
| ger40_four_ema_long@v2 | +vol_calm | GER40 | M5 | 5Y | 590 | +1.9 | +0.003 ±0.010 | 1.066 | 4.1 |  |
| ger40_four_ema_long@v2 | +vol_calm | GER40 | M5 | 10Y | 907 | +3.9 | +0.004 ±0.009 | 1.084 | 4.1 |  |
| ger40_four_ema_long@v2 | -vol_calm | GER40 | M1 | 5Y | 715 | +8.8 | +0.012 ±0.016 | 1.128 | 5.1 |  |
| ger40_four_ema_long@v2 | -vol_calm | GER40 | M1 | 10Y | 1037 | +9.7 | +0.009 ±0.013 | 1.102 | 5.1 |  |
| ger40_four_ema_long@v2 | -vol_calm | GER40 | M5 | 5Y | 948 | +19.8 | +0.021 ±0.012 | 1.274 | 3.1 |  |
| ger40_four_ema_long@v2 | -vol_calm | GER40 | M5 | 10Y | 1765 | +15.4 | +0.009 ±0.008 | 1.123 | 7.9 |  |
| ger40_four_ema_long@v2 | +vol_expanding | GER40 | M1 | 5Y | 648 | +7.0 | +0.011 ±0.017 | 1.112 | 6.0 |  |
| ger40_four_ema_long@v2 | +vol_expanding | GER40 | M1 | 10Y | 941 | +9.8 | +0.010 ±0.013 | 1.116 | 6.0 |  |
| ger40_four_ema_long@v2 | +vol_expanding | GER40 | M5 | 5Y | 758 | +12.1 | +0.016 ±0.013 | 1.206 | 5.5 |  |
| ger40_four_ema_long@v2 | +vol_expanding | GER40 | M5 | 10Y | 1404 | +10.1 | +0.007 ±0.009 | 1.105 | 7.4 |  |
| ger40_four_ema_long@v2 | -vol_expanding | GER40 | M1 | 5Y | 479 | +13.5 | +0.028 ±0.021 | 1.305 | 3.5 |  |
| ger40_four_ema_long@v2 | -vol_expanding | GER40 | M1 | 10Y | 667 | +11.0 | +0.017 ±0.017 | 1.177 | 5.6 |  |
| ger40_four_ema_long@v2 | -vol_expanding | GER40 | M5 | 5Y | 905 | +10.3 | +0.011 ±0.012 | 1.157 | 3.9 |  |
| ger40_four_ema_long@v2 | -vol_expanding | GER40 | M5 | 10Y | 1540 | +7.6 | +0.005 ±0.008 | 1.072 | 9.6 |  |
| ger40_four_ema_long@v2 | +d1_uptrend | GER40 | M1 | 5Y | 490 | +8.5 | +0.017 ±0.019 | 1.192 | 2.5 |  |
| ger40_four_ema_long@v2 | +d1_uptrend | GER40 | M1 | 10Y | 640 | +11.3 | +0.018 ±0.016 | 1.207 | 2.5 |  |
| ger40_four_ema_long@v2 | +d1_uptrend | GER40 | M5 | 5Y | 794 | +17.0 | +0.021 ±0.012 | 1.31 | 2.8 |  |
| ger40_four_ema_long@v2 | +d1_uptrend | GER40 | M5 | 10Y | 1262 | +13.7 | +0.011 ±0.009 | 1.162 | 6.6 |  |
| ger40_four_ema_long@v2 | -d1_uptrend | GER40 | M1 | 5Y | 239 | +2.0 | +0.009 ±0.032 | 1.075 | 3.8 |  |
| ger40_four_ema_long@v2 | -d1_uptrend | GER40 | M1 | 10Y | 390 | -0.7 | -0.002 ±0.024 | 0.984 | 4.6 |  |
| ger40_four_ema_long@v2 | -d1_uptrend | GER40 | M5 | 5Y | 228 | +0.9 | +0.004 ±0.030 | 1.036 | 4.6 |  |
| ger40_four_ema_long@v2 | -d1_uptrend | GER40 | M5 | 10Y | 490 | -0.3 | -0.001 ±0.018 | 0.993 | 5.5 |  |
