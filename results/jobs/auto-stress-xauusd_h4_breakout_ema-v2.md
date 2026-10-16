# JOB auto-stress-xauusd_h4_breakout_ema-v2 | backtest | xauusd_h4_breakout_ema@v2 | 2026-10-16 01:07 UTC | 2 runs in 11s
Q: Does xauusd_h4_breakout_ema@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 | base | 5Y | 142 | +45.3 | +0.319 ±0.195 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | base | 10Y | 241 | +38.0 | +0.157 ±0.147 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 5Y | 142 | +45.3 | +0.319 ±0.195 | 1.614 | 9.4 |  |
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 10Y | 241 | +38.0 | +0.157 ±0.147 | 1.272 | 12.6 |  |
