# JOB execution-supertrend-v9 | execution | supertrend_ema200_trend@v9 | 2026-10-18 08:16 UTC | 108 runs in 361s
Q: Does supertrend_ema200_trend@v9 (on the demo) pay less with a limit at the signal price than with its market entry?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
execution: each variant is the version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better than the market order would pay, waiting n bars, then a market order or no trade); a touch is no fill. Its trades pair with the version's by signal: `saved` = the R a trade saved on the signals both traded, `missed` = the version's R on the signals the variant never traded. Every variant is counted for the evolver's FDR (8 here); a winner becomes a version only by the better-version switch (results/EXECUTION.md).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | base | 3Y | 765 | +133.1 | +0.174 ±0.091 | +3.07 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 5Y | 1202 | +148.0 | +0.123 ±0.066 | +3.00 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 10Y | 2135 | +234.9 | +0.110 ±0.055 | +3.15 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 1b market | 3Y | 765 | +129.4 | +0.169 ±0.091 | +2.99 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 1b market | 5Y | 1202 | +142.7 | +0.119 ±0.066 | +2.89 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 1b market | 10Y | 2136 | +226.0 | +0.106 ±0.054 | +3.04 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | 3Y | 752 | +124.1 | +0.165 ±0.092 | +2.90 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | 5Y | 1175 | +139.2 | +0.119 ±0.067 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | 10Y | 2081 | +229.3 | +0.110 ±0.055 | +3.10 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 3b market | 3Y | 765 | +128.8 | +0.168 ±0.091 | +2.98 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 3b market | 5Y | 1202 | +140.7 | +0.117 ±0.066 | +2.86 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 3b market | 10Y | 2136 | +224.1 | +0.105 ±0.054 | +3.02 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | 3Y | 757 | +124.2 | +0.164 ±0.091 | +2.89 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | 5Y | 1183 | +137.4 | +0.116 ±0.066 | +2.80 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | 10Y | 2094 | +226.1 | +0.108 ±0.055 | +3.05 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 1b market | 3Y | 765 | +129.8 | +0.170 ±0.091 | +3.00 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 1b market | 5Y | 1202 | +143.3 | +0.119 ±0.066 | +2.90 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 1b market | 10Y | 2136 | +225.2 | +0.105 ±0.054 | +3.03 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | 3Y | 752 | +124.5 | +0.166 ±0.092 | +2.90 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | 5Y | 1174 | +140.1 | +0.119 ±0.067 | +2.86 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | 10Y | 2075 | +226.4 | +0.109 ±0.056 | +3.07 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 3b market | 3Y | 765 | +129.2 | +0.169 ±0.091 | +2.99 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 3b market | 5Y | 1202 | +141.3 | +0.118 ±0.066 | +2.87 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 3b market | 10Y | 2136 | +223.4 | +0.105 ±0.054 | +3.01 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | 3Y | 757 | +124.6 | +0.165 ±0.091 | +2.90 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | 5Y | 1182 | +138.3 | +0.117 ±0.067 | +2.82 | screen ✓ |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | 10Y | 2089 | +222.7 | +0.107 ±0.055 | +3.01 | screen ✓ |

## Execution: each limit entry against the version's own (tracks pooled)
| strategy | variant | period | paired | saved R/tr ±90% | missed | missed mean R ±90% | extra | limits filled / to market / missed | score vs base |
|---|---|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v9 | limit 0t 1b market | 3Y | 765 | -0.005 ±0.006 | 0 | - | 0 | 751 / 14 / 0 | -0.08 |
| supertrend_ema200_trend@v9 | limit 0t 1b market | 5Y | 1202 | -0.004 ±0.004 | 0 | - | 0 | 1174 / 28 / 0 | -0.11 |
| supertrend_ema200_trend@v9 | limit 0t 1b market | 10Y | 2135 | -0.003 ±0.007 | 0 | - | 1 | 2080 / 56 / 0 | -0.11 |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | 3Y | 751 | +0.003 ±0.002 | 14 | +0.764 ±0.724 | 1 | 752 / 0 / 14 | -0.17 |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | 5Y | 1174 | +0.004 ±0.001 | 28 | +0.456 ±0.415 | 1 | 1175 / 0 / 28 | -0.15 |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | 10Y | 2079 | +0.004 ±0.007 | 56 | +0.208 ±0.266 | 2 | 2081 / 0 / 56 | -0.05 |
| supertrend_ema200_trend@v9 | limit 0t 3b market | 3Y | 765 | -0.006 ±0.007 | 0 | - | 0 | 757 / 8 / 0 | -0.09 |
| supertrend_ema200_trend@v9 | limit 0t 3b market | 5Y | 1202 | -0.006 ±0.005 | 0 | - | 0 | 1183 / 19 / 0 | -0.14 |
| supertrend_ema200_trend@v9 | limit 0t 3b market | 10Y | 2135 | -0.004 ±0.008 | 0 | - | 1 | 2094 / 42 / 0 | -0.13 |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | 3Y | 757 | +0.003 ±0.002 | 8 | +1.376 ±1.108 | 0 | 757 / 0 / 8 | -0.18 |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | 5Y | 1183 | +0.004 ±0.001 | 19 | +0.795 ±0.545 | 0 | 1183 / 0 / 19 | -0.20 |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | 10Y | 2093 | +0.004 ±0.007 | 42 | +0.372 ±0.336 | 1 | 2094 / 0 / 42 | -0.10 |
| supertrend_ema200_trend@v9 | limit 2t 1b market | 3Y | 765 | -0.004 ±0.006 | 0 | - | 0 | 751 / 14 / 0 | -0.07 |
| supertrend_ema200_trend@v9 | limit 2t 1b market | 5Y | 1202 | -0.004 ±0.004 | 0 | - | 0 | 1173 / 29 / 0 | -0.10 |
| supertrend_ema200_trend@v9 | limit 2t 1b market | 10Y | 2135 | -0.004 ±0.008 | 0 | - | 1 | 2074 / 62 / 0 | -0.12 |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | 3Y | 751 | +0.003 ±0.002 | 14 | +0.764 ±0.724 | 1 | 752 / 0 / 14 | -0.17 |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | 5Y | 1173 | +0.004 ±0.001 | 29 | +0.434 ±0.402 | 1 | 1174 / 0 / 29 | -0.14 |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | 10Y | 2073 | +0.005 ±0.007 | 62 | +0.263 ±0.258 | 2 | 2075 / 0 / 62 | -0.08 |
| supertrend_ema200_trend@v9 | limit 2t 3b market | 3Y | 765 | -0.005 ±0.007 | 0 | - | 0 | 757 / 8 / 0 | -0.08 |
| supertrend_ema200_trend@v9 | limit 2t 3b market | 5Y | 1202 | -0.006 ±0.005 | 0 | - | 0 | 1182 / 20 / 0 | -0.13 |
| supertrend_ema200_trend@v9 | limit 2t 3b market | 10Y | 2135 | -0.005 ±0.008 | 0 | - | 1 | 2089 / 47 / 0 | -0.14 |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | 3Y | 757 | +0.003 ±0.002 | 8 | +1.376 ±1.108 | 0 | 757 / 0 / 8 | -0.17 |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | 5Y | 1182 | +0.004 ±0.001 | 20 | +0.746 ±0.524 | 0 | 1182 / 0 / 20 | -0.18 |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | 10Y | 2088 | +0.005 ±0.007 | 47 | +0.442 ±0.322 | 1 | 2089 / 0 / 47 | -0.14 |

best for supertrend_ema200_trend@v9: none: no limit entry beats the version's own in every period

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
| supertrend_ema200_trend@v9 | limit 0t 1b market | BTCUSD | H1 | 3Y | 286 | +60.7 | +0.212 ±0.168 | 1.53 | 8.3 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | BTCUSD | H1 | 5Y | 421 | +80.7 | +0.192 ±0.128 | 1.495 | 15.3 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | BTCUSD | H1 | 10Y | 685 | +99.7 | +0.146 ±0.111 | 1.32 | 30.2 | ! |
| supertrend_ema200_trend@v9 | limit 0t 1b market | BTCUSD | H4 | 3Y | 120 | +13.7 | +0.114 ±0.237 | 1.297 | 8.7 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | BTCUSD | H4 | 5Y | 189 | +14.0 | +0.074 ±0.169 | 1.19 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | BTCUSD | H4 | 10Y | 297 | +50.2 | +0.169 ±0.172 | 1.393 | 13.6 | ! |
| supertrend_ema200_trend@v9 | limit 0t 1b market | XAUUSD | H1 | 3Y | 252 | +35.2 | +0.140 ±0.136 | 1.359 | 13.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.4 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | XAUUSD | H1 | 10Y | 817 | +37.3 | +0.046 ±0.071 | 1.111 | 24.6 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | XAUUSD | H4 | 3Y | 107 | +19.9 | +0.186 ±0.219 | 1.492 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | XAUUSD | H4 | 5Y | 181 | +17.7 | +0.098 ±0.146 | 1.264 | 9.7 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b market | XAUUSD | H4 | 10Y | 337 | +38.9 | +0.115 ±0.121 | 1.303 | 9.7 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | BTCUSD | H1 | 3Y | 284 | +59.7 | +0.210 ±0.169 | 1.522 | 9.5 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | BTCUSD | H1 | 5Y | 413 | +80.4 | +0.195 ±0.131 | 1.497 | 14.7 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | BTCUSD | H1 | 10Y | 668 | +102.4 | +0.153 ±0.114 | 1.335 | 28.9 | ! |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | BTCUSD | H4 | 3Y | 117 | +11.8 | +0.101 ±0.240 | 1.261 | 7.9 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | BTCUSD | H4 | 5Y | 182 | +11.4 | +0.063 ±0.172 | 1.16 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | BTCUSD | H4 | 10Y | 286 | +49.5 | +0.173 ±0.177 | 1.4 | 12.6 | ! |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | XAUUSD | H1 | 3Y | 250 | +35.1 | +0.141 ±0.137 | 1.362 | 13.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | XAUUSD | H1 | 5Y | 408 | +30.6 | +0.075 ±0.098 | 1.193 | 20.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | XAUUSD | H1 | 10Y | 804 | +38.5 | +0.048 ±0.072 | 1.116 | 24.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | XAUUSD | H4 | 3Y | 101 | +17.5 | +0.173 ±0.229 | 1.446 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | XAUUSD | H4 | 5Y | 172 | +16.9 | +0.098 ±0.152 | 1.262 | 9.2 |  |
| supertrend_ema200_trend@v9 | limit 0t 1b skip | XAUUSD | H4 | 10Y | 323 | +38.9 | +0.120 ±0.126 | 1.313 | 9.2 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | BTCUSD | H1 | 3Y | 286 | +60.6 | +0.212 ±0.168 | 1.529 | 8.3 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | BTCUSD | H1 | 5Y | 421 | +80.0 | +0.190 ±0.128 | 1.49 | 15.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | BTCUSD | H1 | 10Y | 685 | +98.9 | +0.144 ±0.111 | 1.317 | 30.1 | ! |
| supertrend_ema200_trend@v9 | limit 0t 3b market | BTCUSD | H4 | 3Y | 120 | +13.4 | +0.111 ±0.237 | 1.289 | 8.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | BTCUSD | H4 | 5Y | 189 | +13.2 | +0.070 ±0.168 | 1.179 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | BTCUSD | H4 | 10Y | 297 | +49.5 | +0.167 ±0.171 | 1.387 | 13.5 | ! |
| supertrend_ema200_trend@v9 | limit 0t 3b market | XAUUSD | H1 | 3Y | 252 | +34.9 | +0.138 ±0.136 | 1.356 | 13.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | XAUUSD | H1 | 5Y | 411 | +29.9 | +0.073 ±0.097 | 1.187 | 20.5 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | XAUUSD | H1 | 10Y | 817 | +36.8 | +0.045 ±0.071 | 1.11 | 24.7 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | XAUUSD | H4 | 3Y | 107 | +19.9 | +0.186 ±0.219 | 1.493 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | XAUUSD | H4 | 5Y | 181 | +17.6 | +0.097 ±0.146 | 1.262 | 9.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b market | XAUUSD | H4 | 10Y | 337 | +38.9 | +0.115 ±0.121 | 1.303 | 9.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | BTCUSD | H1 | 3Y | 285 | +59.5 | +0.209 ±0.168 | 1.519 | 9.5 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | BTCUSD | H1 | 5Y | 415 | +79.8 | +0.192 ±0.130 | 1.492 | 15.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | BTCUSD | H1 | 10Y | 670 | +101.8 | +0.152 ±0.114 | 1.333 | 28.9 | ! |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | BTCUSD | H4 | 3Y | 117 | +11.8 | +0.101 ±0.240 | 1.261 | 7.9 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | BTCUSD | H4 | 5Y | 183 | +10.9 | +0.060 ±0.171 | 1.151 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | BTCUSD | H4 | 10Y | 287 | +48.9 | +0.171 ±0.176 | 1.394 | 12.6 | ! |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | XAUUSD | H1 | 3Y | 251 | +34.2 | +0.136 ±0.136 | 1.349 | 13.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | XAUUSD | H1 | 5Y | 409 | +29.7 | +0.073 ±0.098 | 1.186 | 20.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | XAUUSD | H1 | 10Y | 807 | +36.5 | +0.045 ±0.072 | 1.109 | 24.1 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | XAUUSD | H4 | 3Y | 104 | +18.7 | +0.180 ±0.223 | 1.471 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | XAUUSD | H4 | 5Y | 176 | +17.1 | +0.097 ±0.149 | 1.259 | 9.2 |  |
| supertrend_ema200_trend@v9 | limit 0t 3b skip | XAUUSD | H4 | 10Y | 330 | +38.8 | +0.118 ±0.123 | 1.307 | 9.2 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | BTCUSD | H1 | 3Y | 286 | +60.7 | +0.212 ±0.168 | 1.53 | 8.3 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | BTCUSD | H1 | 5Y | 421 | +80.7 | +0.192 ±0.128 | 1.495 | 15.3 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | BTCUSD | H1 | 10Y | 685 | +99.7 | +0.146 ±0.111 | 1.32 | 30.2 | ! |
| supertrend_ema200_trend@v9 | limit 2t 1b market | BTCUSD | H4 | 3Y | 120 | +13.7 | +0.114 ±0.237 | 1.297 | 8.7 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | BTCUSD | H4 | 5Y | 189 | +14.0 | +0.074 ±0.169 | 1.19 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | BTCUSD | H4 | 10Y | 297 | +50.2 | +0.169 ±0.172 | 1.393 | 13.6 | ! |
| supertrend_ema200_trend@v9 | limit 2t 1b market | XAUUSD | H1 | 3Y | 252 | +35.5 | +0.141 ±0.136 | 1.362 | 13.0 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | XAUUSD | H1 | 5Y | 411 | +30.9 | +0.075 ±0.097 | 1.194 | 20.1 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | XAUUSD | H1 | 10Y | 817 | +37.5 | +0.046 ±0.071 | 1.112 | 24.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | XAUUSD | H4 | 3Y | 107 | +19.9 | +0.186 ±0.219 | 1.493 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | XAUUSD | H4 | 5Y | 181 | +17.7 | +0.098 ±0.146 | 1.264 | 9.7 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b market | XAUUSD | H4 | 10Y | 337 | +37.8 | +0.112 ±0.121 | 1.295 | 9.7 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | BTCUSD | H1 | 3Y | 284 | +59.7 | +0.210 ±0.169 | 1.522 | 9.5 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | BTCUSD | H1 | 5Y | 413 | +80.4 | +0.195 ±0.131 | 1.497 | 14.7 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | BTCUSD | H1 | 10Y | 668 | +102.5 | +0.153 ±0.114 | 1.335 | 28.9 | ! |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | BTCUSD | H4 | 3Y | 117 | +11.8 | +0.101 ±0.240 | 1.261 | 7.9 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | BTCUSD | H4 | 5Y | 182 | +11.4 | +0.063 ±0.172 | 1.16 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | BTCUSD | H4 | 10Y | 286 | +49.5 | +0.173 ±0.177 | 1.4 | 12.6 | ! |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | XAUUSD | H1 | 3Y | 250 | +35.5 | +0.142 ±0.137 | 1.366 | 13.0 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | XAUUSD | H1 | 5Y | 408 | +31.2 | +0.076 ±0.098 | 1.197 | 19.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | XAUUSD | H1 | 10Y | 800 | +36.9 | +0.046 ±0.072 | 1.111 | 24.4 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | XAUUSD | H4 | 3Y | 101 | +17.5 | +0.174 ±0.229 | 1.448 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | XAUUSD | H4 | 5Y | 171 | +17.2 | +0.100 ±0.153 | 1.267 | 8.9 |  |
| supertrend_ema200_trend@v9 | limit 2t 1b skip | XAUUSD | H4 | 10Y | 321 | +37.6 | +0.117 ±0.126 | 1.303 | 8.9 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | BTCUSD | H1 | 3Y | 286 | +60.6 | +0.212 ±0.168 | 1.529 | 8.3 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | BTCUSD | H1 | 5Y | 421 | +80.0 | +0.190 ±0.128 | 1.49 | 15.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | BTCUSD | H1 | 10Y | 685 | +99.0 | +0.144 ±0.111 | 1.318 | 30.1 | ! |
| supertrend_ema200_trend@v9 | limit 2t 3b market | BTCUSD | H4 | 3Y | 120 | +13.4 | +0.111 ±0.237 | 1.289 | 8.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | BTCUSD | H4 | 5Y | 189 | +13.2 | +0.070 ±0.168 | 1.179 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | BTCUSD | H4 | 10Y | 297 | +49.5 | +0.167 ±0.171 | 1.387 | 13.5 | ! |
| supertrend_ema200_trend@v9 | limit 2t 3b market | XAUUSD | H1 | 3Y | 252 | +35.2 | +0.140 ±0.136 | 1.359 | 13.0 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | XAUUSD | H1 | 5Y | 411 | +30.4 | +0.074 ±0.097 | 1.191 | 20.3 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | XAUUSD | H1 | 10Y | 817 | +37.4 | +0.046 ±0.071 | 1.111 | 24.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | XAUUSD | H4 | 3Y | 107 | +20.0 | +0.187 ±0.219 | 1.495 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | XAUUSD | H4 | 5Y | 181 | +17.6 | +0.097 ±0.146 | 1.261 | 9.9 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b market | XAUUSD | H4 | 10Y | 337 | +37.6 | +0.112 ±0.121 | 1.293 | 9.9 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | BTCUSD | H1 | 3Y | 285 | +59.5 | +0.209 ±0.168 | 1.519 | 9.5 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | BTCUSD | H1 | 5Y | 415 | +79.8 | +0.192 ±0.130 | 1.492 | 15.1 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | BTCUSD | H1 | 10Y | 670 | +101.9 | +0.152 ±0.114 | 1.333 | 28.9 | ! |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | BTCUSD | H4 | 3Y | 117 | +11.8 | +0.101 ±0.240 | 1.261 | 7.9 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | BTCUSD | H4 | 5Y | 183 | +10.9 | +0.060 ±0.171 | 1.151 | 12.2 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | BTCUSD | H4 | 10Y | 287 | +49.0 | +0.171 ±0.176 | 1.394 | 12.6 | ! |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | XAUUSD | H1 | 3Y | 251 | +34.5 | +0.138 ±0.136 | 1.353 | 13.0 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | XAUUSD | H1 | 5Y | 409 | +30.2 | +0.074 ±0.098 | 1.19 | 19.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | XAUUSD | H1 | 10Y | 804 | +34.3 | +0.043 ±0.072 | 1.103 | 24.4 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | XAUUSD | H4 | 3Y | 104 | +18.8 | +0.181 ±0.223 | 1.473 | 6.8 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | XAUUSD | H4 | 5Y | 175 | +17.4 | +0.099 ±0.150 | 1.265 | 8.9 |  |
| supertrend_ema200_trend@v9 | limit 2t 3b skip | XAUUSD | H4 | 10Y | 328 | +37.5 | +0.114 ±0.124 | 1.297 | 8.9 |  |

Data warnings:
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 1b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 1b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 1b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 1b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 3b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 3b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 3b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 0t 3b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 1b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 1b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 1b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 1b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 3b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 3b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 3b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|limit 2t 3b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
