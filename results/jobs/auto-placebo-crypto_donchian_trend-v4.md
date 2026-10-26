# JOB auto-placebo-crypto_donchian_trend-v4 | placebo | crypto_donchian_trend@v4 | 2026-10-26 19:11 UTC | 16 runs in 85s
Q: Does crypto_donchian_trend@v4's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 | base | 5Y | 100 | +36.0 | +0.360 ±0.382 | screen ✓ |
| crypto_donchian_trend@v4 | base | 10Y | 163 | +55.0 | +0.338 ±0.315 | screen ✓ |
| crypto_donchian_trend@v4 | flip | 5Y | 157 | -11.0 | -0.070 ±0.133 |  |
| crypto_donchian_trend@v4 | flip | 10Y | 267 | -95.6 | -0.358 ±0.107 |  |
| crypto_donchian_trend@v4 | anytime_long | 5Y | 483 | -6.8 | -0.014 ±0.094 |  |
| crypto_donchian_trend@v4 | anytime_long | 10Y | 784 | -75.1 | -0.096 ±0.081 |  |
| crypto_donchian_trend@v4 | anytime_short | 5Y | 169 | -18.3 | -0.108 ±0.130 |  |
| crypto_donchian_trend@v4 | anytime_short | 10Y | 259 | -87.9 | -0.339 ±0.106 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 | 5Y | 97 (3 + 60 unpaired) | +0.356 | -0.045 | +0.155 | +0.416 | 0.102 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| crypto_donchian_trend@v4 | 10Y | 152 (11 + 115 unpaired) | +0.389 | -0.316 | +0.035 | +0.254 | 0.004 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 (timing) | 5Y | 100 | 652 | +0.360 | -0.038 | -0.047 | +0.139 | 0.001 | beats any moment |
| crypto_donchian_trend@v4 (timing) | 10Y | 163 | 1043 | +0.338 | -0.156 | -0.154 | +0.006 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 5Y | 52 | +12.2 | +0.234 ±0.552 | 1.369 | 7.4 | n<100 |
| crypto_donchian_trend@v4 | base | BTCUSD | H4 | 10Y | 84 | +35.4 | +0.422 ±0.496 | 1.618 | 13.0 | n<100 ! |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 5Y | 48 | +23.9 | +0.497 ±0.530 | 2.009 | 7.0 | n<100 |
| crypto_donchian_trend@v4 | base | ETHUSD | H4 | 10Y | 79 | +19.6 | +0.248 ±0.384 | 1.426 | 17.0 | n<100 ! |
| crypto_donchian_trend@v4 | flip | BTCUSD | H4 | 5Y | 75 | -6.2 | -0.082 ±0.196 | 0.845 | 10.0 | n<100 |
| crypto_donchian_trend@v4 | flip | BTCUSD | H4 | 10Y | 130 | -47.8 | -0.368 ±0.159 | 0.488 | 50.1 | ! |
| crypto_donchian_trend@v4 | flip | ETHUSD | H4 | 5Y | 82 | -4.8 | -0.059 ±0.182 | 0.882 | 9.2 | n<100 |
| crypto_donchian_trend@v4 | flip | ETHUSD | H4 | 10Y | 137 | -47.8 | -0.349 ±0.144 | 0.487 | 51.6 | ! |
| crypto_donchian_trend@v4 | anytime_long | BTCUSD | H4 | 5Y | 259 | -11.8 | -0.045 ±0.118 | 0.874 | 19.3 |  |
| crypto_donchian_trend@v4 | anytime_long | BTCUSD | H4 | 10Y | 412 | -28.1 | -0.068 ±0.112 | 0.838 | 45.8 | ! |
| crypto_donchian_trend@v4 | anytime_long | ETHUSD | H4 | 5Y | 224 | +5.0 | +0.022 ±0.150 | 1.058 | 12.9 |  |
| crypto_donchian_trend@v4 | anytime_long | ETHUSD | H4 | 10Y | 372 | -47.1 | -0.127 ±0.116 | 0.736 | 69.4 | ! |
| crypto_donchian_trend@v4 | anytime_short | BTCUSD | H4 | 5Y | 78 | -6.6 | -0.084 ±0.186 | 0.755 | 16.5 | n<100 |
| crypto_donchian_trend@v4 | anytime_short | BTCUSD | H4 | 10Y | 109 | -33.4 | -0.306 ±0.174 | 0.432 | 38.4 | ! |
| crypto_donchian_trend@v4 | anytime_short | ETHUSD | H4 | 5Y | 91 | -11.7 | -0.129 ±0.181 | 0.708 | 18.3 | n<100 |
| crypto_donchian_trend@v4 | anytime_short | ETHUSD | H4 | 10Y | 150 | -54.5 | -0.363 ±0.133 | 0.379 | 57.9 | ! |

Data warnings:
- crypto_donchian_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|anytime_long|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|anytime_long|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|anytime_short|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|anytime_short|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
