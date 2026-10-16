# JOB auto-stress-keltner_breakout-v8 | backtest | keltner_breakout@v8 | 2026-10-16 13:14 UTC | 20 runs in 39s
Q: Does keltner_breakout@v8 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v8 | base | 5Y | 1860 | +106.4 | +0.057 ±0.061 | screen ✓ |
| keltner_breakout@v8 | base | 10Y | 3454 | +56.5 | +0.016 ±0.044 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v8 | base | BTCUSD | H1 | 5Y | 270 | +49.1 | +0.182 ±0.191 | 1.355 | 16.3 |  |
| keltner_breakout@v8 | base | BTCUSD | H1 | 10Y | 446 | +57.8 | +0.130 ±0.157 | 1.227 | 17.9 | ! |
| keltner_breakout@v8 | base | BTCUSD | H4 | 5Y | 81 | +37.9 | +0.468 ±0.418 | 1.857 | 9.5 | n<100 |
| keltner_breakout@v8 | base | BTCUSD | H4 | 10Y | 158 | +50.7 | +0.321 ±0.283 | 1.555 | 11.1 | ! |
| keltner_breakout@v8 | base | XAUUSD | H1 | 5Y | 311 | -0.6 | -0.002 ±0.138 | 0.996 | 45.6 |  |
| keltner_breakout@v8 | base | XAUUSD | H1 | 10Y | 567 | +11.2 | +0.020 ±0.109 | 1.035 | 48.0 |  |
| keltner_breakout@v8 | base | XAUUSD | H4 | 5Y | 111 | +6.6 | +0.059 ±0.198 | 1.141 | 13.2 |  |
| keltner_breakout@v8 | base | XAUUSD | H4 | 10Y | 196 | +13.2 | +0.067 ±0.161 | 1.147 | 14.7 |  |
| keltner_breakout@v8 | base | NAS100 | H1 | 5Y | 299 | +56.2 | +0.188 ±0.163 | 1.368 | 23.9 |  |
| keltner_breakout@v8 | base | NAS100 | H1 | 10Y | 602 | +14.9 | +0.025 ±0.103 | 1.046 | 50.4 |  |
| keltner_breakout@v8 | base | NAS100 | H4 | 5Y | 104 | +3.3 | +0.031 ±0.180 | 1.074 | 9.9 |  |
| keltner_breakout@v8 | base | NAS100 | H4 | 10Y | 200 | -13.1 | -0.065 ±0.127 | 0.864 | 18.5 |  |
| keltner_breakout@v8 | base | XTIUSD | H1 | 5Y | 283 | -71.5 | -0.253 ±0.115 | 0.582 | 75.6 |  |
| keltner_breakout@v8 | base | XTIUSD | H1 | 10Y | 487 | -113.8 | -0.234 ±0.091 | 0.62 | 122.5 | ! |
| keltner_breakout@v8 | base | XTIUSD | H4 | 5Y | 66 | -3.1 | -0.046 ±0.327 | 0.915 | 15.9 | n<100 |
| keltner_breakout@v8 | base | XTIUSD | H4 | 10Y | 135 | -10.8 | -0.080 ±0.191 | 0.846 | 26.4 | ! |
| keltner_breakout@v8 | base | GER40 | H1 | 5Y | 250 | +23.7 | +0.095 ±0.177 | 1.177 | 17.7 |  |
| keltner_breakout@v8 | base | GER40 | H1 | 10Y | 506 | +29.7 | +0.059 ±0.121 | 1.104 | 27.0 |  |
| keltner_breakout@v8 | base | GER40 | H4 | 5Y | 85 | +4.7 | +0.056 ±0.241 | 1.108 | 10.2 | n<100 |
| keltner_breakout@v8 | base | GER40 | H4 | 10Y | 157 | +16.7 | +0.107 ±0.172 | 1.227 | 18.1 |  |

Data warnings:
- keltner_breakout@v8|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v8|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v8|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
