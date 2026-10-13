# JOB auto-placebo-vwap_trend_pullback-v1 | placebo | vwap_trend_pullback@v1 | 2026-10-13 02:01 UTC | 16 runs in 57s
Q: Does vwap_trend_pullback@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 | base | 5Y | 785 | +151.9 | +0.194 ±0.130 | screen ✓ |
| vwap_trend_pullback@v1 | base | 10Y | 1282 | +93.0 | +0.073 ±0.105 | screen ✓ |
| vwap_trend_pullback@v1 | flip | 5Y | 1444 | -207.6 | -0.144 ±0.046 |  |
| vwap_trend_pullback@v1 | flip | 10Y | 2370 | -661.3 | -0.279 ±0.036 |  |
| vwap_trend_pullback@v1 | anytime_long | 5Y | 1230 | -17.3 | -0.014 ±0.081 |  |
| vwap_trend_pullback@v1 | anytime_long | 10Y | 1971 | -216.9 | -0.110 ±0.065 |  |
| vwap_trend_pullback@v1 | anytime_short | 5Y | 1211 | -91.9 | -0.076 ±0.061 |  |
| vwap_trend_pullback@v1 | anytime_short | 10Y | 2086 | -514.5 | -0.247 ±0.049 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 | 5Y | 713 (72 + 731 unpaired) | +0.202 | -0.119 | +0.044 | +0.123 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| vwap_trend_pullback@v1 | 10Y | 1126 (156 + 1244 unpaired) | +0.108 | -0.174 | -0.031 | +0.032 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 (timing) | 5Y | 785 | 2441 | +0.194 | -0.045 | -0.044 | +0.033 | 0.001 | beats any moment |
| vwap_trend_pullback@v1 (timing) | 10Y | 1282 | 4057 | +0.072 | -0.180 | -0.177 | -0.115 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| vwap_trend_pullback@v1 | base | BTCUSD | H4 | 5Y | 381 | +73.3 | +0.193 ±0.200 | 1.467 | 16.6 |  |
| vwap_trend_pullback@v1 | base | BTCUSD | H4 | 10Y | 635 | +69.1 | +0.109 ±0.160 | 1.215 | 36.9 | ! |
| vwap_trend_pullback@v1 | base | ETHUSD | H4 | 5Y | 404 | +78.6 | +0.195 ±0.169 | 1.504 | 11.8 |  |
| vwap_trend_pullback@v1 | base | ETHUSD | H4 | 10Y | 647 | +23.9 | +0.037 ±0.137 | 1.072 | 79.4 | ! |
| vwap_trend_pullback@v1 | flip | BTCUSD | H4 | 5Y | 712 | -106.7 | -0.150 ±0.066 | 0.727 | 119.7 |  |
| vwap_trend_pullback@v1 | flip | BTCUSD | H4 | 10Y | 1190 | -332.2 | -0.279 ±0.053 | 0.554 | 336.8 | ! |
| vwap_trend_pullback@v1 | flip | ETHUSD | H4 | 5Y | 732 | -100.9 | -0.138 ±0.064 | 0.738 | 106.2 |  |
| vwap_trend_pullback@v1 | flip | ETHUSD | H4 | 10Y | 1180 | -329.1 | -0.279 ±0.050 | 0.536 | 338.6 | ! |
| vwap_trend_pullback@v1 | anytime_long | BTCUSD | H4 | 5Y | 599 | -4.0 | -0.007 ±0.126 | 0.987 | 43.4 |  |
| vwap_trend_pullback@v1 | anytime_long | BTCUSD | H4 | 10Y | 975 | -72.4 | -0.074 ±0.099 | 0.866 | 112.4 | ! |
| vwap_trend_pullback@v1 | anytime_long | ETHUSD | H4 | 5Y | 631 | -13.3 | -0.021 ±0.104 | 0.956 | 39.1 |  |
| vwap_trend_pullback@v1 | anytime_long | ETHUSD | H4 | 10Y | 996 | -144.5 | -0.145 ±0.084 | 0.74 | 161.7 | ! |
| vwap_trend_pullback@v1 | anytime_short | BTCUSD | H4 | 5Y | 594 | -48.4 | -0.082 ±0.087 | 0.83 | 88.9 |  |
| vwap_trend_pullback@v1 | anytime_short | BTCUSD | H4 | 10Y | 1041 | -250.2 | -0.240 ±0.072 | 0.595 | 270.1 | ! |
| vwap_trend_pullback@v1 | anytime_short | ETHUSD | H4 | 5Y | 617 | -43.4 | -0.070 ±0.086 | 0.851 | 62.7 |  |
| vwap_trend_pullback@v1 | anytime_short | ETHUSD | H4 | 10Y | 1045 | -264.2 | -0.253 ±0.068 | 0.578 | 280.4 | ! |

Data warnings:
- vwap_trend_pullback@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|anytime_long|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- vwap_trend_pullback@v1|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|anytime_short|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
