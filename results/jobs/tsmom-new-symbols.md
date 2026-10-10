# JOB tsmom-new-symbols | backtest | tsmom_12m@v1 | 2026-10-10 11:03 UTC | 15 runs in 232s
Q: Does tsmom_12m@v1's 12-month momentum earn on US500, GER40, XAGUSD, AUDUSD, USDCAD?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tsmom_12m@v1 | base | 3Y | 170 | +2.2 | +0.013 ±0.126 |  |
| tsmom_12m@v1 | base | 5Y | 287 | -14.9 | -0.052 ±0.091 |  |
| tsmom_12m@v1 | base | 10Y | 580 | -40.6 | -0.070 ±0.063 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tsmom_12m@v1 | base | US500 | H4 | 3Y | 34 | +2.7 | +0.078 ±0.271 | 1.197 | 4.4 | n<100 |
| tsmom_12m@v1 | base | US500 | H4 | 5Y | 57 | +0.7 | +0.013 ±0.198 | 1.032 | 5.0 | n<100 |
| tsmom_12m@v1 | base | US500 | H4 | 10Y | 115 | -7.0 | -0.061 ±0.138 | 0.853 | 13.6 |  |
| tsmom_12m@v1 | base | GER40 | H4 | 3Y | 32 | +2.0 | +0.062 ±0.306 | 1.167 | 4.4 | n<100 |
| tsmom_12m@v1 | base | GER40 | H4 | 5Y | 55 | -0.8 | -0.014 ±0.209 | 0.963 | 8.0 | n<100 |
| tsmom_12m@v1 | base | GER40 | H4 | 10Y | 111 | -7.3 | -0.066 ±0.146 | 0.841 | 17.1 |  |
| tsmom_12m@v1 | base | XAGUSD | H4 | 3Y | 34 | +6.8 | +0.200 ±0.321 | 1.551 | 5.1 | n<100 |
| tsmom_12m@v1 | base | XAGUSD | H4 | 5Y | 57 | +0.9 | +0.016 ±0.224 | 1.038 | 12.5 | n<100 |
| tsmom_12m@v1 | base | XAGUSD | H4 | 10Y | 116 | -11.4 | -0.098 ±0.148 | 0.776 | 23.3 |  |
| tsmom_12m@v1 | base | AUDUSD | H4 | 3Y | 35 | -5.9 | -0.168 ±0.276 | 0.667 | 10.1 | n<100 |
| tsmom_12m@v1 | base | AUDUSD | H4 | 5Y | 59 | -9.5 | -0.160 ±0.204 | 0.669 | 13.7 | n<100 |
| tsmom_12m@v1 | base | AUDUSD | H4 | 10Y | 119 | -2.9 | -0.024 ±0.145 | 0.942 | 14.3 |  |
| tsmom_12m@v1 | base | USDCAD | H4 | 3Y | 35 | -3.3 | -0.095 ±0.241 | 0.762 | 5.4 | n<100 |
| tsmom_12m@v1 | base | USDCAD | H4 | 5Y | 59 | -6.3 | -0.107 ±0.181 | 0.735 | 8.0 | n<100 |
| tsmom_12m@v1 | base | USDCAD | H4 | 10Y | 119 | -11.9 | -0.100 ±0.126 | 0.751 | 16.6 |  |
