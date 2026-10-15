# JOB supertrend-v9-be-sweep | sweep | supertrend_ema200_trend@v9 | 2026-10-15 01:05 UTC | 24 runs in 111s
Q: Does supertrend_ema200_trend@v9 earn more with break-even at 1.5, 2.0 or 3.0R?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | 5Y | 1202 | +148.0 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | 10Y | 2135 | +234.9 | +0.110 ±0.055 | screen ✓ |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | 5Y | 1202 | +146.9 | +0.122 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | 10Y | 2135 | +235.4 | +0.110 ±0.054 | screen ✓ |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | 5Y | 1202 | +148.3 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | 10Y | 2135 | +233.1 | +0.109 ±0.055 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | base (be_at_r=2.0) | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | BTCUSD | H1 | 5Y | 421 | +80.6 | +0.192 ±0.127 | 1.496 | 15.2 |  |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | BTCUSD | H1 | 10Y | 684 | +105.0 | +0.153 ±0.114 | 1.338 | 28.8 | ! |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | BTCUSD | H4 | 10Y | 297 | +51.2 | +0.172 ±0.169 | 1.407 | 13.7 | ! |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | XAUUSD | H1 | 5Y | 411 | +28.7 | +0.070 ±0.096 | 1.182 | 23.0 |  |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | XAUUSD | H1 | 10Y | 817 | +37.5 | +0.046 ±0.070 | 1.113 | 23.7 |  |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | be_at_r=1.5 | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | BTCUSD | H1 | 10Y | 684 | +103.4 | +0.151 ±0.114 | 1.331 | 28.8 | ! |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | BTCUSD | H4 | 10Y | 297 | +49.4 | +0.166 ±0.169 | 1.386 | 14.7 | ! |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | XAUUSD | H4 | 5Y | 181 | +21.0 | +0.116 ±0.149 | 1.316 | 8.6 |  |
| supertrend_ema200_trend@v9 | be_at_r=3.0 | XAUUSD | H4 | 10Y | 337 | +42.0 | +0.125 ±0.122 | 1.33 | 8.8 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|be_at_r=1.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|be_at_r=1.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|be_at_r=3.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|be_at_r=3.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
