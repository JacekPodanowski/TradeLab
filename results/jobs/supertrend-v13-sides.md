# JOB supertrend-v13-sides | filter | supertrend_ema200_trend@v13 | 2026-10-18 08:56 UTC | 36 runs in 273s
Q: Do supertrend v13's gated shorts (a year down more than 10%) earn, or do its longs carry the edge?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | 3Y | 436 | +130.0 | +0.298 ±0.127 | +3.70 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 5Y | 512 | +139.8 | +0.273 ±0.116 | +3.71 | screen ✓ |
| supertrend_ema200_trend@v13 | base | 10Y | 815 | +220.5 | +0.271 ±0.105 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v13 | +long_only | 3Y | 414 | +119.7 | +0.289 ±0.131 | +3.53 | screen ✓ |
| supertrend_ema200_trend@v13 | +long_only | 5Y | 431 | +122.2 | +0.284 ±0.127 | +3.57 | screen ✓ |
| supertrend_ema200_trend@v13 | +long_only | 10Y | 686 | +183.3 | +0.267 ±0.107 | +3.82 | screen ✓ |
| supertrend_ema200_trend@v13 | -long_only | 3Y | 22 | +10.3 | +0.470 ±0.542 | +1.21 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | 5Y | 81 | +17.6 | +0.217 | +1.17 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | 10Y | 129 | +37.1 | +0.288 ±0.350 | +1.32 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 3Y | 153 | +36.9 | +0.241 ±0.230 | 1.609 | 5.6 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 5Y | 193 | +47.3 | +0.245 ±0.204 | 1.629 | 5.6 |  |
| supertrend_ema200_trend@v13 | base | BTCUSD | H1 | 10Y | 327 | +71.3 | +0.218 ±0.180 | 1.489 | 18.2 | ! |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 3Y | 66 | +23.2 | +0.351 ±0.400 | 1.997 | 4.0 | n<100 |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v13 | base | BTCUSD | H4 | 10Y | 153 | +46.5 | +0.304 ±0.281 | 1.735 | 8.5 | ! |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 3Y | 143 | +37.2 | +0.260 ±0.177 | 1.713 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H1 | 10Y | 220 | +54.4 | +0.247 ±0.144 | 1.681 | 6.3 |  |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 3Y | 74 | +32.7 | +0.441 ±0.302 | 2.473 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base | XAUUSD | H4 | 10Y | 115 | +48.3 | +0.420 ±0.285 | 2.329 | 5.7 |  |
| supertrend_ema200_trend@v13 | +long_only | BTCUSD | H1 | 3Y | 138 | +30.2 | +0.219 ±0.246 | 1.542 | 5.6 |  |
| supertrend_ema200_trend@v13 | +long_only | BTCUSD | H1 | 5Y | 144 | +30.2 | +0.209 ±0.237 | 1.527 | 5.6 |  |
| supertrend_ema200_trend@v13 | +long_only | BTCUSD | H1 | 10Y | 250 | +37.0 | +0.148 ±0.187 | 1.32 | 15.1 | ! |
| supertrend_ema200_trend@v13 | +long_only | BTCUSD | H4 | 3Y | 59 | +19.6 | +0.332 ±0.433 | 1.885 | 4.0 | n<100 |
| supertrend_ema200_trend@v13 | +long_only | BTCUSD | H4 | 5Y | 60 | +19.0 | +0.317 ±0.426 | 1.836 | 4.2 | n<100 |
| supertrend_ema200_trend@v13 | +long_only | BTCUSD | H4 | 10Y | 106 | +40.9 | +0.386 ±0.311 | 2.026 | 5.0 | ! |
| supertrend_ema200_trend@v13 | +long_only | XAUUSD | H1 | 3Y | 143 | +37.2 | +0.260 ±0.177 | 1.713 | 5.5 |  |
| supertrend_ema200_trend@v13 | +long_only | XAUUSD | H1 | 5Y | 150 | +40.6 | +0.271 ±0.173 | 1.747 | 5.5 |  |
| supertrend_ema200_trend@v13 | +long_only | XAUUSD | H1 | 10Y | 217 | +56.6 | +0.261 ±0.146 | 1.728 | 5.5 |  |
| supertrend_ema200_trend@v13 | +long_only | XAUUSD | H4 | 3Y | 74 | +32.7 | +0.441 ±0.302 | 2.473 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +long_only | XAUUSD | H4 | 5Y | 77 | +32.4 | +0.421 ±0.293 | 2.384 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | +long_only | XAUUSD | H4 | 10Y | 113 | +48.9 | +0.433 ±0.289 | 2.366 | 5.3 |  |
| supertrend_ema200_trend@v13 | -long_only | BTCUSD | H1 | 3Y | 15 | +6.7 | +0.450 ±0.652 | 2.352 | 2.2 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | BTCUSD | H1 | 5Y | 49 | +17.1 | +0.349 ±0.403 | 1.955 | 4.2 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | BTCUSD | H1 | 10Y | 77 | +34.3 | +0.445 ±0.461 | 2.139 | 10.3 | n<100 ! |
| supertrend_ema200_trend@v13 | -long_only | BTCUSD | H4 | 3Y | 7 | +3.6 | +0.512 ±1.053 | 4.22 | 1.1 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | BTCUSD | H4 | 5Y | 29 | +2.6 | +0.091 ±0.407 | 1.237 | 4.9 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | BTCUSD | H4 | 10Y | 47 | +5.6 | +0.119 ±0.594 | 1.239 | 9.0 | n<100 ! |
| supertrend_ema200_trend@v13 | -long_only | XAUUSD | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | XAUUSD | H1 | 5Y | 2 | -1.8 | -0.880 ±0.224 | 0.0 | 1.8 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | XAUUSD | H1 | 10Y | 3 | -2.2 | -0.717 ±0.297 | 0.0 | 2.2 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | XAUUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | XAUUSD | H4 | 5Y | 1 | -0.4 | -0.404 | 0.0 | 0.4 | n<100 |
| supertrend_ema200_trend@v13 | -long_only | XAUUSD | H4 | 10Y | 2 | -0.6 | -0.284 ±0.197 | 0.0 | 0.6 | n<100 |

Data warnings:
- supertrend_ema200_trend@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+long_only|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|+long_only|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-long_only|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|-long_only|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
