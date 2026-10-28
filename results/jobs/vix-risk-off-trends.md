# JOB vix-risk-off-trends | filter | keltner_d1_trend@v2, index_orb@v7, ger40_h1_dual_ma_long_trend@v6 | 2026-10-28 11:39 UTC | 150 runs in 477s
Q: Does the VIX's stress regime (high, or the term inverted) sort our trend rules' losers?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v2 | base | 3Y | 184 | +56.9 | +0.309 ±0.264 | +1.82 | screen ✓ |
| keltner_d1_trend@v2 | base | 5Y | 280 | +79.8 | +0.285 ±0.198 | +2.22 | screen ✓ |
| keltner_d1_trend@v2 | base | 10Y | 539 | +65.5 | +0.122 ±0.127 | +1.48 | screen ✓ |
| keltner_d1_trend@v2 | +vix_calm | 3Y | 182 | +55.7 | +0.306 ±0.267 | +1.78 | screen ✓ |
| keltner_d1_trend@v2 | +vix_calm | 5Y | 262 | +75.4 | +0.288 ±0.200 | +2.21 | screen ✓ |
| keltner_d1_trend@v2 | +vix_calm | 10Y | 496 | +52.2 | +0.105 ±0.129 | +1.26 | screen ✓ |
| keltner_d1_trend@v2 | -vix_calm | 3Y | 7 | +0.2 | +0.027 | +0.07 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | 5Y | 35 | +11.3 | +0.322 | +0.90 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | 10Y | 82 | +19.3 | +0.235 ±0.339 | +1.12 | n<100 screen ✓ |
| keltner_d1_trend@v2 | +vix_contango | 3Y | 181 | +51.6 | +0.285 ±0.266 | +1.67 | screen ✓ |
| keltner_d1_trend@v2 | +vix_contango | 5Y | 276 | +75.5 | +0.274 ±0.199 | +2.12 | screen ✓ |
| keltner_d1_trend@v2 | +vix_contango | 10Y | 525 | +65.0 | +0.124 ±0.128 | +1.50 | screen ✓ |
| keltner_d1_trend@v2 | -vix_contango | 3Y | 15 | +8.0 | +0.533 | +1.17 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | 5Y | 20 | +8.5 | +0.423 | +1.22 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | 10Y | 44 | +7.6 | +0.172 | +0.67 | n<100 |
| index_orb@v7 | base | 3Y | 160 | +109.7 | +0.686 ±0.328 | +3.34 | screen ✓ |
| index_orb@v7 | base | 5Y | 261 | +157.0 | +0.602 ±0.254 | +3.81 | screen ✓ |
| index_orb@v7 | base | 10Y | 464 | +212.7 | +0.458 ±0.190 | +3.91 | screen ✓ |
| index_orb@v7 | +vix_calm | 3Y | 157 | +109.2 | +0.696 ±0.333 | +3.34 | screen ✓ |
| index_orb@v7 | +vix_calm | 5Y | 246 | +146.2 | +0.594 ±0.259 | +3.69 | screen ✓ |
| index_orb@v7 | +vix_calm | 10Y | 419 | +199.2 | +0.476 ±0.201 | +3.84 | screen ✓ |
| index_orb@v7 | -vix_calm | 3Y | 3 | +0.5 | +0.166 ±1.930 | +0.17 | n<100 |
| index_orb@v7 | -vix_calm | 5Y | 15 | +10.8 | +0.717 ±1.245 | +0.95 | n<100 |
| index_orb@v7 | -vix_calm | 10Y | 45 | +13.4 | +0.299 ±0.600 | +0.82 | n<100 |
| index_orb@v7 | +vix_contango | 3Y | 157 | +106.4 | +0.678 ±0.334 | +3.26 | screen ✓ |
| index_orb@v7 | +vix_contango | 5Y | 256 | +145.8 | +0.570 ±0.252 | +3.64 | screen ✓ |
| index_orb@v7 | +vix_contango | 10Y | 444 | +186.6 | +0.420 ±0.189 | +3.61 | screen ✓ |
| index_orb@v7 | -vix_contango | 3Y | 3 | +3.3 | +1.084 ±1.756 | +1.01 | n<100 |
| index_orb@v7 | -vix_contango | 5Y | 5 | +11.2 | +2.232 ±2.989 | +1.17 | n<100 |
| index_orb@v7 | -vix_contango | 10Y | 20 | +26.1 | +1.306 ±1.370 | +1.51 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | base | 3Y | 283 | +88.4 | +0.312 ±0.147 | +3.57 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | +3.03 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | +3.01 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vix_calm | 3Y | 274 | +86.8 | +0.317 ±0.148 | +3.60 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vix_calm | 5Y | 426 | +85.1 | +0.200 ±0.111 | +3.05 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vix_calm | 10Y | 833 | +85.0 | +0.102 ±0.072 | +2.40 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -vix_calm | 3Y | 9 | +1.6 | +0.181 ±1.129 | +0.28 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_calm | 5Y | 51 | +6.6 | +0.130 ±0.397 | +0.57 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_calm | 10Y | 117 | +34.5 | +0.295 ±0.262 | +1.91 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vix_contango | 3Y | 272 | +87.6 | +0.322 ±0.149 | +3.64 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vix_contango | 5Y | 465 | +92.0 | +0.198 ±0.108 | +3.10 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vix_contango | 10Y | 914 | +112.9 | +0.124 ±0.071 | +2.97 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -vix_contango | 3Y | 11 | +0.8 | +0.072 ±0.929 | +0.13 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_contango | 5Y | 12 | -0.2 | -0.018 ±0.861 | -0.04 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_contango | 10Y | 36 | +6.5 | +0.182 ±0.519 | +0.57 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 3Y | 25 | +9.9 | +0.397 ±0.786 | 1.799 | 3.6 | n<100 |
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 5Y | 38 | +13.3 | +0.351 ±0.597 | 1.659 | 6.6 | n<100 |
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 10Y | 63 | +30.5 | +0.485 ±0.492 | 1.945 | 6.6 | n<100 ! |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 3Y | 28 | +4.2 | +0.150 ±0.541 | 1.298 | 5.0 | n<100 |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 5Y | 39 | +5.2 | +0.134 ±0.431 | 1.254 | 5.6 | n<100 |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 10Y | 70 | +5.5 | +0.079 ±0.303 | 1.151 | 7.3 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 3Y | 22 | +4.8 | +0.218 ±0.557 | 1.489 | 3.5 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 5Y | 33 | +7.0 | +0.212 ±0.397 | 1.544 | 3.5 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 10Y | 75 | -3.5 | -0.047 ±0.219 | 0.899 | 13.2 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 3Y | 21 | +1.3 | +0.064 ±0.455 | 1.155 | 2.8 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 5Y | 31 | +0.6 | +0.018 ±0.352 | 1.043 | 3.6 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 10Y | 69 | -11.5 | -0.167 ±0.201 | 0.663 | 15.7 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 3Y | 21 | +3.2 | +0.155 ±0.483 | 1.368 | 2.5 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 5Y | 34 | +0.7 | +0.019 ±0.324 | 1.046 | 4.9 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 10Y | 73 | -9.3 | -0.127 ±0.227 | 0.738 | 14.1 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 3Y | 18 | +25.4 | +1.411 ±1.840 | 4.846 | 3.6 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 5Y | 29 | +23.9 | +0.824 ±1.164 | 3.148 | 5.4 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 10Y | 61 | +21.0 | +0.345 ±0.614 | 1.688 | 14.5 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 3Y | 25 | +8.1 | +0.325 ±0.642 | 1.637 | 6.1 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 5Y | 38 | +16.9 | +0.446 ±0.486 | 1.987 | 6.1 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 10Y | 63 | +17.9 | +0.284 ±0.363 | 1.527 | 9.0 | n<100 ! |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 3Y | 24 | -0.1 | -0.005 ±0.375 | 0.989 | 5.2 | n<100 |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 5Y | 38 | +12.2 | +0.321 ±0.534 | 1.747 | 5.2 | n<100 |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 10Y | 65 | +14.9 | +0.230 ±0.384 | 1.547 | 8.1 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | BTCUSD | H4 | 3Y | 25 | +9.8 | +0.391 ±0.784 | 1.786 | 3.7 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | BTCUSD | H4 | 5Y | 36 | +14.9 | +0.414 ±0.625 | 1.804 | 4.9 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | BTCUSD | H4 | 10Y | 58 | +24.3 | +0.419 ±0.503 | 1.794 | 6.4 | n<100 ! |
| keltner_d1_trend@v2 | +vix_calm | XAUUSD | H4 | 3Y | 28 | +2.3 | +0.082 ±0.543 | 1.152 | 5.1 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | XAUUSD | H4 | 5Y | 38 | +4.2 | +0.110 ±0.441 | 1.203 | 4.8 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | XAUUSD | H4 | 10Y | 66 | +5.5 | +0.084 ±0.313 | 1.16 | 6.5 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | NAS100 | H4 | 3Y | 22 | +4.8 | +0.218 ±0.557 | 1.489 | 3.5 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | NAS100 | H4 | 5Y | 32 | +8.0 | +0.250 ±0.405 | 1.675 | 3.5 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | NAS100 | H4 | 10Y | 70 | -3.7 | -0.053 ±0.230 | 0.887 | 13.2 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | GER40 | H4 | 3Y | 21 | +1.3 | +0.064 ±0.455 | 1.155 | 2.8 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | GER40 | H4 | 5Y | 29 | -0.5 | -0.018 ±0.358 | 0.959 | 4.7 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | GER40 | H4 | 10Y | 64 | -11.6 | -0.182 ±0.206 | 0.632 | 15.8 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | US500 | H4 | 3Y | 21 | +3.2 | +0.155 ±0.483 | 1.368 | 2.5 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | US500 | H4 | 5Y | 32 | +2.6 | +0.081 ±0.336 | 1.212 | 3.0 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | US500 | H4 | 10Y | 68 | -7.0 | -0.103 ±0.240 | 0.782 | 11.8 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | XAGUSD | H4 | 3Y | 18 | +25.4 | +1.411 ±1.840 | 4.846 | 3.6 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | XAGUSD | H4 | 5Y | 27 | +24.1 | +0.894 ±1.248 | 3.297 | 5.2 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | XAGUSD | H4 | 10Y | 56 | +14.0 | +0.250 ±0.639 | 1.48 | 19.4 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | ETHUSD | H4 | 3Y | 24 | +9.0 | +0.375 ±0.664 | 1.759 | 5.2 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | ETHUSD | H4 | 5Y | 35 | +19.1 | +0.545 ±0.518 | 2.27 | 5.2 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | ETHUSD | H4 | 10Y | 55 | +25.4 | +0.462 ±0.398 | 1.977 | 5.2 | n<100 ! |
| keltner_d1_trend@v2 | +vix_calm | USDJPY | H4 | 3Y | 23 | -0.2 | -0.008 ±0.387 | 0.983 | 4.9 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | USDJPY | H4 | 5Y | 33 | +3.1 | +0.093 ±0.348 | 1.218 | 4.9 | n<100 |
| keltner_d1_trend@v2 | +vix_calm | USDJPY | H4 | 10Y | 59 | +5.3 | +0.090 ±0.315 | 1.209 | 8.5 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | BTCUSD | H4 | 3Y | 1 | +1.8 | +1.846 | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | BTCUSD | H4 | 5Y | 5 | +0.8 | +0.157 ±1.095 | 1.281 | 2.8 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | BTCUSD | H4 | 10Y | 10 | +7.5 | +0.748 ±1.186 | 2.916 | 2.9 | n<100 ! |
| keltner_d1_trend@v2 | -vix_calm | XAUUSD | H4 | 3Y | 1 | +1.0 | +0.969 | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | XAUUSD | H4 | 5Y | 5 | +3.4 | +0.687 ±1.244 | 2.8 | 1.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | XAUUSD | H4 | 10Y | 11 | +5.0 | +0.454 ±0.849 | 2.035 | 2.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | NAS100 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | NAS100 | H4 | 5Y | 1 | -1.0 | -1.008 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | NAS100 | H4 | 10Y | 7 | +0.3 | +0.044 ±0.531 | 1.14 | 1.1 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | GER40 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | GER40 | H4 | 5Y | 3 | +0.2 | +0.067 ±1.506 | 1.12 | 1.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | GER40 | H4 | 10Y | 9 | -2.2 | -0.244 ±0.540 | 0.549 | 3.1 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | US500 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | US500 | H4 | 5Y | 3 | -2.3 | -0.772 ±0.396 | 0.0 | 2.3 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | US500 | H4 | 10Y | 9 | -2.7 | -0.300 ±0.447 | 0.437 | 3.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | XAGUSD | H4 | 3Y | 1 | -1.0 | -1.008 | 0.0 | 1.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | XAGUSD | H4 | 5Y | 5 | -0.0 | -0.004 ±0.709 | 0.988 | 1.0 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | XAGUSD | H4 | 10Y | 12 | +7.4 | +0.616 ±1.053 | 2.586 | 3.3 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | ETHUSD | H4 | 3Y | 1 | -0.9 | -0.883 | 0.0 | 0.9 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | ETHUSD | H4 | 5Y | 4 | -1.7 | -0.415 ±0.560 | 0.222 | 1.7 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | ETHUSD | H4 | 10Y | 12 | -6.8 | -0.565 ±0.421 | 0.259 | 7.0 | n<100 ! |
| keltner_d1_trend@v2 | -vix_calm | USDJPY | H4 | 3Y | 3 | -0.7 | -0.244 ±0.590 | 0.372 | 1.2 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | USDJPY | H4 | 5Y | 9 | +11.8 | +1.316 ±1.910 | 4.914 | 1.2 | n<100 |
| keltner_d1_trend@v2 | -vix_calm | USDJPY | H4 | 10Y | 12 | +10.8 | +0.897 ±1.458 | 3.588 | 2.1 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | BTCUSD | H4 | 3Y | 24 | +7.6 | +0.317 ±0.782 | 1.666 | 3.9 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | BTCUSD | H4 | 5Y | 36 | +12.0 | +0.334 ±0.606 | 1.661 | 5.6 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | BTCUSD | H4 | 10Y | 60 | +30.3 | +0.505 ±0.505 | 2.035 | 5.6 | n<100 ! |
| keltner_d1_trend@v2 | +vix_contango | XAUUSD | H4 | 3Y | 28 | +1.8 | +0.064 ±0.542 | 1.12 | 5.6 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | XAUUSD | H4 | 5Y | 39 | +2.8 | +0.072 ±0.431 | 1.131 | 6.1 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | XAUUSD | H4 | 10Y | 65 | +6.8 | +0.104 ±0.323 | 1.2 | 7.8 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | NAS100 | H4 | 3Y | 22 | +4.4 | +0.201 ±0.562 | 1.434 | 3.9 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | NAS100 | H4 | 5Y | 33 | +6.6 | +0.200 ±0.400 | 1.499 | 3.9 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | NAS100 | H4 | 10Y | 75 | -4.3 | -0.058 ±0.219 | 0.877 | 13.2 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | GER40 | H4 | 3Y | 21 | +1.3 | +0.064 ±0.455 | 1.155 | 2.8 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | GER40 | H4 | 5Y | 31 | +0.6 | +0.018 ±0.352 | 1.043 | 3.6 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | GER40 | H4 | 10Y | 68 | -10.5 | -0.155 ±0.203 | 0.683 | 15.3 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | US500 | H4 | 3Y | 20 | +3.7 | +0.184 ±0.505 | 1.44 | 2.1 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | US500 | H4 | 5Y | 33 | +1.1 | +0.033 ±0.333 | 1.08 | 4.9 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | US500 | H4 | 10Y | 72 | -8.8 | -0.123 ±0.230 | 0.747 | 14.1 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | XAGUSD | H4 | 3Y | 18 | +25.3 | +1.407 ±1.841 | 4.798 | 3.6 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | XAGUSD | H4 | 5Y | 29 | +23.8 | +0.822 ±1.164 | 3.129 | 5.4 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | XAGUSD | H4 | 10Y | 61 | +19.5 | +0.320 ±0.615 | 1.618 | 16.0 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | ETHUSD | H4 | 3Y | 25 | +7.6 | +0.305 ±0.628 | 1.599 | 6.1 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | ETHUSD | H4 | 5Y | 38 | +16.5 | +0.433 ±0.478 | 1.959 | 6.1 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | ETHUSD | H4 | 10Y | 61 | +19.5 | +0.319 ±0.367 | 1.611 | 6.9 | n<100 ! |
| keltner_d1_trend@v2 | +vix_contango | USDJPY | H4 | 3Y | 23 | -0.2 | -0.008 ±0.387 | 0.983 | 4.9 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | USDJPY | H4 | 5Y | 37 | +12.2 | +0.328 ±0.548 | 1.761 | 4.9 | n<100 |
| keltner_d1_trend@v2 | +vix_contango | USDJPY | H4 | 10Y | 63 | +12.7 | +0.201 ±0.365 | 1.482 | 7.5 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | BTCUSD | H4 | 3Y | 3 | +4.3 | +1.442 ±2.165 | 5.268 | 1.0 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | BTCUSD | H4 | 5Y | 4 | +3.3 | +0.827 ±1.835 | 2.628 | 1.0 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | BTCUSD | H4 | 10Y | 6 | +1.4 | +0.235 ±1.314 | 1.359 | 2.9 | n<100 ! |
| keltner_d1_trend@v2 | -vix_contango | XAUUSD | H4 | 3Y | 2 | +1.5 | +0.730 ±0.394 | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | XAUUSD | H4 | 5Y | 3 | +1.7 | +0.583 ±0.332 | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | XAUUSD | H4 | 10Y | 12 | -3.8 | -0.318 ±0.362 | 0.399 | 5.6 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | NAS100 | H4 | 3Y | 1 | -0.6 | -0.631 | 0.0 | 0.6 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | NAS100 | H4 | 5Y | 1 | -0.6 | -0.631 | 0.0 | 0.6 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | NAS100 | H4 | 10Y | 2 | +0.2 | +0.123 ±1.241 | 1.39 | 0.6 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | GER40 | H4 | 3Y | 1 | -0.9 | -0.875 | 0.0 | 0.9 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | GER40 | H4 | 5Y | 1 | -0.9 | -0.875 | 0.0 | 0.9 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | GER40 | H4 | 10Y | 2 | -1.9 | -0.944 ±0.113 | 0.0 | 1.9 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | US500 | H4 | 3Y | 1 | -0.4 | -0.436 | 0.0 | 0.4 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | US500 | H4 | 5Y | 1 | -0.4 | -0.436 | 0.0 | 0.4 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | US500 | H4 | 10Y | 1 | -0.4 | -0.436 | 0.0 | 0.4 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | XAGUSD | H4 | 3Y | 2 | -1.5 | -0.732 ±0.454 | 0.0 | 1.5 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | XAGUSD | H4 | 5Y | 3 | -1.4 | -0.483 ±0.486 | 0.011 | 1.5 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | XAGUSD | H4 | 10Y | 7 | +1.4 | +0.195 ±0.749 | 1.529 | 1.5 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | ETHUSD | H4 | 3Y | 1 | +4.6 | +4.646 | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | ETHUSD | H4 | 5Y | 1 | +4.6 | +4.646 | - | 0.0 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | ETHUSD | H4 | 10Y | 5 | +2.6 | +0.519 ±1.844 | 1.804 | 2.3 | n<100 ! |
| keltner_d1_trend@v2 | -vix_contango | USDJPY | H4 | 3Y | 4 | +1.0 | +0.242 ±0.901 | 1.829 | 1.2 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | USDJPY | H4 | 5Y | 6 | +2.2 | +0.359 ±0.584 | 2.846 | 1.2 | n<100 |
| keltner_d1_trend@v2 | -vix_contango | USDJPY | H4 | 10Y | 9 | +8.1 | +0.898 ±1.443 | 3.923 | 1.6 | n<100 |
| index_orb@v7 | base | NAS100 | M5 | 3Y | 160 | +109.7 | +0.686 ±0.328 | 2.144 | 8.0 |  |
| index_orb@v7 | base | NAS100 | M5 | 5Y | 261 | +157.0 | +0.602 ±0.254 | 1.956 | 24.3 |  |
| index_orb@v7 | base | NAS100 | M5 | 10Y | 464 | +212.7 | +0.458 ±0.190 | 1.692 | 24.3 |  |
| index_orb@v7 | +vix_calm | NAS100 | M5 | 3Y | 157 | +109.2 | +0.696 ±0.333 | 2.163 | 8.0 |  |
| index_orb@v7 | +vix_calm | NAS100 | M5 | 5Y | 246 | +146.2 | +0.594 ±0.259 | 1.949 | 25.9 |  |
| index_orb@v7 | +vix_calm | NAS100 | M5 | 10Y | 419 | +199.2 | +0.476 ±0.201 | 1.727 | 25.9 |  |
| index_orb@v7 | -vix_calm | NAS100 | M5 | 3Y | 3 | +0.5 | +0.166 ±1.930 | 1.247 | 2.0 | n<100 |
| index_orb@v7 | -vix_calm | NAS100 | M5 | 5Y | 15 | +10.8 | +0.717 ±1.245 | 2.064 | 6.1 | n<100 |
| index_orb@v7 | -vix_calm | NAS100 | M5 | 10Y | 45 | +13.4 | +0.299 ±0.600 | 1.404 | 7.1 | n<100 |
| index_orb@v7 | +vix_contango | NAS100 | M5 | 3Y | 157 | +106.4 | +0.678 ±0.334 | 2.122 | 8.0 |  |
| index_orb@v7 | +vix_contango | NAS100 | M5 | 5Y | 256 | +145.8 | +0.570 ±0.252 | 1.9 | 23.3 |  |
| index_orb@v7 | +vix_contango | NAS100 | M5 | 10Y | 444 | +186.6 | +0.420 ±0.189 | 1.632 | 23.3 |  |
| index_orb@v7 | -vix_contango | NAS100 | M5 | 3Y | 3 | +3.3 | +1.084 ±1.756 | 4.24 | 1.0 | n<100 |
| index_orb@v7 | -vix_contango | NAS100 | M5 | 5Y | 5 | +11.2 | +2.232 ±2.989 | 6.535 | 1.0 | n<100 |
| index_orb@v7 | -vix_contango | NAS100 | M5 | 10Y | 20 | +26.1 | +1.306 ±1.370 | 3.132 | 3.1 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vix_calm | GER40 | H1 | 3Y | 274 | +86.8 | +0.317 ±0.148 | 1.718 | 8.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vix_calm | GER40 | H1 | 5Y | 426 | +85.1 | +0.200 ±0.111 | 1.439 | 16.0 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vix_calm | GER40 | H1 | 10Y | 833 | +85.0 | +0.102 ±0.072 | 1.232 | 22.8 |  |
| ger40_h1_dual_ma_long_trend@v6 | -vix_calm | GER40 | H1 | 3Y | 9 | +1.6 | +0.181 ±1.129 | 1.251 | 3.4 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_calm | GER40 | H1 | 5Y | 51 | +6.6 | +0.130 ±0.397 | 1.2 | 10.4 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_calm | GER40 | H1 | 10Y | 117 | +34.5 | +0.295 ±0.262 | 1.506 | 10.4 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vix_contango | GER40 | H1 | 3Y | 272 | +87.6 | +0.322 ±0.149 | 1.731 | 8.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vix_contango | GER40 | H1 | 5Y | 465 | +92.0 | +0.198 ±0.108 | 1.421 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vix_contango | GER40 | H1 | 10Y | 914 | +112.9 | +0.124 ±0.071 | 1.274 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | -vix_contango | GER40 | H1 | 3Y | 11 | +0.8 | +0.072 ±0.929 | 1.106 | 5.3 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_contango | GER40 | H1 | 5Y | 12 | -0.2 | -0.018 ±0.861 | 0.974 | 6.3 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -vix_contango | GER40 | H1 | 10Y | 36 | +6.5 | +0.182 ±0.519 | 1.277 | 11.5 | n<100 |

Data warnings:
- keltner_d1_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|+vix_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|+vix_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|-vix_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|-vix_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|+vix_contango|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|+vix_contango|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|-vix_contango|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|-vix_contango|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
