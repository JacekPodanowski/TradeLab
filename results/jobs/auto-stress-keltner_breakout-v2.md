# JOB auto-stress-keltner_breakout-v2 | backtest | keltner_breakout@v2 | 2026-10-13 00:45 UTC | 20 runs in 47s
Q: Does keltner_breakout@v2 keep its result at 3 times the model's slippage?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): BTCUSD slippage 30; XAUUSD slippage 0.3; NAS100 slippage 1.5; XTIUSD slippage 0.06; GER40 slippage 1.8

## By strategy and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v2 | base | 5Y | 1464 | +17.2 | +0.012 ±0.048 |  |
| keltner_breakout@v2 | base | 10Y | 2927 | -32.0 | -0.011 ±0.034 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v2 | base | BTCUSD | H1 | 5Y | 190 | -4.3 | -0.022 ±0.153 | 0.95 | 11.3 |  |
| keltner_breakout@v2 | base | BTCUSD | H1 | 10Y | 330 | +9.3 | +0.028 ±0.131 | 1.063 | 14.3 | ! |
| keltner_breakout@v2 | base | BTCUSD | H4 | 5Y | 61 | +5.5 | +0.091 ±0.258 | 1.24 | 5.6 | n<100 |
| keltner_breakout@v2 | base | BTCUSD | H4 | 10Y | 133 | +22.6 | +0.170 ±0.198 | 1.425 | 6.1 | ! |
| keltner_breakout@v2 | base | XAUUSD | H1 | 5Y | 249 | +2.3 | +0.009 ±0.120 | 1.021 | 31.9 |  |
| keltner_breakout@v2 | base | XAUUSD | H1 | 10Y | 457 | +12.5 | +0.027 ±0.089 | 1.066 | 31.9 |  |
| keltner_breakout@v2 | base | XAUUSD | H4 | 5Y | 93 | +11.1 | +0.120 ±0.160 | 1.393 | 7.9 | n<100 |
| keltner_breakout@v2 | base | XAUUSD | H4 | 10Y | 179 | +11.1 | +0.062 ±0.124 | 1.186 | 11.0 |  |
| keltner_breakout@v2 | base | NAS100 | H1 | 5Y | 254 | +12.3 | +0.048 ±0.120 | 1.124 | 14.6 |  |
| keltner_breakout@v2 | base | NAS100 | H1 | 10Y | 550 | -39.2 | -0.071 ±0.072 | 0.831 | 56.8 |  |
| keltner_breakout@v2 | base | NAS100 | H4 | 5Y | 112 | +4.7 | +0.042 ±0.130 | 1.141 | 6.6 |  |
| keltner_breakout@v2 | base | NAS100 | H4 | 10Y | 238 | -15.8 | -0.066 ±0.085 | 0.808 | 24.2 |  |
| keltner_breakout@v2 | base | XTIUSD | H1 | 5Y | 185 | -29.2 | -0.158 ±0.119 | 0.659 | 30.0 |  |
| keltner_breakout@v2 | base | XTIUSD | H1 | 10Y | 358 | -35.4 | -0.099 ±0.090 | 0.776 | 46.0 | ! |
| keltner_breakout@v2 | base | XTIUSD | H4 | 5Y | 63 | +1.3 | +0.021 ±0.237 | 1.06 | 8.6 | n<100 |
| keltner_breakout@v2 | base | XTIUSD | H4 | 10Y | 143 | -10.8 | -0.076 ±0.129 | 0.797 | 20.2 | ! |
| keltner_breakout@v2 | base | GER40 | H1 | 5Y | 188 | +8.5 | +0.045 ±0.140 | 1.123 | 10.5 |  |
| keltner_breakout@v2 | base | GER40 | H1 | 10Y | 398 | -0.2 | -0.001 ±0.094 | 0.999 | 22.7 |  |
| keltner_breakout@v2 | base | GER40 | H4 | 5Y | 69 | +4.8 | +0.069 ±0.206 | 1.181 | 6.6 | n<100 |
| keltner_breakout@v2 | base | GER40 | H4 | 10Y | 141 | +13.8 | +0.098 ±0.143 | 1.276 | 9.1 |  |

Data warnings:
- keltner_breakout@v2|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
