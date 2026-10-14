# JOB golden-master-v4-timeframes | backtest | golden_master@v4 | 2026-10-14 00:28 UTC | 6 runs in 21s
Q: Does golden_master@v4 earn on XAUUSD M30 and H4?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v4 | base | 3Y | 292 | +53.4 | +0.183 ±0.155 | screen ✓ |
| golden_master@v4 | base | 5Y | 459 | +20.2 | +0.044 ±0.117 |  |
| golden_master@v4 | base | 10Y | 910 | -72.4 | -0.080 ±0.081 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v4 | base | XAUUSD | M30 | 3Y | 241 | +59.1 | +0.245 ±0.177 | 1.413 | 16.6 |  |
| golden_master@v4 | base | XAUUSD | M30 | 5Y | 393 | +25.0 | +0.064 ±0.130 | 1.102 | 41.2 |  |
| golden_master@v4 | base | XAUUSD | M30 | 10Y | 787 | -68.4 | -0.087 ±0.089 | 0.874 | 140.8 |  |
| golden_master@v4 | base | XAUUSD | H4 | 3Y | 51 | -5.7 | -0.112 ±0.295 | 0.814 | 11.8 | n<100 |
| golden_master@v4 | base | XAUUSD | H4 | 5Y | 66 | -4.9 | -0.074 ±0.259 | 0.87 | 14.5 | n<100 |
| golden_master@v4 | base | XAUUSD | H4 | 10Y | 123 | -4.0 | -0.032 ±0.180 | 0.936 | 14.9 |  |
