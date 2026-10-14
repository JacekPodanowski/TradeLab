# JOB auto-placebo-gold_h4_donchian_2r-v1 | placebo | gold_h4_donchian_2r@v1 | 2026-10-14 00:56 UTC | 6 runs in 22s
Q: Does gold_h4_donchian_2r@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | base | 5Y | 226 | +25.5 | +0.113 ±0.107 | screen ✓ |
| gold_h4_donchian_2r@v1 | base | 10Y | 405 | +26.5 | +0.066 ±0.081 | screen ✓ |
| gold_h4_donchian_2r@v1 | flip | 5Y | 229 | -43.6 | -0.190 ±0.107 |  |
| gold_h4_donchian_2r@v1 | flip | 10Y | 411 | -66.7 | -0.162 ±0.080 |  |
| gold_h4_donchian_2r@v1 | anytime | 5Y | 784 | +51.9 | +0.066 ±0.058 | screen ✓ |
| gold_h4_donchian_2r@v1 | anytime | 10Y | 1515 | +3.5 | +0.002 ±0.042 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | 5Y | 225 (1 + 4 unpaired) | +0.118 | -0.194 | -0.039 | +0.074 | 0.013 | beats the placebo |
| gold_h4_donchian_2r@v1 | 10Y | 404 (1 + 7 unpaired) | +0.068 | -0.162 | -0.047 | +0.036 | 0.013 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 (timing) | 5Y | 226 | 784 | +0.113 | +0.066 | +0.066 | +0.153 | 0.207 | no better than any moment its filters allow |
| gold_h4_donchian_2r@v1 (timing) | 10Y | 405 | 1515 | +0.066 | +0.002 | +0.004 | +0.074 | 0.077 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | base | XAUUSD | H4 | 5Y | 226 | +25.5 | +0.113 ±0.107 | 1.26 | 16.7 |  |
| gold_h4_donchian_2r@v1 | base | XAUUSD | H4 | 10Y | 405 | +26.5 | +0.066 ±0.081 | 1.143 | 27.4 |  |
| gold_h4_donchian_2r@v1 | flip | XAUUSD | H4 | 5Y | 229 | -43.6 | -0.190 ±0.107 | 0.681 | 56.0 |  |
| gold_h4_donchian_2r@v1 | flip | XAUUSD | H4 | 10Y | 411 | -66.7 | -0.162 ±0.080 | 0.721 | 67.7 |  |
| gold_h4_donchian_2r@v1 | anytime | XAUUSD | H4 | 5Y | 784 | +51.9 | +0.066 ±0.058 | 1.144 | 25.2 |  |
| gold_h4_donchian_2r@v1 | anytime | XAUUSD | H4 | 10Y | 1515 | +3.5 | +0.002 ±0.042 | 1.005 | 71.1 |  |
