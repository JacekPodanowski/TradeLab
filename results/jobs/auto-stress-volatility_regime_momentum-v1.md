# JOB auto-stress-volatility_regime_momentum-v1 | backtest | volatility_regime_momentum@v1 | 2026-10-12 00:17 UTC | 12 runs in 94s
Q: Does volatility_regime_momentum@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3; EURUSD slippage 6e-05; USDJPY slippage 0.009; NAS100 slippage 1.5; US500 slippage 0.9; XTIUSD slippage 0.06

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 | base | 5Y | 375 | +15.6 | +0.041 ±0.040 | screen ✓ |
| volatility_regime_momentum@v1 | base | 10Y | 689 | +1.8 | +0.003 ±0.029 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 | base | XAUUSD | H4 | 5Y | 82 | +4.9 | +0.060 ±0.100 | 1.304 | 3.8 | n<100 |
| volatility_regime_momentum@v1 | base | XAUUSD | H4 | 10Y | 137 | +0.1 | +0.001 ±0.076 | 1.003 | 8.4 |  |
| volatility_regime_momentum@v1 | base | EURUSD | H4 | 5Y | 53 | +1.7 | +0.033 ±0.086 | 1.234 | 1.4 | n<100 |
| volatility_regime_momentum@v1 | base | EURUSD | H4 | 10Y | 96 | +3.3 | +0.034 ±0.070 | 1.227 | 2.3 | n<100 |
| volatility_regime_momentum@v1 | base | USDJPY | H4 | 5Y | 69 | +2.1 | +0.031 ±0.096 | 1.177 | 2.9 | n<100 |
| volatility_regime_momentum@v1 | base | USDJPY | H4 | 10Y | 110 | -5.8 | -0.052 ±0.075 | 0.76 | 8.1 |  |
| volatility_regime_momentum@v1 | base | NAS100 | H4 | 5Y | 67 | +2.8 | +0.041 ±0.085 | 1.275 | 2.0 | n<100 |
| volatility_regime_momentum@v1 | base | NAS100 | H4 | 10Y | 139 | +1.1 | +0.008 ±0.062 | 1.046 | 5.7 |  |
| volatility_regime_momentum@v1 | base | US500 | H4 | 5Y | 64 | +1.4 | +0.022 ±0.092 | 1.13 | 2.7 | n<100 |
| volatility_regime_momentum@v1 | base | US500 | H4 | 10Y | 127 | -1.4 | -0.011 ±0.063 | 0.937 | 5.3 |  |
| volatility_regime_momentum@v1 | base | XTIUSD | H4 | 5Y | 40 | +2.6 | +0.064 ±0.129 | 1.371 | 3.1 | n<100 |
| volatility_regime_momentum@v1 | base | XTIUSD | H4 | 10Y | 80 | +4.5 | +0.056 ±0.085 | 1.354 | 3.2 | n<100 ! |

Data warnings:
- volatility_regime_momentum@v1|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
