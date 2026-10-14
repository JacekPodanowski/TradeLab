# JOB supertrend-v9-mult-fine | sweep | supertrend_ema200_trend@v9 | 2026-10-14 12:53 UTC | 24 runs in 99s
Q: Does supertrend_ema200_trend@v9 earn more with a Supertrend band of 1.5, 2.0 or 2.5?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | 5Y | 1202 | +148.0 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | 10Y | 2135 | +234.9 | +0.110 ±0.055 | screen ✓ |
| supertrend_ema200_trend@v9 | st_mult=1.5 | 5Y | 1615 | +51.6 | +0.032 ±0.043 | screen ✓ |
| supertrend_ema200_trend@v9 | st_mult=1.5 | 10Y | 2860 | +116.1 | +0.041 ±0.037 | screen ✓ |
| supertrend_ema200_trend@v9 | st_mult=2.5 | 5Y | 915 | +168.7 | +0.184 ±0.092 | screen ✓ |
| supertrend_ema200_trend@v9 | st_mult=2.5 | 10Y | 1635 | +224.1 | +0.137 ±0.072 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | base (st_mult=2.0) | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | st_mult=1.5 | BTCUSD | H1 | 5Y | 576 | +28.9 | +0.050 ±0.083 | 1.14 | 13.7 |  |
| supertrend_ema200_trend@v9 | st_mult=1.5 | BTCUSD | H1 | 10Y | 940 | +54.6 | +0.058 ±0.082 | 1.143 | 34.6 | ! |
| supertrend_ema200_trend@v9 | st_mult=1.5 | BTCUSD | H4 | 5Y | 285 | +4.2 | +0.015 ±0.095 | 1.044 | 14.1 |  |
| supertrend_ema200_trend@v9 | st_mult=1.5 | BTCUSD | H4 | 10Y | 441 | +7.8 | +0.018 ±0.085 | 1.049 | 24.0 | ! |
| supertrend_ema200_trend@v9 | st_mult=1.5 | XAUUSD | H1 | 5Y | 503 | +5.6 | +0.011 ±0.069 | 1.034 | 29.8 |  |
| supertrend_ema200_trend@v9 | st_mult=1.5 | XAUUSD | H1 | 10Y | 999 | +31.8 | +0.032 ±0.053 | 1.092 | 29.8 |  |
| supertrend_ema200_trend@v9 | st_mult=1.5 | XAUUSD | H4 | 5Y | 251 | +12.8 | +0.051 ±0.093 | 1.17 | 8.9 |  |
| supertrend_ema200_trend@v9 | st_mult=1.5 | XAUUSD | H4 | 10Y | 480 | +22.0 | +0.046 ±0.075 | 1.144 | 13.1 |  |
| supertrend_ema200_trend@v9 | st_mult=2.5 | BTCUSD | H1 | 5Y | 326 | +83.4 | +0.256 ±0.183 | 1.571 | 14.4 |  |
| supertrend_ema200_trend@v9 | st_mult=2.5 | BTCUSD | H1 | 10Y | 530 | +89.9 | +0.170 ±0.146 | 1.312 | 45.5 | ! |
| supertrend_ema200_trend@v9 | st_mult=2.5 | BTCUSD | H4 | 5Y | 142 | +12.8 | +0.090 ±0.222 | 1.197 | 14.0 |  |
| supertrend_ema200_trend@v9 | st_mult=2.5 | BTCUSD | H4 | 10Y | 224 | +50.1 | +0.224 ±0.236 | 1.444 | 14.0 | ! |
| supertrend_ema200_trend@v9 | st_mult=2.5 | XAUUSD | H1 | 5Y | 323 | +47.3 | +0.146 ±0.137 | 1.335 | 22.5 |  |
| supertrend_ema200_trend@v9 | st_mult=2.5 | XAUUSD | H1 | 10Y | 623 | +54.6 | +0.088 ±0.098 | 1.189 | 31.5 |  |
| supertrend_ema200_trend@v9 | st_mult=2.5 | XAUUSD | H4 | 5Y | 124 | +25.3 | +0.204 ±0.205 | 1.552 | 10.5 |  |
| supertrend_ema200_trend@v9 | st_mult=2.5 | XAUUSD | H4 | 10Y | 258 | +29.4 | +0.114 ±0.147 | 1.279 | 12.8 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|st_mult=1.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|st_mult=1.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|st_mult=2.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|st_mult=2.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
