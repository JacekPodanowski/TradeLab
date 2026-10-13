# JOB supertrend-v4-stop-sweep | sweep | supertrend_ema200_trend@v4 | 2026-10-13 12:51 UTC | 32 runs in 148s
Q: Does supertrend_ema200_trend@v4 earn more with a 2.0, 2.5, 3.0 or 3.5-ATR stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | 5Y | 755 | +105.2 | +0.139 ±0.110 | screen ✓ |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | 10Y | 1312 | +223.3 | +0.170 ±0.093 | screen ✓ |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | 5Y | 755 | +113.1 | +0.150 ±0.146 | screen ✓ |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | 10Y | 1312 | +203.7 | +0.155 ±0.117 | screen ✓ |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | 5Y | 755 | +118.9 | +0.157 ±0.126 | screen ✓ |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | 10Y | 1312 | +237.4 | +0.181 ±0.107 | screen ✓ |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | 5Y | 755 | +88.6 | +0.117 ±0.096 | screen ✓ |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | 10Y | 1312 | +183.2 | +0.140 ±0.081 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | BTCUSD | H1 | 5Y | 282 | +45.7 | +0.162 ±0.217 | 1.297 | 19.2 |  |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | BTCUSD | H1 | 10Y | 429 | +96.2 | +0.224 ±0.199 | 1.388 | 20.8 | ! |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | BTCUSD | H4 | 5Y | 118 | -0.7 | -0.006 ±0.223 | 0.989 | 17.3 |  |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | BTCUSD | H4 | 10Y | 182 | +34.7 | +0.191 ±0.261 | 1.339 | 17.3 | ! |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | XAUUSD | H1 | 5Y | 251 | +41.5 | +0.166 ±0.164 | 1.347 | 22.1 |  |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | XAUUSD | H1 | 10Y | 485 | +73.1 | +0.151 ±0.132 | 1.303 | 23.3 |  |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | XAUUSD | H4 | 5Y | 104 | +18.6 | +0.179 ±0.262 | 1.375 | 10.4 |  |
| supertrend_ema200_trend@v4 | base (sl_atr=3.0) | XAUUSD | H4 | 10Y | 216 | +19.3 | +0.089 ±0.174 | 1.181 | 16.7 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | BTCUSD | H1 | 5Y | 282 | +60.5 | +0.214 ±0.295 | 1.313 | 23.6 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | BTCUSD | H1 | 10Y | 429 | +93.9 | +0.219 ±0.234 | 1.306 | 47.1 | ! |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | BTCUSD | H4 | 5Y | 118 | +9.7 | +0.082 ±0.313 | 1.131 | 21.0 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | BTCUSD | H4 | 10Y | 182 | +55.1 | +0.303 ±0.366 | 1.43 | 21.0 | ! |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | XAUUSD | H1 | 5Y | 251 | +12.5 | +0.050 ±0.195 | 1.076 | 42.5 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | XAUUSD | H1 | 10Y | 485 | +34.3 | +0.071 ±0.166 | 1.107 | 42.5 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | XAUUSD | H4 | 5Y | 104 | +30.4 | +0.293 ±0.368 | 1.484 | 12.9 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.0 | XAUUSD | H4 | 10Y | 216 | +20.3 | +0.094 ±0.238 | 1.144 | 27.7 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | BTCUSD | H1 | 5Y | 282 | +48.0 | +0.170 ±0.246 | 1.278 | 20.7 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | BTCUSD | H1 | 10Y | 429 | +100.6 | +0.235 ±0.227 | 1.361 | 25.1 | ! |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | BTCUSD | H4 | 5Y | 118 | +2.3 | +0.019 ±0.258 | 1.035 | 18.9 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | BTCUSD | H4 | 10Y | 182 | +42.7 | +0.235 ±0.305 | 1.374 | 18.9 | ! |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | XAUUSD | H1 | 5Y | 251 | +46.2 | +0.184 ±0.191 | 1.336 | 26.4 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | XAUUSD | H1 | 10Y | 485 | +77.9 | +0.161 ±0.150 | 1.285 | 27.4 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | XAUUSD | H4 | 5Y | 104 | +22.3 | +0.215 ±0.303 | 1.403 | 12.5 |  |
| supertrend_ema200_trend@v4 | sl_atr=2.5 | XAUUSD | H4 | 10Y | 216 | +16.2 | +0.075 ±0.199 | 1.131 | 21.7 |  |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | BTCUSD | H1 | 5Y | 282 | +33.7 | +0.119 ±0.188 | 1.244 | 18.2 |  |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | BTCUSD | H1 | 10Y | 429 | +75.7 | +0.176 ±0.173 | 1.341 | 18.2 | ! |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | BTCUSD | H4 | 5Y | 118 | +3.1 | +0.026 ±0.201 | 1.058 | 14.5 |  |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | BTCUSD | H4 | 10Y | 182 | +30.4 | +0.167 ±0.230 | 1.328 | 14.5 | ! |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | XAUUSD | H1 | 5Y | 251 | +31.5 | +0.126 ±0.143 | 1.294 | 21.2 |  |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | XAUUSD | H1 | 10Y | 485 | +58.1 | +0.120 ±0.115 | 1.269 | 21.2 |  |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | XAUUSD | H4 | 5Y | 104 | +20.3 | +0.195 ±0.230 | 1.479 | 10.4 |  |
| supertrend_ema200_trend@v4 | sl_atr=3.5 | XAUUSD | H4 | 10Y | 216 | +19.0 | +0.088 ±0.152 | 1.204 | 16.6 |  |

Data warnings:
- supertrend_ema200_trend@v4|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|sl_atr=2.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|sl_atr=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|sl_atr=2.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|sl_atr=2.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|sl_atr=3.5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|sl_atr=3.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
