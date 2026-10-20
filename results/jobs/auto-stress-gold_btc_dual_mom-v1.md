# JOB auto-stress-gold_btc_dual_mom-v1 | backtest | gold_btc_dual_mom@v1 | 2026-10-20 16:59 UTC | 4 runs in 16s
Q: Does gold_btc_dual_mom@v1 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): XAUUSD slippage 0.3; BTCUSD slippage 30

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 | base | 5Y | 242 | +14.9 | +0.061 ±0.071 | screen ✓ |
| gold_btc_dual_mom@v1 | base | 10Y | 409 | +13.7 | +0.033 ±0.059 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 | base | XAUUSD | H4 | 5Y | 115 | +18.8 | +0.163 ±0.100 | 1.908 | 3.1 |  |
| gold_btc_dual_mom@v1 | base | XAUUSD | H4 | 10Y | 171 | +18.4 | +0.107 ±0.083 | 1.541 | 5.5 |  |
| gold_btc_dual_mom@v1 | base | BTCUSD | H4 | 5Y | 127 | -3.9 | -0.031 ±0.100 | 0.888 | 11.2 |  |
| gold_btc_dual_mom@v1 | base | BTCUSD | H4 | 10Y | 238 | -4.7 | -0.020 ±0.082 | 0.933 | 13.6 | ! |

Data warnings:
- gold_btc_dual_mom@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
