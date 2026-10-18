# JOB auto-stress-xrp_d1_bb_breakout-v1 | backtest | xrp_d1_bb_breakout@v1 | 2026-10-18 22:40 UTC | 2 runs in 2s
Q: Does xrp_d1_bb_breakout@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XRPUSD slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 | base | 5Y | 36 | +24.2 | +0.672 ±0.973 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | base | 10Y | 60 | +34.5 | +0.575 ±0.685 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 | base | XRPUSD | H4 | 5Y | 36 | +24.2 | +0.672 ±0.973 | 4.187 | 4.4 | n<100 |
| xrp_d1_bb_breakout@v1 | base | XRPUSD | H4 | 10Y | 60 | +34.5 | +0.575 ±0.685 | 2.775 | 7.6 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
