# JOB keltner-d1-v7-stop-sweep | sweep | keltner_d1_trend@v7 | 2026-11-01 16:48 UTC | 96 runs in 221s
Q: Does the daily breakout's 1-ATR stop hold at its neighbours?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base (sl_datr=1.0) | 3Y | 206 | +130.4 | +0.633 ±0.412 | +2.37 | screen ✓ |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | 5Y | 317 | +164.1 | +0.518 ±0.309 | +2.57 | screen ✓ |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | 10Y | 602 | +165.3 | +0.275 ±0.196 | +2.17 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=0.8 | 3Y | 217 | +176.0 | +0.811 ±0.483 | +2.59 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=0.8 | 5Y | 338 | +216.6 | +0.641 ±0.357 | +2.75 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=0.8 | 10Y | 651 | +214.2 | +0.329 ±0.223 | +2.29 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=1.2 | 3Y | 196 | +106.2 | +0.542 ±0.365 | +2.29 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=1.2 | 5Y | 299 | +138.4 | +0.463 ±0.275 | +2.57 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=1.2 | 10Y | 574 | +130.3 | +0.227 ±0.174 | +2.02 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=1.4 | 3Y | 186 | +93.2 | +0.501 ±0.332 | +2.33 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=1.4 | 5Y | 284 | +123.0 | +0.433 ±0.251 | +2.64 | screen ✓ |
| keltner_d1_trend@v7 | sl_datr=1.4 | 10Y | 550 | +113.8 | +0.207 ±0.158 | +2.03 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v7 | base (sl_datr=1.0) | BTCUSD | H4 | 3Y | 30 | +26.7 | +0.890 ±1.305 | 2.33 | 6.4 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | BTCUSD | H4 | 5Y | 43 | +39.0 | +0.906 ±1.012 | 2.358 | 8.0 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | BTCUSD | H4 | 10Y | 71 | +69.8 | +0.983 ±0.783 | 2.457 | 8.1 | n<100 ! |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | XAUUSD | H4 | 3Y | 29 | +20.0 | +0.688 ±1.117 | 2.029 | 7.0 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | XAUUSD | H4 | 5Y | 43 | +22.5 | +0.524 ±0.805 | 1.759 | 7.0 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | XAUUSD | H4 | 10Y | 77 | +28.5 | +0.371 ±0.540 | 1.537 | 10.2 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | NAS100 | H4 | 3Y | 24 | +14.6 | +0.608 ±0.874 | 2.068 | 4.0 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | NAS100 | H4 | 5Y | 38 | +13.4 | +0.354 ±0.592 | 1.617 | 5.7 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | NAS100 | H4 | 10Y | 81 | +1.5 | +0.018 ±0.330 | 1.028 | 16.3 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | GER40 | H4 | 3Y | 23 | +4.7 | +0.203 ±0.790 | 1.316 | 4.9 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | GER40 | H4 | 5Y | 34 | +3.9 | +0.114 ±0.588 | 1.177 | 5.8 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | GER40 | H4 | 10Y | 73 | -8.9 | -0.122 ±0.329 | 0.822 | 19.7 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | US500 | H4 | 3Y | 21 | +14.5 | +0.689 ±0.846 | 2.317 | 3.4 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | US500 | H4 | 5Y | 35 | +8.4 | +0.240 ±0.548 | 1.42 | 7.2 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | US500 | H4 | 10Y | 78 | -7.2 | -0.092 ±0.343 | 0.865 | 24.5 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | XAGUSD | H4 | 3Y | 24 | +34.6 | +1.442 ±2.187 | 3.164 | 8.0 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | XAGUSD | H4 | 5Y | 39 | +26.7 | +0.684 ±1.367 | 1.978 | 14.7 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | XAGUSD | H4 | 10Y | 78 | +19.7 | +0.252 ±0.757 | 1.328 | 26.2 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | ETHUSD | H4 | 3Y | 29 | +15.2 | +0.523 ±0.961 | 1.702 | 8.2 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | ETHUSD | H4 | 5Y | 43 | +24.7 | +0.575 ±0.730 | 1.834 | 8.2 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | ETHUSD | H4 | 10Y | 74 | +29.9 | +0.405 ±0.526 | 1.515 | 16.1 | n<100 ! |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | USDJPY | H4 | 3Y | 26 | +0.3 | +0.010 ±0.508 | 1.018 | 5.2 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | USDJPY | H4 | 5Y | 42 | +25.5 | +0.608 ±0.936 | 2.058 | 5.2 | n<100 |
| keltner_d1_trend@v7 | base (sl_datr=1.0) | USDJPY | H4 | 10Y | 70 | +32.0 | +0.458 ±0.652 | 1.795 | 11.1 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | BTCUSD | H4 | 3Y | 30 | +38.0 | +1.266 ±1.599 | 2.887 | 6.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | BTCUSD | H4 | 5Y | 45 | +53.2 | +1.181 ±1.187 | 2.715 | 9.1 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | BTCUSD | H4 | 10Y | 74 | +92.4 | +1.249 ±0.920 | 2.748 | 9.1 | n<100 ! |
| keltner_d1_trend@v7 | sl_datr=0.8 | XAUUSD | H4 | 3Y | 30 | +27.7 | +0.923 ±1.333 | 2.288 | 8.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | XAUUSD | H4 | 5Y | 44 | +33.1 | +0.752 ±0.967 | 2.035 | 8.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | XAUUSD | H4 | 10Y | 81 | +41.5 | +0.512 ±0.630 | 1.691 | 11.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | NAS100 | H4 | 3Y | 25 | +19.8 | +0.792 ±1.030 | 2.286 | 5.1 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | NAS100 | H4 | 5Y | 40 | +18.4 | +0.461 ±0.686 | 1.738 | 6.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | NAS100 | H4 | 10Y | 90 | -3.9 | -0.043 ±0.355 | 0.941 | 25.9 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | GER40 | H4 | 3Y | 25 | +6.2 | +0.250 ±0.900 | 1.344 | 5.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | GER40 | H4 | 5Y | 37 | +5.5 | +0.148 ±0.668 | 1.204 | 7.3 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | GER40 | H4 | 10Y | 80 | -10.5 | -0.132 ±0.367 | 0.831 | 25.3 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | US500 | H4 | 3Y | 21 | +20.2 | +0.962 ±1.023 | 2.759 | 3.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | US500 | H4 | 5Y | 35 | +14.1 | +0.404 ±0.662 | 1.668 | 7.2 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | US500 | H4 | 10Y | 82 | -4.3 | -0.053 ±0.394 | 0.929 | 26.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | XAGUSD | H4 | 3Y | 27 | +42.1 | +1.559 ±2.418 | 3.035 | 11.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | XAGUSD | H4 | 5Y | 44 | +30.8 | +0.700 ±1.504 | 1.874 | 20.9 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | XAGUSD | H4 | 10Y | 85 | +26.5 | +0.311 ±0.857 | 1.372 | 30.9 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | ETHUSD | H4 | 3Y | 31 | +20.9 | +0.673 ±1.105 | 1.84 | 8.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | ETHUSD | H4 | 5Y | 48 | +28.5 | +0.594 ±0.803 | 1.78 | 8.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | ETHUSD | H4 | 10Y | 82 | +35.1 | +0.428 ±0.579 | 1.496 | 18.7 | n<100 ! |
| keltner_d1_trend@v7 | sl_datr=0.8 | USDJPY | H4 | 3Y | 28 | +1.1 | +0.040 ±0.572 | 1.063 | 7.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | USDJPY | H4 | 5Y | 45 | +32.9 | +0.732 ±1.083 | 2.168 | 7.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=0.8 | USDJPY | H4 | 10Y | 77 | +37.6 | +0.488 ±0.737 | 1.731 | 17.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | BTCUSD | H4 | 3Y | 30 | +19.3 | +0.642 ±1.107 | 1.972 | 6.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | BTCUSD | H4 | 5Y | 43 | +28.8 | +0.669 ±0.859 | 2.033 | 7.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | BTCUSD | H4 | 10Y | 70 | +53.3 | +0.761 ±0.675 | 2.168 | 7.6 | n<100 ! |
| keltner_d1_trend@v7 | sl_datr=1.2 | XAUUSD | H4 | 3Y | 29 | +13.7 | +0.474 ±0.947 | 1.721 | 7.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | XAUUSD | H4 | 5Y | 42 | +15.5 | +0.369 ±0.699 | 1.552 | 7.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | XAUUSD | H4 | 10Y | 74 | +20.5 | +0.277 ±0.477 | 1.423 | 7.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | NAS100 | H4 | 3Y | 24 | +10.7 | +0.446 ±0.743 | 1.831 | 3.9 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | NAS100 | H4 | 5Y | 36 | +12.2 | +0.340 ±0.527 | 1.672 | 3.9 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | NAS100 | H4 | 10Y | 79 | -0.4 | -0.005 ±0.290 | 0.992 | 15.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | GER40 | H4 | 3Y | 21 | +5.0 | +0.240 ±0.723 | 1.45 | 3.3 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | GER40 | H4 | 5Y | 32 | +3.7 | +0.115 ±0.526 | 1.206 | 5.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | GER40 | H4 | 10Y | 70 | -8.4 | -0.120 ±0.291 | 0.804 | 18.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | US500 | H4 | 3Y | 21 | +10.8 | +0.516 ±0.725 | 2.038 | 3.1 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | US500 | H4 | 5Y | 35 | +5.2 | +0.148 ±0.468 | 1.28 | 6.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | US500 | H4 | 10Y | 75 | -7.4 | -0.098 ±0.304 | 0.841 | 20.3 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | XAGUSD | H4 | 3Y | 22 | +28.7 | +1.304 ±2.000 | 3.098 | 7.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | XAGUSD | H4 | 5Y | 35 | +23.9 | +0.683 ±1.274 | 2.12 | 10.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | XAGUSD | H4 | 10Y | 71 | +17.4 | +0.245 ±0.700 | 1.351 | 20.8 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | ETHUSD | H4 | 3Y | 25 | +15.3 | +0.613 ±0.927 | 1.963 | 8.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | ETHUSD | H4 | 5Y | 37 | +25.7 | +0.694 ±0.707 | 2.22 | 8.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | ETHUSD | H4 | 10Y | 68 | +27.9 | +0.410 ±0.486 | 1.589 | 14.6 | n<100 ! |
| keltner_d1_trend@v7 | sl_datr=1.2 | USDJPY | H4 | 3Y | 24 | +2.6 | +0.108 ±0.476 | 1.221 | 5.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | USDJPY | H4 | 5Y | 39 | +23.4 | +0.601 ±0.843 | 2.193 | 5.5 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.2 | USDJPY | H4 | 10Y | 67 | +27.3 | +0.408 ±0.571 | 1.789 | 10.3 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | BTCUSD | H4 | 3Y | 27 | +17.2 | +0.639 ±1.059 | 2.053 | 5.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | BTCUSD | H4 | 5Y | 40 | +24.7 | +0.619 ±0.798 | 2.032 | 7.2 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | BTCUSD | H4 | 10Y | 66 | +44.8 | +0.678 ±0.621 | 2.108 | 7.9 | n<100 ! |
| keltner_d1_trend@v7 | sl_datr=1.4 | XAUUSD | H4 | 3Y | 27 | +13.0 | +0.482 ±0.870 | 1.86 | 4.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | XAUUSD | H4 | 5Y | 39 | +14.8 | +0.380 ±0.646 | 1.656 | 4.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | XAUUSD | H4 | 10Y | 71 | +17.7 | +0.250 ±0.429 | 1.427 | 6.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | NAS100 | H4 | 3Y | 22 | +10.6 | +0.483 ±0.696 | 2.05 | 3.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | NAS100 | H4 | 5Y | 33 | +12.5 | +0.379 ±0.492 | 1.89 | 3.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | NAS100 | H4 | 10Y | 76 | +0.3 | +0.004 ±0.263 | 1.007 | 14.9 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | GER40 | H4 | 3Y | 21 | +3.4 | +0.162 ±0.631 | 1.324 | 3.1 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | GER40 | H4 | 5Y | 32 | +1.7 | +0.052 ±0.461 | 1.099 | 5.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | GER40 | H4 | 10Y | 70 | -10.3 | -0.147 ±0.255 | 0.742 | 17.2 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | US500 | H4 | 3Y | 21 | +8.8 | +0.418 ±0.631 | 1.923 | 2.8 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | US500 | H4 | 5Y | 34 | +4.9 | +0.143 ±0.416 | 1.313 | 5.0 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | US500 | H4 | 10Y | 73 | -5.1 | -0.070 ±0.272 | 0.87 | 15.4 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | XAGUSD | H4 | 3Y | 19 | +27.6 | +1.453 ±1.995 | 3.827 | 4.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | XAGUSD | H4 | 5Y | 30 | +26.4 | +0.880 ±1.284 | 2.794 | 6.2 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | XAGUSD | H4 | 10Y | 62 | +23.1 | +0.372 ±0.695 | 1.617 | 16.3 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | ETHUSD | H4 | 3Y | 25 | +11.9 | +0.475 ±0.808 | 1.792 | 7.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | ETHUSD | H4 | 5Y | 37 | +20.3 | +0.548 ±0.617 | 2.021 | 7.6 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | ETHUSD | H4 | 10Y | 65 | +23.0 | +0.354 ±0.444 | 1.548 | 13.2 | n<100 ! |
| keltner_d1_trend@v7 | sl_datr=1.4 | USDJPY | H4 | 3Y | 24 | +0.7 | +0.028 ±0.427 | 1.058 | 5.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | USDJPY | H4 | 5Y | 39 | +17.7 | +0.453 ±0.731 | 1.918 | 5.7 | n<100 |
| keltner_d1_trend@v7 | sl_datr=1.4 | USDJPY | H4 | 10Y | 67 | +20.3 | +0.303 ±0.495 | 1.617 | 9.3 | n<100 |

Data warnings:
- keltner_d1_trend@v7|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|sl_datr=0.8|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|sl_datr=0.8|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|sl_datr=1.2|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|sl_datr=1.2|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|sl_datr=1.4|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|sl_datr=1.4|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
