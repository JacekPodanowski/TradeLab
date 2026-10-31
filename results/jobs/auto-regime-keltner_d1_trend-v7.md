# JOB auto-regime-keltner_d1_trend-v7 | filter | keltner_d1_trend@v7 | 2026-10-31 09:17 UTC | 144 runs in 1401s
Q: Does keltner_d1_trend@v7 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | 5Y | 319 | +161.0 | +0.505 ±0.306 | +2.53 | screen ✓ |
| keltner_d1_trend@v7 | base | 10Y | 602 | +156.0 | +0.259 ±0.196 | +2.06 | screen ✓ |
| keltner_d1_trend@v7 | +vol_calm | 5Y | 140 | +39.9 | +0.285 ±0.327 | +1.32 | screen ✓ |
| keltner_d1_trend@v7 | +vol_calm | 10Y | 283 | +24.9 | +0.088 ±0.219 | +0.63 |  |
| keltner_d1_trend@v7 | -vol_calm | 5Y | 264 | +147.4 | +0.558 ±0.348 | +2.53 | screen ✓ |
| keltner_d1_trend@v7 | -vol_calm | 10Y | 501 | +143.3 | +0.286 ±0.222 | +2.04 | screen ✓ |
| keltner_d1_trend@v7 | +vol_expanding | 5Y | 127 | +62.5 | +0.493 ±0.408 | +1.95 | screen ✓ |
| keltner_d1_trend@v7 | +vol_expanding | 10Y | 252 | +66.6 | +0.264 ±0.268 | +1.58 | screen ✓ |
| keltner_d1_trend@v7 | -vol_expanding | 5Y | 287 | +118.1 | +0.412 ±0.316 | +2.05 | screen ✓ |
| keltner_d1_trend@v7 | -vol_expanding | 10Y | 526 | +77.1 | +0.146 ±0.200 | +1.16 | screen ✓ |
| keltner_d1_trend@v7 | +d1_uptrend | 5Y | 256 | +131.2 | +0.513 ±0.359 | +2.22 | screen ✓ |
| keltner_d1_trend@v7 | +d1_uptrend | 10Y | 479 | +128.4 | +0.268 ±0.226 | +1.87 | screen ✓ |
| keltner_d1_trend@v7 | -d1_uptrend | 5Y | 72 | +17.6 | +0.244 ±0.457 | +0.77 | n<100 screen ✓ |
| keltner_d1_trend@v7 | -d1_uptrend | 10Y | 119 | -5.1 | -0.043 ±0.304 | -0.21 |  |
| keltner_d1_trend@v7 | +d1_mom12_with | 5Y | 253 | +123.2 | +0.487 ±0.362 | +2.11 | screen ✓ |
| keltner_d1_trend@v7 | +d1_mom12_with | 10Y | 440 | +135.3 | +0.307 ±0.239 | +2.03 | screen ✓ |
| keltner_d1_trend@v7 | -d1_mom12_with | 5Y | 70 | +20.2 | +0.288 ±0.472 | +0.87 | n<100 screen ✓ |
| keltner_d1_trend@v7 | -d1_mom12_with | 10Y | 136 | +4.2 | +0.031 ±0.319 | +0.15 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 5Y | 43 | +37.5 | +0.872 ±1.014 | 2.261 | 8.0 | n<100 |
| keltner_d1_trend@v7 | base | BTCUSD | H4 | 10Y | 70 | +69.4 | +0.991 ±0.794 | 2.447 | 8.1 | n<100 ! |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 5Y | 44 | +21.3 | +0.483 ±0.790 | 1.688 | 7.0 | n<100 |
| keltner_d1_trend@v7 | base | XAUUSD | H4 | 10Y | 78 | +27.7 | +0.355 ±0.533 | 1.513 | 10.2 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 5Y | 38 | +9.1 | +0.240 ±0.561 | 1.418 | 5.7 | n<100 |
| keltner_d1_trend@v7 | base | NAS100 | H4 | 10Y | 82 | -6.1 | -0.075 ±0.315 | 0.888 | 19.3 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 5Y | 33 | +5.4 | +0.164 ±0.601 | 1.266 | 6.4 | n<100 |
| keltner_d1_trend@v7 | base | GER40 | H4 | 10Y | 72 | -7.9 | -0.110 ±0.333 | 0.839 | 19.8 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 5Y | 35 | +6.3 | +0.181 ±0.529 | 1.317 | 7.2 | n<100 |
| keltner_d1_trend@v7 | base | US500 | H4 | 10Y | 79 | -12.6 | -0.160 ±0.332 | 0.772 | 24.8 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 5Y | 39 | +26.7 | +0.684 ±1.367 | 1.978 | 14.7 | n<100 |
| keltner_d1_trend@v7 | base | XAGUSD | H4 | 10Y | 78 | +22.7 | +0.291 ±0.758 | 1.385 | 26.2 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 5Y | 44 | +30.3 | +0.688 ±0.719 | 2.055 | 7.2 | n<100 |
| keltner_d1_trend@v7 | base | ETHUSD | H4 | 10Y | 73 | +30.9 | +0.424 ±0.533 | 1.541 | 16.1 | n<100 ! |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 5Y | 43 | +24.5 | +0.570 ±0.916 | 1.974 | 5.2 | n<100 |
| keltner_d1_trend@v7 | base | USDJPY | H4 | 10Y | 70 | +32.0 | +0.458 ±0.652 | 1.795 | 11.1 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | BTCUSD | H4 | 5Y | 16 | +16.2 | +1.011 ±1.687 | 2.388 | 4.7 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | BTCUSD | H4 | 10Y | 30 | +31.6 | +1.054 ±1.130 | 2.706 | 5.1 | n<100 ! |
| keltner_d1_trend@v7 | +vol_calm | XAUUSD | H4 | 5Y | 17 | -6.6 | -0.387 ±0.550 | 0.507 | 7.5 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | XAUUSD | H4 | 10Y | 29 | -1.9 | -0.066 ±0.567 | 0.909 | 7.5 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | NAS100 | H4 | 5Y | 20 | +16.5 | +0.826 ±0.928 | 3.063 | 3.1 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | NAS100 | H4 | 10Y | 46 | +7.0 | +0.153 ±0.472 | 1.267 | 9.5 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | GER40 | H4 | 5Y | 22 | -11.6 | -0.525 ±0.366 | 0.315 | 11.6 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | GER40 | H4 | 10Y | 43 | -17.9 | -0.415 ±0.283 | 0.43 | 18.8 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | US500 | H4 | 5Y | 22 | +0.7 | +0.030 ±0.476 | 1.062 | 3.7 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | US500 | H4 | 10Y | 57 | -10.2 | -0.179 ±0.418 | 0.739 | 20.2 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | XAGUSD | H4 | 5Y | 5 | +1.4 | +0.279 ±1.392 | 1.439 | 2.3 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | XAGUSD | H4 | 10Y | 17 | +4.1 | +0.242 ±1.206 | 1.31 | 8.1 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | ETHUSD | H4 | 5Y | 15 | +15.5 | +1.035 ±1.510 | 2.642 | 6.2 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | ETHUSD | H4 | 10Y | 23 | +10.2 | +0.443 ±1.049 | 1.573 | 8.4 | n<100 ! |
| keltner_d1_trend@v7 | +vol_calm | USDJPY | H4 | 5Y | 23 | +7.8 | +0.339 ±0.591 | 1.774 | 5.1 | n<100 |
| keltner_d1_trend@v7 | +vol_calm | USDJPY | H4 | 10Y | 38 | +1.9 | +0.049 ±0.400 | 1.096 | 6.5 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | BTCUSD | H4 | 5Y | 36 | +36.8 | +1.023 ±1.095 | 2.606 | 5.5 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | BTCUSD | H4 | 10Y | 62 | +51.7 | +0.833 ±0.832 | 2.124 | 13.7 | n<100 ! |
| keltner_d1_trend@v7 | -vol_calm | XAUUSD | H4 | 5Y | 40 | +24.5 | +0.612 ±0.860 | 1.905 | 6.0 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | XAUUSD | H4 | 10Y | 72 | +25.9 | +0.360 ±0.567 | 1.526 | 9.4 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | NAS100 | H4 | 5Y | 28 | +6.2 | +0.221 ±0.562 | 1.415 | 3.6 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | NAS100 | H4 | 10Y | 57 | -1.1 | -0.020 ±0.359 | 0.969 | 9.4 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | GER40 | H4 | 5Y | 21 | +12.5 | +0.596 ±0.889 | 2.079 | 3.8 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | GER40 | H4 | 10Y | 55 | +3.1 | +0.057 ±0.420 | 1.087 | 12.5 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | US500 | H4 | 5Y | 27 | +1.5 | +0.054 ±0.663 | 1.078 | 9.5 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | US500 | H4 | 10Y | 55 | -3.7 | -0.066 ±0.453 | 0.907 | 17.6 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | XAGUSD | H4 | 5Y | 38 | +27.4 | +0.722 ±1.402 | 2.039 | 14.8 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | XAGUSD | H4 | 10Y | 74 | +21.3 | +0.288 ±0.794 | 1.38 | 25.5 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | ETHUSD | H4 | 5Y | 37 | +14.1 | +0.382 ±0.656 | 1.576 | 8.1 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | ETHUSD | H4 | 10Y | 65 | +15.1 | +0.232 ±0.503 | 1.295 | 13.2 | n<100 ! |
| keltner_d1_trend@v7 | -vol_calm | USDJPY | H4 | 5Y | 37 | +24.3 | +0.658 ±1.059 | 2.019 | 5.1 | n<100 |
| keltner_d1_trend@v7 | -vol_calm | USDJPY | H4 | 10Y | 61 | +31.0 | +0.508 ±0.741 | 1.832 | 10.4 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | BTCUSD | H4 | 5Y | 26 | +15.5 | +0.595 ±1.341 | 1.774 | 6.5 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | BTCUSD | H4 | 10Y | 47 | +8.2 | +0.173 ±0.872 | 1.202 | 18.2 | n<100 ! |
| keltner_d1_trend@v7 | +vol_expanding | XAUUSD | H4 | 5Y | 14 | +22.4 | +1.598 ±1.419 | 4.851 | 2.2 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | XAUUSD | H4 | 10Y | 37 | +15.2 | +0.411 ±0.662 | 1.658 | 9.7 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | NAS100 | H4 | 5Y | 12 | +3.4 | +0.283 ±1.048 | 1.445 | 3.2 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | NAS100 | H4 | 10Y | 27 | -0.2 | -0.007 ±0.553 | 0.99 | 7.3 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | GER40 | H4 | 5Y | 6 | +5.7 | +0.954 ±1.629 | 2.644 | 2.4 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | GER40 | H4 | 10Y | 18 | +2.9 | +0.162 ±0.705 | 1.243 | 5.5 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | US500 | H4 | 5Y | 10 | +1.4 | +0.135 ±1.284 | 1.181 | 6.5 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | US500 | H4 | 10Y | 18 | +3.1 | +0.172 ±0.836 | 1.263 | 7.8 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | XAGUSD | H4 | 5Y | 21 | +3.5 | +0.166 ±0.869 | 1.233 | 10.7 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | XAGUSD | H4 | 10Y | 41 | -2.9 | -0.071 ±0.566 | 0.908 | 19.4 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | ETHUSD | H4 | 5Y | 21 | +7.7 | +0.365 ±0.815 | 1.636 | 3.2 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | ETHUSD | H4 | 10Y | 41 | +22.8 | +0.557 ±0.617 | 1.968 | 3.2 | n<100 ! |
| keltner_d1_trend@v7 | +vol_expanding | USDJPY | H4 | 5Y | 17 | +3.1 | +0.182 ±0.578 | 1.358 | 3.0 | n<100 |
| keltner_d1_trend@v7 | +vol_expanding | USDJPY | H4 | 10Y | 23 | +17.5 | +0.760 ±1.033 | 2.455 | 3.0 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | BTCUSD | H4 | 5Y | 36 | +26.0 | +0.723 ±0.982 | 2.111 | 6.9 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | BTCUSD | H4 | 10Y | 56 | +53.0 | +0.947 ±0.805 | 2.55 | 7.2 | n<100 ! |
| keltner_d1_trend@v7 | -vol_expanding | XAUUSD | H4 | 5Y | 39 | +8.3 | +0.212 ±0.786 | 1.285 | 10.6 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | XAUUSD | H4 | 10Y | 64 | +20.6 | +0.321 ±0.588 | 1.466 | 12.3 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | NAS100 | H4 | 5Y | 37 | +6.2 | +0.168 ±0.570 | 1.278 | 6.6 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | NAS100 | H4 | 10Y | 76 | -11.4 | -0.150 ±0.324 | 0.784 | 20.7 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | GER40 | H4 | 5Y | 32 | +6.4 | +0.200 ±0.615 | 1.333 | 6.4 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | GER40 | H4 | 10Y | 68 | -6.7 | -0.098 ±0.346 | 0.857 | 21.6 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | US500 | H4 | 5Y | 31 | +2.4 | +0.077 ±0.477 | 1.141 | 7.5 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | US500 | H4 | 10Y | 74 | -16.3 | -0.220 ±0.320 | 0.688 | 27.7 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | XAGUSD | H4 | 5Y | 37 | +26.7 | +0.722 ±1.433 | 2.009 | 14.7 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | XAGUSD | H4 | 10Y | 67 | +21.7 | +0.324 ±0.859 | 1.425 | 24.2 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | ETHUSD | H4 | 5Y | 34 | +16.9 | +0.498 ±0.815 | 1.738 | 6.2 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | ETHUSD | H4 | 10Y | 53 | +2.5 | +0.048 ±0.576 | 1.056 | 18.0 | n<100 ! |
| keltner_d1_trend@v7 | -vol_expanding | USDJPY | H4 | 5Y | 41 | +25.2 | +0.614 ±0.959 | 2.04 | 5.4 | n<100 |
| keltner_d1_trend@v7 | -vol_expanding | USDJPY | H4 | 10Y | 68 | +13.6 | +0.200 ±0.595 | 1.332 | 16.2 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | BTCUSD | H4 | 5Y | 31 | +33.0 | +1.064 ±1.282 | 2.591 | 4.2 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | BTCUSD | H4 | 10Y | 50 | +53.0 | +1.060 ±0.974 | 2.528 | 9.3 | n<100 ! |
| keltner_d1_trend@v7 | +d1_uptrend | XAUUSD | H4 | 5Y | 39 | +18.9 | +0.486 ±0.867 | 1.683 | 7.0 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | XAUUSD | H4 | 10Y | 62 | +31.5 | +0.508 ±0.651 | 1.723 | 10.4 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | NAS100 | H4 | 5Y | 32 | +13.2 | +0.411 ±0.649 | 1.777 | 4.0 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | NAS100 | H4 | 10Y | 67 | +7.7 | +0.115 ±0.368 | 1.196 | 12.0 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | GER40 | H4 | 5Y | 32 | -3.8 | -0.119 ±0.556 | 0.826 | 9.9 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | GER40 | H4 | 10Y | 62 | -15.2 | -0.244 ±0.340 | 0.657 | 21.3 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | US500 | H4 | 5Y | 26 | +6.3 | +0.242 ±0.685 | 1.4 | 5.9 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | US500 | H4 | 10Y | 69 | -7.5 | -0.109 ±0.374 | 0.844 | 23.8 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | XAGUSD | H4 | 5Y | 33 | +31.6 | +0.957 ±1.605 | 2.452 | 9.8 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | XAGUSD | H4 | 10Y | 62 | +23.0 | +0.371 ±0.935 | 1.477 | 19.5 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | ETHUSD | H4 | 5Y | 23 | +11.0 | +0.477 ±0.970 | 1.755 | 3.9 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | ETHUSD | H4 | 10Y | 48 | +20.4 | +0.424 ±0.655 | 1.57 | 10.9 | n<100 ! |
| keltner_d1_trend@v7 | +d1_uptrend | USDJPY | H4 | 5Y | 40 | +21.1 | +0.527 ±0.974 | 1.867 | 6.1 | n<100 |
| keltner_d1_trend@v7 | +d1_uptrend | USDJPY | H4 | 10Y | 59 | +15.5 | +0.263 ±0.690 | 1.419 | 12.5 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | BTCUSD | H4 | 5Y | 14 | +2.1 | +0.152 ±1.347 | 1.188 | 8.0 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | BTCUSD | H4 | 10Y | 22 | -2.2 | -0.099 ±0.902 | 0.882 | 8.8 | n<100 ! |
| keltner_d1_trend@v7 | -d1_uptrend | XAUUSD | H4 | 5Y | 7 | +3.9 | +0.553 ±1.433 | 1.886 | 3.1 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | XAUUSD | H4 | 10Y | 13 | +3.2 | +0.245 ±0.808 | 1.458 | 3.3 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | NAS100 | H4 | 5Y | 8 | -1.7 | -0.212 ±0.661 | 0.652 | 4.6 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | NAS100 | H4 | 10Y | 11 | -3.9 | -0.356 ±0.502 | 0.449 | 6.8 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | GER40 | H4 | 5Y | 4 | +5.9 | +1.470 ±2.292 | 4.342 | 1.8 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | GER40 | H4 | 10Y | 10 | +1.7 | +0.168 ±1.098 | 1.232 | 6.0 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | US500 | H4 | 5Y | 3 | -0.5 | -0.180 ±0.975 | 0.641 | 1.5 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | US500 | H4 | 10Y | 6 | -2.0 | -0.341 ±0.607 | 0.433 | 2.0 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | XAGUSD | H4 | 5Y | 10 | -8.1 | -0.807 ±0.287 | 0.072 | 8.1 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | XAGUSD | H4 | 10Y | 18 | -10.3 | -0.574 ±0.323 | 0.213 | 10.3 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | ETHUSD | H4 | 5Y | 18 | +12.8 | +0.710 ±1.147 | 2.049 | 4.2 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | ETHUSD | H4 | 10Y | 24 | +4.4 | +0.184 ±0.958 | 1.195 | 9.6 | n<100 ! |
| keltner_d1_trend@v7 | -d1_uptrend | USDJPY | H4 | 5Y | 8 | +3.2 | +0.398 ±1.199 | 1.708 | 3.5 | n<100 |
| keltner_d1_trend@v7 | -d1_uptrend | USDJPY | H4 | 10Y | 15 | +4.0 | +0.269 ±0.711 | 1.565 | 3.5 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | BTCUSD | H4 | 5Y | 31 | +34.7 | +1.120 ±1.275 | 2.823 | 4.2 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | BTCUSD | H4 | 10Y | 49 | +51.5 | +1.051 ±0.967 | 2.683 | 8.6 | n<100 ! |
| keltner_d1_trend@v7 | +d1_mom12_with | XAUUSD | H4 | 5Y | 40 | +18.3 | +0.458 ±0.833 | 1.681 | 7.0 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | XAUUSD | H4 | 10Y | 61 | +20.9 | +0.342 ±0.611 | 1.479 | 10.0 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | NAS100 | H4 | 5Y | 31 | +11.1 | +0.357 ±0.674 | 1.619 | 4.0 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | NAS100 | H4 | 10Y | 65 | +4.5 | +0.069 ±0.373 | 1.116 | 10.6 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | GER40 | H4 | 5Y | 29 | +1.4 | +0.048 ±0.634 | 1.077 | 8.7 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | GER40 | H4 | 10Y | 53 | -9.0 | -0.170 ±0.403 | 0.762 | 19.2 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | US500 | H4 | 5Y | 21 | +10.5 | +0.498 ±0.822 | 1.9 | 3.4 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | US500 | H4 | 10Y | 63 | -2.3 | -0.036 ±0.407 | 0.947 | 19.5 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | XAGUSD | H4 | 5Y | 31 | +29.3 | +0.947 ±1.710 | 2.332 | 12.0 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | XAGUSD | H4 | 10Y | 47 | +37.7 | +0.803 ±1.217 | 2.124 | 14.7 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | ETHUSD | H4 | 5Y | 29 | -3.7 | -0.127 ±0.716 | 0.831 | 13.2 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | ETHUSD | H4 | 10Y | 50 | +12.7 | +0.255 ±0.603 | 1.346 | 13.2 | n<100 ! |
| keltner_d1_trend@v7 | +d1_mom12_with | USDJPY | H4 | 5Y | 41 | +21.6 | +0.526 ±0.956 | 1.862 | 7.2 | n<100 |
| keltner_d1_trend@v7 | +d1_mom12_with | USDJPY | H4 | 10Y | 52 | +19.2 | +0.369 ±0.758 | 1.658 | 7.9 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | BTCUSD | H4 | 5Y | 13 | +2.1 | +0.161 ±1.455 | 1.184 | 7.6 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | BTCUSD | H4 | 10Y | 19 | +5.2 | +0.275 ±1.189 | 1.314 | 8.6 | n<100 ! |
| keltner_d1_trend@v7 | -d1_mom12_with | XAUUSD | H4 | 5Y | 8 | +2.1 | +0.266 ±1.416 | 1.344 | 6.2 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | XAUUSD | H4 | 10Y | 15 | +13.4 | +0.894 ±1.355 | 2.415 | 6.2 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | NAS100 | H4 | 5Y | 7 | -1.9 | -0.278 ±0.572 | 0.508 | 3.7 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | NAS100 | H4 | 10Y | 8 | -3.0 | -0.379 ±0.523 | 0.398 | 4.8 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | GER40 | H4 | 5Y | 5 | +3.4 | +0.674 ±1.616 | 2.213 | 1.8 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | GER40 | H4 | 10Y | 16 | +0.4 | +0.026 ±0.603 | 1.048 | 4.9 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | US500 | H4 | 5Y | 7 | -3.9 | -0.563 ±0.468 | 0.196 | 4.9 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | US500 | H4 | 10Y | 10 | -6.1 | -0.611 ±0.351 | 0.136 | 6.1 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | XAGUSD | H4 | 5Y | 12 | -7.1 | -0.590 ±0.444 | 0.265 | 9.0 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | XAGUSD | H4 | 10Y | 25 | -19.4 | -0.775 ±0.240 | 0.122 | 21.3 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | ETHUSD | H4 | 5Y | 10 | +24.7 | +2.474 ±1.849 | 7.152 | 1.3 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | ETHUSD | H4 | 10Y | 20 | +13.5 | +0.673 ±1.202 | 1.729 | 12.2 | n<100 ! |
| keltner_d1_trend@v7 | -d1_mom12_with | USDJPY | H4 | 5Y | 8 | +0.8 | +0.100 ±0.929 | 1.177 | 2.5 | n<100 |
| keltner_d1_trend@v7 | -d1_mom12_with | USDJPY | H4 | 10Y | 23 | +0.3 | +0.011 ±0.610 | 1.017 | 9.2 | n<100 |

Data warnings:
- keltner_d1_trend@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
