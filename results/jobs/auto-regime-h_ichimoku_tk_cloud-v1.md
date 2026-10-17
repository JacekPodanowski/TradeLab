# JOB auto-regime-h_ichimoku_tk_cloud-v1 | filter | h_ichimoku_tk_cloud@v1 | 2026-10-17 03:38 UTC | 180 runs in 1676s
Q: Does h_ichimoku_tk_cloud@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 | base | 5Y | 3834 | +173.9 | +0.045 ±0.042 | +1.68 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | base | 10Y | 7282 | +146.5 | +0.020 ±0.030 | +1.05 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | +vol_calm | 5Y | 1122 | +135.4 | +0.121 ±0.087 | +2.17 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | +vol_calm | 10Y | 2285 | +194.7 | +0.085 ±0.059 | +2.28 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | -vol_calm | 5Y | 2766 | +37.3 | +0.013 ±0.046 | +0.45 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | 10Y | 5072 | -38.0 | -0.007 ±0.033 | -0.35 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | 5Y | 1082 | +30.1 | +0.028 ±0.069 | +0.63 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | 10Y | 1957 | +51.1 | +0.026 ±0.052 | +0.77 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | 5Y | 2817 | +145.1 | +0.052 ±0.051 | +1.60 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | 10Y | 5421 | +111.8 | +0.021 ±0.035 | +0.92 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | 5Y | 2508 | +113.9 | +0.045 ±0.050 | +1.45 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | 10Y | 4348 | +155.4 | +0.036 ±0.038 | +1.49 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | 5Y | 1249 | +36.3 | +0.029 ±0.077 | +0.57 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | 10Y | 2391 | -20.4 | -0.009 ±0.052 | -0.25 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | 5Y | 2021 | +225.3 | +0.111 ±0.060 | +2.93 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | 10Y | 3597 | +282.3 | +0.078 ±0.044 | +2.82 | screen ✓ |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | 5Y | 1705 | -64.1 | -0.038 ±0.060 | -0.98 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | 10Y | 3008 | -134.5 | -0.045 ±0.044 | -1.59 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H1 | 5Y | 597 | +19.0 | +0.032 ±0.100 | 1.068 | 38.2 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H1 | 10Y | 1199 | +41.6 | +0.035 ±0.073 | 1.074 | 60.2 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H4 | 5Y | 145 | +20.6 | +0.142 ±0.232 | 1.295 | 21.9 |  |
| h_ichimoku_tk_cloud@v1 | base | XAUUSD | H4 | 10Y | 284 | +23.5 | +0.083 ±0.150 | 1.18 | 21.9 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H1 | 5Y | 640 | -25.1 | -0.039 ±0.085 | 0.918 | 39.7 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H1 | 10Y | 1279 | -108.8 | -0.085 ±0.059 | 0.831 | 108.8 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H4 | 5Y | 141 | +24.8 | +0.176 ±0.183 | 1.441 | 11.1 |  |
| h_ichimoku_tk_cloud@v1 | base | NAS100 | H4 | 10Y | 283 | +18.1 | +0.064 ±0.125 | 1.143 | 24.7 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H1 | 5Y | 643 | -45.1 | -0.070 ±0.088 | 0.856 | 54.2 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H1 | 10Y | 1223 | -20.2 | -0.017 ±0.066 | 0.965 | 54.2 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H4 | 5Y | 157 | +2.6 | +0.017 ±0.164 | 1.037 | 12.0 |  |
| h_ichimoku_tk_cloud@v1 | base | EURUSD | H4 | 10Y | 287 | -11.7 | -0.041 ±0.124 | 0.916 | 30.4 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H1 | 5Y | 561 | +96.4 | +0.172 ±0.127 | 1.381 | 21.3 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H1 | 10Y | 1131 | +96.1 | +0.085 ±0.081 | 1.185 | 57.7 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H4 | 5Y | 147 | +22.6 | +0.153 ±0.210 | 1.336 | 11.0 |  |
| h_ichimoku_tk_cloud@v1 | base | USDJPY | H4 | 10Y | 281 | +37.9 | +0.135 ±0.147 | 1.296 | 13.5 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H1 | 5Y | 650 | +22.4 | +0.034 ±0.114 | 1.076 | 25.3 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H1 | 10Y | 1076 | +14.9 | +0.014 ±0.090 | 1.028 | 42.2 | ! |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H4 | 5Y | 153 | +35.7 | +0.233 ±0.268 | 1.585 | 8.7 |  |
| h_ichimoku_tk_cloud@v1 | base | BTCUSD | H4 | 10Y | 239 | +55.1 | +0.231 ±0.213 | 1.512 | 18.6 | ! |
| h_ichimoku_tk_cloud@v1 | +vol_calm | XAUUSD | H1 | 5Y | 185 | +17.0 | +0.092 ±0.183 | 1.205 | 18.3 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | XAUUSD | H1 | 10Y | 396 | +49.4 | +0.125 ±0.141 | 1.271 | 34.6 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | XAUUSD | H4 | 5Y | 43 | +3.1 | +0.072 ±0.422 | 1.141 | 12.3 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | XAUUSD | H4 | 10Y | 79 | +11.6 | +0.146 ±0.327 | 1.306 | 12.3 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | NAS100 | H1 | 5Y | 170 | -11.0 | -0.065 ±0.168 | 0.865 | 23.1 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | NAS100 | H1 | 10Y | 359 | -20.0 | -0.056 ±0.114 | 0.888 | 23.5 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | NAS100 | H4 | 5Y | 36 | +12.4 | +0.344 ±0.459 | 1.822 | 3.1 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | NAS100 | H4 | 10Y | 83 | +1.1 | +0.014 ±0.258 | 1.026 | 15.1 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | EURUSD | H1 | 5Y | 171 | +5.1 | +0.030 ±0.186 | 1.065 | 20.0 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | EURUSD | H1 | 10Y | 332 | +18.8 | +0.057 ±0.142 | 1.123 | 21.7 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | EURUSD | H4 | 5Y | 32 | +5.6 | +0.174 ±0.341 | 1.491 | 5.9 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | EURUSD | H4 | 10Y | 66 | +2.0 | +0.030 ±0.281 | 1.062 | 9.1 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | USDJPY | H1 | 5Y | 188 | +78.8 | +0.419 ±0.275 | 1.956 | 12.4 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | USDJPY | H1 | 10Y | 386 | +83.7 | +0.217 ±0.167 | 1.479 | 34.9 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | USDJPY | H4 | 5Y | 46 | +13.4 | +0.291 ±0.378 | 1.743 | 3.5 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | USDJPY | H4 | 10Y | 95 | +21.8 | +0.230 ±0.249 | 1.578 | 5.5 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | BTCUSD | H1 | 5Y | 202 | +2.9 | +0.014 ±0.213 | 1.031 | 20.4 |  |
| h_ichimoku_tk_cloud@v1 | +vol_calm | BTCUSD | H1 | 10Y | 395 | +10.6 | +0.027 ±0.152 | 1.052 | 33.1 | ! |
| h_ichimoku_tk_cloud@v1 | +vol_calm | BTCUSD | H4 | 5Y | 49 | +8.1 | +0.165 ±0.638 | 1.33 | 8.7 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_calm | BTCUSD | H4 | 10Y | 94 | +15.7 | +0.167 ±0.419 | 1.302 | 13.5 | n<100 ! |
| h_ichimoku_tk_cloud@v1 | -vol_calm | XAUUSD | H1 | 5Y | 419 | +3.4 | +0.008 ±0.118 | 1.017 | 36.4 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | XAUUSD | H1 | 10Y | 816 | +0.7 | +0.001 ±0.083 | 1.002 | 51.9 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | XAUUSD | H4 | 5Y | 102 | +17.5 | +0.172 ±0.278 | 1.366 | 15.5 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | XAUUSD | H4 | 10Y | 203 | +14.2 | +0.070 ±0.166 | 1.158 | 15.5 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | NAS100 | H1 | 5Y | 486 | -21.5 | -0.044 ±0.096 | 0.909 | 29.5 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | NAS100 | H1 | 10Y | 943 | -95.9 | -0.102 ±0.068 | 0.799 | 95.9 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | NAS100 | H4 | 5Y | 106 | +13.4 | +0.126 ±0.188 | 1.326 | 11.6 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | NAS100 | H4 | 10Y | 199 | +18.7 | +0.094 ±0.143 | 1.229 | 15.7 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | EURUSD | H1 | 5Y | 484 | -51.0 | -0.105 ±0.099 | 0.788 | 59.1 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | EURUSD | H1 | 10Y | 909 | -38.6 | -0.042 ±0.073 | 0.91 | 59.1 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | EURUSD | H4 | 5Y | 127 | -2.9 | -0.023 ±0.185 | 0.952 | 14.1 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | EURUSD | H4 | 10Y | 221 | -12.8 | -0.058 ±0.138 | 0.881 | 24.0 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | USDJPY | H1 | 5Y | 386 | +20.4 | +0.053 ±0.130 | 1.115 | 21.7 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | USDJPY | H1 | 10Y | 762 | +16.7 | +0.022 ±0.088 | 1.047 | 26.1 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | USDJPY | H4 | 5Y | 103 | +9.5 | +0.092 ±0.249 | 1.192 | 9.8 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | USDJPY | H4 | 10Y | 188 | +16.4 | +0.087 ±0.180 | 1.181 | 14.7 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | BTCUSD | H1 | 5Y | 449 | +20.9 | +0.047 ±0.135 | 1.105 | 20.5 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | BTCUSD | H1 | 10Y | 686 | +3.1 | +0.005 ±0.110 | 1.009 | 31.5 | ! |
| h_ichimoku_tk_cloud@v1 | -vol_calm | BTCUSD | H4 | 5Y | 104 | +27.6 | +0.266 ±0.257 | 1.755 | 6.6 |  |
| h_ichimoku_tk_cloud@v1 | -vol_calm | BTCUSD | H4 | 10Y | 145 | +39.4 | +0.272 ±0.224 | 1.707 | 8.2 | ! |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | XAUUSD | H1 | 5Y | 154 | +18.7 | +0.122 ±0.183 | 1.284 | 10.5 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | XAUUSD | H1 | 10Y | 288 | +47.3 | +0.164 ±0.143 | 1.395 | 13.5 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 20 | +5.2 | +0.259 ±0.631 | 1.614 | 3.7 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 44 | +10.6 | +0.241 ±0.361 | 1.637 | 6.0 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | NAS100 | H1 | 5Y | 244 | +1.3 | +0.005 ±0.143 | 1.011 | 16.1 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | NAS100 | H1 | 10Y | 458 | -44.8 | -0.098 ±0.100 | 0.806 | 54.9 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | NAS100 | H4 | 5Y | 45 | +3.3 | +0.073 ±0.301 | 1.163 | 9.0 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | NAS100 | H4 | 10Y | 84 | -2.1 | -0.025 ±0.204 | 0.946 | 9.0 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | EURUSD | H1 | 5Y | 192 | -36.2 | -0.188 ±0.126 | 0.628 | 38.8 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | EURUSD | H1 | 10Y | 356 | -25.1 | -0.070 ±0.100 | 0.846 | 45.9 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | EURUSD | H4 | 5Y | 27 | +2.8 | +0.103 ±0.387 | 1.244 | 3.4 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | EURUSD | H4 | 10Y | 55 | -3.8 | -0.068 ±0.238 | 0.844 | 9.1 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | USDJPY | H1 | 5Y | 139 | +17.0 | +0.122 ±0.250 | 1.278 | 18.0 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | USDJPY | H1 | 10Y | 274 | +24.1 | +0.088 ±0.154 | 1.2 | 18.0 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | USDJPY | H4 | 5Y | 30 | +2.6 | +0.088 ±0.467 | 1.193 | 9.9 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | USDJPY | H4 | 10Y | 55 | +14.0 | +0.255 ±0.343 | 1.65 | 9.9 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | BTCUSD | H1 | 5Y | 191 | +0.8 | +0.004 ±0.151 | 1.011 | 17.2 |  |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | BTCUSD | H1 | 10Y | 286 | +7.1 | +0.025 ±0.152 | 1.058 | 17.7 | ! |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 40 | +14.6 | +0.365 ±0.415 | 2.271 | 2.4 | n<100 |
| h_ichimoku_tk_cloud@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 57 | +23.7 | +0.416 ±0.365 | 2.287 | 2.4 | n<100 ! |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | XAUUSD | H1 | 5Y | 451 | +0.3 | +0.001 ±0.117 | 1.002 | 42.4 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | XAUUSD | H1 | 10Y | 924 | -6.8 | -0.007 ±0.083 | 0.985 | 76.8 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 126 | +16.1 | +0.128 ±0.248 | 1.262 | 20.9 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 239 | +19.2 | +0.080 ±0.166 | 1.173 | 20.9 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | NAS100 | H1 | 5Y | 424 | -22.2 | -0.052 ±0.106 | 0.892 | 39.6 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | NAS100 | H1 | 10Y | 858 | -60.2 | -0.070 ±0.073 | 0.86 | 61.7 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | NAS100 | H4 | 5Y | 97 | +22.8 | +0.235 ±0.227 | 1.636 | 5.5 | n<100 |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | NAS100 | H4 | 10Y | 199 | +21.8 | +0.109 ±0.156 | 1.249 | 18.9 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | EURUSD | H1 | 5Y | 465 | -11.2 | -0.024 ±0.111 | 0.95 | 30.2 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | EURUSD | H1 | 10Y | 893 | +10.1 | +0.011 ±0.082 | 1.024 | 30.2 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | EURUSD | H4 | 5Y | 132 | -1.8 | -0.013 ±0.180 | 0.971 | 13.0 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | EURUSD | H4 | 10Y | 232 | -7.2 | -0.031 ±0.143 | 0.937 | 24.3 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | USDJPY | H1 | 5Y | 430 | +79.4 | +0.185 ±0.146 | 1.408 | 22.7 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | USDJPY | H1 | 10Y | 869 | +72.5 | +0.083 ±0.094 | 1.18 | 61.3 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | USDJPY | H4 | 5Y | 117 | +19.9 | +0.170 ±0.237 | 1.372 | 12.4 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | USDJPY | H4 | 10Y | 227 | +25.9 | +0.114 ±0.162 | 1.243 | 20.4 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | BTCUSD | H1 | 5Y | 462 | +20.6 | +0.045 ±0.148 | 1.094 | 25.6 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | BTCUSD | H1 | 10Y | 798 | +5.2 | +0.007 ±0.108 | 1.012 | 55.2 | ! |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 113 | +21.1 | +0.187 ±0.332 | 1.426 | 7.8 |  |
| h_ichimoku_tk_cloud@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 182 | +31.4 | +0.173 ±0.256 | 1.352 | 18.6 | ! |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | XAUUSD | H1 | 5Y | 440 | +8.0 | +0.018 ±0.109 | 1.04 | 42.1 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | XAUUSD | H1 | 10Y | 793 | +33.6 | +0.042 ±0.088 | 1.092 | 50.4 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 114 | +18.4 | +0.162 ±0.275 | 1.324 | 20.4 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 199 | +12.2 | +0.061 ±0.183 | 1.13 | 21.0 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | NAS100 | H1 | 5Y | 492 | -15.9 | -0.032 ±0.099 | 0.934 | 37.6 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | NAS100 | H1 | 10Y | 973 | -63.5 | -0.065 ±0.070 | 0.872 | 63.5 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | NAS100 | H4 | 5Y | 100 | +18.3 | +0.183 ±0.230 | 1.438 | 13.4 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | NAS100 | H4 | 10Y | 210 | +15.3 | +0.073 ±0.152 | 1.157 | 18.9 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | EURUSD | H1 | 5Y | 329 | -26.2 | -0.080 ±0.128 | 0.837 | 40.7 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | EURUSD | H1 | 10Y | 545 | +6.9 | +0.013 ±0.108 | 1.027 | 40.7 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | EURUSD | H4 | 5Y | 81 | -2.8 | -0.034 ±0.204 | 0.923 | 10.4 | n<100 |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | EURUSD | H4 | 10Y | 131 | -1.7 | -0.013 ±0.179 | 0.971 | 12.2 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | USDJPY | H1 | 5Y | 407 | +75.1 | +0.185 ±0.157 | 1.4 | 24.8 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | USDJPY | H1 | 10Y | 612 | +90.3 | +0.148 ±0.122 | 1.319 | 31.8 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | USDJPY | H4 | 5Y | 105 | +22.2 | +0.212 ±0.270 | 1.455 | 11.0 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | USDJPY | H4 | 10Y | 146 | +32.7 | +0.224 ±0.224 | 1.504 | 11.0 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | BTCUSD | H1 | 5Y | 352 | +0.5 | +0.001 ±0.129 | 1.003 | 21.9 |  |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | BTCUSD | H1 | 10Y | 602 | +9.9 | +0.016 ±0.107 | 1.036 | 28.7 | ! |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | BTCUSD | H4 | 5Y | 88 | +16.0 | +0.182 ±0.263 | 1.488 | 7.6 | n<100 |
| h_ichimoku_tk_cloud@v1 | +d1_uptrend | BTCUSD | H4 | 10Y | 137 | +19.8 | +0.144 ±0.211 | 1.352 | 10.1 | ! |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | XAUUSD | H1 | 5Y | 157 | +10.9 | +0.070 ±0.225 | 1.142 | 14.0 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | XAUUSD | H1 | 10Y | 315 | +4.0 | +0.013 ±0.151 | 1.026 | 41.0 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 31 | +2.2 | +0.071 ±0.400 | 1.168 | 9.5 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 62 | +1.9 | +0.031 ±0.272 | 1.068 | 9.5 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | NAS100 | H1 | 5Y | 149 | -10.2 | -0.069 ±0.161 | 0.846 | 16.5 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | NAS100 | H1 | 10Y | 200 | -9.4 | -0.047 ±0.136 | 0.891 | 16.5 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | NAS100 | H4 | 5Y | 41 | +6.4 | +0.157 ±0.290 | 1.451 | 5.0 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | NAS100 | H4 | 10Y | 51 | +10.1 | +0.198 ±0.269 | 1.59 | 5.0 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | EURUSD | H1 | 5Y | 315 | -18.0 | -0.057 ±0.122 | 0.882 | 26.6 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | EURUSD | H1 | 10Y | 584 | -21.1 | -0.036 ±0.091 | 0.925 | 32.8 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | EURUSD | H4 | 5Y | 78 | +3.9 | +0.051 ±0.256 | 1.11 | 8.3 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | EURUSD | H4 | 10Y | 131 | +1.7 | +0.013 ±0.195 | 1.027 | 12.6 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | USDJPY | H1 | 5Y | 154 | +21.2 | +0.138 ±0.207 | 1.326 | 8.9 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | USDJPY | H1 | 10Y | 440 | -10.2 | -0.023 ±0.110 | 0.95 | 37.6 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | USDJPY | H4 | 5Y | 42 | +0.3 | +0.008 ±0.295 | 1.017 | 7.6 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | USDJPY | H4 | 10Y | 106 | +1.1 | +0.011 ±0.207 | 1.023 | 19.3 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | BTCUSD | H1 | 5Y | 234 | +2.5 | +0.011 ±0.234 | 1.023 | 18.6 |  |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | BTCUSD | H1 | 10Y | 413 | -19.1 | -0.046 ±0.159 | 0.915 | 49.1 | ! |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | BTCUSD | H4 | 5Y | 48 | +17.0 | +0.353 ±0.675 | 1.77 | 7.8 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_uptrend | BTCUSD | H4 | 10Y | 89 | +20.6 | +0.232 ±0.446 | 1.426 | 18.6 | n<100 ! |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | XAUUSD | H1 | 5Y | 320 | +49.2 | +0.154 ±0.156 | 1.327 | 25.5 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | XAUUSD | H1 | 10Y | 582 | +73.8 | +0.127 ±0.117 | 1.269 | 31.2 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | XAUUSD | H4 | 5Y | 80 | +22.0 | +0.275 ±0.309 | 1.639 | 17.3 | n<100 |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | XAUUSD | H4 | 10Y | 143 | +22.7 | +0.159 ±0.217 | 1.359 | 17.3 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | NAS100 | H1 | 5Y | 365 | +7.1 | +0.019 ±0.117 | 1.043 | 20.1 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | NAS100 | H1 | 10Y | 668 | -10.5 | -0.016 ±0.085 | 0.968 | 28.4 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | NAS100 | H4 | 5Y | 85 | +21.5 | +0.253 ±0.255 | 1.645 | 6.1 | n<100 |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | NAS100 | H4 | 10Y | 165 | +34.8 | +0.211 ±0.183 | 1.5 | 11.0 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | EURUSD | H1 | 5Y | 335 | -2.0 | -0.006 ±0.128 | 0.987 | 21.7 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | EURUSD | H1 | 10Y | 579 | +48.2 | +0.083 ±0.106 | 1.179 | 21.7 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | EURUSD | H4 | 5Y | 82 | +13.5 | +0.165 ±0.257 | 1.361 | 6.0 | n<100 |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | EURUSD | H4 | 10Y | 135 | +22.2 | +0.164 ±0.207 | 1.358 | 6.8 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | USDJPY | H1 | 5Y | 315 | +63.2 | +0.200 ±0.177 | 1.442 | 12.1 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | USDJPY | H1 | 10Y | 550 | +51.9 | +0.094 ±0.122 | 1.203 | 28.4 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | USDJPY | H4 | 5Y | 86 | +22.3 | +0.259 ±0.305 | 1.586 | 7.1 | n<100 |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | USDJPY | H4 | 10Y | 138 | +14.2 | +0.103 ±0.218 | 1.213 | 16.9 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | BTCUSD | H1 | 5Y | 281 | +18.8 | +0.067 ±0.178 | 1.146 | 20.5 |  |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | BTCUSD | H1 | 10Y | 514 | +6.2 | +0.012 ±0.127 | 1.024 | 30.7 | ! |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | BTCUSD | H4 | 5Y | 72 | +9.7 | +0.135 ±0.319 | 1.303 | 9.0 | n<100 |
| h_ichimoku_tk_cloud@v1 | +d1_mom12_with | BTCUSD | H4 | 10Y | 123 | +18.9 | +0.153 ±0.251 | 1.324 | 11.4 | ! |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | XAUUSD | H1 | 5Y | 279 | -31.7 | -0.114 ±0.115 | 0.754 | 43.5 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | XAUUSD | H1 | 10Y | 508 | -49.7 | -0.098 ±0.093 | 0.792 | 72.3 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | XAUUSD | H4 | 5Y | 67 | -1.3 | -0.019 ±0.339 | 0.964 | 13.3 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | XAUUSD | H4 | 10Y | 116 | -6.8 | -0.059 ±0.217 | 0.88 | 13.4 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | NAS100 | H1 | 5Y | 277 | -30.4 | -0.110 ±0.121 | 0.783 | 35.9 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | NAS100 | H1 | 10Y | 470 | -41.0 | -0.087 ±0.098 | 0.824 | 41.0 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | NAS100 | H4 | 5Y | 56 | +3.2 | +0.058 ±0.251 | 1.142 | 8.3 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | NAS100 | H4 | 10Y | 91 | -8.5 | -0.093 ±0.182 | 0.798 | 12.6 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | EURUSD | H1 | 5Y | 309 | -38.4 | -0.124 ±0.124 | 0.749 | 48.6 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | EURUSD | H1 | 10Y | 532 | -55.4 | -0.104 ±0.094 | 0.787 | 63.6 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | EURUSD | H4 | 5Y | 75 | -10.9 | -0.145 ±0.195 | 0.671 | 18.3 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | EURUSD | H4 | 10Y | 117 | -15.2 | -0.130 ±0.169 | 0.71 | 22.6 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | USDJPY | H1 | 5Y | 248 | +32.2 | +0.130 ±0.180 | 1.29 | 12.8 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | USDJPY | H1 | 10Y | 481 | +12.9 | +0.027 ±0.118 | 1.057 | 33.0 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | USDJPY | H4 | 5Y | 61 | +0.3 | +0.004 ±0.269 | 1.009 | 14.1 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | USDJPY | H4 | 10Y | 110 | +20.8 | +0.190 ±0.231 | 1.442 | 14.1 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | BTCUSD | H1 | 5Y | 273 | -5.5 | -0.020 ±0.184 | 0.956 | 32.9 |  |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | BTCUSD | H1 | 10Y | 482 | -13.3 | -0.028 ±0.134 | 0.944 | 32.9 | ! |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | BTCUSD | H4 | 5Y | 60 | +18.4 | +0.307 ±0.531 | 1.836 | 7.5 | n<100 |
| h_ichimoku_tk_cloud@v1 | -d1_mom12_with | BTCUSD | H4 | 10Y | 101 | +21.6 | +0.214 ±0.378 | 1.475 | 7.9 | ! |

Data warnings:
- h_ichimoku_tk_cloud@v1|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
