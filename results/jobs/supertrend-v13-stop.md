# JOB supertrend-v13-stop | sweep | supertrend_ema200_trend@v13 | 2026-10-19 02:19 UTC | 48 runs in 457s
Q: Does supertrend_ema200_trend@v13 (strong years) earn more with a 2, 3, 4 or 5 ATR stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | 3Y | 436 | +130.0 | +0.298 ±0.127 | +3.70 | screen ✓ |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | 5Y | 512 | +139.8 | +0.273 ±0.116 | +3.71 | screen ✓ |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | 10Y | 815 | +220.5 | +0.271 ±0.105 | +3.94 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | 3Y | 436 | +168.8 | +0.387 ±0.182 | +3.33 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | 5Y | 512 | +171.0 | +0.334 ±0.161 | +3.22 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | 10Y | 814 | +248.6 | +0.305 ±0.143 | +3.23 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | 3Y | 436 | +94.3 | +0.216 ±0.097 | +3.55 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | 5Y | 512 | +100.8 | +0.197 ±0.088 | +3.53 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | 10Y | 815 | +158.1 | +0.194 ±0.079 | +3.77 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | 3Y | 436 | +75.8 | +0.174 ±0.078 | +3.56 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | 5Y | 512 | +81.5 | +0.159 ±0.071 | +3.56 | screen ✓ |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | 10Y | 815 | +127.3 | +0.156 ±0.063 | +3.79 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | BTCUSD | H1 | 3Y | 153 | +36.9 | +0.241 ±0.230 | 1.609 | 5.6 |  |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | BTCUSD | H1 | 5Y | 193 | +47.3 | +0.245 ±0.204 | 1.629 | 5.6 |  |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | BTCUSD | H1 | 10Y | 327 | +71.3 | +0.218 ±0.180 | 1.489 | 18.2 | ! |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | BTCUSD | H4 | 3Y | 66 | +23.2 | +0.351 ±0.400 | 1.997 | 4.0 | n<100 |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | BTCUSD | H4 | 10Y | 153 | +46.5 | +0.304 ±0.281 | 1.735 | 8.5 | ! |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | XAUUSD | H1 | 3Y | 143 | +37.2 | +0.260 ±0.177 | 1.713 | 5.5 |  |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | XAUUSD | H1 | 5Y | 152 | +38.9 | +0.256 ±0.172 | 1.692 | 5.5 |  |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | XAUUSD | H1 | 10Y | 220 | +54.4 | +0.247 ±0.144 | 1.681 | 6.3 |  |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | XAUUSD | H4 | 3Y | 74 | +32.7 | +0.441 ±0.302 | 2.473 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | XAUUSD | H4 | 5Y | 78 | +32.0 | +0.411 ±0.289 | 2.344 | 4.7 | n<100 |
| supertrend_ema200_trend@v13 | base (sl_atr=3.0) | XAUUSD | H4 | 10Y | 115 | +48.3 | +0.420 ±0.285 | 2.329 | 5.7 |  |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | BTCUSD | H1 | 3Y | 153 | +43.1 | +0.282 ±0.328 | 1.496 | 9.8 |  |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | BTCUSD | H1 | 5Y | 193 | +43.3 | +0.225 ±0.273 | 1.398 | 13.8 |  |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | BTCUSD | H1 | 10Y | 326 | +47.9 | +0.147 ±0.228 | 1.23 | 23.1 | ! |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | BTCUSD | H4 | 3Y | 66 | +28.1 | +0.426 ±0.577 | 1.827 | 8.5 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | BTCUSD | H4 | 5Y | 89 | +27.1 | +0.305 ±0.455 | 1.558 | 11.2 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | BTCUSD | H4 | 10Y | 153 | +66.8 | +0.437 ±0.406 | 1.769 | 11.2 | ! |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | XAUUSD | H1 | 3Y | 143 | +48.1 | +0.336 ±0.247 | 1.66 | 14.3 |  |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | XAUUSD | H1 | 5Y | 152 | +52.1 | +0.343 ±0.239 | 1.675 | 14.3 |  |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | XAUUSD | H1 | 10Y | 220 | +61.8 | +0.281 ±0.195 | 1.547 | 14.3 |  |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | XAUUSD | H4 | 3Y | 74 | +49.5 | +0.669 ±0.447 | 2.57 | 6.6 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | XAUUSD | H4 | 5Y | 78 | +48.4 | +0.621 ±0.429 | 2.415 | 6.6 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=2.0 | XAUUSD | H4 | 10Y | 115 | +72.1 | +0.627 ±0.423 | 2.357 | 9.5 |  |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | BTCUSD | H1 | 3Y | 153 | +25.2 | +0.165 ±0.176 | 1.523 | 4.7 |  |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | BTCUSD | H1 | 5Y | 193 | +32.8 | +0.170 ±0.155 | 1.552 | 4.7 |  |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | BTCUSD | H1 | 10Y | 327 | +47.5 | +0.145 ±0.133 | 1.417 | 14.2 | ! |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | BTCUSD | H4 | 3Y | 66 | +17.6 | +0.266 ±0.303 | 1.983 | 3.0 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | BTCUSD | H4 | 5Y | 89 | +16.0 | +0.180 ±0.240 | 1.613 | 6.6 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | BTCUSD | H4 | 10Y | 153 | +35.1 | +0.230 ±0.214 | 1.727 | 6.6 | ! |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | XAUUSD | H1 | 3Y | 143 | +26.4 | +0.185 ±0.136 | 1.646 | 4.3 |  |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | XAUUSD | H1 | 5Y | 152 | +27.3 | +0.180 ±0.131 | 1.618 | 4.3 |  |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | XAUUSD | H1 | 10Y | 220 | +38.9 | +0.177 ±0.110 | 1.626 | 5.3 |  |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | XAUUSD | H4 | 3Y | 74 | +25.1 | +0.339 ±0.226 | 2.541 | 3.3 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | XAUUSD | H4 | 5Y | 78 | +24.6 | +0.315 ±0.216 | 2.404 | 3.3 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=4.0 | XAUUSD | H4 | 10Y | 115 | +36.6 | +0.318 ±0.214 | 2.345 | 4.3 |  |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | BTCUSD | H1 | 3Y | 153 | +19.9 | +0.130 ±0.142 | 1.51 | 4.1 |  |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | BTCUSD | H1 | 5Y | 193 | +26.2 | +0.136 ±0.125 | 1.549 | 4.1 |  |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | BTCUSD | H1 | 10Y | 327 | +37.3 | +0.114 ±0.106 | 1.407 | 11.2 | ! |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | BTCUSD | H4 | 3Y | 66 | +15.0 | +0.227 ±0.242 | 2.118 | 2.3 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | BTCUSD | H4 | 5Y | 89 | +14.0 | +0.157 ±0.191 | 1.702 | 5.1 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | BTCUSD | H4 | 10Y | 153 | +29.7 | +0.194 ±0.172 | 1.794 | 5.4 | ! |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | XAUUSD | H1 | 3Y | 143 | +20.8 | +0.146 ±0.109 | 1.639 | 3.2 |  |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | XAUUSD | H1 | 5Y | 152 | +21.7 | +0.142 ±0.105 | 1.616 | 3.2 |  |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | XAUUSD | H1 | 10Y | 220 | +30.9 | +0.140 ±0.088 | 1.623 | 4.1 |  |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | XAUUSD | H4 | 3Y | 74 | +20.1 | +0.271 ±0.181 | 2.538 | 2.7 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | XAUUSD | H4 | 5Y | 78 | +19.7 | +0.252 ±0.173 | 2.402 | 2.7 | n<100 |
| supertrend_ema200_trend@v13 | sl_atr=5.0 | XAUUSD | H4 | 10Y | 115 | +29.4 | +0.256 ±0.171 | 2.355 | 3.4 |  |

Data warnings:
- supertrend_ema200_trend@v13|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|sl_atr=2.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|sl_atr=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|sl_atr=4.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|sl_atr=4.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|sl_atr=5.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|sl_atr=5.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
