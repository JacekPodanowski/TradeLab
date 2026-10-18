# JOB auto-stress-xrp_d1_adx_directional-v1 | backtest | xrp_d1_adx_directional@v1 | 2026-10-18 22:39 UTC | 2 runs in 2s
Q: Does xrp_d1_adx_directional@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XRPUSD slippage 0.009

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 | base | 5Y | 30 | +17.0 | +0.566 ±0.985 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | base | 10Y | 59 | +27.0 | +0.457 ±0.586 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 | base | XRPUSD | H4 | 5Y | 30 | +17.0 | +0.566 ±0.985 | 4.052 | 3.1 | n<100 |
| xrp_d1_adx_directional@v1 | base | XRPUSD | H4 | 10Y | 59 | +27.0 | +0.457 ±0.586 | 2.795 | 6.1 | n<100 ! |

Data warnings:
- xrp_d1_adx_directional@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
