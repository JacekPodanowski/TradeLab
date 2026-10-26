# JOB auto-placebo-xauusd_forecast_to_fill-v1 | placebo | xauusd_forecast_to_fill@v1 | 2026-10-23 00:29 UTC | 6 runs in 30s
Q: Does xauusd_forecast_to_fill@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 | base | 5Y | 454 | +39.3 | +0.087 ±0.088 | screen ✓ |
| xauusd_forecast_to_fill@v1 | base | 10Y | 835 | +32.0 | +0.038 ±0.066 | screen ✓ |
| xauusd_forecast_to_fill@v1 | flip | 5Y | 523 | -74.8 | -0.143 ±0.067 |  |
| xauusd_forecast_to_fill@v1 | flip | 10Y | 948 | -96.0 | -0.101 ±0.057 |  |
| xauusd_forecast_to_fill@v1 | anytime | 5Y | 922 | +43.8 | +0.047 ±0.047 | screen ✓ |
| xauusd_forecast_to_fill@v1 | anytime | 10Y | 1882 | +36.6 | +0.019 ±0.032 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 | 5Y | 81 (373 + 442 unpaired) | +0.179 | -0.184 | -0.008 | +0.173 | 0.045 | too few to conclude; weak pairing: over 20% of trades unpaired (positions block later signals) |
| xauusd_forecast_to_fill@v1 | 10Y | 149 (686 + 799 unpaired) | +0.039 | -0.108 | -0.035 | +0.090 | 0.174 | no better than a random direction; weak pairing: over 20% of trades unpaired (positions block later signals) |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 (timing) | 5Y | 454 | 922 | +0.086 | +0.048 | +0.046 | +0.094 | 0.079 | no better than any moment its filters allow |
| xauusd_forecast_to_fill@v1 (timing) | 10Y | 835 | 1882 | +0.038 | +0.019 | +0.021 | +0.056 | 0.193 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_forecast_to_fill@v1 | base | XAUUSD | H4 | 5Y | 454 | +39.3 | +0.087 ±0.088 | 1.243 | 18.7 |  |
| xauusd_forecast_to_fill@v1 | base | XAUUSD | H4 | 10Y | 835 | +32.0 | +0.038 ±0.066 | 1.101 | 35.6 |  |
| xauusd_forecast_to_fill@v1 | flip | XAUUSD | H4 | 5Y | 523 | -74.8 | -0.143 ±0.067 | 0.671 | 83.9 |  |
| xauusd_forecast_to_fill@v1 | flip | XAUUSD | H4 | 10Y | 948 | -96.0 | -0.101 ±0.057 | 0.76 | 102.9 |  |
| xauusd_forecast_to_fill@v1 | anytime | XAUUSD | H4 | 5Y | 922 | +43.8 | +0.047 ±0.047 | 1.201 | 22.4 |  |
| xauusd_forecast_to_fill@v1 | anytime | XAUUSD | H4 | 10Y | 1882 | +36.6 | +0.019 ±0.032 | 1.083 | 38.0 |  |
