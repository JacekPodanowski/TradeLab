# JOB auto-stress-xauusd_h4_breakout_ema-v3 | backtest | xauusd_h4_breakout_ema@v3 | 2026-10-18 00:52 UTC | 2 runs in 12s
Q: Does xauusd_h4_breakout_ema@v3 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base | 5Y | 111 | +45.3 | +0.408 ±0.223 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | base | 10Y | 178 | +45.5 | +0.256 ±0.173 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base | XAUUSD | H4 | 5Y | 111 | +45.3 | +0.408 ±0.223 | 1.823 | 6.3 |  |
| xauusd_h4_breakout_ema@v3 | base | XAUUSD | H4 | 10Y | 178 | +45.5 | +0.256 ±0.173 | 1.472 | 13.9 |  |
