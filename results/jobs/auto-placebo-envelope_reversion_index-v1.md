# JOB auto-placebo-envelope_reversion_index-v1 | placebo | envelope_reversion_index@v1 | 2026-10-14 02:44 UTC | 18 runs in 234s
Q: Does envelope_reversion_index@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 | base | 5Y | 193 | +8.7 | +0.045 ±0.073 | screen ✓ |
| envelope_reversion_index@v1 | base | 10Y | 342 | +10.8 | +0.032 ±0.053 | screen ✓ |
| envelope_reversion_index@v1 | flip | 5Y | 180 | -28.6 | -0.159 ±0.064 |  |
| envelope_reversion_index@v1 | flip | 10Y | 316 | -40.8 | -0.129 ±0.062 |  |
| envelope_reversion_index@v1 | anytime | 5Y | 2623 | -18.2 | -0.007 ±0.007 |  |
| envelope_reversion_index@v1 | anytime | 10Y | 5391 | -64.9 | -0.012 ±0.005 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 | 5Y | 159 (34 + 21 unpaired) | +0.049 | -0.148 | -0.050 | +0.018 | 0.011 | beats the placebo |
| envelope_reversion_index@v1 | 10Y | 281 (61 + 35 unpaired) | +0.055 | -0.122 | -0.033 | +0.025 | 0.008 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 (timing) | 5Y | 193 | 2623 | +0.045 | -0.007 | -0.007 | +0.016 | 0.001 | beats any moment |
| envelope_reversion_index@v1 (timing) | 10Y | 342 | 5391 | +0.032 | -0.012 | -0.011 | +0.007 | 0.001 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 | base | US500 | H4 | 5Y | 55 | +0.4 | +0.008 ±0.146 | 1.028 | 4.3 | n<100 |
| envelope_reversion_index@v1 | base | US500 | H4 | 10Y | 104 | -1.7 | -0.016 ±0.103 | 0.942 | 6.7 |  |
| envelope_reversion_index@v1 | base | NAS100 | H4 | 5Y | 63 | +6.2 | +0.099 ±0.124 | 1.461 | 2.5 | n<100 |
| envelope_reversion_index@v1 | base | NAS100 | H4 | 10Y | 110 | +6.7 | +0.061 ±0.093 | 1.266 | 4.8 |  |
| envelope_reversion_index@v1 | base | GER40 | H4 | 5Y | 75 | +2.0 | +0.027 ±0.115 | 1.116 | 4.5 | n<100 |
| envelope_reversion_index@v1 | base | GER40 | H4 | 10Y | 128 | +5.8 | +0.046 ±0.083 | 1.216 | 4.5 |  |
| envelope_reversion_index@v1 | flip | US500 | H4 | 5Y | 52 | -7.7 | -0.148 ±0.138 | 0.548 | 9.0 | n<100 |
| envelope_reversion_index@v1 | flip | US500 | H4 | 10Y | 95 | -11.9 | -0.126 ±0.122 | 0.621 | 13.3 | n<100 |
| envelope_reversion_index@v1 | flip | NAS100 | H4 | 5Y | 60 | -10.6 | -0.177 ±0.115 | 0.466 | 11.8 | n<100 |
| envelope_reversion_index@v1 | flip | NAS100 | H4 | 10Y | 103 | -14.6 | -0.142 ±0.106 | 0.579 | 15.0 |  |
| envelope_reversion_index@v1 | flip | GER40 | H4 | 5Y | 68 | -10.2 | -0.150 ±0.087 | 0.445 | 11.7 | n<100 |
| envelope_reversion_index@v1 | flip | GER40 | H4 | 10Y | 118 | -14.3 | -0.121 ±0.098 | 0.575 | 16.5 |  |
| envelope_reversion_index@v1 | anytime | US500 | H4 | 5Y | 909 | -10.7 | -0.012 ±0.011 | 0.739 | 13.0 |  |
| envelope_reversion_index@v1 | anytime | US500 | H4 | 10Y | 1874 | -38.9 | -0.021 ±0.008 | 0.598 | 41.3 |  |
| envelope_reversion_index@v1 | anytime | NAS100 | H4 | 5Y | 889 | -0.5 | -0.001 ±0.012 | 0.987 | 7.0 |  |
| envelope_reversion_index@v1 | anytime | NAS100 | H4 | 10Y | 1852 | -13.4 | -0.007 ±0.008 | 0.834 | 19.9 |  |
| envelope_reversion_index@v1 | anytime | GER40 | H4 | 5Y | 825 | -7.0 | -0.008 ±0.013 | 0.83 | 10.3 |  |
| envelope_reversion_index@v1 | anytime | GER40 | H4 | 10Y | 1665 | -12.6 | -0.008 ±0.009 | 0.853 | 16.5 |  |
