# JOB auto-placebo-gold_btc_dual_mom-v1 | placebo | gold_btc_dual_mom@v1 | 2026-10-20 16:52 UTC | 12 runs in 42s
Q: Does gold_btc_dual_mom@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 | base | 5Y | 242 | +15.8 | +0.065 ±0.071 | screen ✓ |
| gold_btc_dual_mom@v1 | base | 10Y | 409 | +17.3 | +0.042 ±0.060 | screen ✓ |
| gold_btc_dual_mom@v1 | flip | 5Y | 242 | -29.3 | -0.121 ±0.068 |  |
| gold_btc_dual_mom@v1 | flip | 10Y | 409 | -63.0 | -0.154 ±0.052 |  |
| gold_btc_dual_mom@v1 | anytime | 5Y | 891 | +11.2 | +0.013 ±0.030 |  |
| gold_btc_dual_mom@v1 | anytime | 10Y | 1652 | -22.6 | -0.014 ±0.022 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 | 5Y | 191 (51 + 51 unpaired) | +0.027 | -0.102 | -0.037 | +0.042 | 0.087 | no better than a random direction; weak pairing: over 20% of trades unpaired (positions block later signals) |
| gold_btc_dual_mom@v1 | 10Y | 354 (55 + 55 unpaired) | +0.023 | -0.152 | -0.066 | -0.012 | 0.004 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 (timing) | 5Y | 242 | 891 | +0.065 | +0.013 | +0.011 | +0.064 | 0.045 | beats any moment |
| gold_btc_dual_mom@v1 (timing) | 10Y | 409 | 1652 | +0.042 | -0.014 | -0.019 | +0.020 | 0.006 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 | base | XAUUSD | H4 | 5Y | 115 | +19.1 | +0.166 ±0.100 | 1.929 | 3.1 |  |
| gold_btc_dual_mom@v1 | base | XAUUSD | H4 | 10Y | 171 | +19.0 | +0.111 ±0.083 | 1.565 | 5.3 |  |
| gold_btc_dual_mom@v1 | base | BTCUSD | H4 | 5Y | 127 | -3.3 | -0.026 ±0.100 | 0.905 | 10.9 |  |
| gold_btc_dual_mom@v1 | base | BTCUSD | H4 | 10Y | 238 | -1.7 | -0.007 ±0.083 | 0.975 | 11.9 | ! |
| gold_btc_dual_mom@v1 | flip | XAUUSD | H4 | 5Y | 115 | -24.5 | -0.213 ±0.095 | 0.424 | 25.6 |  |
| gold_btc_dual_mom@v1 | flip | XAUUSD | H4 | 10Y | 171 | -26.0 | -0.152 ±0.077 | 0.532 | 29.3 |  |
| gold_btc_dual_mom@v1 | flip | BTCUSD | H4 | 5Y | 127 | -4.8 | -0.038 ±0.096 | 0.862 | 8.5 |  |
| gold_btc_dual_mom@v1 | flip | BTCUSD | H4 | 10Y | 238 | -37.0 | -0.155 ±0.071 | 0.544 | 39.0 | ! |
| gold_btc_dual_mom@v1 | anytime | XAUUSD | H4 | 5Y | 448 | +18.0 | +0.040 ±0.040 | 1.264 | 12.5 |  |
| gold_btc_dual_mom@v1 | anytime | XAUUSD | H4 | 10Y | 904 | +8.8 | +0.010 ±0.027 | 1.062 | 20.5 |  |
| gold_btc_dual_mom@v1 | anytime | BTCUSD | H4 | 5Y | 443 | -6.8 | -0.015 ±0.045 | 0.92 | 13.5 |  |
| gold_btc_dual_mom@v1 | anytime | BTCUSD | H4 | 10Y | 748 | -31.4 | -0.042 ±0.037 | 0.808 | 39.4 | ! |

Data warnings:
- gold_btc_dual_mom@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
