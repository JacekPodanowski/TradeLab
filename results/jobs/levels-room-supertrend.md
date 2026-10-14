# JOB levels-room-supertrend | filter | supertrend_ema200_trend@v7 | 2026-10-14 12:52 UTC | 24 runs in 147s
Q: Does supertrend_ema200_trend@v7 do better with 2 ATR of room to the next level in the trade's direction?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | 5Y | 755 | +105.9 | +0.140 ±0.110 | screen ✓ |
| supertrend_ema200_trend@v7 | base | 10Y | 1312 | +224.7 | +0.171 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v7 | +room_2atr | 5Y | 34 | -0.1 | -0.003 | n<100 |
| supertrend_ema200_trend@v7 | +room_2atr | 10Y | 55 | -2.6 | -0.048 ±0.423 | n<100 |
| supertrend_ema200_trend@v7 | -room_2atr | 5Y | 678 | +93.6 | +0.138 ±0.115 | screen ✓ |
| supertrend_ema200_trend@v7 | -room_2atr | 10Y | 1180 | +188.4 | +0.160 ±0.098 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base | BTCUSD | H1 | 5Y | 282 | +46.4 | +0.165 ±0.217 | 1.304 | 19.2 |  |
| supertrend_ema200_trend@v7 | base | BTCUSD | H1 | 10Y | 429 | +96.9 | +0.226 ±0.198 | 1.392 | 20.8 | ! |
| supertrend_ema200_trend@v7 | base | BTCUSD | H4 | 5Y | 118 | -0.7 | -0.006 ±0.223 | 0.989 | 17.3 |  |
| supertrend_ema200_trend@v7 | base | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v7 | base | XAUUSD | H1 | 5Y | 251 | +41.5 | +0.166 ±0.164 | 1.347 | 22.1 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H1 | 10Y | 485 | +73.9 | +0.152 ±0.132 | 1.308 | 22.2 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H4 | 5Y | 104 | +18.6 | +0.179 ±0.262 | 1.374 | 10.4 |  |
| supertrend_ema200_trend@v7 | base | XAUUSD | H4 | 10Y | 216 | +19.2 | +0.089 ±0.174 | 1.18 | 16.7 |  |
| supertrend_ema200_trend@v7 | +room_2atr | BTCUSD | H1 | 5Y | 16 | -9.5 | -0.593 ±0.252 | 0.131 | 9.5 | n<100 |
| supertrend_ema200_trend@v7 | +room_2atr | BTCUSD | H1 | 10Y | 22 | -15.5 | -0.705 ±0.199 | 0.085 | 15.5 | n<100 ! |
| supertrend_ema200_trend@v7 | +room_2atr | BTCUSD | H4 | 5Y | 3 | -2.7 | -0.902 ±0.238 | 0.0 | 2.7 | n<100 |
| supertrend_ema200_trend@v7 | +room_2atr | BTCUSD | H4 | 10Y | 6 | -3.4 | -0.574 ±0.344 | 0.09 | 3.4 | n<100 ! |
| supertrend_ema200_trend@v7 | +room_2atr | XAUUSD | H1 | 5Y | 14 | +11.6 | +0.828 ±1.037 | 2.767 | 2.2 | n<100 |
| supertrend_ema200_trend@v7 | +room_2atr | XAUUSD | H1 | 10Y | 23 | +18.7 | +0.812 ±0.918 | 2.774 | 2.2 | n<100 |
| supertrend_ema200_trend@v7 | +room_2atr | XAUUSD | H4 | 5Y | 1 | +0.5 | +0.474 | - | 0.0 | n<100 |
| supertrend_ema200_trend@v7 | +room_2atr | XAUUSD | H4 | 10Y | 4 | -2.4 | -0.591 ±0.589 | 0.167 | 2.8 | n<100 |
| supertrend_ema200_trend@v7 | -room_2atr | BTCUSD | H1 | 5Y | 255 | +61.6 | +0.242 ±0.237 | 1.456 | 18.4 |  |
| supertrend_ema200_trend@v7 | -room_2atr | BTCUSD | H1 | 10Y | 384 | +109.6 | +0.285 ±0.217 | 1.505 | 18.4 | ! |
| supertrend_ema200_trend@v7 | -room_2atr | BTCUSD | H4 | 5Y | 109 | -5.3 | -0.048 ±0.223 | 0.906 | 20.1 |  |
| supertrend_ema200_trend@v7 | -room_2atr | BTCUSD | H4 | 10Y | 166 | +27.0 | +0.163 ±0.276 | 1.283 | 20.1 | ! |
| supertrend_ema200_trend@v7 | -room_2atr | XAUUSD | H1 | 5Y | 215 | +22.4 | +0.104 ±0.160 | 1.215 | 19.4 |  |
| supertrend_ema200_trend@v7 | -room_2atr | XAUUSD | H1 | 10Y | 427 | +43.4 | +0.102 ±0.133 | 1.203 | 23.0 |  |
| supertrend_ema200_trend@v7 | -room_2atr | XAUUSD | H4 | 5Y | 99 | +14.9 | +0.150 ±0.265 | 1.313 | 10.0 | n<100 |
| supertrend_ema200_trend@v7 | -room_2atr | XAUUSD | H4 | 10Y | 203 | +8.4 | +0.041 ±0.164 | 1.083 | 17.8 |  |

Data warnings:
- supertrend_ema200_trend@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|+room_2atr|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|+room_2atr|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|-room_2atr|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|-room_2atr|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
