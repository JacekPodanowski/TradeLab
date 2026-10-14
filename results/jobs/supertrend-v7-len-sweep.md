# JOB supertrend-v7-len-sweep | sweep | supertrend_ema200_trend@v7 | 2026-10-14 01:02 UTC | 16 runs in 75s
Q: Does supertrend_ema200_trend@v7 earn more with a Supertrend length of 10 or 20?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 1 variants besides the version itself: the best of 2 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base (st_len=10) | 5Y | 755 | +105.9 | +0.140 ±0.110 | screen ✓ |
| supertrend_ema200_trend@v7 | base (st_len=10) | 10Y | 1312 | +224.7 | +0.171 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v7 | st_len=20 | 5Y | 748 | +142.8 | +0.191 ±0.114 | screen ✓ |
| supertrend_ema200_trend@v7 | st_len=20 | 10Y | 1304 | +208.4 | +0.160 ±0.090 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v7 | base (st_len=10) | BTCUSD | H1 | 5Y | 282 | +46.4 | +0.165 ±0.217 | 1.304 | 19.2 |  |
| supertrend_ema200_trend@v7 | base (st_len=10) | BTCUSD | H1 | 10Y | 429 | +96.9 | +0.226 ±0.198 | 1.392 | 20.8 | ! |
| supertrend_ema200_trend@v7 | base (st_len=10) | BTCUSD | H4 | 5Y | 118 | -0.7 | -0.006 ±0.223 | 0.989 | 17.3 |  |
| supertrend_ema200_trend@v7 | base (st_len=10) | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v7 | base (st_len=10) | XAUUSD | H1 | 5Y | 251 | +41.5 | +0.166 ±0.164 | 1.347 | 22.1 |  |
| supertrend_ema200_trend@v7 | base (st_len=10) | XAUUSD | H1 | 10Y | 485 | +73.9 | +0.152 ±0.132 | 1.308 | 22.2 |  |
| supertrend_ema200_trend@v7 | base (st_len=10) | XAUUSD | H4 | 5Y | 104 | +18.6 | +0.179 ±0.262 | 1.374 | 10.4 |  |
| supertrend_ema200_trend@v7 | base (st_len=10) | XAUUSD | H4 | 10Y | 216 | +19.2 | +0.089 ±0.174 | 1.18 | 16.7 |  |
| supertrend_ema200_trend@v7 | st_len=20 | BTCUSD | H1 | 5Y | 272 | +59.4 | +0.218 ±0.223 | 1.412 | 14.6 |  |
| supertrend_ema200_trend@v7 | st_len=20 | BTCUSD | H1 | 10Y | 421 | +84.3 | +0.200 ±0.177 | 1.35 | 21.1 | ! |
| supertrend_ema200_trend@v7 | st_len=20 | BTCUSD | H4 | 5Y | 117 | +5.3 | +0.045 ±0.226 | 1.091 | 15.2 |  |
| supertrend_ema200_trend@v7 | st_len=20 | BTCUSD | H4 | 10Y | 185 | +31.0 | +0.168 ±0.265 | 1.289 | 15.2 | ! |
| supertrend_ema200_trend@v7 | st_len=20 | XAUUSD | H1 | 5Y | 258 | +48.4 | +0.187 ±0.179 | 1.375 | 22.5 |  |
| supertrend_ema200_trend@v7 | st_len=20 | XAUUSD | H1 | 10Y | 484 | +64.6 | +0.133 ±0.136 | 1.255 | 27.9 |  |
| supertrend_ema200_trend@v7 | st_len=20 | XAUUSD | H4 | 5Y | 101 | +29.8 | +0.295 ±0.270 | 1.684 | 8.7 |  |
| supertrend_ema200_trend@v7 | st_len=20 | XAUUSD | H4 | 10Y | 214 | +28.5 | +0.133 ±0.177 | 1.28 | 15.5 |  |

Data warnings:
- supertrend_ema200_trend@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_len=20|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|st_len=20|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
