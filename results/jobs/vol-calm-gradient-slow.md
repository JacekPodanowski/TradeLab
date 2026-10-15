# JOB vol-calm-gradient-slow | filter | keltner_d1_trend@v1, xauusd_h4_donchian@v1 | 2026-10-15 14:00 UTC | 126 runs in 291s
Q: Do the slow trend rules earn more the calmer the regime at entry (ATR 14 below 0.8, 0.9, 1.0 x ATR 100)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_d1_trend@v1 | base | 5Y | 197 | +55.5 | +0.282 ±0.198 | screen ✓ |
| keltner_d1_trend@v1 | base | 10Y | 377 | +43.4 | +0.115 ±0.130 | screen ✓ |
| keltner_d1_trend@v1 | +calm_08 | 5Y | 40 | -5.0 | -0.126 ±0.185 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | 10Y | 83 | -15.2 | -0.183 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | 5Y | 186 | +55.1 | +0.296 ±0.209 | screen ✓ |
| keltner_d1_trend@v1 | -calm_08 | 10Y | 356 | +45.8 | +0.129 ±0.137 | screen ✓ |
| keltner_d1_trend@v1 | +calm_09 | 5Y | 81 | +2.4 | +0.029 ±0.224 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | 10Y | 170 | -23.4 | -0.138 ±0.134 |  |
| keltner_d1_trend@v1 | -calm_09 | 5Y | 167 | +56.6 | +0.339 ±0.222 | screen ✓ |
| keltner_d1_trend@v1 | -calm_09 | 10Y | 320 | +45.2 | +0.141 ±0.147 | screen ✓ |
| keltner_d1_trend@v1 | +calm_10 | 5Y | 135 | +29.7 | +0.220 ±0.227 | screen ✓ |
| keltner_d1_trend@v1 | +calm_10 | 10Y | 270 | +10.6 | +0.039 ±0.145 |  |
| keltner_d1_trend@v1 | -calm_10 | 5Y | 137 | +43.3 | +0.316 ±0.229 | screen ✓ |
| keltner_d1_trend@v1 | -calm_10 | 10Y | 254 | +41.2 | +0.162 ±0.161 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 5Y | 156 | +49.5 | +0.318 ±0.192 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 10Y | 291 | +40.7 | +0.140 ±0.138 | screen ✓ |
| xauusd_h4_donchian@v1 | +calm_08 | 5Y | 10 | +3.5 | +0.353 ±0.774 | n<100 |
| xauusd_h4_donchian@v1 | +calm_08 | 10Y | 21 | +8.4 | +0.399 ±0.524 | n<100 |
| xauusd_h4_donchian@v1 | -calm_08 | 5Y | 152 | +44.8 | +0.295 ±0.194 | screen ✓ |
| xauusd_h4_donchian@v1 | -calm_08 | 10Y | 281 | +33.9 | +0.120 ±0.140 | screen ✓ |
| xauusd_h4_donchian@v1 | +calm_09 | 5Y | 38 | +0.2 | +0.006 ±0.377 | n<100 |
| xauusd_h4_donchian@v1 | +calm_09 | 10Y | 73 | -1.6 | -0.022 ±0.268 | n<100 |
| xauusd_h4_donchian@v1 | -calm_09 | 5Y | 137 | +46.0 | +0.336 ±0.205 | screen ✓ |
| xauusd_h4_donchian@v1 | -calm_09 | 10Y | 245 | +37.8 | +0.154 ±0.151 | screen ✓ |
| xauusd_h4_donchian@v1 | +calm_10 | 5Y | 88 | +4.9 | +0.056 ±0.246 | n<100 |
| xauusd_h4_donchian@v1 | +calm_10 | 10Y | 167 | +5.2 | +0.031 ±0.179 |  |
| xauusd_h4_donchian@v1 | -calm_10 | 5Y | 97 | +51.0 | +0.526 ±0.244 | n<100 screen ✓ |
| xauusd_h4_donchian@v1 | -calm_10 | 10Y | 171 | +49.0 | +0.286 ±0.185 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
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
| keltner_d1_trend@v1 | +calm_08 | BTCUSD | H4 | 5Y | 2 | +0.5 | +0.234 ±1.743 | 1.567 | 0.8 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | BTCUSD | H4 | 10Y | 4 | -0.0 | -0.002 ±0.785 | 0.993 | 1.3 | n<100 ! |
| keltner_d1_trend@v1 | +calm_08 | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | XAUUSD | H4 | 10Y | 2 | +2.2 | +1.119 ±0.346 | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | NAS100 | H4 | 5Y | 11 | -2.2 | -0.200 ±0.277 | 0.421 | 3.2 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | NAS100 | H4 | 10Y | 23 | -7.2 | -0.312 ±0.199 | 0.288 | 8.2 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | GER40 | H4 | 5Y | 8 | +0.0 | +0.002 ±0.562 | 1.004 | 2.6 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | GER40 | H4 | 10Y | 18 | +0.3 | +0.017 ±0.298 | 1.057 | 2.6 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | US500 | H4 | 5Y | 11 | -0.6 | -0.052 ±0.313 | 0.804 | 1.5 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | US500 | H4 | 10Y | 26 | -7.2 | -0.278 ±0.228 | 0.377 | 8.0 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | XAGUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | XAGUSD | H4 | 10Y | 1 | -1.1 | -1.077 | 0.0 | 1.1 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | ETHUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | ETHUSD | H4 | 10Y | 1 | +0.5 | +0.518 | - | 0.0 | n<100 ! |
| keltner_d1_trend@v1 | +calm_08 | USDJPY | H4 | 5Y | 8 | -2.7 | -0.341 ±0.375 | 0.277 | 3.8 | n<100 |
| keltner_d1_trend@v1 | +calm_08 | USDJPY | H4 | 10Y | 8 | -2.7 | -0.341 ±0.375 | 0.277 | 3.8 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | BTCUSD | H4 | 5Y | 24 | +16.7 | +0.695 ±0.735 | 2.74 | 2.3 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | BTCUSD | H4 | 10Y | 44 | +29.5 | +0.670 ±0.533 | 2.692 | 3.1 | n<100 ! |
| keltner_d1_trend@v1 | -calm_08 | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | XAUUSD | H4 | 10Y | 49 | +8.8 | +0.180 ±0.365 | 1.412 | 6.4 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | NAS100 | H4 | 5Y | 22 | +0.9 | +0.040 ±0.374 | 1.105 | 4.0 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | NAS100 | H4 | 10Y | 48 | -7.9 | -0.164 ±0.213 | 0.628 | 10.1 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | GER40 | H4 | 5Y | 18 | +1.2 | +0.064 ±0.495 | 1.144 | 2.9 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | GER40 | H4 | 10Y | 41 | -5.2 | -0.127 ±0.260 | 0.729 | 8.7 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | US500 | H4 | 5Y | 17 | +2.5 | +0.146 ±0.432 | 1.477 | 2.0 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | US500 | H4 | 10Y | 37 | -2.3 | -0.061 ±0.350 | 0.859 | 9.5 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | XAGUSD | H4 | 10Y | 47 | +6.5 | +0.138 ±0.447 | 1.285 | 10.1 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | ETHUSD | H4 | 5Y | 28 | +9.1 | +0.325 ±0.452 | 1.861 | 3.6 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | ETHUSD | H4 | 10Y | 49 | +8.5 | +0.174 ±0.331 | 1.383 | 7.6 | n<100 ! |
| keltner_d1_trend@v1 | -calm_08 | USDJPY | H4 | 5Y | 27 | +6.3 | +0.233 ±0.696 | 1.482 | 5.4 | n<100 |
| keltner_d1_trend@v1 | -calm_08 | USDJPY | H4 | 10Y | 41 | +7.9 | +0.192 ±0.493 | 1.436 | 5.4 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | BTCUSD | H4 | 5Y | 6 | +4.3 | +0.725 ±1.724 | 2.455 | 2.4 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | BTCUSD | H4 | 10Y | 12 | +4.0 | +0.330 ±0.865 | 1.89 | 3.2 | n<100 ! |
| keltner_d1_trend@v1 | +calm_09 | XAUUSD | H4 | 5Y | 7 | -3.5 | -0.498 ±0.355 | 0.133 | 3.5 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | XAUUSD | H4 | 10Y | 14 | -1.6 | -0.117 ±0.446 | 0.76 | 3.5 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | NAS100 | H4 | 5Y | 17 | -2.3 | -0.135 ±0.294 | 0.641 | 3.4 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | NAS100 | H4 | 10Y | 37 | -10.6 | -0.286 ±0.192 | 0.389 | 12.1 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | GER40 | H4 | 5Y | 13 | +0.4 | +0.029 ±0.613 | 1.06 | 2.9 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | GER40 | H4 | 10Y | 28 | -2.1 | -0.075 ±0.324 | 0.826 | 4.5 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | US500 | H4 | 5Y | 18 | -2.2 | -0.121 ±0.274 | 0.655 | 3.3 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | US500 | H4 | 10Y | 40 | -13.9 | -0.348 ±0.178 | 0.297 | 13.9 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | XAGUSD | H4 | 5Y | 2 | -0.1 | -0.058 ±1.044 | 0.832 | 0.7 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | XAGUSD | H4 | 10Y | 7 | +1.4 | +0.197 ±1.176 | 1.393 | 2.8 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | ETHUSD | H4 | 5Y | 3 | +5.7 | +1.916 ±2.794 | 6.644 | 1.0 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | ETHUSD | H4 | 10Y | 8 | +2.2 | +0.275 ±1.248 | 1.432 | 5.1 | n<100 ! |
| keltner_d1_trend@v1 | +calm_09 | USDJPY | H4 | 5Y | 15 | -0.0 | -0.003 ±0.397 | 0.993 | 2.3 | n<100 |
| keltner_d1_trend@v1 | +calm_09 | USDJPY | H4 | 10Y | 24 | -2.7 | -0.111 ±0.272 | 0.712 | 3.8 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | BTCUSD | H4 | 5Y | 22 | +15.8 | +0.716 ±0.723 | 2.992 | 2.1 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | BTCUSD | H4 | 10Y | 41 | +26.9 | +0.657 ±0.544 | 2.634 | 3.2 | n<100 ! |
| keltner_d1_trend@v1 | -calm_09 | XAUUSD | H4 | 5Y | 23 | +12.1 | +0.526 ±0.614 | 2.506 | 3.6 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | XAUUSD | H4 | 10Y | 44 | +7.8 | +0.177 ±0.391 | 1.418 | 6.4 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | NAS100 | H4 | 5Y | 19 | -1.6 | -0.083 ±0.426 | 0.825 | 4.9 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | NAS100 | H4 | 10Y | 40 | -9.3 | -0.233 ±0.237 | 0.516 | 10.1 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | GER40 | H4 | 5Y | 15 | +3.4 | +0.223 ±0.556 | 1.639 | 2.9 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | GER40 | H4 | 10Y | 36 | -2.3 | -0.065 ±0.285 | 0.851 | 7.6 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | US500 | H4 | 5Y | 12 | +4.2 | +0.352 ±0.569 | 2.412 | 1.8 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | US500 | H4 | 10Y | 28 | +0.7 | +0.025 ±0.454 | 1.057 | 7.8 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | XAGUSD | H4 | 5Y | 24 | +9.0 | +0.375 ±0.733 | 1.973 | 4.7 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | XAGUSD | H4 | 10Y | 45 | +8.3 | +0.184 ±0.465 | 1.393 | 8.4 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | ETHUSD | H4 | 5Y | 28 | +7.3 | +0.260 ±0.409 | 1.688 | 3.6 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | ETHUSD | H4 | 10Y | 49 | +6.1 | +0.125 ±0.313 | 1.271 | 7.9 | n<100 ! |
| keltner_d1_trend@v1 | -calm_09 | USDJPY | H4 | 5Y | 24 | +6.5 | +0.271 ±0.767 | 1.573 | 3.8 | n<100 |
| keltner_d1_trend@v1 | -calm_09 | USDJPY | H4 | 10Y | 37 | +7.0 | +0.190 ±0.538 | 1.418 | 5.5 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | BTCUSD | H4 | 5Y | 14 | +8.7 | +0.620 ±0.879 | 2.485 | 2.2 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | BTCUSD | H4 | 10Y | 29 | +23.2 | +0.800 ±0.645 | 3.123 | 2.5 | n<100 ! |
| keltner_d1_trend@v1 | +calm_10 | XAUUSD | H4 | 5Y | 18 | +3.6 | +0.198 ±0.750 | 1.385 | 5.2 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | XAUUSD | H4 | 10Y | 33 | +2.6 | +0.078 ±0.446 | 1.162 | 6.2 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | NAS100 | H4 | 5Y | 22 | +2.2 | +0.101 ±0.355 | 1.329 | 1.8 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | NAS100 | H4 | 10Y | 45 | -7.1 | -0.157 ±0.213 | 0.625 | 11.6 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | GER40 | H4 | 5Y | 18 | -1.8 | -0.098 ±0.474 | 0.806 | 3.8 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | GER40 | H4 | 10Y | 39 | -8.2 | -0.211 ±0.253 | 0.571 | 10.2 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | US500 | H4 | 5Y | 19 | +2.5 | +0.133 ±0.364 | 1.461 | 1.7 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | US500 | H4 | 10Y | 45 | -7.8 | -0.173 ±0.291 | 0.64 | 13.5 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | XAGUSD | H4 | 5Y | 10 | -0.9 | -0.087 ±0.435 | 0.782 | 1.6 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | XAGUSD | H4 | 10Y | 23 | +1.9 | +0.081 ±0.437 | 1.191 | 4.5 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | ETHUSD | H4 | 5Y | 13 | +8.7 | +0.672 ±0.796 | 3.538 | 1.0 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | ETHUSD | H4 | 10Y | 23 | +3.2 | +0.139 ±0.520 | 1.3 | 6.4 | n<100 ! |
| keltner_d1_trend@v1 | +calm_10 | USDJPY | H4 | 5Y | 21 | +6.6 | +0.313 ±0.857 | 1.711 | 3.7 | n<100 |
| keltner_d1_trend@v1 | +calm_10 | USDJPY | H4 | 10Y | 33 | +2.8 | +0.085 ±0.554 | 1.198 | 7.5 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | BTCUSD | H4 | 5Y | 19 | +11.9 | +0.627 ±0.784 | 2.799 | 2.5 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | BTCUSD | H4 | 10Y | 37 | +21.6 | +0.583 ±0.566 | 2.465 | 3.3 | n<100 ! |
| keltner_d1_trend@v1 | -calm_10 | XAUUSD | H4 | 5Y | 20 | +11.6 | +0.579 ±0.602 | 2.785 | 3.3 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | XAUUSD | H4 | 10Y | 37 | +9.0 | +0.243 ±0.417 | 1.584 | 5.7 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | NAS100 | H4 | 5Y | 13 | -1.9 | -0.143 ±0.499 | 0.707 | 3.1 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | NAS100 | H4 | 10Y | 24 | -6.4 | -0.266 ±0.329 | 0.509 | 6.4 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | GER40 | H4 | 5Y | 10 | +3.6 | +0.363 ±0.719 | 2.239 | 1.6 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | GER40 | H4 | 10Y | 23 | +0.1 | +0.002 ±0.379 | 1.006 | 4.7 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | US500 | H4 | 5Y | 8 | +3.0 | +0.377 ±0.847 | 2.091 | 1.5 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | US500 | H4 | 10Y | 17 | +0.3 | +0.019 ±0.473 | 1.043 | 4.2 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | XAGUSD | H4 | 5Y | 23 | +8.3 | +0.361 ±0.767 | 1.87 | 4.9 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | XAGUSD | H4 | 10Y | 43 | +8.1 | +0.187 ±0.493 | 1.383 | 8.0 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | ETHUSD | H4 | 5Y | 26 | +4.9 | +0.188 ±0.418 | 1.456 | 4.6 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | ETHUSD | H4 | 10Y | 47 | +3.6 | +0.077 ±0.317 | 1.158 | 8.0 | n<100 ! |
| keltner_d1_trend@v1 | -calm_10 | USDJPY | H4 | 5Y | 18 | +1.9 | +0.103 ±0.472 | 1.234 | 2.7 | n<100 |
| keltner_d1_trend@v1 | -calm_10 | USDJPY | H4 | 10Y | 26 | +5.0 | +0.193 ±0.432 | 1.465 | 2.8 | n<100 |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 5Y | 156 | +49.5 | +0.318 ±0.192 | 1.574 | 11.3 |  |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 10Y | 291 | +40.7 | +0.140 ±0.138 | 1.225 | 25.9 |  |
| xauusd_h4_donchian@v1 | +calm_08 | XAUUSD | H4 | 5Y | 10 | +3.5 | +0.353 ±0.774 | 1.675 | 4.1 | n<100 |
| xauusd_h4_donchian@v1 | +calm_08 | XAUUSD | H4 | 10Y | 21 | +8.4 | +0.399 ±0.524 | 1.771 | 6.6 | n<100 |
| xauusd_h4_donchian@v1 | -calm_08 | XAUUSD | H4 | 5Y | 152 | +44.8 | +0.295 ±0.194 | 1.526 | 11.3 |  |
| xauusd_h4_donchian@v1 | -calm_08 | XAUUSD | H4 | 10Y | 281 | +33.9 | +0.120 ±0.140 | 1.192 | 28.0 |  |
| xauusd_h4_donchian@v1 | +calm_09 | XAUUSD | H4 | 5Y | 38 | +0.2 | +0.006 ±0.377 | 1.009 | 10.2 | n<100 |
| xauusd_h4_donchian@v1 | +calm_09 | XAUUSD | H4 | 10Y | 73 | -1.6 | -0.022 ±0.268 | 0.968 | 15.0 | n<100 |
| xauusd_h4_donchian@v1 | -calm_09 | XAUUSD | H4 | 5Y | 137 | +46.0 | +0.336 ±0.205 | 1.617 | 10.2 |  |
| xauusd_h4_donchian@v1 | -calm_09 | XAUUSD | H4 | 10Y | 245 | +37.8 | +0.154 ±0.151 | 1.251 | 24.7 |  |
| xauusd_h4_donchian@v1 | +calm_10 | XAUUSD | H4 | 5Y | 88 | +4.9 | +0.056 ±0.246 | 1.088 | 14.0 | n<100 |
| xauusd_h4_donchian@v1 | +calm_10 | XAUUSD | H4 | 10Y | 167 | +5.2 | +0.031 ±0.179 | 1.048 | 19.6 |  |
| xauusd_h4_donchian@v1 | -calm_10 | XAUUSD | H4 | 5Y | 97 | +51.0 | +0.526 ±0.244 | 2.1 | 5.6 | n<100 |
| xauusd_h4_donchian@v1 | -calm_10 | XAUUSD | H4 | 10Y | 171 | +49.0 | +0.286 ±0.185 | 1.499 | 11.7 |  |

Data warnings:
- keltner_d1_trend@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+calm_08|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+calm_08|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-calm_08|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-calm_08|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+calm_09|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+calm_09|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-calm_09|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-calm_09|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|+calm_10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|+calm_10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v1|-calm_10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|-calm_10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
