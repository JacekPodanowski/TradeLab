# JOB vol-regime-winners | filter | keltner_breakout@v6, supertrend_ema200_trend@v9, golden_master@v7, ger40_h1_dual_ma_long_trend@v6, index_orb@v2 | 2026-10-15 01:25 UTC | 170 runs in 699s
Q: Do the proven trend winners do better when volatility is expanding (ATR 14 above ATR 100) or when it is calm?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | 5Y | 1860 | +176.7 | +0.095 ±0.062 | screen ✓ |
| keltner_breakout@v6 | base | 10Y | 3454 | +251.0 | +0.073 ±0.046 | screen ✓ |
| keltner_breakout@v6 | +vol_expanding | 5Y | 706 | +64.2 | +0.091 ±0.094 | screen ✓ |
| keltner_breakout@v6 | +vol_expanding | 10Y | 1259 | +1.6 | +0.001 ±0.067 |  |
| keltner_breakout@v6 | -vol_expanding | 5Y | 1319 | +83.9 | +0.064 ±0.074 | screen ✓ |
| keltner_breakout@v6 | -vol_expanding | 10Y | 2482 | +191.9 | +0.077 ±0.056 | screen ✓ |
| keltner_breakout@v6 | +vol_calm | 5Y | 502 | +20.0 | +0.040 ±0.122 |  |
| keltner_breakout@v6 | +vol_calm | 10Y | 1006 | +91.3 | +0.091 ±0.090 | screen ✓ |
| keltner_breakout@v6 | -vol_calm | 5Y | 1516 | +164.2 | +0.108 ±0.068 | screen ✓ |
| keltner_breakout@v6 | -vol_calm | 10Y | 2740 | +188.0 | +0.069 ±0.050 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 5Y | 1202 | +148.0 | +0.123 ±0.066 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 10Y | 2135 | +234.9 | +0.110 ±0.055 | screen ✓ |
| supertrend_ema200_trend@v9 | +vol_expanding | 5Y | 316 | +37.7 | +0.119 ±0.112 | screen ✓ |
| supertrend_ema200_trend@v9 | +vol_expanding | 10Y | 535 | +53.2 | +0.099 ±0.092 | screen ✓ |
| supertrend_ema200_trend@v9 | -vol_expanding | 5Y | 897 | +114.3 | +0.127 ±0.079 | screen ✓ |
| supertrend_ema200_trend@v9 | -vol_expanding | 10Y | 1618 | +184.2 | +0.114 ±0.065 | screen ✓ |
| supertrend_ema200_trend@v9 | +vol_calm | 5Y | 381 | +89.2 | +0.234 ±0.147 | screen ✓ |
| supertrend_ema200_trend@v9 | +vol_calm | 10Y | 707 | +143.6 | +0.203 ±0.113 | screen ✓ |
| supertrend_ema200_trend@v9 | -vol_calm | 5Y | 842 | +66.5 | +0.079 ±0.068 | screen ✓ |
| supertrend_ema200_trend@v9 | -vol_calm | 10Y | 1454 | +98.7 | +0.068 ±0.059 | screen ✓ |
| golden_master@v7 | base | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | +vol_expanding | 5Y | 57 | +17.1 | +0.299 ±0.362 | n<100 screen ✓ |
| golden_master@v7 | +vol_expanding | 10Y | 107 | +1.0 | +0.010 ±0.237 |  |
| golden_master@v7 | -vol_expanding | 5Y | 178 | +55.8 | +0.314 ±0.244 | screen ✓ |
| golden_master@v7 | -vol_expanding | 10Y | 336 | +42.2 | +0.126 ±0.168 | screen ✓ |
| golden_master@v7 | +vol_calm | 5Y | 63 | +37.2 | +0.591 ±0.455 | n<100 screen ✓ |
| golden_master@v7 | +vol_calm | 10Y | 125 | +25.7 | +0.206 ±0.293 | screen ✓ |
| golden_master@v7 | -vol_calm | 5Y | 179 | +37.6 | +0.210 ±0.220 | screen ✓ |
| golden_master@v7 | -vol_calm | 10Y | 327 | +21.5 | +0.066 ±0.155 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vol_expanding | 5Y | 129 | +18.5 | +0.143 ±0.197 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vol_expanding | 10Y | 260 | +26.0 | +0.100 ±0.130 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -vol_expanding | 5Y | 348 | +73.2 | +0.210 ±0.128 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -vol_expanding | 10Y | 690 | +93.4 | +0.135 ±0.084 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vol_calm | 5Y | 101 | +33.8 | +0.334 ±0.242 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +vol_calm | 10Y | 205 | +45.1 | +0.220 ±0.157 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -vol_calm | 5Y | 376 | +58.0 | +0.154 ±0.120 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -vol_calm | 10Y | 745 | +74.4 | +0.100 ±0.079 | screen ✓ |
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| index_orb@v2 | +vol_expanding | 5Y | 810 | +125.1 | +0.154 ±0.127 | screen ✓ |
| index_orb@v2 | +vol_expanding | 10Y | 1467 | +195.6 | +0.133 ±0.095 | screen ✓ |
| index_orb@v2 | -vol_expanding | 5Y | 50 | +7.1 | +0.142 ±0.478 | n<100 |
| index_orb@v2 | -vol_expanding | 10Y | 209 | +64.2 | +0.307 ±0.289 | screen ✓ |
| index_orb@v2 | +vol_calm | 5Y | 3 | -3.1 | -1.019 ±0.008 | n<100 |
| index_orb@v2 | +vol_calm | 10Y | 12 | -5.8 | -0.484 ±0.897 | n<100 |
| index_orb@v2 | -vol_calm | 5Y | 857 | +135.3 | +0.158 ±0.123 | screen ✓ |
| index_orb@v2 | -vol_calm | 10Y | 1664 | +265.7 | +0.160 ±0.091 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | BTCUSD | H1 | 5Y | 270 | +63.5 | +0.235 ±0.194 | 1.482 | 14.8 |  |
| keltner_breakout@v6 | base | BTCUSD | H1 | 10Y | 446 | +106.3 | +0.238 ±0.166 | 1.456 | 14.8 | ! |
| keltner_breakout@v6 | base | BTCUSD | H4 | 5Y | 81 | +40.6 | +0.501 ±0.426 | 1.935 | 9.1 | n<100 |
| keltner_breakout@v6 | base | BTCUSD | H4 | 10Y | 158 | +62.0 | +0.392 ±0.293 | 1.708 | 9.1 | ! |
| keltner_breakout@v6 | base | XAUUSD | H1 | 5Y | 311 | +9.0 | +0.029 ±0.139 | 1.055 | 37.8 |  |
| keltner_breakout@v6 | base | XAUUSD | H1 | 10Y | 567 | +34.7 | +0.061 ±0.111 | 1.112 | 39.8 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 5Y | 111 | +8.0 | +0.072 ±0.198 | 1.174 | 12.7 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 10Y | 196 | +16.9 | +0.086 ±0.162 | 1.193 | 14.0 |  |
| keltner_breakout@v6 | base | NAS100 | H1 | 5Y | 299 | +64.7 | +0.216 ±0.165 | 1.431 | 22.6 |  |
| keltner_breakout@v6 | base | NAS100 | H1 | 10Y | 602 | +45.6 | +0.076 ±0.105 | 1.145 | 30.2 |  |
| keltner_breakout@v6 | base | NAS100 | H4 | 5Y | 104 | +4.7 | +0.046 ±0.181 | 1.108 | 9.8 |  |
| keltner_breakout@v6 | base | NAS100 | H4 | 10Y | 200 | -7.8 | -0.039 ±0.129 | 0.917 | 14.3 |  |
| keltner_breakout@v6 | base | XTIUSD | H1 | 5Y | 283 | -53.1 | -0.188 ±0.117 | 0.668 | 58.2 |  |
| keltner_breakout@v6 | base | XTIUSD | H1 | 10Y | 487 | -76.0 | -0.156 ±0.094 | 0.726 | 91.0 | ! |
| keltner_breakout@v6 | base | XTIUSD | H4 | 5Y | 66 | -0.6 | -0.009 ±0.330 | 0.982 | 14.0 | n<100 |
| keltner_breakout@v6 | base | XTIUSD | H4 | 10Y | 135 | -4.9 | -0.037 ±0.193 | 0.927 | 22.6 | ! |
| keltner_breakout@v6 | base | GER40 | H1 | 5Y | 250 | +33.4 | +0.134 ±0.180 | 1.256 | 15.3 |  |
| keltner_breakout@v6 | base | GER40 | H1 | 10Y | 506 | +53.7 | +0.106 ±0.124 | 1.193 | 23.0 |  |
| keltner_breakout@v6 | base | GER40 | H4 | 5Y | 85 | +6.5 | +0.077 ±0.244 | 1.152 | 10.0 | n<100 |
| keltner_breakout@v6 | base | GER40 | H4 | 10Y | 157 | +20.6 | +0.131 ±0.174 | 1.284 | 17.2 |  |
| keltner_breakout@v6 | +vol_expanding | BTCUSD | H1 | 5Y | 129 | +43.7 | +0.339 ±0.256 | 1.751 | 8.2 |  |
| keltner_breakout@v6 | +vol_expanding | BTCUSD | H1 | 10Y | 202 | +28.2 | +0.140 ±0.192 | 1.265 | 16.5 | ! |
| keltner_breakout@v6 | +vol_expanding | BTCUSD | H4 | 5Y | 29 | +6.9 | +0.239 ±0.559 | 1.467 | 4.1 | n<100 |
| keltner_breakout@v6 | +vol_expanding | BTCUSD | H4 | 10Y | 60 | +7.5 | +0.125 ±0.355 | 1.244 | 6.1 | n<100 ! |
| keltner_breakout@v6 | +vol_expanding | XAUUSD | H1 | 5Y | 151 | +0.0 | +0.000 ±0.175 | 1.0 | 15.4 |  |
| keltner_breakout@v6 | +vol_expanding | XAUUSD | H1 | 10Y | 268 | +8.4 | +0.032 ±0.140 | 1.063 | 15.4 |  |
| keltner_breakout@v6 | +vol_expanding | XAUUSD | H4 | 5Y | 43 | +16.3 | +0.380 ±0.370 | 2.191 | 5.9 | n<100 |
| keltner_breakout@v6 | +vol_expanding | XAUUSD | H4 | 10Y | 77 | +8.6 | +0.112 ±0.251 | 1.255 | 13.6 | n<100 |
| keltner_breakout@v6 | +vol_expanding | NAS100 | H1 | 5Y | 118 | +20.1 | +0.170 ±0.252 | 1.347 | 12.0 |  |
| keltner_breakout@v6 | +vol_expanding | NAS100 | H1 | 10Y | 211 | +5.9 | +0.028 ±0.173 | 1.054 | 25.2 |  |
| keltner_breakout@v6 | +vol_expanding | NAS100 | H4 | 5Y | 16 | +2.7 | +0.166 ±0.301 | 1.709 | 1.3 | n<100 |
| keltner_breakout@v6 | +vol_expanding | NAS100 | H4 | 10Y | 35 | +0.6 | +0.016 ±0.279 | 1.043 | 3.7 | n<100 |
| keltner_breakout@v6 | +vol_expanding | XTIUSD | H1 | 5Y | 108 | -22.7 | -0.210 ±0.157 | 0.591 | 26.9 |  |
| keltner_breakout@v6 | +vol_expanding | XTIUSD | H1 | 10Y | 187 | -36.4 | -0.195 ±0.127 | 0.629 | 39.6 | ! |
| keltner_breakout@v6 | +vol_expanding | XTIUSD | H4 | 5Y | 20 | +7.0 | +0.350 ±0.926 | 1.656 | 5.4 | n<100 |
| keltner_breakout@v6 | +vol_expanding | XTIUSD | H4 | 10Y | 37 | +1.6 | +0.044 ±0.533 | 1.081 | 11.2 | n<100 ! |
| keltner_breakout@v6 | +vol_expanding | GER40 | H1 | 5Y | 79 | -1.4 | -0.018 ±0.295 | 0.967 | 12.3 | n<100 |
| keltner_breakout@v6 | +vol_expanding | GER40 | H1 | 10Y | 152 | -13.0 | -0.086 ±0.193 | 0.85 | 25.9 |  |
| keltner_breakout@v6 | +vol_expanding | GER40 | H4 | 5Y | 13 | -8.4 | -0.644 ±0.418 | 0.239 | 8.4 | n<100 |
| keltner_breakout@v6 | +vol_expanding | GER40 | H4 | 10Y | 30 | -9.8 | -0.327 ±0.275 | 0.448 | 13.3 | n<100 |
| keltner_breakout@v6 | -vol_expanding | BTCUSD | H1 | 5Y | 167 | +16.6 | +0.099 ±0.254 | 1.185 | 21.2 |  |
| keltner_breakout@v6 | -vol_expanding | BTCUSD | H1 | 10Y | 289 | +76.8 | +0.266 ±0.225 | 1.502 | 21.2 | ! |
| keltner_breakout@v6 | -vol_expanding | BTCUSD | H4 | 5Y | 60 | +35.3 | +0.589 ±0.517 | 2.118 | 7.0 | n<100 |
| keltner_breakout@v6 | -vol_expanding | BTCUSD | H4 | 10Y | 109 | +57.6 | +0.529 ±0.382 | 1.946 | 8.2 | ! |
| keltner_breakout@v6 | -vol_expanding | XAUUSD | H1 | 5Y | 199 | -3.9 | -0.020 ±0.180 | 0.965 | 41.6 |  |
| keltner_breakout@v6 | -vol_expanding | XAUUSD | H1 | 10Y | 370 | +4.8 | +0.013 ±0.143 | 1.022 | 48.8 |  |
| keltner_breakout@v6 | -vol_expanding | XAUUSD | H4 | 5Y | 72 | -10.5 | -0.146 ±0.210 | 0.701 | 19.8 | n<100 |
| keltner_breakout@v6 | -vol_expanding | XAUUSD | H4 | 10Y | 128 | +4.6 | +0.036 ±0.201 | 1.077 | 20.1 |  |
| keltner_breakout@v6 | -vol_expanding | NAS100 | H1 | 5Y | 219 | +48.3 | +0.221 ±0.202 | 1.423 | 16.6 |  |
| keltner_breakout@v6 | -vol_expanding | NAS100 | H1 | 10Y | 457 | +30.1 | +0.066 ±0.124 | 1.121 | 30.0 |  |
| keltner_breakout@v6 | -vol_expanding | NAS100 | H4 | 5Y | 90 | +2.3 | +0.026 ±0.203 | 1.058 | 8.8 | n<100 |
| keltner_breakout@v6 | -vol_expanding | NAS100 | H4 | 10Y | 169 | -9.0 | -0.053 ±0.142 | 0.891 | 13.8 |  |
| keltner_breakout@v6 | -vol_expanding | XTIUSD | H1 | 5Y | 203 | -41.9 | -0.206 ±0.146 | 0.657 | 47.8 |  |
| keltner_breakout@v6 | -vol_expanding | XTIUSD | H1 | 10Y | 346 | -54.0 | -0.156 ±0.118 | 0.74 | 74.0 | ! |
| keltner_breakout@v6 | -vol_expanding | XTIUSD | H4 | 5Y | 48 | -9.7 | -0.202 ±0.245 | 0.63 | 10.7 | n<100 |
| keltner_breakout@v6 | -vol_expanding | XTIUSD | H4 | 10Y | 101 | -12.9 | -0.127 ±0.168 | 0.748 | 16.1 | ! |
| keltner_breakout@v6 | -vol_expanding | GER40 | H1 | 5Y | 189 | +32.5 | +0.172 ±0.214 | 1.331 | 15.9 |  |
| keltner_breakout@v6 | -vol_expanding | GER40 | H1 | 10Y | 384 | +65.4 | +0.170 ±0.149 | 1.316 | 17.4 |  |
| keltner_breakout@v6 | -vol_expanding | GER40 | H4 | 5Y | 72 | +14.9 | +0.207 ±0.272 | 1.464 | 6.1 | n<100 |
| keltner_breakout@v6 | -vol_expanding | GER40 | H4 | 10Y | 129 | +28.4 | +0.220 ±0.201 | 1.5 | 11.3 |  |
| keltner_breakout@v6 | +vol_calm | BTCUSD | H1 | 5Y | 53 | +9.2 | +0.173 ±0.448 | 1.321 | 6.9 | n<100 |
| keltner_breakout@v6 | +vol_calm | BTCUSD | H1 | 10Y | 116 | +30.3 | +0.261 ±0.316 | 1.51 | 9.4 | ! |
| keltner_breakout@v6 | +vol_calm | BTCUSD | H4 | 5Y | 25 | +9.2 | +0.369 ±0.870 | 1.586 | 5.2 | n<100 |
| keltner_breakout@v6 | +vol_calm | BTCUSD | H4 | 10Y | 54 | +11.4 | +0.211 ±0.569 | 1.308 | 8.2 | n<100 ! |
| keltner_breakout@v6 | +vol_calm | XAUUSD | H1 | 5Y | 60 | +7.3 | +0.121 ±0.429 | 1.2 | 19.0 | n<100 |
| keltner_breakout@v6 | +vol_calm | XAUUSD | H1 | 10Y | 106 | +29.1 | +0.275 ±0.336 | 1.492 | 23.1 |  |
| keltner_breakout@v6 | +vol_calm | XAUUSD | H4 | 5Y | 17 | -5.8 | -0.339 ±0.384 | 0.411 | 8.1 | n<100 |
| keltner_breakout@v6 | +vol_calm | XAUUSD | H4 | 10Y | 36 | +12.3 | +0.342 ±0.546 | 1.663 | 8.1 | n<100 |
| keltner_breakout@v6 | +vol_calm | NAS100 | H1 | 5Y | 97 | +17.1 | +0.176 ±0.286 | 1.333 | 8.8 | n<100 |
| keltner_breakout@v6 | +vol_calm | NAS100 | H1 | 10Y | 215 | +7.4 | +0.034 ±0.176 | 1.06 | 22.9 |  |
| keltner_breakout@v6 | +vol_calm | NAS100 | H4 | 5Y | 41 | -8.8 | -0.214 ±0.264 | 0.602 | 11.6 | n<100 |
| keltner_breakout@v6 | +vol_calm | NAS100 | H4 | 10Y | 91 | -16.2 | -0.178 ±0.177 | 0.663 | 17.2 | n<100 |
| keltner_breakout@v6 | +vol_calm | XTIUSD | H1 | 5Y | 71 | -17.5 | -0.247 ±0.258 | 0.613 | 22.8 | n<100 |
| keltner_breakout@v6 | +vol_calm | XTIUSD | H1 | 10Y | 118 | -18.6 | -0.158 ±0.222 | 0.753 | 35.5 | ! |
| keltner_breakout@v6 | +vol_calm | XTIUSD | H4 | 5Y | 17 | -10.3 | -0.605 ±0.295 | 0.148 | 10.3 | n<100 |
| keltner_breakout@v6 | +vol_calm | XTIUSD | H4 | 10Y | 36 | -11.0 | -0.305 ±0.257 | 0.463 | 13.6 | n<100 ! |
| keltner_breakout@v6 | +vol_calm | GER40 | H1 | 5Y | 83 | +11.4 | +0.137 ±0.284 | 1.278 | 8.2 | n<100 |
| keltner_breakout@v6 | +vol_calm | GER40 | H1 | 10Y | 170 | +31.6 | +0.186 ±0.227 | 1.343 | 14.0 |  |
| keltner_breakout@v6 | +vol_calm | GER40 | H4 | 5Y | 38 | +8.2 | +0.215 ±0.381 | 1.528 | 5.0 | n<100 |
| keltner_breakout@v6 | +vol_calm | GER40 | H4 | 10Y | 64 | +15.0 | +0.235 ±0.298 | 1.554 | 6.4 | n<100 |
| keltner_breakout@v6 | -vol_calm | BTCUSD | H1 | 5Y | 236 | +59.6 | +0.253 ±0.207 | 1.53 | 12.7 |  |
| keltner_breakout@v6 | -vol_calm | BTCUSD | H1 | 10Y | 366 | +75.2 | +0.205 ±0.181 | 1.386 | 17.6 | ! |
| keltner_breakout@v6 | -vol_calm | BTCUSD | H4 | 5Y | 59 | +35.3 | +0.598 ±0.482 | 2.21 | 5.6 | n<100 |
| keltner_breakout@v6 | -vol_calm | BTCUSD | H4 | 10Y | 110 | +65.9 | +0.599 ±0.358 | 2.238 | 5.6 | ! |
| keltner_breakout@v6 | -vol_calm | XAUUSD | H1 | 5Y | 273 | +2.4 | +0.009 ±0.135 | 1.017 | 32.0 |  |
| keltner_breakout@v6 | -vol_calm | XAUUSD | H1 | 10Y | 504 | +5.3 | +0.010 ±0.110 | 1.019 | 32.2 |  |
| keltner_breakout@v6 | -vol_calm | XAUUSD | H4 | 5Y | 96 | +11.8 | +0.122 ±0.219 | 1.308 | 10.5 | n<100 |
| keltner_breakout@v6 | -vol_calm | XAUUSD | H4 | 10Y | 166 | +8.7 | +0.052 ±0.157 | 1.122 | 13.1 |  |
| keltner_breakout@v6 | -vol_calm | NAS100 | H1 | 5Y | 234 | +49.6 | +0.212 ±0.188 | 1.426 | 21.8 |  |
| keltner_breakout@v6 | -vol_calm | NAS100 | H1 | 10Y | 451 | +39.2 | +0.087 ±0.121 | 1.173 | 22.6 |  |
| keltner_breakout@v6 | -vol_calm | NAS100 | H4 | 5Y | 71 | +12.9 | +0.182 ±0.226 | 1.503 | 7.9 | n<100 |
| keltner_breakout@v6 | -vol_calm | NAS100 | H4 | 10Y | 126 | +6.5 | +0.051 ±0.166 | 1.121 | 8.4 |  |
| keltner_breakout@v6 | -vol_calm | XTIUSD | H1 | 5Y | 240 | -43.2 | -0.180 ±0.124 | 0.674 | 48.8 |  |
| keltner_breakout@v6 | -vol_calm | XTIUSD | H1 | 10Y | 407 | -60.8 | -0.149 ±0.101 | 0.73 | 73.4 | ! |
| keltner_breakout@v6 | -vol_calm | XTIUSD | H4 | 5Y | 51 | +7.6 | +0.149 ±0.411 | 1.306 | 6.5 | n<100 |
| keltner_breakout@v6 | -vol_calm | XTIUSD | H4 | 10Y | 102 | +1.5 | +0.015 ±0.237 | 1.03 | 12.6 | ! |
| keltner_breakout@v6 | -vol_calm | GER40 | H1 | 5Y | 198 | +21.4 | +0.108 ±0.209 | 1.196 | 19.2 |  |
| keltner_breakout@v6 | -vol_calm | GER40 | H1 | 10Y | 396 | +34.2 | +0.086 ±0.140 | 1.155 | 23.1 |  |
| keltner_breakout@v6 | -vol_calm | GER40 | H4 | 5Y | 58 | +6.8 | +0.117 ±0.284 | 1.233 | 5.9 | n<100 |
| keltner_breakout@v6 | -vol_calm | GER40 | H4 | 10Y | 112 | +12.4 | +0.111 ±0.188 | 1.247 | 12.9 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | +vol_expanding | BTCUSD | H1 | 5Y | 109 | +10.7 | +0.098 ±0.172 | 1.267 | 6.0 |  |
| supertrend_ema200_trend@v9 | +vol_expanding | BTCUSD | H1 | 10Y | 174 | +6.9 | +0.039 ±0.154 | 1.097 | 10.2 | ! |
| supertrend_ema200_trend@v9 | +vol_expanding | BTCUSD | H4 | 5Y | 44 | -2.5 | -0.056 ±0.403 | 0.88 | 9.4 | n<100 |
| supertrend_ema200_trend@v9 | +vol_expanding | BTCUSD | H4 | 10Y | 77 | +0.3 | +0.004 ±0.280 | 1.01 | 11.6 | n<100 ! |
| supertrend_ema200_trend@v9 | +vol_expanding | XAUUSD | H1 | 5Y | 131 | +4.6 | +0.035 ±0.134 | 1.107 | 10.9 |  |
| supertrend_ema200_trend@v9 | +vol_expanding | XAUUSD | H1 | 10Y | 225 | +21.8 | +0.097 ±0.131 | 1.268 | 10.9 |  |
| supertrend_ema200_trend@v9 | +vol_expanding | XAUUSD | H4 | 5Y | 32 | +24.9 | +0.779 ±0.499 | 4.62 | 1.4 | n<100 |
| supertrend_ema200_trend@v9 | +vol_expanding | XAUUSD | H4 | 10Y | 59 | +24.1 | +0.409 ±0.312 | 2.47 | 4.5 | n<100 |
| supertrend_ema200_trend@v9 | -vol_expanding | BTCUSD | H1 | 5Y | 317 | +68.9 | +0.217 ±0.159 | 1.547 | 12.7 |  |
| supertrend_ema200_trend@v9 | -vol_expanding | BTCUSD | H1 | 10Y | 517 | +96.6 | +0.187 ±0.141 | 1.395 | 25.3 | ! |
| supertrend_ema200_trend@v9 | -vol_expanding | BTCUSD | H4 | 5Y | 145 | +19.2 | +0.133 ±0.187 | 1.364 | 8.6 |  |
| supertrend_ema200_trend@v9 | -vol_expanding | BTCUSD | H4 | 10Y | 220 | +50.1 | +0.228 ±0.206 | 1.541 | 12.4 | ! |
| supertrend_ema200_trend@v9 | -vol_expanding | XAUUSD | H1 | 5Y | 286 | +30.3 | +0.106 ±0.127 | 1.259 | 19.2 |  |
| supertrend_ema200_trend@v9 | -vol_expanding | XAUUSD | H1 | 10Y | 602 | +19.4 | +0.032 ±0.083 | 1.076 | 36.1 |  |
| supertrend_ema200_trend@v9 | -vol_expanding | XAUUSD | H4 | 5Y | 149 | -4.2 | -0.028 ±0.139 | 0.93 | 13.4 |  |
| supertrend_ema200_trend@v9 | -vol_expanding | XAUUSD | H4 | 10Y | 279 | +18.0 | +0.065 ±0.131 | 1.163 | 13.4 |  |
| supertrend_ema200_trend@v9 | +vol_calm | BTCUSD | H1 | 5Y | 162 | +50.7 | +0.313 ±0.261 | 1.746 | 8.5 |  |
| supertrend_ema200_trend@v9 | +vol_calm | BTCUSD | H1 | 10Y | 277 | +58.2 | +0.210 ±0.200 | 1.426 | 29.4 | ! |
| supertrend_ema200_trend@v9 | +vol_calm | BTCUSD | H4 | 5Y | 63 | +3.6 | +0.057 ±0.345 | 1.126 | 8.7 | n<100 |
| supertrend_ema200_trend@v9 | +vol_calm | BTCUSD | H4 | 10Y | 113 | +30.0 | +0.265 ±0.342 | 1.567 | 8.7 | ! |
| supertrend_ema200_trend@v9 | +vol_calm | XAUUSD | H1 | 5Y | 113 | +38.1 | +0.337 ±0.250 | 1.837 | 8.0 |  |
| supertrend_ema200_trend@v9 | +vol_calm | XAUUSD | H1 | 10Y | 239 | +47.4 | +0.198 ±0.148 | 1.498 | 15.2 |  |
| supertrend_ema200_trend@v9 | +vol_calm | XAUUSD | H4 | 5Y | 43 | -3.1 | -0.073 ±0.207 | 0.813 | 6.3 | n<100 |
| supertrend_ema200_trend@v9 | +vol_calm | XAUUSD | H4 | 10Y | 78 | +8.0 | +0.103 ±0.319 | 1.251 | 10.4 | n<100 |
| supertrend_ema200_trend@v9 | -vol_calm | BTCUSD | H1 | 5Y | 268 | +32.1 | +0.120 ±0.126 | 1.323 | 11.6 |  |
| supertrend_ema200_trend@v9 | -vol_calm | BTCUSD | H1 | 10Y | 417 | +49.8 | +0.120 ±0.132 | 1.279 | 15.7 | ! |
| supertrend_ema200_trend@v9 | -vol_calm | BTCUSD | H4 | 5Y | 127 | +12.2 | +0.096 ±0.191 | 1.265 | 7.2 |  |
| supertrend_ema200_trend@v9 | -vol_calm | BTCUSD | H4 | 10Y | 185 | +19.4 | +0.105 ±0.173 | 1.259 | 15.3 | ! |
| supertrend_ema200_trend@v9 | -vol_calm | XAUUSD | H1 | 5Y | 305 | -6.3 | -0.021 ±0.092 | 0.946 | 26.2 |  |
| supertrend_ema200_trend@v9 | -vol_calm | XAUUSD | H1 | 10Y | 589 | -8.8 | -0.015 ±0.077 | 0.964 | 30.1 |  |
| supertrend_ema200_trend@v9 | -vol_calm | XAUUSD | H4 | 5Y | 142 | +28.5 | +0.200 ±0.194 | 1.55 | 8.4 |  |
| supertrend_ema200_trend@v9 | -vol_calm | XAUUSD | H4 | 10Y | 263 | +38.3 | +0.146 ±0.131 | 1.394 | 10.2 |  |
| golden_master@v7 | base | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | +vol_expanding | XAUUSD | H1 | 5Y | 57 | +17.1 | +0.299 ±0.362 | 1.565 | 5.1 | n<100 |
| golden_master@v7 | +vol_expanding | XAUUSD | H1 | 10Y | 107 | +1.0 | +0.010 ±0.237 | 1.016 | 16.0 |  |
| golden_master@v7 | -vol_expanding | XAUUSD | H1 | 5Y | 178 | +55.8 | +0.314 ±0.244 | 1.501 | 14.7 |  |
| golden_master@v7 | -vol_expanding | XAUUSD | H1 | 10Y | 336 | +42.2 | +0.126 ±0.168 | 1.185 | 45.7 |  |
| golden_master@v7 | +vol_calm | XAUUSD | H1 | 5Y | 63 | +37.2 | +0.591 ±0.455 | 1.95 | 8.7 | n<100 |
| golden_master@v7 | +vol_calm | XAUUSD | H1 | 10Y | 125 | +25.7 | +0.206 ±0.293 | 1.295 | 15.6 |  |
| golden_master@v7 | -vol_calm | XAUUSD | H1 | 5Y | 179 | +37.6 | +0.210 ±0.220 | 1.353 | 11.0 |  |
| golden_master@v7 | -vol_calm | XAUUSD | H1 | 10Y | 327 | +21.5 | +0.066 ±0.155 | 1.103 | 38.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vol_expanding | GER40 | H1 | 5Y | 129 | +18.5 | +0.143 ±0.197 | 1.299 | 11.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vol_expanding | GER40 | H1 | 10Y | 260 | +26.0 | +0.100 ±0.130 | 1.22 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | -vol_expanding | GER40 | H1 | 5Y | 348 | +73.2 | +0.210 ±0.128 | 1.443 | 10.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | -vol_expanding | GER40 | H1 | 10Y | 690 | +93.4 | +0.135 ±0.084 | 1.295 | 17.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vol_calm | GER40 | H1 | 5Y | 101 | +33.8 | +0.334 ±0.242 | 1.8 | 9.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +vol_calm | GER40 | H1 | 10Y | 205 | +45.1 | +0.220 ±0.157 | 1.526 | 14.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | -vol_calm | GER40 | H1 | 5Y | 376 | +58.0 | +0.154 ±0.120 | 1.314 | 15.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | -vol_calm | GER40 | H1 | 10Y | 745 | +74.4 | +0.100 ±0.079 | 1.213 | 18.0 |  |
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | +vol_expanding | NAS100 | M5 | 5Y | 810 | +125.1 | +0.154 ±0.127 | 1.216 | 26.1 |  |
| index_orb@v2 | +vol_expanding | NAS100 | M5 | 10Y | 1467 | +195.6 | +0.133 ±0.095 | 1.184 | 36.2 |  |
| index_orb@v2 | -vol_expanding | NAS100 | M5 | 5Y | 50 | +7.1 | +0.142 ±0.478 | 1.189 | 14.0 | n<100 |
| index_orb@v2 | -vol_expanding | NAS100 | M5 | 10Y | 209 | +64.2 | +0.307 ±0.289 | 1.411 | 26.3 |  |
| index_orb@v2 | +vol_calm | NAS100 | M5 | 5Y | 3 | -3.1 | -1.019 ±0.008 | 0.0 | 3.1 | n<100 |
| index_orb@v2 | +vol_calm | NAS100 | M5 | 10Y | 12 | -5.8 | -0.484 ±0.897 | 0.487 | 7.2 | n<100 |
| index_orb@v2 | -vol_calm | NAS100 | M5 | 5Y | 857 | +135.3 | +0.158 ±0.123 | 1.22 | 26.1 |  |
| index_orb@v2 | -vol_calm | NAS100 | M5 | 10Y | 1664 | +265.7 | +0.160 ±0.091 | 1.22 | 46.1 |  |

Data warnings:
- keltner_breakout@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
