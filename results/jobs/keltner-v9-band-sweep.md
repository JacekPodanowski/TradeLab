# JOB keltner-v9-band-sweep | sweep | keltner_breakout@v9 | 2026-10-17 07:43 UTC | 60 runs in 439s
Q: With the 12-month gate, is keltner_breakout's best band still 2.5 ATR, or 2.0 or 3.0?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base (kc_mult=2.5) | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v9 | base (kc_mult=2.5) | 10Y | 2205 | +268.7 | +0.122 ±0.059 | +2.98 | screen ✓ |
| keltner_breakout@v9 | kc_mult=2.0 | 5Y | 1803 | +233.7 | +0.130 ±0.066 | +2.66 | screen ✓ |
| keltner_breakout@v9 | kc_mult=2.0 | 10Y | 3348 | +298.0 | +0.089 ±0.047 | +2.56 | screen ✓ |
| keltner_breakout@v9 | kc_mult=3.0 | 5Y | 769 | +79.0 | +0.103 ±0.102 | +1.50 | screen ✓ |
| keltner_breakout@v9 | kc_mult=3.0 | 10Y | 1412 | +111.4 | +0.079 ±0.072 | +1.61 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base (kc_mult=2.5) | BTCUSD | H1 | 5Y | 172 | +30.6 | +0.178 ±0.256 | 1.357 | 14.8 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | BTCUSD | H1 | 10Y | 287 | +60.5 | +0.211 ±0.201 | 1.409 | 14.8 | ! |
| keltner_breakout@v9 | base (kc_mult=2.5) | BTCUSD | H4 | 5Y | 50 | +33.6 | +0.671 ±0.552 | 2.259 | 3.6 | n<100 |
| keltner_breakout@v9 | base (kc_mult=2.5) | BTCUSD | H4 | 10Y | 104 | +52.1 | +0.501 ±0.346 | 1.968 | 5.4 | ! |
| keltner_breakout@v9 | base (kc_mult=2.5) | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | XAUUSD | H1 | 10Y | 382 | +35.4 | +0.093 ±0.141 | 1.175 | 42.3 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v9 | base (kc_mult=2.5) | XAUUSD | H4 | 10Y | 137 | +25.0 | +0.182 ±0.212 | 1.426 | 13.3 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | NAS100 | H1 | 5Y | 241 | +46.5 | +0.193 ±0.191 | 1.37 | 22.6 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | NAS100 | H1 | 10Y | 469 | +43.8 | +0.093 ±0.123 | 1.179 | 27.5 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | NAS100 | H4 | 5Y | 84 | +9.2 | +0.110 ±0.211 | 1.271 | 9.8 | n<100 |
| keltner_breakout@v9 | base (kc_mult=2.5) | NAS100 | H4 | 10Y | 154 | +8.6 | +0.056 ±0.154 | 1.128 | 9.8 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | XTIUSD | H1 | 5Y | 86 | -11.9 | -0.138 ±0.231 | 0.755 | 19.3 | n<100 |
| keltner_breakout@v9 | base (kc_mult=2.5) | XTIUSD | H1 | 10Y | 187 | -27.6 | -0.148 ±0.153 | 0.739 | 34.1 | ! |
| keltner_breakout@v9 | base (kc_mult=2.5) | XTIUSD | H4 | 5Y | 20 | +8.5 | +0.424 ±0.931 | 1.857 | 5.2 | n<100 |
| keltner_breakout@v9 | base (kc_mult=2.5) | XTIUSD | H4 | 10Y | 58 | -1.0 | -0.018 ±0.361 | 0.966 | 16.0 | n<100 ! |
| keltner_breakout@v9 | base (kc_mult=2.5) | GER40 | H1 | 5Y | 162 | +38.3 | +0.236 ±0.251 | 1.462 | 14.5 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | GER40 | H1 | 10Y | 320 | +55.4 | +0.173 ±0.163 | 1.331 | 14.5 |  |
| keltner_breakout@v9 | base (kc_mult=2.5) | GER40 | H4 | 5Y | 59 | +11.7 | +0.199 ±0.315 | 1.415 | 7.8 | n<100 |
| keltner_breakout@v9 | base (kc_mult=2.5) | GER40 | H4 | 10Y | 107 | +16.6 | +0.155 ±0.219 | 1.331 | 7.8 |  |
| keltner_breakout@v9 | kc_mult=2.0 | BTCUSD | H1 | 5Y | 256 | +10.1 | +0.039 ±0.195 | 1.069 | 17.6 |  |
| keltner_breakout@v9 | kc_mult=2.0 | BTCUSD | H1 | 10Y | 431 | +30.6 | +0.071 ±0.155 | 1.126 | 17.6 | ! |
| keltner_breakout@v9 | kc_mult=2.0 | BTCUSD | H4 | 5Y | 79 | +30.8 | +0.390 ±0.432 | 1.717 | 6.7 | n<100 |
| keltner_breakout@v9 | kc_mult=2.0 | BTCUSD | H4 | 10Y | 147 | +55.3 | +0.376 ±0.287 | 1.743 | 6.7 | ! |
| keltner_breakout@v9 | kc_mult=2.0 | XAUUSD | H1 | 5Y | 353 | +34.4 | +0.097 ±0.147 | 1.178 | 50.8 |  |
| keltner_breakout@v9 | kc_mult=2.0 | XAUUSD | H1 | 10Y | 554 | +65.4 | +0.118 ±0.122 | 1.216 | 50.8 |  |
| keltner_breakout@v9 | kc_mult=2.0 | XAUUSD | H4 | 5Y | 123 | +27.5 | +0.223 ±0.215 | 1.538 | 17.5 |  |
| keltner_breakout@v9 | kc_mult=2.0 | XAUUSD | H4 | 10Y | 191 | +40.2 | +0.211 ±0.195 | 1.468 | 18.7 |  |
| keltner_breakout@v9 | kc_mult=2.0 | NAS100 | H1 | 5Y | 359 | +32.7 | +0.091 ±0.143 | 1.175 | 38.7 |  |
| keltner_breakout@v9 | kc_mult=2.0 | NAS100 | H1 | 10Y | 713 | +8.3 | +0.012 ±0.091 | 1.022 | 41.6 |  |
| keltner_breakout@v9 | kc_mult=2.0 | NAS100 | H4 | 5Y | 135 | +23.2 | +0.172 ±0.178 | 1.436 | 14.1 |  |
| keltner_breakout@v9 | kc_mult=2.0 | NAS100 | H4 | 10Y | 267 | +13.7 | +0.051 ±0.119 | 1.119 | 21.6 |  |
| keltner_breakout@v9 | kc_mult=2.0 | XTIUSD | H1 | 5Y | 130 | -3.9 | -0.030 ±0.208 | 0.946 | 16.0 |  |
| keltner_breakout@v9 | kc_mult=2.0 | XTIUSD | H1 | 10Y | 291 | -12.7 | -0.044 ±0.134 | 0.92 | 21.2 | ! |
| keltner_breakout@v9 | kc_mult=2.0 | XTIUSD | H4 | 5Y | 40 | +8.6 | +0.214 ±0.522 | 1.446 | 5.3 | n<100 |
| keltner_breakout@v9 | kc_mult=2.0 | XTIUSD | H4 | 10Y | 101 | -5.8 | -0.057 ±0.248 | 0.892 | 21.9 | ! |
| keltner_breakout@v9 | kc_mult=2.0 | GER40 | H1 | 5Y | 246 | +46.4 | +0.189 ±0.201 | 1.357 | 14.1 |  |
| keltner_breakout@v9 | kc_mult=2.0 | GER40 | H1 | 10Y | 490 | +66.0 | +0.135 ±0.131 | 1.251 | 22.9 |  |
| keltner_breakout@v9 | kc_mult=2.0 | GER40 | H4 | 5Y | 82 | +24.0 | +0.293 ±0.270 | 1.679 | 6.4 | n<100 |
| keltner_breakout@v9 | kc_mult=2.0 | GER40 | H4 | 10Y | 163 | +36.9 | +0.226 ±0.182 | 1.519 | 7.0 |  |
| keltner_breakout@v9 | kc_mult=3.0 | BTCUSD | H1 | 5Y | 122 | +20.9 | +0.171 ±0.328 | 1.31 | 14.5 |  |
| keltner_breakout@v9 | kc_mult=3.0 | BTCUSD | H1 | 10Y | 206 | +32.8 | +0.159 ±0.240 | 1.297 | 18.1 | ! |
| keltner_breakout@v9 | kc_mult=3.0 | BTCUSD | H4 | 5Y | 34 | +29.2 | +0.857 ±0.669 | 2.768 | 2.8 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | BTCUSD | H4 | 10Y | 75 | +41.9 | +0.559 ±0.408 | 2.104 | 4.4 | n<100 ! |
| keltner_breakout@v9 | kc_mult=3.0 | XAUUSD | H1 | 5Y | 160 | -14.1 | -0.088 ±0.182 | 0.846 | 34.8 |  |
| keltner_breakout@v9 | kc_mult=3.0 | XAUUSD | H1 | 10Y | 254 | +2.8 | +0.011 ±0.162 | 1.019 | 34.8 |  |
| keltner_breakout@v9 | kc_mult=3.0 | XAUUSD | H4 | 5Y | 64 | -13.1 | -0.204 ±0.237 | 0.62 | 14.1 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | XAUUSD | H4 | 10Y | 97 | -3.1 | -0.032 ±0.248 | 0.938 | 14.1 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | NAS100 | H1 | 5Y | 152 | +26.0 | +0.171 ±0.212 | 1.35 | 11.4 |  |
| keltner_breakout@v9 | kc_mult=3.0 | NAS100 | H1 | 10Y | 295 | +20.0 | +0.068 ±0.144 | 1.135 | 26.2 |  |
| keltner_breakout@v9 | kc_mult=3.0 | NAS100 | H4 | 5Y | 39 | +9.0 | +0.231 ±0.355 | 1.493 | 3.1 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | NAS100 | H4 | 10Y | 80 | -4.1 | -0.052 ±0.218 | 0.902 | 16.4 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | XTIUSD | H1 | 5Y | 52 | -19.1 | -0.368 ±0.246 | 0.435 | 23.4 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | XTIUSD | H1 | 10Y | 112 | -27.5 | -0.246 ±0.185 | 0.605 | 31.8 | ! |
| keltner_breakout@v9 | kc_mult=3.0 | XTIUSD | H4 | 5Y | 14 | +6.0 | +0.429 ±1.117 | 2.012 | 4.5 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | XTIUSD | H4 | 10Y | 29 | -0.9 | -0.033 ±0.581 | 0.941 | 11.8 | n<100 ! |
| keltner_breakout@v9 | kc_mult=3.0 | GER40 | H1 | 5Y | 100 | +16.5 | +0.165 ±0.320 | 1.282 | 15.1 |  |
| keltner_breakout@v9 | kc_mult=3.0 | GER40 | H1 | 10Y | 206 | +20.1 | +0.097 ±0.196 | 1.175 | 15.1 |  |
| keltner_breakout@v9 | kc_mult=3.0 | GER40 | H4 | 5Y | 32 | +17.8 | +0.557 ±0.413 | 3.07 | 3.1 | n<100 |
| keltner_breakout@v9 | kc_mult=3.0 | GER40 | H4 | 10Y | 58 | +29.6 | +0.510 ±0.284 | 2.979 | 3.1 | n<100 |

Data warnings:
- keltner_breakout@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|kc_mult=2.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|kc_mult=2.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|kc_mult=2.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|kc_mult=2.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|kc_mult=3.0|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|kc_mult=3.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|kc_mult=3.0|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|kc_mult=3.0|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
