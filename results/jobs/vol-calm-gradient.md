# JOB vol-calm-gradient | filter | supertrend_ema200_trend@v9, ger40_h1_dual_ma_long_trend@v6, golden_master@v7 | 2026-10-15 14:07 UTC | 126 runs in 394s
Q: Do the trend winners earn more the calmer the regime at entry (ATR 14 below 0.8, 0.9, 1.0 x ATR 100)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | 3Y | 765 | +133.1 | +0.174 ±0.091 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 5Y | 1202 | +148.0 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 10Y | 2135 | +234.9 | +0.110 ±0.055 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_08 | 3Y | 106 | +47.3 | +0.446 ±0.352 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_08 | 5Y | 151 | +56.8 | +0.376 ±0.273 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_08 | 10Y | 281 | +84.3 | +0.300 ±0.215 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_08 | 3Y | 668 | +90.1 | +0.135 ±0.089 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_08 | 5Y | 1060 | +95.5 | +0.090 ±0.064 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_08 | 10Y | 1867 | +154.8 | +0.083 ±0.054 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_09 | 3Y | 247 | +78.4 | +0.318 ±0.206 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_09 | 5Y | 381 | +89.2 | +0.234 ±0.147 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_09 | 10Y | 707 | +143.6 | +0.203 ±0.113 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_09 | 3Y | 536 | +58.1 | +0.108 ±0.091 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_09 | 5Y | 842 | +66.5 | +0.079 ±0.068 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_09 | 10Y | 1454 | +98.7 | +0.068 ±0.059 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_10 | 3Y | 422 | +97.7 | +0.231 ±0.136 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_10 | 5Y | 675 | +103.0 | +0.153 ±0.096 | screen ✓ |
| supertrend_ema200_trend@v9 | +calm_10 | 10Y | 1243 | +153.4 | +0.123 ±0.076 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_10 | 3Y | 355 | +35.9 | +0.101 ±0.113 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_10 | 5Y | 544 | +47.3 | +0.087 ±0.085 | screen ✓ |
| supertrend_ema200_trend@v9 | -calm_10 | 10Y | 917 | +81.6 | +0.089 ±0.075 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 3Y | 283 | +88.4 | +0.312 ±0.147 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm_08 | 3Y | 14 | +2.2 | +0.159 ±0.733 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +calm_08 | 5Y | 27 | +1.7 | +0.064 ±0.482 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +calm_08 | 10Y | 64 | +5.6 | +0.088 ±0.286 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -calm_08 | 3Y | 269 | +86.2 | +0.320 ±0.151 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_08 | 5Y | 450 | +90.0 | +0.200 ±0.110 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_08 | 10Y | 886 | +113.8 | +0.128 ±0.073 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm_09 | 3Y | 51 | +26.1 | +0.512 ±0.385 | n<100 screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm_09 | 5Y | 101 | +33.8 | +0.334 ±0.242 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm_09 | 10Y | 205 | +45.1 | +0.220 ±0.157 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_09 | 3Y | 232 | +62.3 | +0.268 ±0.159 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_09 | 5Y | 376 | +58.0 | +0.154 ±0.120 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_09 | 10Y | 745 | +74.4 | +0.100 ±0.079 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm_10 | 3Y | 136 | +44.2 | +0.325 ±0.219 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm_10 | 5Y | 239 | +54.0 | +0.226 ±0.156 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +calm_10 | 10Y | 470 | +77.8 | +0.166 ±0.102 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_10 | 3Y | 147 | +44.2 | +0.301 ±0.200 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_10 | 5Y | 238 | +37.7 | +0.159 ±0.148 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -calm_10 | 10Y | 480 | +41.6 | +0.087 ±0.097 | screen ✓ |
| golden_master@v7 | base | 3Y | 142 | +64.2 | +0.452 ±0.269 | screen ✓ |
| golden_master@v7 | base | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | +calm_08 | 3Y | 7 | +14.6 | +2.091 ±1.375 | n<100 |
| golden_master@v7 | +calm_08 | 5Y | 11 | +15.6 | +1.416 ±1.157 | n<100 |
| golden_master@v7 | +calm_08 | 10Y | 30 | +15.6 | +0.520 ±0.637 | n<100 screen ✓ |
| golden_master@v7 | -calm_08 | 3Y | 136 | +48.6 | +0.357 ±0.268 | screen ✓ |
| golden_master@v7 | -calm_08 | 5Y | 222 | +54.5 | +0.246 ±0.206 | screen ✓ |
| golden_master@v7 | -calm_08 | 10Y | 412 | +26.0 | +0.063 ±0.142 |  |
| golden_master@v7 | +calm_09 | 3Y | 36 | +35.4 | +0.984 ±0.625 | n<100 screen ✓ |
| golden_master@v7 | +calm_09 | 5Y | 63 | +37.2 | +0.591 ±0.455 | n<100 screen ✓ |
| golden_master@v7 | +calm_09 | 10Y | 125 | +25.7 | +0.206 ±0.293 | screen ✓ |
| golden_master@v7 | -calm_09 | 3Y | 114 | +33.6 | +0.294 ±0.282 | screen ✓ |
| golden_master@v7 | -calm_09 | 5Y | 179 | +37.6 | +0.210 ±0.220 | screen ✓ |
| golden_master@v7 | -calm_09 | 10Y | 327 | +21.5 | +0.066 ±0.155 |  |
| golden_master@v7 | +calm_10 | 3Y | 72 | +46.3 | +0.643 ±0.413 | n<100 screen ✓ |
| golden_master@v7 | +calm_10 | 5Y | 136 | +45.3 | +0.333 ±0.287 | screen ✓ |
| golden_master@v7 | +calm_10 | 10Y | 253 | +36.1 | +0.142 ±0.197 | screen ✓ |
| golden_master@v7 | -calm_10 | 3Y | 74 | +18.6 | +0.251 ±0.336 | n<100 screen ✓ |
| golden_master@v7 | -calm_10 | 5Y | 107 | +22.0 | +0.206 ±0.271 | screen ✓ |
| golden_master@v7 | -calm_10 | 10Y | 200 | +4.8 | +0.024 ±0.187 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 3Y | 286 | +60.2 | +0.210 ±0.167 | 1.524 | 8.4 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 3Y | 120 | +15.5 | +0.129 ±0.241 | 1.338 | 8.4 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 3Y | 252 | +35.6 | +0.141 ±0.136 | 1.363 | 13.4 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 3Y | 107 | +21.8 | +0.204 ±0.223 | 1.546 | 6.8 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | +calm_08 | BTCUSD | H1 | 3Y | 64 | +25.8 | +0.403 ±0.477 | 1.853 | 5.4 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | BTCUSD | H1 | 5Y | 80 | +41.4 | +0.517 ±0.424 | 2.228 | 5.4 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | BTCUSD | H1 | 10Y | 134 | +28.3 | +0.211 ±0.302 | 1.398 | 25.9 | ! |
| supertrend_ema200_trend@v9 | +calm_08 | BTCUSD | H4 | 3Y | 17 | +2.4 | +0.143 ±0.611 | 1.386 | 4.3 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | BTCUSD | H4 | 5Y | 37 | +0.5 | +0.013 ±0.332 | 1.034 | 7.5 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | BTCUSD | H4 | 10Y | 71 | +27.6 | +0.388 ±0.466 | 1.862 | 7.5 | n<100 ! |
| supertrend_ema200_trend@v9 | +calm_08 | XAUUSD | H1 | 3Y | 18 | +22.0 | +1.221 ±0.996 | 4.659 | 4.0 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | XAUUSD | H1 | 5Y | 25 | +18.1 | +0.726 ±0.770 | 2.67 | 4.9 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | XAUUSD | H1 | 10Y | 60 | +21.4 | +0.357 ±0.394 | 1.808 | 9.6 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | XAUUSD | H4 | 3Y | 7 | -2.9 | -0.411 ±0.420 | 0.229 | 3.7 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | XAUUSD | H4 | 5Y | 9 | -3.2 | -0.354 ±0.372 | 0.297 | 4.0 | n<100 |
| supertrend_ema200_trend@v9 | +calm_08 | XAUUSD | H4 | 10Y | 16 | +7.0 | +0.439 ±1.277 | 2.018 | 4.4 | n<100 |
| supertrend_ema200_trend@v9 | -calm_08 | BTCUSD | H1 | 3Y | 228 | +33.5 | +0.147 ±0.162 | 1.384 | 8.6 |  |
| supertrend_ema200_trend@v9 | -calm_08 | BTCUSD | H1 | 5Y | 347 | +37.9 | +0.109 ±0.120 | 1.287 | 17.2 |  |
| supertrend_ema200_trend@v9 | -calm_08 | BTCUSD | H1 | 10Y | 558 | +75.4 | +0.135 ±0.119 | 1.309 | 17.2 | ! |
| supertrend_ema200_trend@v9 | -calm_08 | BTCUSD | H4 | 3Y | 103 | +13.1 | +0.127 ±0.263 | 1.33 | 10.2 |  |
| supertrend_ema200_trend@v9 | -calm_08 | BTCUSD | H4 | 5Y | 152 | +16.3 | +0.107 ±0.198 | 1.277 | 10.2 |  |
| supertrend_ema200_trend@v9 | -calm_08 | BTCUSD | H4 | 10Y | 226 | +22.8 | +0.101 ±0.167 | 1.241 | 17.0 | ! |
| supertrend_ema200_trend@v9 | -calm_08 | XAUUSD | H1 | 3Y | 235 | +13.0 | +0.055 ±0.121 | 1.14 | 12.2 |  |
| supertrend_ema200_trend@v9 | -calm_08 | XAUUSD | H1 | 5Y | 387 | +11.6 | +0.030 ±0.090 | 1.078 | 17.1 |  |
| supertrend_ema200_trend@v9 | -calm_08 | XAUUSD | H1 | 10Y | 760 | +16.1 | +0.021 ±0.069 | 1.052 | 23.7 |  |
| supertrend_ema200_trend@v9 | -calm_08 | XAUUSD | H4 | 3Y | 102 | +30.5 | +0.299 ±0.252 | 1.826 | 6.8 |  |
| supertrend_ema200_trend@v9 | -calm_08 | XAUUSD | H4 | 5Y | 174 | +29.7 | +0.171 ±0.165 | 1.474 | 8.3 |  |
| supertrend_ema200_trend@v9 | -calm_08 | XAUUSD | H4 | 10Y | 323 | +40.5 | +0.125 ±0.116 | 1.334 | 8.8 |  |
| supertrend_ema200_trend@v9 | +calm_09 | BTCUSD | H1 | 3Y | 115 | +35.2 | +0.306 ±0.336 | 1.642 | 8.5 |  |
| supertrend_ema200_trend@v9 | +calm_09 | BTCUSD | H1 | 5Y | 162 | +50.7 | +0.313 ±0.261 | 1.746 | 8.5 |  |
| supertrend_ema200_trend@v9 | +calm_09 | BTCUSD | H1 | 10Y | 277 | +58.2 | +0.210 ±0.200 | 1.426 | 29.4 | ! |
| supertrend_ema200_trend@v9 | +calm_09 | BTCUSD | H4 | 3Y | 35 | +2.0 | +0.057 ±0.551 | 1.118 | 8.7 | n<100 |
| supertrend_ema200_trend@v9 | +calm_09 | BTCUSD | H4 | 5Y | 63 | +3.6 | +0.057 ±0.345 | 1.126 | 8.7 | n<100 |
| supertrend_ema200_trend@v9 | +calm_09 | BTCUSD | H4 | 10Y | 113 | +30.0 | +0.265 ±0.342 | 1.567 | 8.7 | ! |
| supertrend_ema200_trend@v9 | +calm_09 | XAUUSD | H1 | 3Y | 72 | +42.0 | +0.584 ±0.355 | 2.586 | 4.3 | n<100 |
| supertrend_ema200_trend@v9 | +calm_09 | XAUUSD | H1 | 5Y | 113 | +38.1 | +0.337 ±0.250 | 1.837 | 8.0 |  |
| supertrend_ema200_trend@v9 | +calm_09 | XAUUSD | H1 | 10Y | 239 | +47.4 | +0.198 ±0.148 | 1.498 | 15.2 |  |
| supertrend_ema200_trend@v9 | +calm_09 | XAUUSD | H4 | 3Y | 25 | -0.8 | -0.034 ±0.304 | 0.918 | 4.2 | n<100 |
| supertrend_ema200_trend@v9 | +calm_09 | XAUUSD | H4 | 5Y | 43 | -3.1 | -0.073 ±0.207 | 0.813 | 6.3 | n<100 |
| supertrend_ema200_trend@v9 | +calm_09 | XAUUSD | H4 | 10Y | 78 | +8.0 | +0.103 ±0.319 | 1.251 | 10.4 | n<100 |
| supertrend_ema200_trend@v9 | -calm_09 | BTCUSD | H1 | 3Y | 179 | +24.0 | +0.134 ±0.160 | 1.373 | 6.9 |  |
| supertrend_ema200_trend@v9 | -calm_09 | BTCUSD | H1 | 5Y | 268 | +32.1 | +0.120 ±0.126 | 1.323 | 11.6 |  |
| supertrend_ema200_trend@v9 | -calm_09 | BTCUSD | H1 | 10Y | 417 | +49.8 | +0.120 ±0.132 | 1.279 | 15.7 | ! |
| supertrend_ema200_trend@v9 | -calm_09 | BTCUSD | H4 | 3Y | 86 | +12.5 | +0.145 ±0.254 | 1.418 | 7.0 | n<100 |
| supertrend_ema200_trend@v9 | -calm_09 | BTCUSD | H4 | 5Y | 127 | +12.2 | +0.096 ±0.191 | 1.265 | 7.2 |  |
| supertrend_ema200_trend@v9 | -calm_09 | BTCUSD | H4 | 10Y | 185 | +19.4 | +0.105 ±0.173 | 1.259 | 15.3 | ! |
| supertrend_ema200_trend@v9 | -calm_09 | XAUUSD | H1 | 3Y | 186 | -6.3 | -0.034 ±0.117 | 0.914 | 23.0 |  |
| supertrend_ema200_trend@v9 | -calm_09 | XAUUSD | H1 | 5Y | 305 | -6.3 | -0.021 ±0.092 | 0.946 | 26.2 |  |
| supertrend_ema200_trend@v9 | -calm_09 | XAUUSD | H1 | 10Y | 589 | -8.8 | -0.015 ±0.077 | 0.964 | 30.1 |  |
| supertrend_ema200_trend@v9 | -calm_09 | XAUUSD | H4 | 3Y | 85 | +27.9 | +0.328 ±0.292 | 1.902 | 7.6 | n<100 |
| supertrend_ema200_trend@v9 | -calm_09 | XAUUSD | H4 | 5Y | 142 | +28.5 | +0.200 ±0.194 | 1.55 | 8.4 |  |
| supertrend_ema200_trend@v9 | -calm_09 | XAUUSD | H4 | 10Y | 263 | +38.3 | +0.146 ±0.131 | 1.394 | 10.2 |  |
| supertrend_ema200_trend@v9 | +calm_10 | BTCUSD | H1 | 3Y | 158 | +48.1 | +0.305 ±0.263 | 1.715 | 10.5 |  |
| supertrend_ema200_trend@v9 | +calm_10 | BTCUSD | H1 | 5Y | 236 | +60.5 | +0.256 ±0.195 | 1.646 | 11.6 |  |
| supertrend_ema200_trend@v9 | +calm_10 | BTCUSD | H1 | 10Y | 404 | +59.4 | +0.147 ±0.151 | 1.303 | 41.4 | ! |
| supertrend_ema200_trend@v9 | +calm_10 | BTCUSD | H4 | 3Y | 71 | +14.9 | +0.210 ±0.316 | 1.559 | 4.4 | n<100 |
| supertrend_ema200_trend@v9 | +calm_10 | BTCUSD | H4 | 5Y | 116 | +15.0 | +0.129 ±0.217 | 1.341 | 9.7 |  |
| supertrend_ema200_trend@v9 | +calm_10 | BTCUSD | H4 | 10Y | 184 | +46.0 | +0.250 ±0.238 | 1.576 | 11.4 | ! |
| supertrend_ema200_trend@v9 | +calm_10 | XAUUSD | H1 | 3Y | 131 | +42.3 | +0.323 ±0.224 | 1.854 | 6.4 |  |
| supertrend_ema200_trend@v9 | +calm_10 | XAUUSD | H1 | 5Y | 214 | +42.5 | +0.198 ±0.159 | 1.496 | 14.3 |  |
| supertrend_ema200_trend@v9 | +calm_10 | XAUUSD | H1 | 10Y | 462 | +40.7 | +0.088 ±0.101 | 1.208 | 31.6 |  |
| supertrend_ema200_trend@v9 | +calm_10 | XAUUSD | H4 | 3Y | 62 | -7.7 | -0.124 ±0.214 | 0.717 | 11.4 | n<100 |
| supertrend_ema200_trend@v9 | +calm_10 | XAUUSD | H4 | 5Y | 109 | -14.9 | -0.137 ±0.145 | 0.674 | 18.6 |  |
| supertrend_ema200_trend@v9 | +calm_10 | XAUUSD | H4 | 10Y | 193 | +7.2 | +0.037 ±0.166 | 1.092 | 19.0 |  |
| supertrend_ema200_trend@v9 | -calm_10 | BTCUSD | H1 | 3Y | 135 | +11.4 | +0.085 ±0.178 | 1.222 | 7.3 |  |
| supertrend_ema200_trend@v9 | -calm_10 | BTCUSD | H1 | 5Y | 193 | +18.5 | +0.096 ±0.145 | 1.251 | 7.3 |  |
| supertrend_ema200_trend@v9 | -calm_10 | BTCUSD | H1 | 10Y | 290 | +43.5 | +0.150 ±0.168 | 1.361 | 12.3 | ! |
| supertrend_ema200_trend@v9 | -calm_10 | BTCUSD | H4 | 3Y | 49 | +0.6 | +0.012 ±0.374 | 1.031 | 8.7 | n<100 |
| supertrend_ema200_trend@v9 | -calm_10 | BTCUSD | H4 | 5Y | 73 | +1.8 | +0.024 ±0.280 | 1.061 | 8.7 | n<100 |
| supertrend_ema200_trend@v9 | -calm_10 | BTCUSD | H4 | 10Y | 113 | +4.4 | +0.039 ±0.217 | 1.093 | 9.8 | ! |
| supertrend_ema200_trend@v9 | -calm_10 | XAUUSD | H1 | 3Y | 126 | -5.6 | -0.045 ±0.138 | 0.887 | 15.4 |  |
| supertrend_ema200_trend@v9 | -calm_10 | XAUUSD | H1 | 5Y | 205 | -8.0 | -0.039 ±0.104 | 0.894 | 18.2 |  |
| supertrend_ema200_trend@v9 | -calm_10 | XAUUSD | H1 | 10Y | 369 | -0.2 | -0.000 ±0.093 | 0.999 | 21.8 |  |
| supertrend_ema200_trend@v9 | -calm_10 | XAUUSD | H4 | 3Y | 45 | +29.5 | +0.656 ±0.418 | 3.311 | 2.7 | n<100 |
| supertrend_ema200_trend@v9 | -calm_10 | XAUUSD | H4 | 5Y | 73 | +35.0 | +0.479 ±0.285 | 2.627 | 3.9 | n<100 |
| supertrend_ema200_trend@v9 | -calm_10 | XAUUSD | H4 | 10Y | 145 | +33.9 | +0.234 ±0.176 | 1.682 | 9.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm_08 | GER40 | H1 | 3Y | 14 | +2.2 | +0.159 ±0.733 | 1.293 | 4.5 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +calm_08 | GER40 | H1 | 5Y | 27 | +1.7 | +0.064 ±0.482 | 1.116 | 5.2 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +calm_08 | GER40 | H1 | 10Y | 64 | +5.6 | +0.088 ±0.286 | 1.185 | 5.3 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -calm_08 | GER40 | H1 | 3Y | 269 | +86.2 | +0.320 ±0.151 | 1.72 | 8.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_08 | GER40 | H1 | 5Y | 450 | +90.0 | +0.200 ±0.110 | 1.424 | 15.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_08 | GER40 | H1 | 10Y | 886 | +113.8 | +0.128 ±0.073 | 1.281 | 19.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm_09 | GER40 | H1 | 3Y | 51 | +26.1 | +0.512 ±0.385 | 2.266 | 4.5 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +calm_09 | GER40 | H1 | 5Y | 101 | +33.8 | +0.334 ±0.242 | 1.8 | 9.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm_09 | GER40 | H1 | 10Y | 205 | +45.1 | +0.220 ±0.157 | 1.526 | 14.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_09 | GER40 | H1 | 3Y | 232 | +62.3 | +0.268 ±0.159 | 1.584 | 10.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_09 | GER40 | H1 | 5Y | 376 | +58.0 | +0.154 ±0.120 | 1.314 | 15.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_09 | GER40 | H1 | 10Y | 745 | +74.4 | +0.100 ±0.079 | 1.213 | 18.0 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm_10 | GER40 | H1 | 3Y | 136 | +44.2 | +0.325 ±0.219 | 1.711 | 7.8 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm_10 | GER40 | H1 | 5Y | 239 | +54.0 | +0.226 ±0.156 | 1.477 | 9.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | +calm_10 | GER40 | H1 | 10Y | 470 | +77.8 | +0.166 ±0.102 | 1.371 | 12.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_10 | GER40 | H1 | 3Y | 147 | +44.2 | +0.301 ±0.200 | 1.679 | 9.8 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_10 | GER40 | H1 | 5Y | 238 | +37.7 | +0.159 ±0.148 | 1.331 | 12.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -calm_10 | GER40 | H1 | 10Y | 480 | +41.6 | +0.087 ±0.097 | 1.185 | 21.3 |  |
| golden_master@v7 | base | XAUUSD | H1 | 3Y | 142 | +64.2 | +0.452 ±0.269 | 1.816 | 7.7 |  |
| golden_master@v7 | base | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | +calm_08 | XAUUSD | H1 | 3Y | 7 | +14.6 | +2.091 ±1.375 | 8.221 | 2.0 | n<100 |
| golden_master@v7 | +calm_08 | XAUUSD | H1 | 5Y | 11 | +15.6 | +1.416 ±1.157 | 4.241 | 2.8 | n<100 |
| golden_master@v7 | +calm_08 | XAUUSD | H1 | 10Y | 30 | +15.6 | +0.520 ±0.637 | 1.822 | 4.3 | n<100 |
| golden_master@v7 | -calm_08 | XAUUSD | H1 | 3Y | 136 | +48.6 | +0.357 ±0.268 | 1.625 | 8.5 |  |
| golden_master@v7 | -calm_08 | XAUUSD | H1 | 5Y | 222 | +54.5 | +0.246 ±0.206 | 1.402 | 13.0 |  |
| golden_master@v7 | -calm_08 | XAUUSD | H1 | 10Y | 412 | +26.0 | +0.063 ±0.142 | 1.095 | 53.2 |  |
| golden_master@v7 | +calm_09 | XAUUSD | H1 | 3Y | 36 | +35.4 | +0.984 ±0.625 | 2.905 | 4.2 | n<100 |
| golden_master@v7 | +calm_09 | XAUUSD | H1 | 5Y | 63 | +37.2 | +0.591 ±0.455 | 1.95 | 8.7 | n<100 |
| golden_master@v7 | +calm_09 | XAUUSD | H1 | 10Y | 125 | +25.7 | +0.206 ±0.293 | 1.295 | 15.6 |  |
| golden_master@v7 | -calm_09 | XAUUSD | H1 | 3Y | 114 | +33.6 | +0.294 ±0.282 | 1.513 | 9.3 |  |
| golden_master@v7 | -calm_09 | XAUUSD | H1 | 5Y | 179 | +37.6 | +0.210 ±0.220 | 1.353 | 11.0 |  |
| golden_master@v7 | -calm_09 | XAUUSD | H1 | 10Y | 327 | +21.5 | +0.066 ±0.155 | 1.103 | 38.9 |  |
| golden_master@v7 | +calm_10 | XAUUSD | H1 | 3Y | 72 | +46.3 | +0.643 ±0.413 | 2.143 | 7.4 | n<100 |
| golden_master@v7 | +calm_10 | XAUUSD | H1 | 5Y | 136 | +45.3 | +0.333 ±0.287 | 1.511 | 17.6 |  |
| golden_master@v7 | +calm_10 | XAUUSD | H1 | 10Y | 253 | +36.1 | +0.142 ±0.197 | 1.207 | 43.2 |  |
| golden_master@v7 | -calm_10 | XAUUSD | H1 | 3Y | 74 | +18.6 | +0.251 ±0.336 | 1.45 | 7.1 | n<100 |
| golden_master@v7 | -calm_10 | XAUUSD | H1 | 5Y | 107 | +22.0 | +0.206 ±0.271 | 1.364 | 7.1 |  |
| golden_master@v7 | -calm_10 | XAUUSD | H1 | 10Y | 200 | +4.8 | +0.024 ±0.187 | 1.039 | 19.7 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+calm_08|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+calm_08|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-calm_08|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-calm_08|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+calm_09|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+calm_09|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-calm_09|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-calm_09|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+calm_10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+calm_10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-calm_10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-calm_10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
