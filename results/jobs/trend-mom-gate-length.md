# JOB trend-mom-gate-length | filter | keltner_breakout@v6, supertrend_ema200_trend@v9 | 2026-10-17 01:42 UTC | 196 runs in 1550s
Q: Do the 3-, 6- and 12-month returns cut the same weak trades from keltner_breakout v6 and supertrend v9?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | 5Y | 1860 | +176.7 | +0.095 ±0.062 | +2.11 | screen ✓ |
| keltner_breakout@v6 | base | 10Y | 3454 | +251.0 | +0.073 ±0.046 | +2.20 | screen ✓ |
| keltner_breakout@v6 | +d1_mom3_with | 5Y | 1210 | +137.0 | +0.113 ±0.080 | +2.09 | screen ✓ |
| keltner_breakout@v6 | +d1_mom3_with | 10Y | 2314 | +203.2 | +0.088 ±0.057 | +2.23 | screen ✓ |
| keltner_breakout@v6 | -d1_mom3_with | 5Y | 645 | +40.2 | +0.062 ±0.098 | +0.86 | screen ✓ |
| keltner_breakout@v6 | -d1_mom3_with | 10Y | 1110 | +58.6 | +0.053 ±0.078 | +0.94 | screen ✓ |
| keltner_breakout@v6 | +d1_mom6_with | 5Y | 1203 | +166.7 | +0.139 ±0.081 | +2.48 | screen ✓ |
| keltner_breakout@v6 | +d1_mom6_with | 10Y | 2284 | +238.7 | +0.105 ±0.057 | +2.56 | screen ✓ |
| keltner_breakout@v6 | -d1_mom6_with | 5Y | 589 | +15.3 | +0.026 ±0.099 | +0.36 |  |
| keltner_breakout@v6 | -d1_mom6_with | 10Y | 993 | +13.4 | +0.013 ±0.081 | +0.24 |  |
| keltner_breakout@v6 | +d1_mom12_with | 5Y | 1212 | +181.7 | +0.150 ±0.082 | +2.68 | screen ✓ |
| keltner_breakout@v6 | +d1_mom12_with | 10Y | 2205 | +268.7 | +0.122 ±0.059 | +2.98 | screen ✓ |
| keltner_breakout@v6 | -d1_mom12_with | 5Y | 474 | -3.6 | -0.008 ±0.107 | -0.09 |  |
| keltner_breakout@v6 | -d1_mom12_with | 10Y | 884 | -27.1 | -0.031 ±0.082 | -0.51 |  |
| supertrend_ema200_trend@v9 | base | 5Y | 1202 | +148.0 | +0.123 ±0.066 | +3.00 | screen ✓ |
| supertrend_ema200_trend@v9 | base | 10Y | 2135 | +234.9 | +0.110 ±0.055 | +3.15 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom3_with | 5Y | 746 | +57.1 | +0.077 ±0.077 | +1.57 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom3_with | 10Y | 1325 | +179.5 | +0.135 ±0.070 | +2.97 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom3_with | 5Y | 448 | +97.4 | +0.217 ±0.123 | +2.86 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom3_with | 10Y | 781 | +67.1 | +0.086 ±0.090 | +1.56 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom6_with | 5Y | 687 | +95.2 | +0.139 ±0.091 | +2.42 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom6_with | 10Y | 1180 | +209.7 | +0.178 ±0.078 | +3.48 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom6_with | 5Y | 489 | +56.8 | +0.116 ±0.099 | +1.91 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom6_with | 10Y | 876 | +27.5 | +0.031 ±0.078 | +0.65 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | 5Y | 672 | +114.1 | +0.170 ±0.094 | +2.85 | screen ✓ |
| supertrend_ema200_trend@v9 | +d1_mom12_with | 10Y | 1114 | +202.4 | +0.182 ±0.083 | +3.36 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom12_with | 5Y | 457 | +38.7 | +0.085 ±0.103 | +1.34 | screen ✓ |
| supertrend_ema200_trend@v9 | -d1_mom12_with | 10Y | 842 | +11.3 | +0.013 ±0.076 | +0.29 |  |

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
| keltner_breakout@v6 | +d1_mom3_with | BTCUSD | H1 | 5Y | 138 | +50.2 | +0.364 ±0.319 | 1.734 | 11.7 |  |
| keltner_breakout@v6 | +d1_mom3_with | BTCUSD | H1 | 10Y | 246 | +78.4 | +0.319 ±0.248 | 1.604 | 11.7 | ! |
| keltner_breakout@v6 | +d1_mom3_with | BTCUSD | H4 | 5Y | 52 | +18.2 | +0.351 ±0.464 | 1.623 | 5.6 | n<100 |
| keltner_breakout@v6 | +d1_mom3_with | BTCUSD | H4 | 10Y | 104 | +38.1 | +0.366 ±0.361 | 1.616 | 6.4 | ! |
| keltner_breakout@v6 | +d1_mom3_with | XAUUSD | H1 | 5Y | 230 | +9.4 | +0.041 ±0.152 | 1.08 | 37.3 |  |
| keltner_breakout@v6 | +d1_mom3_with | XAUUSD | H1 | 10Y | 393 | +28.3 | +0.072 ±0.123 | 1.14 | 37.3 |  |
| keltner_breakout@v6 | +d1_mom3_with | XAUUSD | H4 | 5Y | 92 | -0.7 | -0.008 ±0.192 | 0.981 | 11.9 | n<100 |
| keltner_breakout@v6 | +d1_mom3_with | XAUUSD | H4 | 10Y | 142 | +16.6 | +0.117 ±0.189 | 1.273 | 13.0 |  |
| keltner_breakout@v6 | +d1_mom3_with | NAS100 | H1 | 5Y | 217 | +40.9 | +0.188 ±0.202 | 1.358 | 18.0 |  |
| keltner_breakout@v6 | +d1_mom3_with | NAS100 | H1 | 10Y | 453 | +30.1 | +0.066 ±0.124 | 1.125 | 24.5 |  |
| keltner_breakout@v6 | +d1_mom3_with | NAS100 | H4 | 5Y | 81 | +3.1 | +0.038 ±0.209 | 1.091 | 9.7 | n<100 |
| keltner_breakout@v6 | +d1_mom3_with | NAS100 | H4 | 10Y | 164 | -3.9 | -0.024 ±0.144 | 0.949 | 9.8 |  |
| keltner_breakout@v6 | +d1_mom3_with | XTIUSD | H1 | 5Y | 124 | -22.6 | -0.182 ±0.201 | 0.704 | 27.5 |  |
| keltner_breakout@v6 | +d1_mom3_with | XTIUSD | H1 | 10Y | 259 | -48.1 | -0.186 ±0.136 | 0.691 | 61.5 | ! |
| keltner_breakout@v6 | +d1_mom3_with | XTIUSD | H4 | 5Y | 34 | +4.5 | +0.133 ±0.594 | 1.222 | 10.9 | n<100 |
| keltner_breakout@v6 | +d1_mom3_with | XTIUSD | H4 | 10Y | 84 | -4.6 | -0.055 ±0.281 | 0.903 | 23.1 | n<100 ! |
| keltner_breakout@v6 | +d1_mom3_with | GER40 | H1 | 5Y | 176 | +28.4 | +0.161 ±0.233 | 1.299 | 15.6 |  |
| keltner_breakout@v6 | +d1_mom3_with | GER40 | H1 | 10Y | 349 | +52.1 | +0.149 ±0.158 | 1.276 | 19.2 |  |
| keltner_breakout@v6 | +d1_mom3_with | GER40 | H4 | 5Y | 66 | +5.6 | +0.084 ±0.285 | 1.165 | 8.9 | n<100 |
| keltner_breakout@v6 | +d1_mom3_with | GER40 | H4 | 10Y | 120 | +16.3 | +0.136 ±0.209 | 1.286 | 9.1 |  |
| keltner_breakout@v6 | -d1_mom3_with | BTCUSD | H1 | 5Y | 128 | +16.1 | +0.126 ±0.221 | 1.264 | 7.2 |  |
| keltner_breakout@v6 | -d1_mom3_with | BTCUSD | H1 | 10Y | 198 | +37.7 | +0.190 ±0.212 | 1.383 | 9.9 | ! |
| keltner_breakout@v6 | -d1_mom3_with | BTCUSD | H4 | 5Y | 31 | +23.5 | +0.760 ±0.803 | 2.633 | 4.3 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | BTCUSD | H4 | 10Y | 55 | +25.8 | +0.469 ±0.503 | 1.973 | 5.0 | n<100 ! |
| keltner_breakout@v6 | -d1_mom3_with | XAUUSD | H1 | 5Y | 85 | +0.0 | +0.000 ±0.304 | 1.0 | 13.7 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | XAUUSD | H1 | 10Y | 164 | +4.6 | +0.028 ±0.238 | 1.046 | 15.7 |  |
| keltner_breakout@v6 | -d1_mom3_with | XAUUSD | H4 | 5Y | 22 | +7.3 | +0.331 ±0.606 | 1.77 | 4.6 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | XAUUSD | H4 | 10Y | 51 | +2.7 | +0.053 ±0.349 | 1.104 | 8.1 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | NAS100 | H1 | 5Y | 84 | +22.1 | +0.263 ±0.279 | 1.585 | 7.6 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | NAS100 | H1 | 10Y | 144 | +9.7 | +0.067 ±0.189 | 1.138 | 15.4 |  |
| keltner_breakout@v6 | -d1_mom3_with | NAS100 | H4 | 5Y | 24 | +0.9 | +0.037 ±0.358 | 1.088 | 5.1 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | NAS100 | H4 | 10Y | 34 | -2.6 | -0.077 ±0.284 | 0.837 | 5.5 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | XTIUSD | H1 | 5Y | 153 | -34.8 | -0.227 ±0.143 | 0.589 | 41.5 |  |
| keltner_breakout@v6 | -d1_mom3_with | XTIUSD | H1 | 10Y | 226 | -32.0 | -0.142 ±0.135 | 0.744 | 41.5 | ! |
| keltner_breakout@v6 | -d1_mom3_with | XTIUSD | H4 | 5Y | 29 | -1.6 | -0.054 ±0.275 | 0.861 | 4.4 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | XTIUSD | H4 | 10Y | 50 | +1.7 | +0.035 ±0.213 | 1.098 | 4.4 | n<100 ! |
| keltner_breakout@v6 | -d1_mom3_with | GER40 | H1 | 5Y | 70 | +5.5 | +0.078 ±0.292 | 1.153 | 8.6 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | GER40 | H1 | 10Y | 152 | +10.3 | +0.068 ±0.217 | 1.122 | 18.9 |  |
| keltner_breakout@v6 | -d1_mom3_with | GER40 | H4 | 5Y | 19 | +1.2 | +0.064 ±0.475 | 1.134 | 7.2 | n<100 |
| keltner_breakout@v6 | -d1_mom3_with | GER40 | H4 | 10Y | 36 | +0.8 | +0.022 ±0.306 | 1.047 | 10.4 | n<100 |
| keltner_breakout@v6 | +d1_mom6_with | BTCUSD | H1 | 5Y | 134 | +54.4 | +0.406 ±0.332 | 1.858 | 10.3 |  |
| keltner_breakout@v6 | +d1_mom6_with | BTCUSD | H1 | 10Y | 229 | +79.2 | +0.346 ±0.251 | 1.687 | 11.3 | ! |
| keltner_breakout@v6 | +d1_mom6_with | BTCUSD | H4 | 5Y | 47 | +29.4 | +0.626 ±0.572 | 2.102 | 4.2 | n<100 |
| keltner_breakout@v6 | +d1_mom6_with | BTCUSD | H4 | 10Y | 90 | +46.8 | +0.520 ±0.384 | 1.971 | 6.9 | n<100 ! |
| keltner_breakout@v6 | +d1_mom6_with | XAUUSD | H1 | 5Y | 245 | +0.2 | +0.001 ±0.146 | 1.002 | 47.3 |  |
| keltner_breakout@v6 | +d1_mom6_with | XAUUSD | H1 | 10Y | 415 | +24.3 | +0.059 ±0.129 | 1.11 | 47.5 |  |
| keltner_breakout@v6 | +d1_mom6_with | XAUUSD | H4 | 5Y | 95 | -3.4 | -0.036 ±0.190 | 0.916 | 17.6 | n<100 |
| keltner_breakout@v6 | +d1_mom6_with | XAUUSD | H4 | 10Y | 153 | +12.7 | +0.083 ±0.182 | 1.187 | 20.0 |  |
| keltner_breakout@v6 | +d1_mom6_with | NAS100 | H1 | 5Y | 231 | +40.0 | +0.173 ±0.197 | 1.327 | 24.6 |  |
| keltner_breakout@v6 | +d1_mom6_with | NAS100 | H1 | 10Y | 477 | +26.1 | +0.055 ±0.121 | 1.102 | 24.6 |  |
| keltner_breakout@v6 | +d1_mom6_with | NAS100 | H4 | 5Y | 82 | +4.8 | +0.059 ±0.214 | 1.136 | 10.7 | n<100 |
| keltner_breakout@v6 | +d1_mom6_with | NAS100 | H4 | 10Y | 158 | -0.8 | -0.005 ±0.151 | 0.99 | 10.7 |  |
| keltner_breakout@v6 | +d1_mom6_with | XTIUSD | H1 | 5Y | 95 | -3.0 | -0.031 ±0.222 | 0.939 | 14.4 | n<100 |
| keltner_breakout@v6 | +d1_mom6_with | XTIUSD | H1 | 10Y | 219 | -15.9 | -0.073 ±0.147 | 0.863 | 35.9 | ! |
| keltner_breakout@v6 | +d1_mom6_with | XTIUSD | H4 | 5Y | 29 | +2.8 | +0.096 ±0.654 | 1.174 | 8.0 | n<100 |
| keltner_breakout@v6 | +d1_mom6_with | XTIUSD | H4 | 10Y | 74 | -3.8 | -0.052 ±0.300 | 0.903 | 17.3 | n<100 ! |
| keltner_breakout@v6 | +d1_mom6_with | GER40 | H1 | 5Y | 176 | +33.5 | +0.191 ±0.230 | 1.364 | 13.5 |  |
| keltner_breakout@v6 | +d1_mom6_with | GER40 | H1 | 10Y | 352 | +54.0 | +0.153 ±0.156 | 1.284 | 16.0 |  |
| keltner_breakout@v6 | +d1_mom6_with | GER40 | H4 | 5Y | 69 | +8.0 | +0.117 ±0.277 | 1.233 | 7.8 | n<100 |
| keltner_breakout@v6 | +d1_mom6_with | GER40 | H4 | 10Y | 117 | +16.1 | +0.138 ±0.200 | 1.305 | 10.7 |  |
| keltner_breakout@v6 | -d1_mom6_with | BTCUSD | H1 | 5Y | 121 | +6.9 | +0.057 ±0.216 | 1.113 | 8.7 |  |
| keltner_breakout@v6 | -d1_mom6_with | BTCUSD | H1 | 10Y | 193 | +34.0 | +0.176 ±0.230 | 1.343 | 13.0 | ! |
| keltner_breakout@v6 | -d1_mom6_with | BTCUSD | H4 | 5Y | 28 | +9.5 | +0.340 ±0.761 | 1.651 | 5.7 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | BTCUSD | H4 | 10Y | 59 | +13.6 | +0.230 ±0.487 | 1.424 | 6.8 | n<100 ! |
| keltner_breakout@v6 | -d1_mom6_with | XAUUSD | H1 | 5Y | 68 | +7.8 | +0.114 ±0.359 | 1.206 | 14.3 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | XAUUSD | H1 | 10Y | 126 | +9.0 | +0.072 ±0.245 | 1.127 | 15.4 |  |
| keltner_breakout@v6 | -d1_mom6_with | XAUUSD | H4 | 5Y | 18 | +9.4 | +0.522 ±0.705 | 2.4 | 4.3 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | XAUUSD | H4 | 10Y | 36 | +4.4 | +0.123 ±0.406 | 1.271 | 8.2 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | NAS100 | H1 | 5Y | 70 | +23.5 | +0.336 ±0.284 | 1.809 | 3.2 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | NAS100 | H1 | 10Y | 99 | +22.2 | +0.225 ±0.233 | 1.504 | 5.8 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | NAS100 | H4 | 5Y | 22 | -0.1 | -0.003 ±0.322 | 0.991 | 5.3 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | NAS100 | H4 | 10Y | 31 | -1.7 | -0.053 ±0.279 | 0.875 | 5.3 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | XTIUSD | H1 | 5Y | 167 | -48.2 | -0.289 ±0.141 | 0.521 | 55.1 |  |
| keltner_breakout@v6 | -d1_mom6_with | XTIUSD | H1 | 10Y | 242 | -58.3 | -0.241 ±0.124 | 0.6 | 63.7 | ! |
| keltner_breakout@v6 | -d1_mom6_with | XTIUSD | H4 | 5Y | 31 | +3.7 | +0.119 ±0.341 | 1.285 | 3.4 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | XTIUSD | H4 | 10Y | 50 | -0.2 | -0.005 ±0.249 | 0.99 | 8.9 | n<100 ! |
| keltner_breakout@v6 | -d1_mom6_with | GER40 | H1 | 5Y | 51 | +3.7 | +0.073 ±0.347 | 1.14 | 9.6 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | GER40 | H1 | 10Y | 123 | -7.3 | -0.059 ±0.205 | 0.896 | 17.4 |  |
| keltner_breakout@v6 | -d1_mom6_with | GER40 | H4 | 5Y | 13 | -0.8 | -0.065 ±0.619 | 0.885 | 7.2 | n<100 |
| keltner_breakout@v6 | -d1_mom6_with | GER40 | H4 | 10Y | 34 | -2.4 | -0.070 ±0.381 | 0.876 | 9.4 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H1 | 5Y | 172 | +30.6 | +0.178 ±0.256 | 1.357 | 14.8 |  |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H1 | 10Y | 287 | +60.5 | +0.211 ±0.201 | 1.409 | 14.8 | ! |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H4 | 5Y | 50 | +33.6 | +0.671 ±0.552 | 2.259 | 3.6 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | BTCUSD | H4 | 10Y | 104 | +52.1 | +0.501 ±0.346 | 1.968 | 5.4 | ! |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H1 | 10Y | 382 | +35.4 | +0.093 ±0.141 | 1.175 | 42.3 |  |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XAUUSD | H4 | 10Y | 137 | +25.0 | +0.182 ±0.212 | 1.426 | 13.3 |  |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H1 | 5Y | 241 | +46.5 | +0.193 ±0.191 | 1.37 | 22.6 |  |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H1 | 10Y | 469 | +43.8 | +0.093 ±0.123 | 1.179 | 27.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H4 | 5Y | 84 | +9.2 | +0.110 ±0.211 | 1.271 | 9.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | NAS100 | H4 | 10Y | 154 | +8.6 | +0.056 ±0.154 | 1.128 | 9.8 |  |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H1 | 5Y | 86 | -11.9 | -0.138 ±0.231 | 0.755 | 19.3 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H1 | 10Y | 187 | -27.6 | -0.148 ±0.153 | 0.739 | 34.1 | ! |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H4 | 5Y | 20 | +8.5 | +0.424 ±0.931 | 1.857 | 5.2 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | XTIUSD | H4 | 10Y | 58 | -1.0 | -0.018 ±0.361 | 0.966 | 16.0 | n<100 ! |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H1 | 5Y | 162 | +38.3 | +0.236 ±0.251 | 1.462 | 14.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H1 | 10Y | 320 | +55.4 | +0.173 ±0.163 | 1.331 | 14.5 |  |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H4 | 5Y | 59 | +11.7 | +0.199 ±0.315 | 1.415 | 7.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_with | GER40 | H4 | 10Y | 107 | +16.6 | +0.155 ±0.219 | 1.331 | 7.8 |  |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H1 | 5Y | 69 | +21.7 | +0.314 ±0.340 | 1.695 | 5.3 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H1 | 10Y | 120 | +35.8 | +0.298 ±0.324 | 1.591 | 9.3 | ! |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H4 | 5Y | 18 | +6.1 | +0.341 ±1.074 | 1.579 | 5.3 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | BTCUSD | H4 | 10Y | 38 | +8.0 | +0.211 ±0.692 | 1.348 | 6.8 | n<100 ! |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H1 | 5Y | 66 | +2.5 | +0.038 ±0.295 | 1.068 | 13.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H1 | 10Y | 134 | +2.1 | +0.016 ±0.206 | 1.028 | 15.4 |  |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H4 | 5Y | 19 | -1.7 | -0.089 ±0.415 | 0.815 | 5.7 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XAUUSD | H4 | 10Y | 40 | -2.9 | -0.073 ±0.277 | 0.849 | 8.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H1 | 5Y | 59 | +17.1 | +0.290 ±0.316 | 1.679 | 3.8 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H1 | 10Y | 71 | +19.6 | +0.276 ±0.275 | 1.676 | 3.8 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H4 | 5Y | 20 | -4.5 | -0.225 ±0.304 | 0.532 | 6.4 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | NAS100 | H4 | 10Y | 22 | -4.9 | -0.221 ±0.281 | 0.528 | 6.4 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H1 | 5Y | 142 | -38.2 | -0.269 ±0.152 | 0.54 | 41.5 |  |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H1 | 10Y | 246 | -59.8 | -0.243 ±0.119 | 0.59 | 63.1 | ! |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H4 | 5Y | 25 | -2.2 | -0.090 ±0.357 | 0.822 | 6.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | XTIUSD | H4 | 10Y | 52 | -6.9 | -0.132 ±0.223 | 0.731 | 12.7 | n<100 ! |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H1 | 5Y | 44 | -4.1 | -0.094 ±0.317 | 0.836 | 9.0 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H1 | 10Y | 124 | -12.2 | -0.099 ±0.200 | 0.836 | 17.1 |  |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H4 | 5Y | 12 | -0.2 | -0.019 ±0.608 | 0.964 | 4.7 | n<100 |
| keltner_breakout@v6 | -d1_mom12_with | GER40 | H4 | 10Y | 37 | -5.9 | -0.160 ±0.295 | 0.702 | 14.2 | n<100 |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 5Y | 421 | +80.2 | +0.190 ±0.127 | 1.492 | 15.2 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H1 | 10Y | 684 | +104.5 | +0.153 ±0.114 | 1.336 | 28.8 | ! |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 5Y | 189 | +16.8 | +0.089 ±0.171 | 1.229 | 12.3 |  |
| supertrend_ema200_trend@v9 | base | BTCUSD | H4 | 10Y | 297 | +50.4 | +0.170 ±0.169 | 1.397 | 13.7 | ! |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 5Y | 411 | +30.3 | +0.074 ±0.097 | 1.19 | 20.9 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H1 | 10Y | 817 | +38.3 | +0.047 ±0.071 | 1.114 | 24.8 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 5Y | 181 | +20.7 | +0.114 ±0.149 | 1.311 | 8.6 |  |
| supertrend_ema200_trend@v9 | base | XAUUSD | H4 | 10Y | 337 | +41.7 | +0.124 ±0.122 | 1.328 | 8.8 |  |
| supertrend_ema200_trend@v9 | +d1_mom3_with | BTCUSD | H1 | 5Y | 228 | +14.2 | +0.062 ±0.158 | 1.146 | 13.5 |  |
| supertrend_ema200_trend@v9 | +d1_mom3_with | BTCUSD | H1 | 10Y | 385 | +59.6 | +0.155 ±0.157 | 1.335 | 14.5 | ! |
| supertrend_ema200_trend@v9 | +d1_mom3_with | BTCUSD | H4 | 5Y | 137 | +6.9 | +0.050 ±0.191 | 1.126 | 11.7 |  |
| supertrend_ema200_trend@v9 | +d1_mom3_with | BTCUSD | H4 | 10Y | 224 | +35.7 | +0.159 ±0.194 | 1.376 | 11.7 | ! |
| supertrend_ema200_trend@v9 | +d1_mom3_with | XAUUSD | H1 | 5Y | 245 | +17.1 | +0.070 ±0.114 | 1.183 | 19.3 |  |
| supertrend_ema200_trend@v9 | +d1_mom3_with | XAUUSD | H1 | 10Y | 470 | +47.3 | +0.101 ±0.090 | 1.259 | 19.3 |  |
| supertrend_ema200_trend@v9 | +d1_mom3_with | XAUUSD | H4 | 5Y | 136 | +18.9 | +0.139 ±0.171 | 1.388 | 5.3 |  |
| supertrend_ema200_trend@v9 | +d1_mom3_with | XAUUSD | H4 | 10Y | 246 | +36.8 | +0.150 ±0.145 | 1.411 | 8.3 |  |
| supertrend_ema200_trend@v9 | -d1_mom3_with | BTCUSD | H1 | 5Y | 184 | +66.6 | +0.362 ±0.214 | 2.068 | 7.6 |  |
| supertrend_ema200_trend@v9 | -d1_mom3_with | BTCUSD | H1 | 10Y | 293 | +50.5 | +0.172 ±0.165 | 1.396 | 33.4 | ! |
| supertrend_ema200_trend@v9 | -d1_mom3_with | BTCUSD | H4 | 5Y | 46 | +9.0 | +0.197 ±0.401 | 1.561 | 5.3 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom3_with | BTCUSD | H4 | 10Y | 72 | +12.2 | +0.170 ±0.340 | 1.38 | 8.9 | n<100 ! |
| supertrend_ema200_trend@v9 | -d1_mom3_with | XAUUSD | H1 | 5Y | 169 | +15.4 | +0.091 ±0.170 | 1.231 | 11.7 |  |
| supertrend_ema200_trend@v9 | -d1_mom3_with | XAUUSD | H1 | 10Y | 328 | -8.5 | -0.026 ±0.115 | 0.941 | 37.6 |  |
| supertrend_ema200_trend@v9 | -d1_mom3_with | XAUUSD | H4 | 5Y | 49 | +6.4 | +0.131 ±0.354 | 1.326 | 5.0 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom3_with | XAUUSD | H4 | 10Y | 88 | +12.8 | +0.146 ±0.259 | 1.366 | 8.8 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom6_with | BTCUSD | H1 | 5Y | 215 | +12.4 | +0.058 ±0.172 | 1.134 | 15.1 |  |
| supertrend_ema200_trend@v9 | +d1_mom6_with | BTCUSD | H1 | 10Y | 359 | +70.8 | +0.197 ±0.170 | 1.442 | 15.1 | ! |
| supertrend_ema200_trend@v9 | +d1_mom6_with | BTCUSD | H4 | 5Y | 117 | +14.4 | +0.123 ±0.253 | 1.296 | 9.0 |  |
| supertrend_ema200_trend@v9 | +d1_mom6_with | BTCUSD | H4 | 10Y | 188 | +22.2 | +0.118 ±0.198 | 1.267 | 14.3 | ! |
| supertrend_ema200_trend@v9 | +d1_mom6_with | XAUUSD | H1 | 5Y | 236 | +31.1 | +0.132 ±0.135 | 1.337 | 10.9 |  |
| supertrend_ema200_trend@v9 | +d1_mom6_with | XAUUSD | H1 | 10Y | 425 | +59.3 | +0.140 ±0.105 | 1.351 | 10.9 |  |
| supertrend_ema200_trend@v9 | +d1_mom6_with | XAUUSD | H4 | 5Y | 119 | +37.2 | +0.313 ±0.221 | 1.941 | 5.3 |  |
| supertrend_ema200_trend@v9 | +d1_mom6_with | XAUUSD | H4 | 10Y | 208 | +57.4 | +0.276 ±0.182 | 1.794 | 6.6 |  |
| supertrend_ema200_trend@v9 | -d1_mom6_with | BTCUSD | H1 | 5Y | 189 | +66.6 | +0.353 ±0.203 | 2.026 | 5.9 |  |
| supertrend_ema200_trend@v9 | -d1_mom6_with | BTCUSD | H1 | 10Y | 302 | +35.8 | +0.118 ±0.153 | 1.264 | 41.4 | ! |
| supertrend_ema200_trend@v9 | -d1_mom6_with | BTCUSD | H4 | 5Y | 56 | +0.7 | +0.013 ±0.207 | 1.037 | 6.4 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom6_with | BTCUSD | H4 | 10Y | 101 | +21.4 | +0.212 ±0.325 | 1.506 | 6.4 | ! |
| supertrend_ema200_trend@v9 | -d1_mom6_with | XAUUSD | H1 | 5Y | 178 | +1.4 | +0.008 ±0.137 | 1.02 | 12.1 |  |
| supertrend_ema200_trend@v9 | -d1_mom6_with | XAUUSD | H1 | 10Y | 354 | -20.3 | -0.057 ±0.098 | 0.865 | 37.0 |  |
| supertrend_ema200_trend@v9 | -d1_mom6_with | XAUUSD | H4 | 5Y | 66 | -11.9 | -0.180 ±0.166 | 0.587 | 13.3 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom6_with | XAUUSD | H4 | 10Y | 119 | -9.4 | -0.079 ±0.140 | 0.809 | 17.8 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H1 | 5Y | 206 | +42.2 | +0.205 ±0.192 | 1.518 | 6.5 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H1 | 10Y | 351 | +64.3 | +0.183 ±0.169 | 1.41 | 20.7 | ! |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H4 | 5Y | 89 | +21.7 | +0.243 ±0.316 | 1.639 | 8.5 | n<100 |
| supertrend_ema200_trend@v9 | +d1_mom12_with | BTCUSD | H4 | 10Y | 157 | +49.8 | +0.317 ±0.278 | 1.76 | 8.6 | ! |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H1 | 5Y | 250 | +19.3 | +0.077 ±0.121 | 1.192 | 21.4 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H1 | 10Y | 406 | +43.0 | +0.106 ±0.106 | 1.258 | 21.4 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H4 | 5Y | 127 | +30.9 | +0.243 ±0.205 | 1.699 | 9.9 |  |
| supertrend_ema200_trend@v9 | +d1_mom12_with | XAUUSD | H4 | 10Y | 200 | +45.3 | +0.227 ±0.183 | 1.641 | 9.9 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H1 | 5Y | 161 | +40.8 | +0.254 ±0.216 | 1.662 | 6.9 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H1 | 10Y | 276 | +28.6 | +0.104 ±0.166 | 1.222 | 22.2 | ! |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H4 | 5Y | 73 | -9.8 | -0.134 ±0.181 | 0.686 | 12.3 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | BTCUSD | H4 | 10Y | 123 | -9.1 | -0.074 ±0.180 | 0.84 | 14.4 | ! |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H1 | 5Y | 165 | +13.2 | +0.080 ±0.159 | 1.223 | 10.8 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H1 | 10Y | 327 | -9.0 | -0.028 ±0.102 | 0.931 | 39.8 |  |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H4 | 5Y | 58 | -5.6 | -0.096 ±0.210 | 0.771 | 9.4 | n<100 |
| supertrend_ema200_trend@v9 | -d1_mom12_with | XAUUSD | H4 | 10Y | 116 | +0.8 | +0.007 ±0.160 | 1.018 | 9.4 |  |

Data warnings:
- keltner_breakout@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom3_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom3_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom3_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom3_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom3_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom3_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom3_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom3_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom6_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom6_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom6_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom6_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom6_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom6_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom6_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom6_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+d1_mom12_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+d1_mom12_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-d1_mom12_with|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-d1_mom12_with|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- supertrend_ema200_trend@v9|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom3_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom3_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom3_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom3_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom6_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom6_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom6_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom6_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom12_with|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
