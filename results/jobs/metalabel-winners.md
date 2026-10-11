# JOB metalabel-winners | metalabel | index_orb@v2, supertrend_ema200_trend@v4 | 2026-10-11 12:44 UTC | 5 runs in 99s
Q: Can a shallow model skip the trading winners' losing trades before they open (T-79)? Each skipped trade saves its whole round trip.
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
metalabel: a shallow model (bagged depth-2 trees on R) learns from each trade's features when it opened which trades to skip (research/metalabel.py); every trade is judged once by a model trained on the other 5 of 6 time groups, purged and embargoed. `kept` = the trades it takes, `skipped` = the ones it would skip; `paths` = the CPCV paths (every 2 of 6 groups) on which the kept trades' total R beats all the trades'. It helps when the skipped trades lose beyond the noise (decide.verdict_avoid) on most paths and the kept trades earn (screen ✓); `+meta` is counted for the evolver's FDR.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| supertrend_ema200_trend@v4 | base | 10Y | 1312 | +223.3 | +0.170 ±0.093 | screen ✓ |

## Meta-label model: out of sample (tracks pooled)
| strategy | period | trades | all mean R ±90% | kept N | kept mean R ±90% | skipped N | skipped mean R ±90% | R added | paths better | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | 10Y | 1676 | +0.155 ±0.091 | 1442 | +0.136 ±0.096 screen ✓ | 234 | +0.272 ±0.277 | -63.6 | 0/5 | no help: the skipped trades don't clearly lose |
| | | reads: body 18, trend 18, range20 14, range100 14, vol 11 | | | | | | | | |
| supertrend_ema200_trend@v4 | 10Y | 1312 | +0.170 ±0.093 | 1047 | +0.203 ±0.109 screen ✓ | 265 | +0.042 ±0.169 | -11.0 | 1/5 | no help: the skipped trades don't clearly lose |
| | | reads: vol 18, side 17, range100 15, trend 10, range20 8 | | | | | | | | |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| supertrend_ema200_trend@v4 | base | BTCUSD | H1 | 10Y | 429 | +96.2 | +0.224 ±0.199 | 1.388 | 20.8 | ! |
| supertrend_ema200_trend@v4 | base | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v4 | base | XAUUSD | H1 | 10Y | 485 | +73.1 | +0.151 ±0.132 | 1.303 | 23.3 |  |
| supertrend_ema200_trend@v4 | base | XAUUSD | H4 | 10Y | 216 | +19.3 | +0.089 ±0.174 | 1.181 | 16.7 |  |

Data warnings:
- supertrend_ema200_trend@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
