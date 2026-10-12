# JOB auto-stress-ger40_late_lunch_long-v1 | backtest | ger40_late_lunch_long@v1 | 2026-10-12 11:38 UTC | 2 runs in 5s
Q: Does ger40_late_lunch_long@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 | base | 5Y | 425 | +14.4 | +0.034 ±0.076 |  |
| ger40_late_lunch_long@v1 | base | 10Y | 808 | +4.8 | +0.006 ±0.055 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_late_lunch_long@v1 | base | GER40 | M30 | 5Y | 425 | +14.4 | +0.034 ±0.076 | 1.087 | 13.4 |  |
| ger40_late_lunch_long@v1 | base | GER40 | M30 | 10Y | 808 | +4.8 | +0.006 ±0.055 | 1.015 | 24.6 |  |
