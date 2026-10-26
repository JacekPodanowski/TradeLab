# JOB auto-placebo-band_ibs_daily_reversion-v1 | placebo | band_ibs_daily_reversion@v1 | 2026-10-26 19:04 UTC | 12 runs in 46s
Q: Does band_ibs_daily_reversion@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | 5Y | 159 | +8.8 | +0.055 ±0.041 | screen ✓ |
| band_ibs_daily_reversion@v1 | base | 10Y | 289 | +10.8 | +0.037 ±0.032 | screen ✓ |
| band_ibs_daily_reversion@v1 | flip | 5Y | 153 | -13.8 | -0.090 ±0.032 |  |
| band_ibs_daily_reversion@v1 | flip | 10Y | 275 | -23.7 | -0.086 ±0.028 |  |
| band_ibs_daily_reversion@v1 | anytime | 5Y | 541 | +16.1 | +0.030 ±0.024 | screen ✓ |
| band_ibs_daily_reversion@v1 | anytime | 10Y | 1035 | +15.4 | +0.015 ±0.017 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | 5Y | 153 (6 + 0 unpaired) | +0.039 | -0.090 | -0.026 | +0.009 | 0.002 | beats the placebo |
| band_ibs_daily_reversion@v1 | 10Y | 275 (14 + 0 unpaired) | +0.029 | -0.086 | -0.028 | +0.002 | 0.002 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 (timing) | 5Y | 159 | 541 | +0.055 | +0.030 | +0.029 | +0.065 | 0.121 | no better than any moment its filters allow |
| band_ibs_daily_reversion@v1 (timing) | 10Y | 289 | 1035 | +0.037 | +0.015 | +0.015 | +0.042 | 0.090 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | NAS100 | H4 | 5Y | 82 | +5.0 | +0.061 ±0.051 | 1.806 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | base | NAS100 | H4 | 10Y | 152 | +9.0 | +0.059 ±0.041 | 1.716 | 2.3 |  |
| band_ibs_daily_reversion@v1 | base | US500 | H4 | 5Y | 77 | +3.8 | +0.050 ±0.066 | 1.479 | 1.9 | n<100 |
| band_ibs_daily_reversion@v1 | base | US500 | H4 | 10Y | 137 | +1.9 | +0.014 ±0.051 | 1.111 | 4.4 |  |
| band_ibs_daily_reversion@v1 | flip | NAS100 | H4 | 5Y | 80 | -6.8 | -0.086 ±0.042 | 0.387 | 7.6 | n<100 |
| band_ibs_daily_reversion@v1 | flip | NAS100 | H4 | 10Y | 147 | -14.9 | -0.102 ±0.036 | 0.371 | 14.9 |  |
| band_ibs_daily_reversion@v1 | flip | US500 | H4 | 5Y | 73 | -7.0 | -0.096 ±0.049 | 0.393 | 7.0 | n<100 |
| band_ibs_daily_reversion@v1 | flip | US500 | H4 | 10Y | 128 | -8.8 | -0.069 ±0.045 | 0.557 | 8.8 |  |
| band_ibs_daily_reversion@v1 | anytime | NAS100 | H4 | 5Y | 276 | +8.5 | +0.031 ±0.035 | 1.295 | 3.7 |  |
| band_ibs_daily_reversion@v1 | anytime | NAS100 | H4 | 10Y | 534 | +12.3 | +0.023 ±0.024 | 1.228 | 5.0 |  |
| band_ibs_daily_reversion@v1 | anytime | US500 | H4 | 5Y | 265 | +7.6 | +0.029 ±0.033 | 1.285 | 3.3 |  |
| band_ibs_daily_reversion@v1 | anytime | US500 | H4 | 10Y | 501 | +3.1 | +0.006 ±0.024 | 1.058 | 8.5 |  |
