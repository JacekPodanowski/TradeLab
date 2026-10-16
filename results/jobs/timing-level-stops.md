# JOB timing-level-stops | placebo | golden_master@v10, golden_master@v7, keltner_d1_trend@v1, keltner_d1_trend@v2, index_orb@v2 | 2026-10-16 07:09 UTC | 116 runs in 346s
Q: With the level stop measured on one unit, do these versions' entries still beat any moment their filters allow?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
placebo: `flip` = the same signals traded the other way, the same stop and target distances; the table below draws the direction at random per signal. p = the share of random directions doing at least as well as the real one: p <= 0.05 = the direction beats a coin; above it the result comes from when the version trades, not which way.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | screen ✓ |
| golden_master@v10 | flip | 5Y | 149 | -32.6 | -0.219 ±0.192 |  |
| golden_master@v10 | flip | 10Y | 255 | -51.3 | -0.201 ±0.154 |  |
| golden_master@v10 | anytime | 5Y | 2393 | -344.2 | -0.144 ±0.058 |  |
| golden_master@v10 | anytime | 10Y | 4262 | -767.8 | -0.180 ±0.043 |  |
| golden_master@v7 | base | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | flip | 5Y | 186 | -44.0 | -0.236 ±0.172 |  |
| golden_master@v7 | flip | 10Y | 356 | -68.2 | -0.192 ±0.132 |  |
| golden_master@v7 | anytime | 5Y | 3339 | -538.4 | -0.161 ±0.049 |  |
| golden_master@v7 | anytime | 10Y | 6614 | -1401.5 | -0.212 ±0.034 |  |
| keltner_d1_trend@v1 | base | 5Y | 197 | +55.5 | +0.282 ±0.198 | screen ✓ |
| keltner_d1_trend@v1 | base | 10Y | 377 | +43.4 | +0.115 ±0.130 | screen ✓ |
| keltner_d1_trend@v1 | flip | 5Y | 317 | -54.9 | -0.173 ±0.080 |  |
| keltner_d1_trend@v1 | flip | 10Y | 603 | -106.9 | -0.177 ±0.059 |  |
| keltner_d1_trend@v1 | anytime | 5Y | 1843 | +1309.4 | +0.710 ±0.704 | screen ✓ |
| keltner_d1_trend@v1 | anytime | 10Y | 3544 | +905.7 | +0.256 ±0.381 | screen ✓ |
| keltner_d1_trend@v2 | base | 5Y | 280 | +79.8 | +0.285 ±0.198 | screen ✓ |
| keltner_d1_trend@v2 | base | 10Y | 539 | +65.5 | +0.122 ±0.127 | screen ✓ |
| keltner_d1_trend@v2 | flip | 5Y | 457 | -71.6 | -0.157 ±0.072 |  |
| keltner_d1_trend@v2 | flip | 10Y | 867 | -178.5 | -0.206 ±0.053 |  |
| keltner_d1_trend@v2 | anytime | 5Y | 1843 | +1309.4 | +0.710 ±0.704 | screen ✓ |
| keltner_d1_trend@v2 | anytime | 10Y | 3544 | +905.7 | +0.256 ±0.381 | screen ✓ |
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| index_orb@v2 | flip | 5Y | 858 | -85.0 | -0.099 ±0.112 |  |
| index_orb@v2 | flip | 10Y | 1673 | -293.7 | -0.176 ±0.078 |  |
| index_orb@v2 | anytime_long | 5Y | 736 | +38.7 | +0.053 ±0.145 |  |
| index_orb@v2 | anytime_long | 10Y | 1466 | -60.7 | -0.041 ±0.096 |  |
| index_orb@v2 | anytime_short | 5Y | 733 | -47.6 | -0.065 ±0.151 |  |
| index_orb@v2 | anytime_short | 10Y | 1398 | -159.7 | -0.114 ±0.109 |  |

## Placebo: the direction drawn at random (2000 draws a row, tracks pooled)
| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | 5Y | 143 (40 + 6 unpaired) | +0.291 | -0.185 | +0.051 | +0.260 | 0.027 | beats the placebo |
| golden_master@v10 | 10Y | 245 (66 + 10 unpaired) | +0.132 | -0.167 | -0.020 | +0.125 | 0.043 | beats the placebo |
| golden_master@v7 | 5Y | 179 (51 + 7 unpaired) | +0.251 | -0.206 | +0.026 | +0.196 | 0.017 | beats the placebo |
| golden_master@v7 | 10Y | 344 (91 + 12 unpaired) | +0.074 | -0.170 | -0.046 | +0.071 | 0.046 | beats the placebo |
| keltner_d1_trend@v1 | 5Y | 195 (2 + 122 unpaired) | +0.290 | -0.200 | +0.043 | +0.180 | 0.003 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v1 | 10Y | 375 (2 + 228 unpaired) | +0.119 | -0.216 | -0.047 | +0.041 | 0.002 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v2 | 5Y | 277 (3 + 180 unpaired) | +0.298 | -0.147 | +0.076 | +0.215 | 0.003 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| keltner_d1_trend@v2 | 10Y | 534 (5 + 333 unpaired) | +0.132 | -0.201 | -0.034 | +0.056 | 0.001 | beats the placebo; weak pairing: over 20% of trades unpaired (positions block later signals) |
| index_orb@v2 | 5Y | 858 (2 + 0 unpaired) | +0.157 | -0.099 | +0.025 | +0.123 | 0.012 | beats the placebo |
| index_orb@v2 | 10Y | 1672 (4 + 1 unpaired) | +0.156 | -0.175 | -0.008 | +0.057 | 0.001 | beats the placebo |

## Timing: the version against entries at any moment its filters allow (2000 draws a row)
`anytime` = the version entering at market whenever it is flat and its filters pass (the same filters, stop, target and exits); each draw takes as many `anytime` trades per track as the version took. p <= 0.05 = its trigger picks better moments than any moment; above it the result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime entry beside the level would otherwise win or lose tens of R).
| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 (timing) | 5Y | 183 | 2393 | +0.335 | +0.057 | +0.050 | +0.327 | 0.046 | beats any moment |
| golden_master@v10 (timing) | 10Y | 311 | 4262 | +0.211 | +0.028 | +0.025 | +0.259 | 0.085 | no better than any moment its filters allow |
| golden_master@v7 (timing) | 5Y | 230 | 3339 | +0.331 | +0.040 | +0.033 | +0.262 | 0.020 | beats any moment |
| golden_master@v7 (timing) | 10Y | 435 | 6614 | +0.168 | +0.001 | -0.005 | +0.172 | 0.053 | no better than any moment its filters allow |
| keltner_d1_trend@v1 (timing) | 5Y | 197 | 1843 | +0.297 | +0.039 | +0.031 | +0.183 | 0.002 | beats any moment |
| keltner_d1_trend@v1 (timing) | 10Y | 377 | 3544 | +0.199 | +0.026 | +0.023 | +0.128 | 0.003 | beats any moment |
| keltner_d1_trend@v2 (timing) | 5Y | 280 | 1843 | +0.347 | +0.050 | +0.040 | +0.196 | 0.001 | beats any moment |
| keltner_d1_trend@v2 (timing) | 10Y | 539 | 3544 | +0.220 | +0.032 | +0.028 | +0.129 | 0.001 | beats any moment |
| index_orb@v2 (timing) | 5Y | 860 | 1469 | +0.145 | +0.059 | +0.059 | +0.127 | 0.021 | beats any moment |
| index_orb@v2 (timing) | 10Y | 1676 | 2864 | +0.154 | +0.056 | +0.056 | +0.113 | 0.003 | beats any moment |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | flip | XAUUSD | H1 | 5Y | 149 | -32.6 | -0.219 ±0.192 | 0.672 | 38.2 |  |
| golden_master@v10 | flip | XAUUSD | H1 | 10Y | 255 | -51.3 | -0.201 ±0.154 | 0.707 | 55.6 |  |
| golden_master@v10 | anytime | XAUUSD | H1 | 5Y | 2393 | -344.2 | -0.144 ±0.058 | 0.813 | 397.5 |  |
| golden_master@v10 | anytime | XAUUSD | H1 | 10Y | 4262 | -767.8 | -0.180 ±0.043 | 0.771 | 818.9 |  |
| golden_master@v7 | base | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | flip | XAUUSD | H1 | 5Y | 186 | -44.0 | -0.236 ±0.172 | 0.649 | 52.0 |  |
| golden_master@v7 | flip | XAUUSD | H1 | 10Y | 356 | -68.2 | -0.192 ±0.132 | 0.72 | 79.8 |  |
| golden_master@v7 | anytime | XAUUSD | H1 | 5Y | 3339 | -538.4 | -0.161 ±0.049 | 0.793 | 588.3 |  |
| golden_master@v7 | anytime | XAUUSD | H1 | 10Y | 6614 | -1401.5 | -0.212 ±0.034 | 0.736 | 1452.1 |  |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | base | BTCUSD | H4 | 10Y | 45 | +29.4 | +0.653 ±0.522 | 2.667 | 2.9 | n<100 ! |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 10Y | 49 | +9.7 | +0.199 ±0.365 | 1.456 | 5.4 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 5Y | 24 | +1.9 | +0.078 ±0.334 | 1.242 | 1.9 | n<100 |
| keltner_d1_trend@v1 | base | NAS100 | H4 | 10Y | 51 | -5.9 | -0.116 ±0.199 | 0.706 | 9.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 5Y | 20 | +2.0 | +0.100 ±0.451 | 1.244 | 2.9 | n<100 |
| keltner_d1_trend@v1 | base | GER40 | H4 | 10Y | 45 | -5.4 | -0.119 ±0.242 | 0.74 | 9.8 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 5Y | 21 | +2.2 | +0.106 ±0.364 | 1.345 | 2.2 | n<100 |
| keltner_d1_trend@v1 | base | US500 | H4 | 10Y | 47 | -6.3 | -0.134 ±0.284 | 0.702 | 12.3 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | base | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | ETHUSD | H4 | 10Y | 49 | +8.8 | +0.179 ±0.332 | 1.396 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 5Y | 30 | +5.1 | +0.169 ±0.629 | 1.356 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base | USDJPY | H4 | 10Y | 44 | +6.6 | +0.151 ±0.462 | 1.345 | 5.7 | n<100 |
| keltner_d1_trend@v1 | flip | BTCUSD | H4 | 5Y | 44 | -11.1 | -0.253 ±0.220 | 0.545 | 14.4 | n<100 |
| keltner_d1_trend@v1 | flip | BTCUSD | H4 | 10Y | 87 | -31.4 | -0.361 ±0.167 | 0.441 | 34.2 | n<100 ! |
| keltner_d1_trend@v1 | flip | XAUUSD | H4 | 5Y | 44 | -9.7 | -0.220 ±0.228 | 0.614 | 11.0 | n<100 |
| keltner_d1_trend@v1 | flip | XAUUSD | H4 | 10Y | 83 | -13.2 | -0.159 ±0.163 | 0.694 | 17.8 | n<100 |
| keltner_d1_trend@v1 | flip | NAS100 | H4 | 5Y | 36 | -7.0 | -0.195 ±0.215 | 0.582 | 9.0 | n<100 |
| keltner_d1_trend@v1 | flip | NAS100 | H4 | 10Y | 77 | -12.8 | -0.167 ±0.157 | 0.65 | 14.6 | n<100 |
| keltner_d1_trend@v1 | flip | GER40 | H4 | 5Y | 32 | -2.0 | -0.062 ±0.262 | 0.862 | 5.4 | n<100 |
| keltner_d1_trend@v1 | flip | GER40 | H4 | 10Y | 64 | +2.9 | +0.045 ±0.181 | 1.122 | 5.5 | n<100 |
| keltner_d1_trend@v1 | flip | US500 | H4 | 5Y | 34 | -7.3 | -0.215 ±0.239 | 0.569 | 9.4 | n<100 |
| keltner_d1_trend@v1 | flip | US500 | H4 | 10Y | 70 | -8.3 | -0.119 ±0.165 | 0.731 | 10.0 | n<100 |
| keltner_d1_trend@v1 | flip | XAGUSD | H4 | 5Y | 34 | -4.8 | -0.142 ±0.229 | 0.683 | 7.8 | n<100 |
| keltner_d1_trend@v1 | flip | XAGUSD | H4 | 10Y | 69 | -8.4 | -0.122 ±0.169 | 0.734 | 10.9 | n<100 |
| keltner_d1_trend@v1 | flip | ETHUSD | H4 | 5Y | 47 | -10.4 | -0.221 ±0.208 | 0.581 | 13.7 | n<100 |
| keltner_d1_trend@v1 | flip | ETHUSD | H4 | 10Y | 87 | -31.3 | -0.360 ±0.158 | 0.412 | 34.6 | n<100 ! |
| keltner_d1_trend@v1 | flip | USDJPY | H4 | 5Y | 46 | -2.5 | -0.055 ±0.217 | 0.874 | 9.5 | n<100 |
| keltner_d1_trend@v1 | flip | USDJPY | H4 | 10Y | 66 | -4.3 | -0.065 ±0.174 | 0.847 | 10.3 | n<100 |
| keltner_d1_trend@v1 | anytime | BTCUSD | H4 | 5Y | 224 | +349.8 | +1.562 ±2.319 | 2.662 | 56.7 |  |
| keltner_d1_trend@v1 | anytime | BTCUSD | H4 | 10Y | 374 | +390.4 | +1.044 ±1.430 | 2.02 | 68.1 | ! |
| keltner_d1_trend@v1 | anytime | XAUUSD | H4 | 5Y | 266 | +67.2 | +0.253 ±0.640 | 1.259 | 75.8 |  |
| keltner_d1_trend@v1 | anytime | XAUUSD | H4 | 10Y | 521 | +37.4 | +0.072 ±0.420 | 1.07 | 131.7 |  |
| keltner_d1_trend@v1 | anytime | NAS100 | H4 | 5Y | 196 | +74.3 | +0.379 ±0.751 | 1.434 | 55.5 |  |
| keltner_d1_trend@v1 | anytime | NAS100 | H4 | 10Y | 392 | -24.2 | -0.062 ±0.408 | 0.934 | 107.1 |  |
| keltner_d1_trend@v1 | anytime | GER40 | H4 | 5Y | 268 | -27.4 | -0.102 ±0.441 | 0.889 | 76.1 |  |
| keltner_d1_trend@v1 | anytime | GER40 | H4 | 10Y | 520 | -129.3 | -0.249 ±0.282 | 0.735 | 183.3 |  |
| keltner_d1_trend@v1 | anytime | US500 | H4 | 5Y | 201 | +103.5 | +0.515 ±1.281 | 1.558 | 49.5 |  |
| keltner_d1_trend@v1 | anytime | US500 | H4 | 10Y | 422 | +3.7 | +0.009 ±0.632 | 1.009 | 112.5 |  |
| keltner_d1_trend@v1 | anytime | XAGUSD | H4 | 5Y | 247 | +32.0 | +0.130 ±1.095 | 1.123 | 134.3 |  |
| keltner_d1_trend@v1 | anytime | XAGUSD | H4 | 10Y | 501 | -81.5 | -0.163 ±0.619 | 0.854 | 283.0 |  |
| keltner_d1_trend@v1 | anytime | ETHUSD | H4 | 5Y | 221 | -5.4 | -0.024 ±0.528 | 0.974 | 57.3 |  |
| keltner_d1_trend@v1 | anytime | ETHUSD | H4 | 10Y | 364 | -17.5 | -0.048 ±0.521 | 0.958 | 144.7 | ! |
| keltner_d1_trend@v1 | anytime | USDJPY | H4 | 5Y | 220 | +715.4 | +3.252 ±4.970 | 4.292 | 58.9 |  |
| keltner_d1_trend@v1 | anytime | USDJPY | H4 | 10Y | 450 | +726.7 | +1.615 ±2.469 | 2.526 | 147.9 |  |
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 5Y | 38 | +13.3 | +0.351 ±0.597 | 1.659 | 6.6 | n<100 |
| keltner_d1_trend@v2 | base | BTCUSD | H4 | 10Y | 63 | +30.5 | +0.485 ±0.492 | 1.945 | 6.6 | n<100 ! |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 5Y | 39 | +5.2 | +0.134 ±0.431 | 1.254 | 5.6 | n<100 |
| keltner_d1_trend@v2 | base | XAUUSD | H4 | 10Y | 70 | +5.5 | +0.079 ±0.303 | 1.151 | 7.3 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 5Y | 33 | +7.0 | +0.212 ±0.397 | 1.544 | 3.5 | n<100 |
| keltner_d1_trend@v2 | base | NAS100 | H4 | 10Y | 75 | -3.5 | -0.047 ±0.219 | 0.899 | 13.2 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 5Y | 31 | +0.6 | +0.018 ±0.352 | 1.043 | 3.6 | n<100 |
| keltner_d1_trend@v2 | base | GER40 | H4 | 10Y | 69 | -11.5 | -0.167 ±0.201 | 0.663 | 15.7 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 5Y | 34 | +0.7 | +0.019 ±0.324 | 1.046 | 4.9 | n<100 |
| keltner_d1_trend@v2 | base | US500 | H4 | 10Y | 73 | -9.3 | -0.127 ±0.227 | 0.738 | 14.1 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 5Y | 29 | +23.9 | +0.824 ±1.164 | 3.148 | 5.4 | n<100 |
| keltner_d1_trend@v2 | base | XAGUSD | H4 | 10Y | 61 | +21.0 | +0.345 ±0.614 | 1.688 | 14.5 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 5Y | 38 | +16.9 | +0.446 ±0.486 | 1.987 | 6.1 | n<100 |
| keltner_d1_trend@v2 | base | ETHUSD | H4 | 10Y | 63 | +17.9 | +0.284 ±0.363 | 1.527 | 9.0 | n<100 ! |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 5Y | 38 | +12.2 | +0.321 ±0.534 | 1.747 | 5.2 | n<100 |
| keltner_d1_trend@v2 | base | USDJPY | H4 | 10Y | 65 | +14.9 | +0.230 ±0.384 | 1.547 | 8.1 | n<100 |
| keltner_d1_trend@v2 | flip | BTCUSD | H4 | 5Y | 59 | -8.0 | -0.136 ±0.200 | 0.738 | 13.3 | n<100 |
| keltner_d1_trend@v2 | flip | BTCUSD | H4 | 10Y | 103 | -33.1 | -0.322 ±0.152 | 0.484 | 36.1 | ! |
| keltner_d1_trend@v2 | flip | XAUUSD | H4 | 5Y | 63 | -1.0 | -0.016 ±0.241 | 0.968 | 8.5 | n<100 |
| keltner_d1_trend@v2 | flip | XAUUSD | H4 | 10Y | 117 | -15.8 | -0.135 ±0.161 | 0.755 | 22.2 |  |
| keltner_d1_trend@v2 | flip | NAS100 | H4 | 5Y | 55 | -12.6 | -0.229 ±0.197 | 0.581 | 14.7 | n<100 |
| keltner_d1_trend@v2 | flip | NAS100 | H4 | 10Y | 120 | -27.2 | -0.227 ±0.136 | 0.59 | 29.8 |  |
| keltner_d1_trend@v2 | flip | GER40 | H4 | 5Y | 47 | -4.6 | -0.099 ±0.207 | 0.785 | 6.9 | n<100 |
| keltner_d1_trend@v2 | flip | GER40 | H4 | 10Y | 97 | -0.1 | -0.001 ±0.151 | 0.998 | 7.5 | n<100 |
| keltner_d1_trend@v2 | flip | US500 | H4 | 5Y | 51 | -9.2 | -0.180 ±0.191 | 0.617 | 10.7 | n<100 |
| keltner_d1_trend@v2 | flip | US500 | H4 | 10Y | 117 | -23.9 | -0.204 ±0.132 | 0.599 | 25.3 |  |
| keltner_d1_trend@v2 | flip | XAGUSD | H4 | 5Y | 55 | -15.0 | -0.272 ±0.193 | 0.526 | 15.0 | n<100 |
| keltner_d1_trend@v2 | flip | XAGUSD | H4 | 10Y | 104 | -25.5 | -0.246 ±0.145 | 0.57 | 27.8 |  |
| keltner_d1_trend@v2 | flip | ETHUSD | H4 | 5Y | 63 | -14.2 | -0.226 ±0.192 | 0.604 | 19.7 | n<100 |
| keltner_d1_trend@v2 | flip | ETHUSD | H4 | 10Y | 108 | -46.1 | -0.426 ±0.153 | 0.392 | 52.6 | ! |
| keltner_d1_trend@v2 | flip | USDJPY | H4 | 5Y | 64 | -6.9 | -0.107 ±0.196 | 0.787 | 14.2 | n<100 |
| keltner_d1_trend@v2 | flip | USDJPY | H4 | 10Y | 101 | -6.8 | -0.067 ±0.154 | 0.859 | 14.2 |  |
| keltner_d1_trend@v2 | anytime | BTCUSD | H4 | 5Y | 224 | +349.8 | +1.562 ±2.319 | 2.662 | 56.7 |  |
| keltner_d1_trend@v2 | anytime | BTCUSD | H4 | 10Y | 374 | +390.4 | +1.044 ±1.430 | 2.02 | 68.1 | ! |
| keltner_d1_trend@v2 | anytime | XAUUSD | H4 | 5Y | 266 | +67.2 | +0.253 ±0.640 | 1.259 | 75.8 |  |
| keltner_d1_trend@v2 | anytime | XAUUSD | H4 | 10Y | 521 | +37.4 | +0.072 ±0.420 | 1.07 | 131.7 |  |
| keltner_d1_trend@v2 | anytime | NAS100 | H4 | 5Y | 196 | +74.3 | +0.379 ±0.751 | 1.434 | 55.5 |  |
| keltner_d1_trend@v2 | anytime | NAS100 | H4 | 10Y | 392 | -24.2 | -0.062 ±0.408 | 0.934 | 107.1 |  |
| keltner_d1_trend@v2 | anytime | GER40 | H4 | 5Y | 268 | -27.4 | -0.102 ±0.441 | 0.889 | 76.1 |  |
| keltner_d1_trend@v2 | anytime | GER40 | H4 | 10Y | 520 | -129.3 | -0.249 ±0.282 | 0.735 | 183.3 |  |
| keltner_d1_trend@v2 | anytime | US500 | H4 | 5Y | 201 | +103.5 | +0.515 ±1.281 | 1.558 | 49.5 |  |
| keltner_d1_trend@v2 | anytime | US500 | H4 | 10Y | 422 | +3.7 | +0.009 ±0.632 | 1.009 | 112.5 |  |
| keltner_d1_trend@v2 | anytime | XAGUSD | H4 | 5Y | 247 | +32.0 | +0.130 ±1.095 | 1.123 | 134.3 |  |
| keltner_d1_trend@v2 | anytime | XAGUSD | H4 | 10Y | 501 | -81.5 | -0.163 ±0.619 | 0.854 | 283.0 |  |
| keltner_d1_trend@v2 | anytime | ETHUSD | H4 | 5Y | 221 | -5.4 | -0.024 ±0.528 | 0.974 | 57.3 |  |
| keltner_d1_trend@v2 | anytime | ETHUSD | H4 | 10Y | 364 | -17.5 | -0.048 ±0.521 | 0.958 | 144.7 | ! |
| keltner_d1_trend@v2 | anytime | USDJPY | H4 | 5Y | 220 | +715.4 | +3.252 ±4.970 | 4.292 | 58.9 |  |
| keltner_d1_trend@v2 | anytime | USDJPY | H4 | 10Y | 450 | +726.7 | +1.615 ±2.469 | 2.526 | 147.9 |  |
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | flip | NAS100 | M5 | 5Y | 858 | -85.0 | -0.099 ±0.112 | 0.872 | 129.3 |  |
| index_orb@v2 | flip | NAS100 | M5 | 10Y | 1673 | -293.7 | -0.176 ±0.078 | 0.779 | 301.8 |  |
| index_orb@v2 | anytime_long | NAS100 | M5 | 5Y | 736 | +38.7 | +0.053 ±0.145 | 1.066 | 43.6 |  |
| index_orb@v2 | anytime_long | NAS100 | M5 | 10Y | 1466 | -60.7 | -0.041 ±0.096 | 0.949 | 104.6 |  |
| index_orb@v2 | anytime_short | NAS100 | M5 | 5Y | 733 | -47.6 | -0.065 ±0.151 | 0.922 | 97.1 |  |
| index_orb@v2 | anytime_short | NAS100 | M5 | 10Y | 1398 | -159.7 | -0.114 ±0.109 | 0.868 | 192.6 |  |

Data warnings:
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|flip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|flip|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|anytime|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|anytime|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
