# JOB keltner-d1-band-sweep | sweep | keltner_d1_trend@v1 | 2026-10-15 13:44 UTC | 96 runs in 121s
Q: Does keltner_d1_trend@v1 earn more with a daily band of 1.5, 2.5 or 3.0 ATR instead of 2.0?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base (kc_mult=2.0) | 3Y | 131 | +38.6 | +0.295 ±0.250 | screen ✓ |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | 5Y | 197 | +55.5 | +0.282 ±0.198 | screen ✓ |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | 10Y | 377 | +43.4 | +0.115 ±0.130 | screen ✓ |
| keltner_d1_trend@v1 | kc_mult=1.5 | 3Y | 184 | +56.9 | +0.309 ±0.264 | screen ✓ |
| keltner_d1_trend@v1 | kc_mult=1.5 | 5Y | 280 | +79.8 | +0.285 ±0.198 | screen ✓ |
| keltner_d1_trend@v1 | kc_mult=1.5 | 10Y | 539 | +65.5 | +0.122 ±0.127 | screen ✓ |
| keltner_d1_trend@v1 | kc_mult=2.5 | 3Y | 81 | +39.1 | +0.482 ±0.315 | n<100 screen ✓ |
| keltner_d1_trend@v1 | kc_mult=2.5 | 5Y | 127 | +47.7 | +0.376 ±0.232 | screen ✓ |
| keltner_d1_trend@v1 | kc_mult=2.5 | 10Y | 247 | +39.9 | +0.162 ±0.151 | screen ✓ |
| keltner_d1_trend@v1 | kc_mult=3.0 | 3Y | 58 | +26.4 | +0.455 ±0.355 | n<100 screen ✓ |
| keltner_d1_trend@v1 | kc_mult=3.0 | 5Y | 89 | +30.1 | +0.339 ±0.259 | n<100 screen ✓ |
| keltner_d1_trend@v1 | kc_mult=3.0 | 10Y | 164 | +30.8 | +0.188 ±0.171 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base (kc_mult=2.0) | BTCUSD | H4 | 3Y | 16 | +12.4 | +0.775 ±1.011 | 3.054 | 2.1 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | BTCUSD | H4 | 10Y | 45 | +29.4 | +0.653 ±0.522 | 2.667 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | XAUUSD | H4 | 3Y | 21 | +4.7 | +0.224 ±0.668 | 1.457 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | XAUUSD | H4 | 10Y | 49 | +9.7 | +0.199 ±0.365 | 1.456 | 5.4 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | NAS100 | H4 | 3Y | 15 | +2.9 | +0.192 ±0.499 | 1.592 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | NAS100 | H4 | 5Y | 24 | +1.9 | +0.078 ±0.334 | 1.242 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | NAS100 | H4 | 10Y | 51 | -5.9 | -0.116 ±0.199 | 0.706 | 9.9 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | GER40 | H4 | 3Y | 15 | +1.5 | +0.102 ±0.567 | 1.232 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | GER40 | H4 | 5Y | 20 | +2.0 | +0.100 ±0.451 | 1.244 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | GER40 | H4 | 10Y | 45 | -5.4 | -0.119 ±0.242 | 0.74 | 9.8 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | US500 | H4 | 3Y | 13 | +4.1 | +0.314 ±0.547 | 2.152 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | US500 | H4 | 5Y | 21 | +2.2 | +0.106 ±0.364 | 1.345 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | US500 | H4 | 10Y | 47 | -6.3 | -0.134 ±0.284 | 0.702 | 12.3 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | XAGUSD | H4 | 3Y | 15 | +12.6 | +0.842 ±1.125 | 3.532 | 2.5 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | ETHUSD | H4 | 3Y | 17 | +5.5 | +0.323 ±0.676 | 1.686 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | ETHUSD | H4 | 10Y | 49 | +8.8 | +0.179 ±0.332 | 1.396 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | USDJPY | H4 | 3Y | 19 | -5.1 | -0.269 ±0.310 | 0.463 | 5.3 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | USDJPY | H4 | 5Y | 30 | +5.1 | +0.169 ±0.629 | 1.356 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base (kc_mult=2.0) | USDJPY | H4 | 10Y | 44 | +6.6 | +0.151 ±0.462 | 1.345 | 5.7 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | BTCUSD | H4 | 3Y | 25 | +9.9 | +0.397 ±0.786 | 1.799 | 3.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | BTCUSD | H4 | 5Y | 38 | +13.3 | +0.351 ±0.597 | 1.659 | 6.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | BTCUSD | H4 | 10Y | 63 | +30.5 | +0.485 ±0.492 | 1.945 | 6.6 | n<100 ! |
| keltner_d1_trend@v1 | kc_mult=1.5 | XAUUSD | H4 | 3Y | 28 | +4.2 | +0.150 ±0.541 | 1.298 | 5.0 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | XAUUSD | H4 | 5Y | 39 | +5.2 | +0.134 ±0.431 | 1.254 | 5.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | XAUUSD | H4 | 10Y | 70 | +5.5 | +0.079 ±0.303 | 1.151 | 7.3 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | NAS100 | H4 | 3Y | 22 | +4.8 | +0.218 ±0.557 | 1.489 | 3.5 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | NAS100 | H4 | 5Y | 33 | +7.0 | +0.212 ±0.397 | 1.544 | 3.5 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | NAS100 | H4 | 10Y | 75 | -3.5 | -0.047 ±0.219 | 0.899 | 13.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | GER40 | H4 | 3Y | 21 | +1.3 | +0.064 ±0.455 | 1.155 | 2.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | GER40 | H4 | 5Y | 31 | +0.6 | +0.018 ±0.352 | 1.043 | 3.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | GER40 | H4 | 10Y | 69 | -11.5 | -0.167 ±0.201 | 0.663 | 15.7 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | US500 | H4 | 3Y | 21 | +3.2 | +0.155 ±0.483 | 1.368 | 2.5 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | US500 | H4 | 5Y | 34 | +0.7 | +0.019 ±0.324 | 1.046 | 4.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | US500 | H4 | 10Y | 73 | -9.3 | -0.127 ±0.227 | 0.738 | 14.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | XAGUSD | H4 | 3Y | 18 | +25.4 | +1.411 ±1.840 | 4.846 | 3.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | XAGUSD | H4 | 5Y | 29 | +23.9 | +0.824 ±1.164 | 3.148 | 5.4 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | XAGUSD | H4 | 10Y | 61 | +21.0 | +0.345 ±0.614 | 1.688 | 14.5 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | ETHUSD | H4 | 3Y | 25 | +8.1 | +0.325 ±0.642 | 1.637 | 6.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | ETHUSD | H4 | 5Y | 38 | +16.9 | +0.446 ±0.486 | 1.987 | 6.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | ETHUSD | H4 | 10Y | 63 | +17.9 | +0.284 ±0.363 | 1.527 | 9.0 | n<100 ! |
| keltner_d1_trend@v1 | kc_mult=1.5 | USDJPY | H4 | 3Y | 24 | -0.1 | -0.005 ±0.375 | 0.989 | 5.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | USDJPY | H4 | 5Y | 38 | +12.2 | +0.321 ±0.534 | 1.747 | 5.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=1.5 | USDJPY | H4 | 10Y | 65 | +14.9 | +0.230 ±0.384 | 1.547 | 8.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | BTCUSD | H4 | 3Y | 8 | +11.4 | +1.429 ±1.321 | 7.443 | 0.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | BTCUSD | H4 | 5Y | 14 | +14.8 | +1.055 ±0.824 | 5.74 | 0.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | BTCUSD | H4 | 10Y | 31 | +24.4 | +0.787 ±0.544 | 3.958 | 3.2 | n<100 ! |
| keltner_d1_trend@v1 | kc_mult=2.5 | XAUUSD | H4 | 3Y | 14 | +5.7 | +0.404 ±0.797 | 2.116 | 2.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | XAUUSD | H4 | 5Y | 19 | +8.4 | +0.440 ±0.594 | 2.531 | 2.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | XAUUSD | H4 | 10Y | 38 | +5.1 | +0.134 ±0.357 | 1.344 | 5.3 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | NAS100 | H4 | 3Y | 11 | +0.4 | +0.035 ±0.620 | 1.088 | 3.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | NAS100 | H4 | 5Y | 15 | -0.4 | -0.025 ±0.456 | 0.929 | 3.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | NAS100 | H4 | 10Y | 32 | -7.5 | -0.234 ±0.250 | 0.472 | 7.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | GER40 | H4 | 3Y | 8 | +2.0 | +0.254 ±0.688 | 1.717 | 2.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | GER40 | H4 | 5Y | 12 | +1.7 | +0.141 ±0.488 | 1.428 | 2.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | GER40 | H4 | 10Y | 23 | -1.0 | -0.044 ±0.282 | 0.869 | 3.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | US500 | H4 | 3Y | 8 | +2.9 | +0.360 ±0.617 | 2.553 | 1.4 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | US500 | H4 | 5Y | 12 | +0.9 | +0.077 ±0.452 | 1.242 | 2.0 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | US500 | H4 | 10Y | 25 | -1.3 | -0.051 ±0.406 | 0.88 | 7.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | XAGUSD | H4 | 3Y | 11 | +11.2 | +1.014 ±1.432 | 4.087 | 1.4 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | XAGUSD | H4 | 5Y | 17 | +8.9 | +0.521 ±0.956 | 2.416 | 3.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | XAGUSD | H4 | 10Y | 32 | +8.5 | +0.266 ±0.569 | 1.616 | 5.4 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | ETHUSD | H4 | 3Y | 11 | +7.4 | +0.671 ±0.677 | 4.103 | 1.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | ETHUSD | H4 | 5Y | 21 | +8.0 | +0.382 ±0.416 | 2.413 | 2.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | ETHUSD | H4 | 10Y | 41 | +4.1 | +0.101 ±0.300 | 1.248 | 8.2 | n<100 ! |
| keltner_d1_trend@v1 | kc_mult=2.5 | USDJPY | H4 | 3Y | 10 | -1.8 | -0.184 ±0.407 | 0.569 | 2.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | USDJPY | H4 | 5Y | 17 | +5.5 | +0.322 ±0.782 | 1.806 | 2.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=2.5 | USDJPY | H4 | 10Y | 25 | +7.5 | +0.302 ±0.575 | 1.793 | 3.4 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | BTCUSD | H4 | 3Y | 7 | +7.7 | +1.096 ±1.148 | 7.041 | 1.0 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | BTCUSD | H4 | 5Y | 12 | +9.1 | +0.759 ±0.708 | 5.459 | 1.0 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | BTCUSD | H4 | 10Y | 25 | +17.1 | +0.684 ±0.458 | 4.767 | 1.2 | n<100 ! |
| keltner_d1_trend@v1 | kc_mult=3.0 | XAUUSD | H4 | 3Y | 12 | +1.0 | +0.082 ±0.626 | 1.205 | 2.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | XAUUSD | H4 | 5Y | 16 | +2.4 | +0.151 ±0.481 | 1.455 | 2.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | XAUUSD | H4 | 10Y | 28 | +1.2 | +0.043 ±0.322 | 1.119 | 3.4 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | NAS100 | H4 | 3Y | 5 | +1.3 | +0.264 ±0.661 | 2.179 | 1.0 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | NAS100 | H4 | 5Y | 8 | +0.1 | +0.008 ±0.455 | 1.026 | 1.3 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | NAS100 | H4 | 10Y | 16 | -2.9 | -0.182 ±0.264 | 0.504 | 4.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | GER40 | H4 | 3Y | 7 | +1.3 | +0.187 ±0.704 | 1.489 | 1.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | GER40 | H4 | 5Y | 10 | +1.3 | +0.128 ±0.489 | 1.422 | 1.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | GER40 | H4 | 10Y | 15 | +0.3 | +0.023 ±0.348 | 1.074 | 1.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | US500 | H4 | 3Y | 4 | +2.4 | +0.608 ±0.944 | 4.203 | 0.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | US500 | H4 | 5Y | 5 | +2.0 | +0.400 ±0.808 | 2.674 | 0.8 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | US500 | H4 | 10Y | 12 | +1.3 | +0.111 ±0.614 | 1.265 | 2.4 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | XAGUSD | H4 | 3Y | 8 | +10.4 | +1.296 ±1.897 | 5.858 | 1.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | XAGUSD | H4 | 5Y | 10 | +9.1 | +0.914 ±1.555 | 3.724 | 3.1 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | XAGUSD | H4 | 10Y | 21 | +8.9 | +0.423 ±0.796 | 2.078 | 4.9 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | ETHUSD | H4 | 3Y | 10 | +3.8 | +0.382 ±0.566 | 2.413 | 1.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | ETHUSD | H4 | 5Y | 16 | +3.6 | +0.227 ±0.390 | 1.818 | 1.2 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | ETHUSD | H4 | 10Y | 31 | +0.3 | +0.011 ±0.305 | 1.027 | 6.0 | n<100 ! |
| keltner_d1_trend@v1 | kc_mult=3.0 | USDJPY | H4 | 3Y | 5 | -1.5 | -0.297 ±0.286 | 0.096 | 1.6 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | USDJPY | H4 | 5Y | 12 | +2.5 | +0.208 ±0.797 | 1.568 | 2.3 | n<100 |
| keltner_d1_trend@v1 | kc_mult=3.0 | USDJPY | H4 | 10Y | 16 | +4.5 | +0.281 ±0.650 | 1.782 | 2.4 | n<100 |

Data warnings:
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|kc_mult=1.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|kc_mult=1.5|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|kc_mult=2.5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|kc_mult=2.5|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|kc_mult=3.0|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|kc_mult=3.0|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
