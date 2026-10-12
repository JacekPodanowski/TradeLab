# JOB auto-stress-ger40_four_ema_long-v1 | backtest | ger40_four_ema_long@v1 | 2026-10-12 11:38 UTC | 4 runs in 97s
Q: Does ger40_four_ema_long@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_four_ema_long@v1 | base | 5Y | 1734 | +0.3 | +0.000 ±0.000 | screen ✓ |
| ger40_four_ema_long@v1 | base | 10Y | 2910 | -0.0 | -0.000 ±0.000 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v1 | base | GER40 | M1 | 5Y | 722 | +0.1 | +0.000 ±0.000 | 1.097 | 0.1 |  |
| ger40_four_ema_long@v1 | base | GER40 | M1 | 10Y | 1046 | +0.0 | +0.000 ±0.000 | 1.021 | 0.2 |  |
| ger40_four_ema_long@v1 | base | GER40 | M5 | 5Y | 1012 | +0.2 | +0.000 ±0.000 | 1.124 | 0.2 |  |
| ger40_four_ema_long@v1 | base | GER40 | M5 | 10Y | 1864 | -0.1 | -0.000 ±0.000 | 0.972 | 0.5 |  |
