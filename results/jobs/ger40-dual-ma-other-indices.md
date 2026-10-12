# JOB ger40-dual-ma-other-indices | backtest | ger40_h1_dual_ma_long_trend@v2 | 2026-10-12 12:43 UTC | 12 runs in 38s
Q: Does ger40_h1_dual_ma_long_trend@v2 (daily-ATR bracket) earn on UK100, US500, NAS100, JP225 H1?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v2 | base | 3Y | 1185 | +16.2 | +0.014 ±0.062 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | 5Y | 1949 | -45.6 | -0.023 ±0.046 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | 10Y | 4012 | -272.2 | -0.068 ±0.032 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v2 | base | UK100 | H1 | 3Y | 297 | -32.6 | -0.110 ±0.118 | 0.814 | 42.5 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | UK100 | H1 | 5Y | 510 | -89.0 | -0.175 ±0.082 | 0.7 | 99.5 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | UK100 | H1 | 10Y | 979 | -172.3 | -0.176 ±0.061 | 0.703 | 186.0 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | US500 | H1 | 3Y | 310 | -5.6 | -0.018 ±0.116 | 0.967 | 27.4 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | US500 | H1 | 5Y | 501 | +5.8 | +0.012 ±0.089 | 1.023 | 27.4 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | US500 | H1 | 10Y | 1039 | -38.1 | -0.037 ±0.062 | 0.932 | 49.3 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | NAS100 | H1 | 3Y | 294 | +33.8 | +0.115 ±0.126 | 1.229 | 12.8 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | NAS100 | H1 | 5Y | 475 | +35.4 | +0.075 ±0.096 | 1.148 | 16.4 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | NAS100 | H1 | 10Y | 1028 | +23.5 | +0.023 ±0.065 | 1.044 | 40.6 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | JP225 | H1 | 3Y | 284 | +20.7 | +0.073 ±0.132 | 1.136 | 22.6 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | JP225 | H1 | 5Y | 463 | +2.2 | +0.005 ±0.099 | 1.009 | 24.2 |  |
| ger40_h1_dual_ma_long_trend@v2 | base | JP225 | H1 | 10Y | 966 | -85.4 | -0.088 ±0.068 | 0.85 | 115.4 |  |
