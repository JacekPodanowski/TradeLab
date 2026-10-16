# JOB auto-placebo-williams_r_trend_pullback-v1 | placebo | williams_r_trend_pullback@v1 | 2026-10-16 01:24 UTC | 18 runs in 61s
Q: Does williams_r_trend_pullback@v1's direction beat a random direction at the same moments and distances?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 | base | 5Y | 528 | +15.4 | +0.029 ±0.100 |  |
| williams_r_trend_pullback@v1 | base | 10Y | 962 | +11.8 | +0.012 ±0.073 |  |
| williams_r_trend_pullback@v1 | flip | 5Y | 508 | -28.2 | -0.055 ±0.076 |  |
| williams_r_trend_pullback@v1 | flip | 10Y | 916 | -102.1 | -0.111 ±0.057 |  |
| williams_r_trend_pullback@v1 | anytime | 5Y | 1025 | +37.5 | +0.037 ±0.071 | screen ✓ |
| williams_r_trend_pullback@v1 | anytime | 10Y | 1930 | +25.0 | +0.013 ±0.052 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 | 5Y | 436 (92 + 72 unpaired) | +0.013 | -0.049 | -0.019 | +0.068 | 0.261 | no better than a random direction |
| williams_r_trend_pullback@v1 | 10Y | 783 (179 + 133 unpaired) | -0.034 | -0.109 | -0.072 | -0.007 | 0.156 | no better than a random direction |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's.
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 (timing) | 5Y | 528 | 1025 | +0.029 | +0.037 | +0.034 | +0.103 | 0.545 | no better than any moment its filters allow |
| williams_r_trend_pullback@v1 (timing) | 10Y | 962 | 1930 | +0.012 | +0.013 | +0.011 | +0.065 | 0.490 | no better than any moment its filters allow |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| williams_r_trend_pullback@v1 | base | XAUUSD | H4 | 5Y | 208 | +19.4 | +0.093 ±0.148 | 1.189 | 23.7 |  |
| williams_r_trend_pullback@v1 | base | XAUUSD | H4 | 10Y | 381 | +14.4 | +0.038 ±0.110 | 1.073 | 28.6 |  |
| williams_r_trend_pullback@v1 | base | EURUSD | H4 | 5Y | 169 | -15.8 | -0.094 ±0.167 | 0.831 | 24.0 |  |
| williams_r_trend_pullback@v1 | base | EURUSD | H4 | 10Y | 322 | -17.9 | -0.056 ±0.120 | 0.898 | 27.3 |  |
| williams_r_trend_pullback@v1 | base | BTCUSD | H4 | 5Y | 151 | +11.8 | +0.078 ±0.214 | 1.15 | 11.0 |  |
| williams_r_trend_pullback@v1 | base | BTCUSD | H4 | 10Y | 259 | +15.4 | +0.059 ±0.155 | 1.112 | 21.7 | ! |
| williams_r_trend_pullback@v1 | flip | XAUUSD | H4 | 5Y | 203 | -30.8 | -0.152 ±0.121 | 0.721 | 39.3 |  |
| williams_r_trend_pullback@v1 | flip | XAUUSD | H4 | 10Y | 362 | -54.7 | -0.151 ±0.090 | 0.722 | 60.0 |  |
| williams_r_trend_pullback@v1 | flip | EURUSD | H4 | 5Y | 159 | +10.3 | +0.065 ±0.134 | 1.157 | 14.3 |  |
| williams_r_trend_pullback@v1 | flip | EURUSD | H4 | 10Y | 304 | +7.4 | +0.024 ±0.098 | 1.055 | 18.8 |  |
| williams_r_trend_pullback@v1 | flip | BTCUSD | H4 | 5Y | 146 | -7.7 | -0.053 ±0.144 | 0.888 | 15.3 |  |
| williams_r_trend_pullback@v1 | flip | BTCUSD | H4 | 10Y | 250 | -54.8 | -0.219 ±0.112 | 0.615 | 59.1 | ! |
| williams_r_trend_pullback@v1 | anytime | XAUUSD | H4 | 5Y | 385 | +37.6 | +0.098 ±0.108 | 1.224 | 18.9 |  |
| williams_r_trend_pullback@v1 | anytime | XAUUSD | H4 | 10Y | 726 | +34.0 | +0.047 ±0.082 | 1.1 | 30.5 |  |
| williams_r_trend_pullback@v1 | anytime | EURUSD | H4 | 5Y | 313 | -26.7 | -0.085 ±0.110 | 0.823 | 31.1 |  |
| williams_r_trend_pullback@v1 | anytime | EURUSD | H4 | 10Y | 646 | -47.5 | -0.074 ±0.077 | 0.846 | 56.6 |  |
| williams_r_trend_pullback@v1 | anytime | BTCUSD | H4 | 5Y | 327 | +26.6 | +0.081 ±0.148 | 1.169 | 12.6 |  |
| williams_r_trend_pullback@v1 | anytime | BTCUSD | H4 | 10Y | 558 | +38.6 | +0.069 ±0.113 | 1.134 | 29.1 | ! |

Data warnings:
- williams_r_trend_pullback@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- williams_r_trend_pullback@v1|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
