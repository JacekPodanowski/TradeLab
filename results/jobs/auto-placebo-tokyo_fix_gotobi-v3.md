# JOB auto-placebo-tokyo_fix_gotobi-v3 | placebo | tokyo_fix_gotobi@v3 | 2026-10-15 12:45 UTC | 18 runs in 74s
Q: Does tokyo_fix_gotobi@v3's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v3 | base | 5Y | 873 | +138.6 | +0.159 ±0.035 | screen ✓ |
| tokyo_fix_gotobi@v3 | base | 10Y | 1755 | +135.3 | +0.077 ±0.022 | screen ✓ |
| tokyo_fix_gotobi@v3 | flip | 5Y | 873 | -311.7 | -0.357 ±0.029 |  |
| tokyo_fix_gotobi@v3 | flip | 10Y | 1755 | -510.0 | -0.291 ±0.019 |  |
| tokyo_fix_gotobi@v3 | anytime | 5Y | 873 | +138.6 | +0.159 ±0.035 | screen ✓ |
| tokyo_fix_gotobi@v3 | anytime | 10Y | 1755 | +135.3 | +0.077 ±0.022 | screen ✓ |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v3 | 5Y | 873 | +0.159 | -0.357 | -0.100 | -0.064 | 0.001 | beats the placebo |
| tokyo_fix_gotobi@v3 | 10Y | 1755 | +0.077 | -0.291 | -0.107 | -0.085 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v3 (timing) | 5Y | 873 | 873 | +0.159 | +0.159 | +0.159 | +0.159 | 1.000 | no better than any moment its filters allow |
| tokyo_fix_gotobi@v3 (timing) | 10Y | 1755 | 1755 | +0.077 | +0.077 | +0.077 | +0.077 | 1.000 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi@v3 | base | USDJPY | M5 | 5Y | 291 | +55.0 | +0.189 ±0.062 | 2.213 | 3.7 |  |
| tokyo_fix_gotobi@v3 | base | USDJPY | M5 | 10Y | 585 | +60.5 | +0.103 ±0.037 | 1.697 | 6.2 |  |
| tokyo_fix_gotobi@v3 | base | EURJPY | M5 | 5Y | 291 | +46.7 | +0.160 ±0.056 | 2.147 | 3.9 |  |
| tokyo_fix_gotobi@v3 | base | EURJPY | M5 | 10Y | 585 | +43.5 | +0.074 ±0.036 | 1.471 | 8.5 |  |
| tokyo_fix_gotobi@v3 | base | GBPJPY | M5 | 5Y | 291 | +36.9 | +0.127 ±0.065 | 1.654 | 9.2 |  |
| tokyo_fix_gotobi@v3 | base | GBPJPY | M5 | 10Y | 585 | +31.3 | +0.053 ±0.043 | 1.255 | 13.5 |  |
| tokyo_fix_gotobi@v3 | flip | USDJPY | M5 | 5Y | 291 | -96.6 | -0.332 ±0.051 | 0.208 | 96.6 |  |
| tokyo_fix_gotobi@v3 | flip | USDJPY | M5 | 10Y | 585 | -153.1 | -0.262 ±0.032 | 0.225 | 153.1 |  |
| tokyo_fix_gotobi@v3 | flip | EURJPY | M5 | 5Y | 291 | -100.4 | -0.345 ±0.047 | 0.158 | 100.7 |  |
| tokyo_fix_gotobi@v3 | flip | EURJPY | M5 | 10Y | 585 | -158.5 | -0.271 ±0.032 | 0.213 | 158.8 |  |
| tokyo_fix_gotobi@v3 | flip | GBPJPY | M5 | 5Y | 291 | -114.6 | -0.394 ±0.053 | 0.164 | 115.2 |  |
| tokyo_fix_gotobi@v3 | flip | GBPJPY | M5 | 10Y | 585 | -198.4 | -0.339 ±0.036 | 0.19 | 198.9 |  |
| tokyo_fix_gotobi@v3 | anytime | USDJPY | M5 | 5Y | 291 | +55.0 | +0.189 ±0.062 | 2.213 | 3.7 |  |
| tokyo_fix_gotobi@v3 | anytime | USDJPY | M5 | 10Y | 585 | +60.5 | +0.103 ±0.037 | 1.697 | 6.2 |  |
| tokyo_fix_gotobi@v3 | anytime | EURJPY | M5 | 5Y | 291 | +46.7 | +0.160 ±0.056 | 2.147 | 3.9 |  |
| tokyo_fix_gotobi@v3 | anytime | EURJPY | M5 | 10Y | 585 | +43.5 | +0.074 ±0.036 | 1.471 | 8.5 |  |
| tokyo_fix_gotobi@v3 | anytime | GBPJPY | M5 | 5Y | 291 | +36.9 | +0.127 ±0.065 | 1.654 | 9.2 |  |
| tokyo_fix_gotobi@v3 | anytime | GBPJPY | M5 | 10Y | 585 | +31.3 | +0.053 ±0.043 | 1.255 | 13.5 |  |
