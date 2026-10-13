# JOB auto-stress-vwap_trend_pullback-v1 | backtest | vwap_trend_pullback@v1 | 2026-10-13 02:01 UTC | 4 runs in 11s
Q: Does vwap_trend_pullback@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; ETHUSD slippage 3

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 | base | 5Y | 785 | +133.6 | +0.170 ±0.128 | screen ✓ |
| vwap_trend_pullback@v1 | base | 10Y | 1282 | +27.6 | +0.022 ±0.102 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 | base | BTCUSD | H4 | 5Y | 381 | +65.6 | +0.172 ±0.196 | 1.406 | 18.4 |  |
| vwap_trend_pullback@v1 | base | BTCUSD | H4 | 10Y | 635 | +43.2 | +0.068 ±0.155 | 1.129 | 50.4 | ! |
| vwap_trend_pullback@v1 | base | ETHUSD | H4 | 5Y | 404 | +68.0 | +0.168 ±0.167 | 1.421 | 14.1 |  |
| vwap_trend_pullback@v1 | base | ETHUSD | H4 | 10Y | 647 | -15.6 | -0.024 ±0.132 | 0.956 | 101.2 | ! |

Data warnings:
- vwap_trend_pullback@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
