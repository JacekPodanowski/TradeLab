# JOB ger40-four-ema-stop-sweep | sweep | ger40_four_ema_long@v2 | 2026-10-13 12:41 UTC | 16 runs in 290s
Q: Does ger40_four_ema_long@v2 earn more per trade with a 150, 200, 250 or 350-point stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base (sl_points=350) | 5Y | 1734 | +28.4 | +0.016 ±0.010 | screen ✓ |
| ger40_four_ema_long@v2 | base (sl_points=350) | 10Y | 2910 | +24.3 | +0.008 ±0.007 | screen ✓ |
| ger40_four_ema_long@v2 | sl_points=150 | 5Y | 1734 | +38.0 | +0.022 ±0.021 | screen ✓ |
| ger40_four_ema_long@v2 | sl_points=150 | 10Y | 2910 | +24.9 | +0.009 ±0.015 | screen ✓ |
| ger40_four_ema_long@v2 | sl_points=200 | 5Y | 1734 | +40.5 | +0.023 ±0.016 | screen ✓ |
| ger40_four_ema_long@v2 | sl_points=200 | 10Y | 2910 | +31.0 | +0.011 ±0.012 | screen ✓ |
| ger40_four_ema_long@v2 | sl_points=250 | 5Y | 1734 | +34.5 | +0.020 ±0.013 | screen ✓ |
| ger40_four_ema_long@v2 | sl_points=250 | 10Y | 2910 | +27.1 | +0.009 ±0.009 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base (sl_points=350) | GER40 | M1 | 5Y | 722 | +10.2 | +0.014 ±0.016 | 1.145 | 4.4 |  |
| ger40_four_ema_long@v2 | base (sl_points=350) | GER40 | M1 | 10Y | 1046 | +11.1 | +0.011 ±0.013 | 1.114 | 4.4 |  |
| ger40_four_ema_long@v2 | base (sl_points=350) | GER40 | M5 | 5Y | 1012 | +18.2 | +0.018 ±0.012 | 1.234 | 5.1 |  |
| ger40_four_ema_long@v2 | base (sl_points=350) | GER40 | M5 | 10Y | 1864 | +13.3 | +0.007 ±0.008 | 1.099 | 9.9 |  |
| ger40_four_ema_long@v2 | sl_points=150 | GER40 | M1 | 5Y | 722 | +10.4 | +0.014 ±0.035 | 1.061 | 8.6 |  |
| ger40_four_ema_long@v2 | sl_points=150 | GER40 | M1 | 10Y | 1046 | +11.6 | +0.011 ±0.028 | 1.05 | 8.6 |  |
| ger40_four_ema_long@v2 | sl_points=150 | GER40 | M5 | 5Y | 1012 | +27.6 | +0.027 ±0.026 | 1.146 | 11.1 |  |
| ger40_four_ema_long@v2 | sl_points=150 | GER40 | M5 | 10Y | 1864 | +13.4 | +0.007 ±0.017 | 1.042 | 24.7 |  |
| ger40_four_ema_long@v2 | sl_points=200 | GER40 | M1 | 5Y | 722 | +16.1 | +0.022 ±0.027 | 1.131 | 6.7 |  |
| ger40_four_ema_long@v2 | sl_points=200 | GER40 | M1 | 10Y | 1046 | +18.8 | +0.018 ±0.021 | 1.112 | 6.7 |  |
| ger40_four_ema_long@v2 | sl_points=200 | GER40 | M5 | 5Y | 1012 | +24.3 | +0.024 ±0.020 | 1.173 | 8.6 |  |
| ger40_four_ema_long@v2 | sl_points=200 | GER40 | M5 | 10Y | 1864 | +12.1 | +0.007 ±0.013 | 1.05 | 20.4 |  |
| ger40_four_ema_long@v2 | sl_points=250 | GER40 | M1 | 5Y | 722 | +12.9 | +0.018 ±0.022 | 1.13 | 5.8 |  |
| ger40_four_ema_long@v2 | sl_points=250 | GER40 | M1 | 10Y | 1046 | +14.5 | +0.014 ±0.018 | 1.107 | 5.8 |  |
| ger40_four_ema_long@v2 | sl_points=250 | GER40 | M5 | 5Y | 1012 | +21.7 | +0.021 ±0.016 | 1.194 | 6.8 |  |
| ger40_four_ema_long@v2 | sl_points=250 | GER40 | M5 | 10Y | 1864 | +12.6 | +0.007 ±0.011 | 1.066 | 15.5 |  |
