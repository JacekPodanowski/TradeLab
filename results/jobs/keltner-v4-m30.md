# JOB keltner-v4-m30 | backtest | keltner_breakout@v4 | 2026-10-14 00:43 UTC | 15 runs in 41s
Q: Does keltner_breakout@v4 earn on M30 on its own five markets?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base | 3Y | 2390 | +71.1 | +0.030 ±0.060 |  |
| keltner_breakout@v4 | base | 5Y | 3953 | +7.4 | +0.002 ±0.046 |  |
| keltner_breakout@v4 | base | 10Y | 7290 | -155.1 | -0.021 ±0.034 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v4 | base | BTCUSD | M30 | 3Y | 441 | +69.9 | +0.158 ±0.171 | 1.272 | 23.8 |  |
| keltner_breakout@v4 | base | BTCUSD | M30 | 5Y | 705 | +92.2 | +0.131 ±0.129 | 1.231 | 23.8 |  |
| keltner_breakout@v4 | base | BTCUSD | M30 | 10Y | 1189 | +66.9 | +0.056 ±0.099 | 1.094 | 69.3 | ! |
| keltner_breakout@v4 | base | XAUUSD | M30 | 3Y | 492 | +41.9 | +0.085 ±0.145 | 1.146 | 39.7 |  |
| keltner_breakout@v4 | base | XAUUSD | M30 | 5Y | 818 | -18.9 | -0.023 ±0.103 | 0.962 | 101.4 |  |
| keltner_breakout@v4 | base | XAUUSD | M30 | 10Y | 1537 | -68.2 | -0.044 ±0.074 | 0.928 | 149.8 |  |
| keltner_breakout@v4 | base | NAS100 | M30 | 3Y | 483 | +19.3 | +0.040 ±0.120 | 1.072 | 31.7 |  |
| keltner_breakout@v4 | base | NAS100 | M30 | 5Y | 812 | +51.3 | +0.063 ±0.096 | 1.112 | 34.6 |  |
| keltner_breakout@v4 | base | NAS100 | M30 | 10Y | 1653 | -10.5 | -0.006 ±0.064 | 0.989 | 86.7 |  |
| keltner_breakout@v4 | base | XTIUSD | M30 | 3Y | 500 | -51.2 | -0.102 ±0.114 | 0.831 | 72.1 |  |
| keltner_breakout@v4 | base | XTIUSD | M30 | 5Y | 836 | -69.1 | -0.083 ±0.090 | 0.863 | 99.4 |  |
| keltner_breakout@v4 | base | XTIUSD | M30 | 10Y | 1391 | -62.3 | -0.045 ±0.071 | 0.925 | 120.7 | ! |
| keltner_breakout@v4 | base | GER40 | M30 | 3Y | 474 | -8.7 | -0.018 ±0.120 | 0.968 | 42.4 |  |
| keltner_breakout@v4 | base | GER40 | M30 | 5Y | 782 | -48.2 | -0.062 ±0.094 | 0.895 | 81.1 |  |
| keltner_breakout@v4 | base | GER40 | M30 | 10Y | 1520 | -81.0 | -0.053 ±0.074 | 0.914 | 133.4 |  |

Data warnings:
- keltner_breakout@v4|base|BTCUSD|M30|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|base|XTIUSD|M30|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
