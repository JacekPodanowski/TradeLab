# JOB auto-stress-xauusd_h4_breakout_ema-v4 | backtest | xauusd_h4_breakout_ema@v4 | 2026-10-19 01:53 UTC | 2 runs in 12s
Q: Does xauusd_h4_breakout_ema@v4 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | 5Y | 134 | +56.5 | +0.422 ±0.170 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | base | 10Y | 212 | +58.0 | +0.273 ±0.136 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 5Y | 134 | +56.5 | +0.422 ±0.170 | 2.033 | 4.2 |  |
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 10Y | 212 | +58.0 | +0.273 ±0.136 | 1.588 | 10.7 |  |
