# JOB auto-placebo-crypto_donchian_trend-v2 | placebo | crypto_donchian_trend@v2 | 2026-10-26 19:08 UTC | 12 runs in 32s
Q: Does crypto_donchian_trend@v2's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| crypto_donchian_trend@v2 | base | 5Y | 75 | +40.4 | +0.539 ±0.482 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 10Y | 126 | +67.8 | +0.538 ±0.388 | screen ✓ |
| crypto_donchian_trend@v2 | flip | 5Y | 124 | -12.3 | -0.099 ±0.153 |  |
| crypto_donchian_trend@v2 | flip | 10Y | 218 | -83.8 | -0.384 ±0.120 |  |
| crypto_donchian_trend@v2 | anytime | 5Y | 483 | -9.4 | -0.019 ±0.092 |  |
| crypto_donchian_trend@v2 | anytime | 10Y | 784 | -75.1 | -0.096 ±0.081 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v2 | 5Y | 73 (2 + 51 unpaired) | +0.575 | -0.082 | +0.247 | +0.573 | 0.049 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| crypto_donchian_trend@v2 | 10Y | 116 (10 + 102 unpaired) | +0.646 | -0.337 | +0.154 | +0.419 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v2 (timing) | 5Y | 75 | 483 | +0.539 | -0.019 | -0.029 | +0.210 | 0.001 | too few to conclude |
| crypto_donchian_trend@v2 (timing) | 10Y | 126 | 784 | +0.538 | -0.096 | -0.097 | +0.100 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 5Y | 41 | +14.9 | +0.364 ±0.677 | 1.585 | 7.3 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 10Y | 68 | +40.0 | +0.589 ±0.591 | 1.894 | 9.6 | n<100 ! |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 5Y | 34 | +25.5 | +0.749 ±0.688 | 2.643 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 10Y | 58 | +27.8 | +0.479 ±0.484 | 1.887 | 10.5 | n<100 ! |
| crypto_donchian_trend@v2 | flip | BTCUSD | H4 | 5Y | 61 | -5.4 | -0.088 ±0.220 | 0.839 | 10.8 | n<100 |
| crypto_donchian_trend@v2 | flip | BTCUSD | H4 | 10Y | 110 | -42.0 | -0.382 ±0.176 | 0.484 | 46.5 | ! |
| crypto_donchian_trend@v2 | flip | ETHUSD | H4 | 5Y | 63 | -6.9 | -0.110 ±0.213 | 0.798 | 13.7 | n<100 |
| crypto_donchian_trend@v2 | flip | ETHUSD | H4 | 10Y | 108 | -41.8 | -0.387 ±0.162 | 0.455 | 48.4 | ! |
| crypto_donchian_trend@v2 | anytime | BTCUSD | H4 | 5Y | 259 | -11.3 | -0.044 ±0.118 | 0.878 | 19.3 |  |
| crypto_donchian_trend@v2 | anytime | BTCUSD | H4 | 10Y | 412 | -28.1 | -0.068 ±0.112 | 0.838 | 45.8 | ! |
| crypto_donchian_trend@v2 | anytime | ETHUSD | H4 | 5Y | 224 | +1.9 | +0.009 ±0.144 | 1.022 | 12.9 |  |
| crypto_donchian_trend@v2 | anytime | ETHUSD | H4 | 10Y | 372 | -47.1 | -0.127 ±0.116 | 0.736 | 69.4 | ! |

Data warnings:
- crypto_donchian_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
