# JOB auto-placebo-volatility_regime_momentum-v1 | placebo | volatility_regime_momentum@v1 | 2026-10-12 00:15 UTC | 36 runs in 236s
Q: Does volatility_regime_momentum@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 | base | 5Y | 375 | +16.3 | +0.044 ±0.040 | screen ✓ |
| volatility_regime_momentum@v1 | base | 10Y | 689 | +3.9 | +0.006 ±0.029 |  |
| volatility_regime_momentum@v1 | flip | 5Y | 365 | -34.1 | -0.093 ±0.040 |  |
| volatility_regime_momentum@v1 | flip | 10Y | 676 | -54.8 | -0.081 ±0.030 |  |
| volatility_regime_momentum@v1 | anytime | 5Y | 812 | +18.6 | +0.023 ±0.025 | screen ✓ |
| volatility_regime_momentum@v1 | anytime | 10Y | 1584 | +2.8 | +0.002 ±0.018 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 | 5Y | 319 (56 + 46 unpaired) | +0.025 | -0.077 | -0.026 | +0.020 | 0.025 | beats the placebo |
| volatility_regime_momentum@v1 | 10Y | 570 (119 + 106 unpaired) | -0.000 | -0.081 | -0.040 | -0.009 | 0.017 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 (timing) | 5Y | 375 | 812 | +0.043 | +0.023 | +0.028 | +0.056 | 0.166 | no better than any moment its filters allow |
| volatility_regime_momentum@v1 (timing) | 10Y | 689 | 1584 | +0.006 | +0.002 | +0.003 | +0.022 | 0.415 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| volatility_regime_momentum@v1 | base | XAUUSD | H4 | 5Y | 82 | +5.0 | +0.061 ±0.100 | 1.311 | 3.8 | n<100 |
| volatility_regime_momentum@v1 | base | XAUUSD | H4 | 10Y | 137 | +0.3 | +0.002 ±0.076 | 1.01 | 8.2 |  |
| volatility_regime_momentum@v1 | base | EURUSD | H4 | 5Y | 53 | +1.8 | +0.034 ±0.086 | 1.242 | 1.4 | n<100 |
| volatility_regime_momentum@v1 | base | EURUSD | H4 | 10Y | 96 | +3.4 | +0.035 ±0.070 | 1.235 | 2.2 | n<100 |
| volatility_regime_momentum@v1 | base | USDJPY | H4 | 5Y | 69 | +2.2 | +0.032 ±0.096 | 1.185 | 2.9 | n<100 |
| volatility_regime_momentum@v1 | base | USDJPY | H4 | 10Y | 110 | -5.6 | -0.051 ±0.075 | 0.766 | 8.0 |  |
| volatility_regime_momentum@v1 | base | NAS100 | H4 | 5Y | 67 | +2.9 | +0.043 ±0.085 | 1.287 | 2.0 | n<100 |
| volatility_regime_momentum@v1 | base | NAS100 | H4 | 10Y | 139 | +1.5 | +0.011 ±0.062 | 1.063 | 5.7 |  |
| volatility_regime_momentum@v1 | base | US500 | H4 | 5Y | 64 | +1.7 | +0.026 ±0.092 | 1.158 | 2.7 | n<100 |
| volatility_regime_momentum@v1 | base | US500 | H4 | 10Y | 127 | -0.5 | -0.004 ±0.063 | 0.975 | 5.0 |  |
| volatility_regime_momentum@v1 | base | XTIUSD | H4 | 5Y | 40 | +2.7 | +0.067 ±0.129 | 1.392 | 3.1 | n<100 |
| volatility_regime_momentum@v1 | base | XTIUSD | H4 | 10Y | 80 | +4.8 | +0.060 ±0.085 | 1.382 | 3.2 | n<100 ! |
| volatility_regime_momentum@v1 | flip | XAUUSD | H4 | 5Y | 80 | -8.7 | -0.108 ±0.101 | 0.619 | 11.6 | n<100 |
| volatility_regime_momentum@v1 | flip | XAUUSD | H4 | 10Y | 136 | -11.8 | -0.087 ±0.076 | 0.67 | 14.8 |  |
| volatility_regime_momentum@v1 | flip | EURUSD | H4 | 5Y | 51 | -3.4 | -0.067 ±0.086 | 0.647 | 4.0 | n<100 |
| volatility_regime_momentum@v1 | flip | EURUSD | H4 | 10Y | 93 | -4.7 | -0.051 ±0.071 | 0.741 | 5.3 | n<100 |
| volatility_regime_momentum@v1 | flip | USDJPY | H4 | 5Y | 68 | -6.0 | -0.088 ±0.093 | 0.629 | 7.1 | n<100 |
| volatility_regime_momentum@v1 | flip | USDJPY | H4 | 10Y | 109 | -1.8 | -0.016 ±0.073 | 0.917 | 8.1 |  |
| volatility_regime_momentum@v1 | flip | NAS100 | H4 | 5Y | 66 | -6.4 | -0.097 ±0.084 | 0.574 | 7.7 | n<100 |
| volatility_regime_momentum@v1 | flip | NAS100 | H4 | 10Y | 136 | -14.5 | -0.107 ±0.064 | 0.569 | 15.8 |  |
| volatility_regime_momentum@v1 | flip | US500 | H4 | 5Y | 63 | -6.5 | -0.102 ±0.092 | 0.572 | 8.0 | n<100 |
| volatility_regime_momentum@v1 | flip | US500 | H4 | 10Y | 125 | -15.6 | -0.125 ±0.064 | 0.497 | 16.3 |  |
| volatility_regime_momentum@v1 | flip | XTIUSD | H4 | 5Y | 37 | -3.2 | -0.085 ±0.148 | 0.677 | 3.7 | n<100 |
| volatility_regime_momentum@v1 | flip | XTIUSD | H4 | 10Y | 77 | -6.3 | -0.081 ±0.092 | 0.66 | 7.9 | n<100 ! |
| volatility_regime_momentum@v1 | anytime | XAUUSD | H4 | 5Y | 140 | +10.7 | +0.076 ±0.068 | 1.477 | 3.9 |  |
| volatility_regime_momentum@v1 | anytime | XAUUSD | H4 | 10Y | 277 | +6.2 | +0.022 ±0.047 | 1.125 | 8.4 |  |
| volatility_regime_momentum@v1 | anytime | EURUSD | H4 | 5Y | 134 | -5.6 | -0.041 ±0.058 | 0.772 | 8.7 |  |
| volatility_regime_momentum@v1 | anytime | EURUSD | H4 | 10Y | 267 | -7.6 | -0.028 ±0.039 | 0.827 | 11.5 |  |
| volatility_regime_momentum@v1 | anytime | USDJPY | H4 | 5Y | 136 | +9.2 | +0.068 ±0.062 | 1.483 | 3.0 |  |
| volatility_regime_momentum@v1 | anytime | USDJPY | H4 | 10Y | 271 | +6.9 | +0.026 ±0.044 | 1.164 | 6.0 |  |
| volatility_regime_momentum@v1 | anytime | NAS100 | H4 | 5Y | 133 | +3.2 | +0.024 ±0.060 | 1.153 | 4.7 |  |
| volatility_regime_momentum@v1 | anytime | NAS100 | H4 | 10Y | 266 | +1.4 | +0.005 ±0.044 | 1.03 | 4.7 |  |
| volatility_regime_momentum@v1 | anytime | US500 | H4 | 5Y | 133 | +0.0 | +0.000 ±0.061 | 1.001 | 4.5 |  |
| volatility_regime_momentum@v1 | anytime | US500 | H4 | 10Y | 267 | -4.1 | -0.015 ±0.041 | 0.907 | 7.1 |  |
| volatility_regime_momentum@v1 | anytime | XTIUSD | H4 | 5Y | 136 | +1.0 | +0.008 ±0.059 | 1.048 | 6.2 |  |
| volatility_regime_momentum@v1 | anytime | XTIUSD | H4 | 10Y | 236 | +0.1 | +0.000 ±0.046 | 1.002 | 7.7 | ! |

Data warnings:
- volatility_regime_momentum@v1|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|flip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|anytime|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
