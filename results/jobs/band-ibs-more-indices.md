# JOB band-ibs-more-indices | backtest | band_ibs_daily_reversion@v1 | 2026-10-22 07:21 UTC | 9 runs in 23s
Q: Does band_ibs_daily_reversion@v1 (buy after a daily close under the lower band with IBS under 0.3) earn on GER40, UK100, JP225 H4?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | 3Y | 124 | +0.6 | +0.005 ±0.052 |  |
| band_ibs_daily_reversion@v1 | base | 5Y | 214 | +3.8 | +0.018 ±0.039 |  |
| band_ibs_daily_reversion@v1 | base | 10Y | 395 | -1.6 | -0.004 ±0.030 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | GER40 | H4 | 3Y | 43 | +0.7 | +0.015 ±0.088 | 1.144 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | base | GER40 | H4 | 5Y | 74 | +3.1 | +0.041 ±0.061 | 1.48 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | base | GER40 | H4 | 10Y | 133 | +1.6 | +0.012 ±0.050 | 1.102 | 4.1 |  |
| band_ibs_daily_reversion@v1 | base | UK100 | H4 | 3Y | 35 | -0.1 | -0.004 ±0.085 | 0.963 | 1.7 | n<100 |
| band_ibs_daily_reversion@v1 | base | UK100 | H4 | 5Y | 59 | +1.8 | +0.031 ±0.070 | 1.334 | 2.3 | n<100 |
| band_ibs_daily_reversion@v1 | base | UK100 | H4 | 10Y | 124 | +0.1 | +0.001 ±0.053 | 1.009 | 3.0 |  |
| band_ibs_daily_reversion@v1 | base | JP225 | H4 | 3Y | 46 | +0.0 | +0.001 ±0.095 | 1.008 | 3.7 | n<100 |
| band_ibs_daily_reversion@v1 | base | JP225 | H4 | 5Y | 81 | -1.1 | -0.014 ±0.070 | 0.894 | 4.2 | n<100 |
| band_ibs_daily_reversion@v1 | base | JP225 | H4 | 10Y | 138 | -3.3 | -0.024 ±0.053 | 0.83 | 6.8 |  |
