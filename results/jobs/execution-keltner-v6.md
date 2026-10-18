# JOB execution-keltner-v6 | execution | keltner_breakout@v6 | 2026-10-18 07:51 UTC | 180 runs in 358s
Q: Does keltner_breakout@v6 (on the demo; fails 3x slippage on some tracks) pay less with a limit at the signal price? 5Y and 10Y only: 10 tracks x 9 entries x 3 periods is over the 200-run cap.
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
execution: each variant is the version with every entry a limit at the signal price (`limit <k>t <n>b <then>`: k points better than the market order would pay, waiting n bars, then a market order or no trade); a touch is no fill. Its trades pair with the version's by signal: `saved` = the R a trade saved on the signals both traded, `missed` = the version's R on the signals the variant never traded. Every variant is counted for the evolver's FDR (8 here); a winner becomes a version only by the better-version switch (results/EXECUTION.md).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | 5Y | 1860 | +176.7 | +0.095 ±0.062 | +2.11 | screen ✓ |
| keltner_breakout@v6 | base | 10Y | 3454 | +251.0 | +0.073 ±0.046 | +2.20 | screen ✓ |
| keltner_breakout@v6 | limit 0t 1b market | 5Y | 1861 | +155.4 | +0.084 ±0.062 | +1.86 | screen ✓ |
| keltner_breakout@v6 | limit 0t 1b market | 10Y | 3456 | +203.0 | +0.059 ±0.046 | +1.77 | screen ✓ |
| keltner_breakout@v6 | limit 0t 1b skip | 5Y | 1826 | +153.6 | +0.084 ±0.063 | +1.85 | screen ✓ |
| keltner_breakout@v6 | limit 0t 1b skip | 10Y | 3369 | +181.5 | +0.054 ±0.047 | +1.60 | screen ✓ |
| keltner_breakout@v6 | limit 0t 3b market | 5Y | 1861 | +152.4 | +0.082 ±0.062 | +1.82 | screen ✓ |
| keltner_breakout@v6 | limit 0t 3b market | 10Y | 3450 | +207.3 | +0.060 ±0.046 | +1.81 | screen ✓ |
| keltner_breakout@v6 | limit 0t 3b skip | 5Y | 1836 | +152.3 | +0.083 ±0.063 | +1.83 | screen ✓ |
| keltner_breakout@v6 | limit 0t 3b skip | 10Y | 3394 | +185.5 | +0.055 ±0.047 | +1.63 | screen ✓ |
| keltner_breakout@v6 | limit 2t 1b market | 5Y | 1861 | +158.1 | +0.085 ±0.062 | +1.89 | screen ✓ |
| keltner_breakout@v6 | limit 2t 1b market | 10Y | 3455 | +200.0 | +0.058 ±0.046 | +1.75 | screen ✓ |
| keltner_breakout@v6 | limit 2t 1b skip | 5Y | 1819 | +160.5 | +0.088 ±0.063 | +1.93 | screen ✓ |
| keltner_breakout@v6 | limit 2t 1b skip | 10Y | 3343 | +188.0 | +0.056 ±0.047 | +1.66 | screen ✓ |
| keltner_breakout@v6 | limit 2t 3b market | 5Y | 1861 | +157.3 | +0.085 ±0.062 | +1.89 | screen ✓ |
| keltner_breakout@v6 | limit 2t 3b market | 10Y | 3449 | +205.3 | +0.060 ±0.046 | +1.80 | screen ✓ |
| keltner_breakout@v6 | limit 2t 3b skip | 5Y | 1833 | +158.4 | +0.086 ±0.063 | +1.90 | screen ✓ |
| keltner_breakout@v6 | limit 2t 3b skip | 10Y | 3384 | +183.7 | +0.054 ±0.047 | +1.62 | screen ✓ |

## Execution: each limit entry against the version's own (tracks pooled)
| strategy | variant | period | paired | saved R/tr ±90% | missed | missed mean R ±90% | extra | limits filled / to market / missed | score vs base |
|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | limit 0t 1b market | 5Y | 1859 | -0.010 ±0.008 | 1 | -0.164 | 2 | 1800 / 61 / 0 | -0.25 |
| keltner_breakout@v6 | limit 0t 1b market | 10Y | 3452 | -0.013 ±0.006 | 2 | -0.276 ±0.184 | 4 | 3298 / 158 / 0 | -0.43 |
| keltner_breakout@v6 | limit 0t 1b skip | 5Y | 1799 | +0.012 ±0.003 | 61 | +0.612 ±0.321 | 27 | 1826 / 0 / 62 | -0.26 |
| keltner_breakout@v6 | limit 0t 1b skip | 10Y | 3296 | +0.013 ±0.003 | 158 | +0.479 ±0.172 | 73 | 3369 / 0 / 162 | -0.60 |
| keltner_breakout@v6 | limit 0t 3b market | 5Y | 1859 | -0.011 ±0.009 | 1 | -0.164 | 2 | 1817 / 44 / 0 | -0.29 |
| keltner_breakout@v6 | limit 0t 3b market | 10Y | 3446 | -0.013 ±0.007 | 8 | -0.738 ±0.241 | 4 | 3334 / 116 / 0 | -0.39 |
| keltner_breakout@v6 | limit 0t 3b skip | 5Y | 1816 | +0.012 ±0.003 | 44 | +1.016 ±0.384 | 20 | 1836 / 0 / 44 | -0.28 |
| keltner_breakout@v6 | limit 0t 3b skip | 10Y | 3335 | +0.014 ±0.003 | 119 | +0.725 ±0.200 | 59 | 3394 / 0 / 118 | -0.57 |
| keltner_breakout@v6 | limit 2t 1b market | 5Y | 1859 | -0.008 ±0.009 | 1 | -0.164 | 2 | 1785 / 76 / 0 | -0.22 |
| keltner_breakout@v6 | limit 2t 1b market | 10Y | 3452 | -0.014 ±0.007 | 2 | -0.276 ±0.184 | 3 | 3252 / 203 / 0 | -0.45 |
| keltner_breakout@v6 | limit 2t 1b skip | 5Y | 1784 | +0.018 ±0.003 | 76 | +0.534 ±0.281 | 35 | 1819 / 0 / 77 | -0.18 |
| keltner_breakout@v6 | limit 2t 1b skip | 10Y | 3251 | +0.020 ±0.003 | 203 | +0.477 ±0.158 | 92 | 3343 / 0 / 211 | -0.54 |
| keltner_breakout@v6 | limit 2t 3b market | 5Y | 1858 | -0.008 ±0.010 | 2 | +0.210 ±0.615 | 3 | 1811 / 51 / 0 | -0.22 |
| keltner_breakout@v6 | limit 2t 3b market | 10Y | 3445 | -0.013 ±0.008 | 9 | -0.591 ±0.322 | 4 | 3309 / 141 / 0 | -0.40 |
| keltner_breakout@v6 | limit 2t 3b skip | 5Y | 1809 | +0.018 ±0.004 | 51 | +0.955 ±0.350 | 24 | 1833 / 0 / 51 | -0.21 |
| keltner_breakout@v6 | limit 2t 3b skip | 10Y | 3310 | +0.021 ±0.003 | 144 | +0.804 ±0.190 | 74 | 3384 / 0 / 143 | -0.58 |

best for keltner_breakout@v6: none: no limit entry beats the version's own in every period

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
| keltner_breakout@v6 | limit 0t 1b market | BTCUSD | H1 | 5Y | 271 | +55.3 | +0.204 ±0.193 | 1.408 | 13.7 |  |
| keltner_breakout@v6 | limit 0t 1b market | BTCUSD | H1 | 10Y | 447 | +103.6 | +0.232 ±0.170 | 1.436 | 14.5 | ! |
| keltner_breakout@v6 | limit 0t 1b market | BTCUSD | H4 | 5Y | 81 | +40.2 | +0.496 ±0.430 | 1.926 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 0t 1b market | BTCUSD | H4 | 10Y | 158 | +63.2 | +0.400 ±0.299 | 1.718 | 9.1 | ! |
| keltner_breakout@v6 | limit 0t 1b market | XAUUSD | H1 | 5Y | 311 | +0.7 | +0.002 ±0.137 | 1.004 | 42.7 |  |
| keltner_breakout@v6 | limit 0t 1b market | XAUUSD | H1 | 10Y | 568 | +14.9 | +0.026 ±0.109 | 1.048 | 45.0 |  |
| keltner_breakout@v6 | limit 0t 1b market | XAUUSD | H4 | 5Y | 111 | +6.1 | +0.055 ±0.195 | 1.132 | 12.7 |  |
| keltner_breakout@v6 | limit 0t 1b market | XAUUSD | H4 | 10Y | 196 | +14.2 | +0.072 ±0.158 | 1.162 | 14.0 |  |
| keltner_breakout@v6 | limit 0t 1b market | NAS100 | H1 | 5Y | 299 | +60.4 | +0.202 ±0.166 | 1.403 | 22.6 |  |
| keltner_breakout@v6 | limit 0t 1b market | NAS100 | H1 | 10Y | 602 | +33.2 | +0.055 ±0.104 | 1.105 | 38.7 |  |
| keltner_breakout@v6 | limit 0t 1b market | NAS100 | H4 | 5Y | 104 | +5.8 | +0.055 ±0.186 | 1.132 | 9.8 |  |
| keltner_breakout@v6 | limit 0t 1b market | NAS100 | H4 | 10Y | 199 | -7.2 | -0.036 ±0.131 | 0.923 | 14.8 |  |
| keltner_breakout@v6 | limit 0t 1b market | XTIUSD | H1 | 5Y | 283 | -49.1 | -0.174 ±0.119 | 0.691 | 55.5 |  |
| keltner_breakout@v6 | limit 0t 1b market | XTIUSD | H1 | 10Y | 487 | -76.0 | -0.156 ±0.094 | 0.726 | 90.4 | ! |
| keltner_breakout@v6 | limit 0t 1b market | XTIUSD | H4 | 5Y | 66 | -1.8 | -0.027 ±0.321 | 0.948 | 14.5 | n<100 |
| keltner_breakout@v6 | limit 0t 1b market | XTIUSD | H4 | 10Y | 135 | -9.2 | -0.069 ±0.187 | 0.863 | 25.6 | ! |
| keltner_breakout@v6 | limit 0t 1b market | GER40 | H1 | 5Y | 250 | +32.9 | +0.131 ±0.183 | 1.249 | 16.1 |  |
| keltner_breakout@v6 | limit 0t 1b market | GER40 | H1 | 10Y | 507 | +48.7 | +0.096 ±0.125 | 1.174 | 27.6 |  |
| keltner_breakout@v6 | limit 0t 1b market | GER40 | H4 | 5Y | 85 | +4.9 | +0.058 ±0.238 | 1.114 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 0t 1b market | GER40 | H4 | 10Y | 157 | +17.8 | +0.113 ±0.171 | 1.243 | 17.8 |  |
| keltner_breakout@v6 | limit 0t 1b skip | BTCUSD | H1 | 5Y | 267 | +49.8 | +0.187 ±0.196 | 1.361 | 14.8 |  |
| keltner_breakout@v6 | limit 0t 1b skip | BTCUSD | H1 | 10Y | 439 | +95.4 | +0.217 ±0.173 | 1.397 | 14.8 | ! |
| keltner_breakout@v6 | limit 0t 1b skip | BTCUSD | H4 | 5Y | 80 | +39.9 | +0.498 ±0.435 | 1.918 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 0t 1b skip | BTCUSD | H4 | 10Y | 157 | +62.1 | +0.396 ±0.302 | 1.7 | 9.1 | ! |
| keltner_breakout@v6 | limit 0t 1b skip | XAUUSD | H1 | 5Y | 305 | +1.3 | +0.004 ±0.139 | 1.008 | 40.9 |  |
| keltner_breakout@v6 | limit 0t 1b skip | XAUUSD | H1 | 10Y | 557 | +11.9 | +0.021 ±0.111 | 1.038 | 45.6 |  |
| keltner_breakout@v6 | limit 0t 1b skip | XAUUSD | H4 | 5Y | 108 | +5.4 | +0.050 ±0.200 | 1.119 | 11.7 |  |
| keltner_breakout@v6 | limit 0t 1b skip | XAUUSD | H4 | 10Y | 193 | +12.4 | +0.064 ±0.161 | 1.141 | 13.0 |  |
| keltner_breakout@v6 | limit 0t 1b skip | NAS100 | H1 | 5Y | 296 | +58.9 | +0.199 ±0.168 | 1.391 | 22.2 |  |
| keltner_breakout@v6 | limit 0t 1b skip | NAS100 | H1 | 10Y | 583 | +31.2 | +0.054 ±0.108 | 1.1 | 41.5 |  |
| keltner_breakout@v6 | limit 0t 1b skip | NAS100 | H4 | 5Y | 100 | +6.6 | +0.066 ±0.189 | 1.16 | 9.8 |  |
| keltner_breakout@v6 | limit 0t 1b skip | NAS100 | H4 | 10Y | 189 | -9.4 | -0.050 ±0.135 | 0.896 | 17.8 |  |
| keltner_breakout@v6 | limit 0t 1b skip | XTIUSD | H1 | 5Y | 280 | -48.0 | -0.171 ±0.120 | 0.696 | 54.8 |  |
| keltner_breakout@v6 | limit 0t 1b skip | XTIUSD | H1 | 10Y | 472 | -76.8 | -0.163 ±0.097 | 0.72 | 91.0 | ! |
| keltner_breakout@v6 | limit 0t 1b skip | XTIUSD | H4 | 5Y | 64 | -1.5 | -0.023 ±0.329 | 0.957 | 14.2 | n<100 |
| keltner_breakout@v6 | limit 0t 1b skip | XTIUSD | H4 | 10Y | 129 | -12.5 | -0.097 ±0.195 | 0.814 | 28.0 | ! |
| keltner_breakout@v6 | limit 0t 1b skip | GER40 | H1 | 5Y | 242 | +34.9 | +0.144 ±0.188 | 1.272 | 16.1 |  |
| keltner_breakout@v6 | limit 0t 1b skip | GER40 | H1 | 10Y | 494 | +48.1 | +0.097 ±0.128 | 1.173 | 28.7 |  |
| keltner_breakout@v6 | limit 0t 1b skip | GER40 | H4 | 5Y | 84 | +6.2 | +0.074 ±0.243 | 1.145 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 0t 1b skip | GER40 | H4 | 10Y | 156 | +19.0 | +0.122 ±0.173 | 1.261 | 17.3 |  |
| keltner_breakout@v6 | limit 0t 3b market | BTCUSD | H1 | 5Y | 271 | +55.9 | +0.206 ±0.193 | 1.414 | 13.7 |  |
| keltner_breakout@v6 | limit 0t 3b market | BTCUSD | H1 | 10Y | 447 | +103.0 | +0.230 ±0.170 | 1.435 | 14.2 | ! |
| keltner_breakout@v6 | limit 0t 3b market | BTCUSD | H4 | 5Y | 81 | +40.3 | +0.497 ±0.430 | 1.927 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 0t 3b market | BTCUSD | H4 | 10Y | 158 | +63.3 | +0.400 ±0.299 | 1.718 | 9.1 | ! |
| keltner_breakout@v6 | limit 0t 3b market | XAUUSD | H1 | 5Y | 311 | -0.1 | -0.000 ±0.137 | 0.999 | 43.7 |  |
| keltner_breakout@v6 | limit 0t 3b market | XAUUSD | H1 | 10Y | 566 | +19.7 | +0.035 ±0.110 | 1.064 | 46.8 |  |
| keltner_breakout@v6 | limit 0t 3b market | XAUUSD | H4 | 5Y | 111 | +5.1 | +0.046 ±0.195 | 1.109 | 12.7 |  |
| keltner_breakout@v6 | limit 0t 3b market | XAUUSD | H4 | 10Y | 196 | +13.5 | +0.069 ±0.158 | 1.152 | 14.0 |  |
| keltner_breakout@v6 | limit 0t 3b market | NAS100 | H1 | 5Y | 299 | +59.1 | +0.198 ±0.166 | 1.394 | 22.6 |  |
| keltner_breakout@v6 | limit 0t 3b market | NAS100 | H1 | 10Y | 600 | +31.2 | +0.052 ±0.105 | 1.1 | 39.6 |  |
| keltner_breakout@v6 | limit 0t 3b market | NAS100 | H4 | 5Y | 104 | +5.5 | +0.053 ±0.185 | 1.126 | 9.8 |  |
| keltner_breakout@v6 | limit 0t 3b market | NAS100 | H4 | 10Y | 199 | -8.2 | -0.041 ±0.131 | 0.914 | 15.5 |  |
| keltner_breakout@v6 | limit 0t 3b market | XTIUSD | H1 | 5Y | 283 | -49.4 | -0.174 ±0.119 | 0.69 | 55.4 |  |
| keltner_breakout@v6 | limit 0t 3b market | XTIUSD | H1 | 10Y | 485 | -72.8 | -0.150 ±0.095 | 0.735 | 90.6 | ! |
| keltner_breakout@v6 | limit 0t 3b market | XTIUSD | H4 | 5Y | 66 | -1.6 | -0.025 ±0.321 | 0.953 | 14.3 | n<100 |
| keltner_breakout@v6 | limit 0t 3b market | XTIUSD | H4 | 10Y | 135 | -8.6 | -0.064 ±0.188 | 0.872 | 25.5 | ! |
| keltner_breakout@v6 | limit 0t 3b market | GER40 | H1 | 5Y | 250 | +32.8 | +0.131 ±0.183 | 1.248 | 15.7 |  |
| keltner_breakout@v6 | limit 0t 3b market | GER40 | H1 | 10Y | 507 | +48.5 | +0.096 ±0.125 | 1.173 | 27.2 |  |
| keltner_breakout@v6 | limit 0t 3b market | GER40 | H4 | 5Y | 85 | +5.0 | +0.058 ±0.237 | 1.115 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 0t 3b market | GER40 | H4 | 10Y | 157 | +17.8 | +0.113 ±0.171 | 1.243 | 17.6 |  |
| keltner_breakout@v6 | limit 0t 3b skip | BTCUSD | H1 | 5Y | 267 | +52.1 | +0.195 ±0.196 | 1.383 | 14.8 |  |
| keltner_breakout@v6 | limit 0t 3b skip | BTCUSD | H1 | 10Y | 439 | +97.5 | +0.222 ±0.173 | 1.409 | 14.8 | ! |
| keltner_breakout@v6 | limit 0t 3b skip | BTCUSD | H4 | 5Y | 80 | +39.9 | +0.498 ±0.435 | 1.918 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 0t 3b skip | BTCUSD | H4 | 10Y | 157 | +62.1 | +0.396 ±0.302 | 1.7 | 9.1 | ! |
| keltner_breakout@v6 | limit 0t 3b skip | XAUUSD | H1 | 5Y | 307 | -0.8 | -0.003 ±0.139 | 0.995 | 43.0 |  |
| keltner_breakout@v6 | limit 0t 3b skip | XAUUSD | H1 | 10Y | 560 | +16.6 | +0.030 ±0.111 | 1.053 | 47.8 |  |
| keltner_breakout@v6 | limit 0t 3b skip | XAUUSD | H4 | 5Y | 109 | +5.4 | +0.050 ±0.198 | 1.118 | 12.7 |  |
| keltner_breakout@v6 | limit 0t 3b skip | XAUUSD | H4 | 10Y | 194 | +13.8 | +0.071 ±0.160 | 1.158 | 14.0 |  |
| keltner_breakout@v6 | limit 0t 3b skip | NAS100 | H1 | 5Y | 296 | +59.5 | +0.201 ±0.168 | 1.395 | 22.2 |  |
| keltner_breakout@v6 | limit 0t 3b skip | NAS100 | H1 | 10Y | 586 | +29.2 | +0.050 ±0.107 | 1.093 | 43.2 |  |
| keltner_breakout@v6 | limit 0t 3b skip | NAS100 | H4 | 5Y | 104 | +5.2 | +0.050 ±0.184 | 1.118 | 9.8 |  |
| keltner_breakout@v6 | limit 0t 3b skip | NAS100 | H4 | 10Y | 195 | -12.9 | -0.066 ±0.132 | 0.865 | 19.9 |  |
| keltner_breakout@v6 | limit 0t 3b skip | XTIUSD | H1 | 5Y | 281 | -49.0 | -0.174 ±0.120 | 0.691 | 54.8 |  |
| keltner_breakout@v6 | limit 0t 3b skip | XTIUSD | H1 | 10Y | 478 | -78.5 | -0.164 ±0.096 | 0.718 | 93.8 | ! |
| keltner_breakout@v6 | limit 0t 3b skip | XTIUSD | H4 | 5Y | 64 | -1.5 | -0.023 ±0.329 | 0.957 | 14.2 | n<100 |
| keltner_breakout@v6 | limit 0t 3b skip | XTIUSD | H4 | 10Y | 131 | -10.7 | -0.081 ±0.193 | 0.842 | 27.1 | ! |
| keltner_breakout@v6 | limit 0t 3b skip | GER40 | H1 | 5Y | 244 | +35.3 | +0.145 ±0.187 | 1.274 | 14.6 |  |
| keltner_breakout@v6 | limit 0t 3b skip | GER40 | H1 | 10Y | 498 | +49.3 | +0.099 ±0.127 | 1.177 | 27.7 |  |
| keltner_breakout@v6 | limit 0t 3b skip | GER40 | H4 | 5Y | 84 | +6.2 | +0.074 ±0.243 | 1.145 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 0t 3b skip | GER40 | H4 | 10Y | 156 | +19.0 | +0.122 ±0.173 | 1.261 | 17.3 |  |
| keltner_breakout@v6 | limit 2t 1b market | BTCUSD | H1 | 5Y | 271 | +55.3 | +0.204 ±0.193 | 1.408 | 13.7 |  |
| keltner_breakout@v6 | limit 2t 1b market | BTCUSD | H1 | 10Y | 447 | +103.6 | +0.232 ±0.170 | 1.436 | 14.5 | ! |
| keltner_breakout@v6 | limit 2t 1b market | BTCUSD | H4 | 5Y | 81 | +40.2 | +0.496 ±0.430 | 1.926 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 2t 1b market | BTCUSD | H4 | 10Y | 158 | +63.3 | +0.400 ±0.299 | 1.719 | 9.1 | ! |
| keltner_breakout@v6 | limit 2t 1b market | XAUUSD | H1 | 5Y | 311 | +1.3 | +0.004 ±0.137 | 1.008 | 42.3 |  |
| keltner_breakout@v6 | limit 2t 1b market | XAUUSD | H1 | 10Y | 567 | +14.5 | +0.025 ±0.109 | 1.046 | 44.5 |  |
| keltner_breakout@v6 | limit 2t 1b market | XAUUSD | H4 | 5Y | 111 | +6.2 | +0.056 ±0.195 | 1.135 | 12.7 |  |
| keltner_breakout@v6 | limit 2t 1b market | XAUUSD | H4 | 10Y | 196 | +13.5 | +0.069 ±0.158 | 1.154 | 14.0 |  |
| keltner_breakout@v6 | limit 2t 1b market | NAS100 | H1 | 5Y | 299 | +59.9 | +0.200 ±0.166 | 1.399 | 22.5 |  |
| keltner_breakout@v6 | limit 2t 1b market | NAS100 | H1 | 10Y | 602 | +32.3 | +0.054 ±0.104 | 1.103 | 36.3 |  |
| keltner_breakout@v6 | limit 2t 1b market | NAS100 | H4 | 5Y | 104 | +5.5 | +0.053 ±0.186 | 1.124 | 9.8 |  |
| keltner_breakout@v6 | limit 2t 1b market | NAS100 | H4 | 10Y | 199 | -7.2 | -0.036 ±0.132 | 0.924 | 14.5 |  |
| keltner_breakout@v6 | limit 2t 1b market | XTIUSD | H1 | 5Y | 283 | -48.0 | -0.170 ±0.120 | 0.695 | 55.2 |  |
| keltner_breakout@v6 | limit 2t 1b market | XTIUSD | H1 | 10Y | 487 | -76.5 | -0.157 ±0.095 | 0.723 | 88.6 | ! |
| keltner_breakout@v6 | limit 2t 1b market | XTIUSD | H4 | 5Y | 66 | -1.2 | -0.018 ±0.324 | 0.967 | 14.1 | n<100 |
| keltner_breakout@v6 | limit 2t 1b market | XTIUSD | H4 | 10Y | 135 | -10.2 | -0.076 ±0.187 | 0.849 | 26.0 | ! |
| keltner_breakout@v6 | limit 2t 1b market | GER40 | H1 | 5Y | 250 | +33.7 | +0.135 ±0.183 | 1.256 | 15.9 |  |
| keltner_breakout@v6 | limit 2t 1b market | GER40 | H1 | 10Y | 507 | +48.7 | +0.096 ±0.125 | 1.174 | 27.3 |  |
| keltner_breakout@v6 | limit 2t 1b market | GER40 | H4 | 5Y | 85 | +5.1 | +0.060 ±0.238 | 1.118 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 2t 1b market | GER40 | H4 | 10Y | 157 | +18.1 | +0.115 ±0.171 | 1.247 | 17.7 |  |
| keltner_breakout@v6 | limit 2t 1b skip | BTCUSD | H1 | 5Y | 267 | +49.8 | +0.187 ±0.196 | 1.361 | 14.8 |  |
| keltner_breakout@v6 | limit 2t 1b skip | BTCUSD | H1 | 10Y | 439 | +95.5 | +0.218 ±0.173 | 1.397 | 14.8 | ! |
| keltner_breakout@v6 | limit 2t 1b skip | BTCUSD | H4 | 5Y | 80 | +39.9 | +0.498 ±0.435 | 1.918 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 2t 1b skip | BTCUSD | H4 | 10Y | 156 | +62.3 | +0.400 ±0.304 | 1.704 | 9.1 | ! |
| keltner_breakout@v6 | limit 2t 1b skip | XAUUSD | H1 | 5Y | 305 | +1.9 | +0.006 ±0.140 | 1.012 | 40.4 |  |
| keltner_breakout@v6 | limit 2t 1b skip | XAUUSD | H1 | 10Y | 553 | +12.3 | +0.022 ±0.112 | 1.04 | 45.2 |  |
| keltner_breakout@v6 | limit 2t 1b skip | XAUUSD | H4 | 5Y | 108 | +5.6 | +0.051 ±0.200 | 1.122 | 11.7 |  |
| keltner_breakout@v6 | limit 2t 1b skip | XAUUSD | H4 | 10Y | 192 | +11.7 | +0.061 ±0.162 | 1.133 | 13.0 |  |
| keltner_breakout@v6 | limit 2t 1b skip | NAS100 | H1 | 5Y | 295 | +58.7 | +0.199 ±0.169 | 1.389 | 22.3 |  |
| keltner_breakout@v6 | limit 2t 1b skip | NAS100 | H1 | 10Y | 578 | +31.8 | +0.055 ±0.109 | 1.103 | 36.1 |  |
| keltner_breakout@v6 | limit 2t 1b skip | NAS100 | H4 | 5Y | 100 | +6.7 | +0.067 ±0.190 | 1.16 | 9.8 |  |
| keltner_breakout@v6 | limit 2t 1b skip | NAS100 | H4 | 10Y | 188 | -7.6 | -0.040 ±0.136 | 0.916 | 16.1 |  |
| keltner_breakout@v6 | limit 2t 1b skip | XTIUSD | H1 | 5Y | 276 | -43.0 | -0.156 ±0.123 | 0.72 | 51.7 |  |
| keltner_breakout@v6 | limit 2t 1b skip | XTIUSD | H1 | 10Y | 462 | -71.7 | -0.155 ±0.099 | 0.732 | 83.3 | ! |
| keltner_breakout@v6 | limit 2t 1b skip | XTIUSD | H4 | 5Y | 62 | -1.2 | -0.020 ±0.342 | 0.963 | 13.2 | n<100 |
| keltner_breakout@v6 | limit 2t 1b skip | XTIUSD | H4 | 10Y | 126 | -13.2 | -0.105 ±0.200 | 0.803 | 28.0 | ! |
| keltner_breakout@v6 | limit 2t 1b skip | GER40 | H1 | 5Y | 242 | +35.8 | +0.148 ±0.189 | 1.279 | 15.9 |  |
| keltner_breakout@v6 | limit 2t 1b skip | GER40 | H1 | 10Y | 493 | +47.4 | +0.096 ±0.129 | 1.17 | 28.4 |  |
| keltner_breakout@v6 | limit 2t 1b skip | GER40 | H4 | 5Y | 84 | +6.4 | +0.076 ±0.243 | 1.148 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 2t 1b skip | GER40 | H4 | 10Y | 156 | +19.4 | +0.124 ±0.173 | 1.266 | 17.2 |  |
| keltner_breakout@v6 | limit 2t 3b market | BTCUSD | H1 | 5Y | 271 | +55.9 | +0.206 ±0.193 | 1.414 | 13.7 |  |
| keltner_breakout@v6 | limit 2t 3b market | BTCUSD | H1 | 10Y | 447 | +103.0 | +0.230 ±0.170 | 1.436 | 14.2 | ! |
| keltner_breakout@v6 | limit 2t 3b market | BTCUSD | H4 | 5Y | 81 | +40.3 | +0.497 ±0.430 | 1.927 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 2t 3b market | BTCUSD | H4 | 10Y | 158 | +63.3 | +0.400 ±0.299 | 1.719 | 9.1 | ! |
| keltner_breakout@v6 | limit 2t 3b market | XAUUSD | H1 | 5Y | 311 | +0.5 | +0.002 ±0.137 | 1.003 | 43.3 |  |
| keltner_breakout@v6 | limit 2t 3b market | XAUUSD | H1 | 10Y | 565 | +18.6 | +0.033 ±0.110 | 1.06 | 46.3 |  |
| keltner_breakout@v6 | limit 2t 3b market | XAUUSD | H4 | 5Y | 111 | +5.2 | +0.047 ±0.196 | 1.111 | 12.7 |  |
| keltner_breakout@v6 | limit 2t 3b market | XAUUSD | H4 | 10Y | 196 | +13.8 | +0.070 ±0.159 | 1.156 | 14.0 |  |
| keltner_breakout@v6 | limit 2t 3b market | NAS100 | H1 | 5Y | 299 | +58.8 | +0.197 ±0.166 | 1.391 | 22.6 |  |
| keltner_breakout@v6 | limit 2t 3b market | NAS100 | H1 | 10Y | 600 | +29.5 | +0.049 ±0.105 | 1.094 | 37.8 |  |
| keltner_breakout@v6 | limit 2t 3b market | NAS100 | H4 | 5Y | 104 | +5.3 | +0.051 ±0.185 | 1.119 | 9.8 |  |
| keltner_breakout@v6 | limit 2t 3b market | NAS100 | H4 | 10Y | 199 | -8.1 | -0.041 ±0.131 | 0.914 | 15.2 |  |
| keltner_breakout@v6 | limit 2t 3b market | XTIUSD | H1 | 5Y | 283 | -46.6 | -0.165 ±0.121 | 0.705 | 53.5 |  |
| keltner_breakout@v6 | limit 2t 3b market | XTIUSD | H1 | 10Y | 485 | -74.8 | -0.154 ±0.094 | 0.726 | 87.3 | ! |
| keltner_breakout@v6 | limit 2t 3b market | XTIUSD | H4 | 5Y | 66 | -0.8 | -0.011 ±0.324 | 0.978 | 13.7 | n<100 |
| keltner_breakout@v6 | limit 2t 3b market | XTIUSD | H4 | 10Y | 135 | -7.5 | -0.055 ±0.190 | 0.889 | 24.4 | ! |
| keltner_breakout@v6 | limit 2t 3b market | GER40 | H1 | 5Y | 250 | +33.7 | +0.135 ±0.183 | 1.255 | 15.5 |  |
| keltner_breakout@v6 | limit 2t 3b market | GER40 | H1 | 10Y | 507 | +49.3 | +0.097 ±0.125 | 1.176 | 26.9 |  |
| keltner_breakout@v6 | limit 2t 3b market | GER40 | H4 | 5Y | 85 | +5.1 | +0.060 ±0.237 | 1.118 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 2t 3b market | GER40 | H4 | 10Y | 157 | +18.1 | +0.115 ±0.171 | 1.248 | 17.5 |  |
| keltner_breakout@v6 | limit 2t 3b skip | BTCUSD | H1 | 5Y | 267 | +52.1 | +0.195 ±0.196 | 1.383 | 14.8 |  |
| keltner_breakout@v6 | limit 2t 3b skip | BTCUSD | H1 | 10Y | 439 | +97.6 | +0.222 ±0.173 | 1.409 | 14.8 | ! |
| keltner_breakout@v6 | limit 2t 3b skip | BTCUSD | H4 | 5Y | 80 | +39.9 | +0.498 ±0.435 | 1.918 | 9.1 | n<100 |
| keltner_breakout@v6 | limit 2t 3b skip | BTCUSD | H4 | 10Y | 157 | +62.2 | +0.396 ±0.302 | 1.7 | 9.1 | ! |
| keltner_breakout@v6 | limit 2t 3b skip | XAUUSD | H1 | 5Y | 307 | -0.2 | -0.001 ±0.139 | 0.999 | 42.5 |  |
| keltner_breakout@v6 | limit 2t 3b skip | XAUUSD | H1 | 10Y | 558 | +15.5 | +0.028 ±0.111 | 1.05 | 47.3 |  |
| keltner_breakout@v6 | limit 2t 3b skip | XAUUSD | H4 | 5Y | 109 | +5.5 | +0.051 ±0.198 | 1.121 | 12.7 |  |
| keltner_breakout@v6 | limit 2t 3b skip | XAUUSD | H4 | 10Y | 194 | +14.1 | +0.073 ±0.160 | 1.161 | 14.0 |  |
| keltner_breakout@v6 | limit 2t 3b skip | NAS100 | H1 | 5Y | 295 | +59.5 | +0.202 ±0.169 | 1.395 | 22.1 |  |
| keltner_breakout@v6 | limit 2t 3b skip | NAS100 | H1 | 10Y | 584 | +26.4 | +0.045 ±0.108 | 1.084 | 42.2 |  |
| keltner_breakout@v6 | limit 2t 3b skip | NAS100 | H4 | 5Y | 104 | +4.4 | +0.042 ±0.186 | 1.099 | 9.8 |  |
| keltner_breakout@v6 | limit 2t 3b skip | NAS100 | H4 | 10Y | 195 | -13.4 | -0.069 ±0.133 | 0.861 | 19.6 |  |
| keltner_breakout@v6 | limit 2t 3b skip | XTIUSD | H1 | 5Y | 279 | -44.7 | -0.160 ±0.123 | 0.714 | 51.3 |  |
| keltner_breakout@v6 | limit 2t 3b skip | XTIUSD | H1 | 10Y | 472 | -76.6 | -0.162 ±0.098 | 0.721 | 86.9 | ! |
| keltner_breakout@v6 | limit 2t 3b skip | XTIUSD | H4 | 5Y | 64 | -0.7 | -0.010 ±0.333 | 0.981 | 13.8 | n<100 |
| keltner_breakout@v6 | limit 2t 3b skip | XTIUSD | H4 | 10Y | 131 | -10.5 | -0.080 ±0.195 | 0.847 | 26.4 | ! |
| keltner_breakout@v6 | limit 2t 3b skip | GER40 | H1 | 5Y | 244 | +36.2 | +0.148 ±0.187 | 1.281 | 14.5 |  |
| keltner_breakout@v6 | limit 2t 3b skip | GER40 | H1 | 10Y | 498 | +49.1 | +0.099 ±0.128 | 1.175 | 27.5 |  |
| keltner_breakout@v6 | limit 2t 3b skip | GER40 | H4 | 5Y | 84 | +6.4 | +0.076 ±0.243 | 1.148 | 9.9 | n<100 |
| keltner_breakout@v6 | limit 2t 3b skip | GER40 | H4 | 10Y | 156 | +19.4 | +0.124 ±0.173 | 1.266 | 17.2 |  |

Data warnings:
- keltner_breakout@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 1b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 1b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 1b market|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 1b market|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 1b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 1b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 1b skip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 1b skip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 3b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 3b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 3b market|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 3b market|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 3b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 3b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 0t 3b skip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 0t 3b skip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 1b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 1b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 1b market|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 1b market|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 1b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 1b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 1b skip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 1b skip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 3b market|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 3b market|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 3b market|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 3b market|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 3b skip|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 3b skip|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|limit 2t 3b skip|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|limit 2t 3b skip|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
