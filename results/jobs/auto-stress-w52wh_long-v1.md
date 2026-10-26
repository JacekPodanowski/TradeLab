# JOB auto-stress-w52wh_long-v1 | backtest | w52wh_long@v1 | 2026-10-26 20:26 UTC | 6 runs in 33s
Q: Does w52wh_long@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 1.5; XAUUSD slippage 0.3; EURUSD slippage 6e-05

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| w52wh_long@v1 | base | 5Y | 123 | +13.4 | +0.109 ±0.130 | screen ✓ |
| w52wh_long@v1 | base | 10Y | 227 | +18.1 | +0.080 ±0.093 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| w52wh_long@v1 | base | NAS100 | H4 | 5Y | 54 | +1.7 | +0.031 ±0.184 | 1.093 | 4.7 | n<100 |
| w52wh_long@v1 | base | NAS100 | H4 | 10Y | 102 | +0.5 | +0.005 ±0.124 | 1.016 | 5.3 |  |
| w52wh_long@v1 | base | XAUUSD | H4 | 5Y | 38 | +12.6 | +0.331 ±0.269 | 2.443 | 2.0 | n<100 |
| w52wh_long@v1 | base | XAUUSD | H4 | 10Y | 63 | +15.5 | +0.246 ±0.220 | 1.893 | 3.7 | n<100 |
| w52wh_long@v1 | base | EURUSD | H4 | 5Y | 31 | -0.9 | -0.028 ±0.224 | 0.913 | 1.9 | n<100 |
| w52wh_long@v1 | base | EURUSD | H4 | 10Y | 62 | +2.1 | +0.034 ±0.156 | 1.121 | 3.3 | n<100 |
