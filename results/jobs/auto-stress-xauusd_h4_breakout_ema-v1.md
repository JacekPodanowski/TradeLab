# JOB auto-stress-xauusd_h4_breakout_ema-v1 | backtest | xauusd_h4_breakout_ema@v1 | 2026-10-09 17:22 UTC | 2 runs in 20s
Q: Does xauusd_h4_breakout_ema@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | 5Y | 168 | +43.1 | +0.256 ±0.178 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | base | 10Y | 325 | +25.7 | +0.079 ±0.126 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 5Y | 168 | +43.1 | +0.256 ±0.178 | 1.475 | 8.1 |  |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 10Y | 325 | +25.7 | +0.079 ±0.126 | 1.129 | 24.3 |  |
