# JOB auto-stress-ger40_four_ema_long-v2 | backtest | ger40_four_ema_long@v2 | 2026-10-12 12:59 UTC | 4 runs in 82s
Q: Does ger40_four_ema_long@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base | 5Y | 1734 | +18.4 | +0.011 ±0.010 | screen ✓ |
| ger40_four_ema_long@v2 | base | 10Y | 2910 | +7.6 | +0.003 ±0.007 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_four_ema_long@v2 | base | GER40 | M1 | 5Y | 722 | +6.1 | +0.008 ±0.017 | 1.085 | 5.0 |  |
| ger40_four_ema_long@v2 | base | GER40 | M1 | 10Y | 1046 | +5.3 | +0.005 ±0.013 | 1.053 | 5.4 |  |
| ger40_four_ema_long@v2 | base | GER40 | M5 | 5Y | 1012 | +12.3 | +0.012 ±0.012 | 1.152 | 6.4 |  |
| ger40_four_ema_long@v2 | base | GER40 | M5 | 10Y | 1864 | +2.3 | +0.001 ±0.008 | 1.017 | 16.3 |  |
