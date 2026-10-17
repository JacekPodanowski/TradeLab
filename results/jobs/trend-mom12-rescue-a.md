# JOB trend-mom12-rescue-a | filter | ichimoku_tk_cloud@v2, rsi_trend_pullback@v2, index_trend_hold@v1 | 2026-10-17 02:01 UTC | 156 runs in 1160s
Q: Are the 10-year losses of ichimoku_tk_cloud, rsi_trend_pullback and index_trend_hold the trades against the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| ichimoku_tk_cloud@v2 | base | 5Y | 3102 | +51.4 | +0.017 ±0.058 | +0.40 |  |
| ichimoku_tk_cloud@v2 | base | 10Y | 5747 | -320.0 | -0.056 ±0.041 | -1.89 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | 5Y | 2478 | +100.2 | +0.040 ±0.067 | +0.86 | screen ✓ |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | 10Y | 4856 | -236.0 | -0.049 ±0.045 | -1.52 |  |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | 5Y | 424 | -40.7 | -0.096 ±0.145 | -0.90 |  |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | 10Y | 782 | -53.8 | -0.069 ±0.107 | -0.90 |  |
| rsi_trend_pullback@v2 | base | 5Y | 3057 | +18.5 | +0.006 ±0.050 | +0.16 |  |
| rsi_trend_pullback@v2 | base | 10Y | 5971 | -166.8 | -0.028 ±0.035 | -1.11 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | 5Y | 2239 | +20.8 | +0.009 ±0.059 | +0.21 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | 10Y | 3991 | -157.1 | -0.039 ±0.042 | -1.30 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | 5Y | 716 | +16.3 | +0.023 ±0.102 | +0.30 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | 10Y | 1468 | +52.0 | +0.035 ±0.074 | +0.69 |  |
| index_trend_hold@v1 | base | 5Y | 625 | +2.6 | +0.004 ±0.034 | +0.17 |  |
| index_trend_hold@v1 | base | 10Y | 1236 | -34.8 | -0.028 ±0.023 | -1.69 |  |
| index_trend_hold@v1 | +d1_mom12_with | 5Y | 412 | +11.3 | +0.027 ±0.049 | +0.79 | screen ✓ |
| index_trend_hold@v1 | +d1_mom12_with | 10Y | 871 | -10.5 | -0.012 ±0.031 | -0.56 |  |
| index_trend_hold@v1 | -d1_mom12_with | 5Y | 114 | -1.8 | -0.016 ±0.057 | -0.45 |  |
| index_trend_hold@v1 | -d1_mom12_with | 10Y | 259 | -2.4 | -0.009 ±0.042 | -0.37 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ichimoku_tk_cloud@v2 | base | XAUUSD | M30 | 5Y | 585 | +53.9 | +0.092 ±0.154 | 1.14 | 70.0 |  |
| ichimoku_tk_cloud@v2 | base | XAUUSD | M30 | 10Y | 1052 | +36.1 | +0.034 ±0.114 | 1.051 | 98.8 |  |
| ichimoku_tk_cloud@v2 | base | XAUUSD | H1 | 5Y | 321 | +63.0 | +0.196 ±0.215 | 1.301 | 31.6 |  |
| ichimoku_tk_cloud@v2 | base | XAUUSD | H1 | 10Y | 596 | +87.6 | +0.147 ±0.169 | 1.219 | 43.9 |  |
| ichimoku_tk_cloud@v2 | base | XAUUSD | H4 | 5Y | 94 | +13.6 | +0.144 ±0.307 | 1.234 | 15.4 | n<100 |
| ichimoku_tk_cloud@v2 | base | XAUUSD | H4 | 10Y | 164 | +33.6 | +0.205 ±0.225 | 1.354 | 15.4 |  |
| ichimoku_tk_cloud@v2 | base | NAS100 | M30 | 5Y | 579 | -15.8 | -0.027 ±0.132 | 0.958 | 46.7 |  |
| ichimoku_tk_cloud@v2 | base | NAS100 | M30 | 10Y | 1113 | -121.7 | -0.109 ±0.089 | 0.837 | 145.2 |  |
| ichimoku_tk_cloud@v2 | base | NAS100 | H1 | 5Y | 356 | +6.5 | +0.018 ±0.167 | 1.029 | 29.7 |  |
| ichimoku_tk_cloud@v2 | base | NAS100 | H1 | 10Y | 680 | -38.6 | -0.057 ±0.110 | 0.913 | 66.2 |  |
| ichimoku_tk_cloud@v2 | base | NAS100 | H4 | 5Y | 99 | +24.6 | +0.249 ±0.263 | 1.483 | 7.1 | n<100 |
| ichimoku_tk_cloud@v2 | base | NAS100 | H4 | 10Y | 189 | +34.7 | +0.183 ±0.185 | 1.351 | 10.8 |  |
| ichimoku_tk_cloud@v2 | base | US500 | M30 | 5Y | 602 | -55.6 | -0.092 ±0.120 | 0.861 | 69.4 |  |
| ichimoku_tk_cloud@v2 | base | US500 | M30 | 10Y | 1115 | -247.3 | -0.222 ±0.078 | 0.68 | 255.3 |  |
| ichimoku_tk_cloud@v2 | base | US500 | H1 | 5Y | 368 | -30.6 | -0.083 ±0.157 | 0.879 | 41.8 |  |
| ichimoku_tk_cloud@v2 | base | US500 | H1 | 10Y | 658 | -93.0 | -0.141 ±0.107 | 0.791 | 93.0 |  |
| ichimoku_tk_cloud@v2 | base | US500 | H4 | 5Y | 98 | -8.3 | -0.085 ±0.238 | 0.867 | 14.2 | n<100 |
| ichimoku_tk_cloud@v2 | base | US500 | H4 | 10Y | 180 | -11.4 | -0.063 ±0.171 | 0.898 | 17.9 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | XAUUSD | M30 | 5Y | 500 | +82.1 | +0.164 ±0.173 | 1.255 | 44.3 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | XAUUSD | M30 | 10Y | 829 | +56.5 | +0.068 ±0.132 | 1.103 | 66.7 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | XAUUSD | H1 | 5Y | 270 | +63.1 | +0.234 ±0.236 | 1.359 | 35.0 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | XAUUSD | H1 | 10Y | 461 | +83.3 | +0.181 ±0.201 | 1.268 | 40.9 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | XAUUSD | H4 | 5Y | 74 | +24.9 | +0.337 ±0.361 | 1.617 | 9.9 | n<100 |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | XAUUSD | H4 | 10Y | 125 | +44.0 | +0.352 ±0.271 | 1.645 | 9.9 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | NAS100 | M30 | 5Y | 503 | -5.8 | -0.012 ±0.145 | 0.982 | 43.8 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | NAS100 | M30 | 10Y | 969 | -87.4 | -0.090 ±0.098 | 0.864 | 114.5 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | NAS100 | H1 | 5Y | 312 | -0.3 | -0.001 ±0.176 | 0.998 | 24.7 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | NAS100 | H1 | 10Y | 593 | -35.6 | -0.060 ±0.117 | 0.908 | 62.5 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | NAS100 | H4 | 5Y | 81 | +21.6 | +0.267 ±0.301 | 1.496 | 6.6 | n<100 |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | NAS100 | H4 | 10Y | 164 | +26.5 | +0.162 ±0.197 | 1.301 | 10.6 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | US500 | M30 | 5Y | 419 | -51.8 | -0.124 ±0.147 | 0.817 | 68.5 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | US500 | M30 | 10Y | 980 | -222.4 | -0.227 ±0.084 | 0.674 | 228.9 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | US500 | H1 | 5Y | 255 | -27.8 | -0.109 ±0.190 | 0.846 | 44.4 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | US500 | H1 | 10Y | 580 | -89.2 | -0.154 ±0.112 | 0.773 | 89.6 |  |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | US500 | H4 | 5Y | 64 | -5.7 | -0.089 ±0.310 | 0.869 | 9.8 | n<100 |
| ichimoku_tk_cloud@v2 | +d1_mom12_with | US500 | H4 | 10Y | 155 | -11.6 | -0.075 ±0.183 | 0.881 | 16.9 |  |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | XAUUSD | M30 | 5Y | 86 | -29.2 | -0.340 ±0.304 | 0.549 | 39.8 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | XAUUSD | M30 | 10Y | 209 | -31.6 | -0.151 ±0.230 | 0.797 | 51.1 |  |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | XAUUSD | H1 | 5Y | 52 | -1.1 | -0.022 ±0.502 | 0.966 | 16.9 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | XAUUSD | H1 | 10Y | 133 | -1.7 | -0.013 ±0.289 | 0.981 | 24.2 |  |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | XAUUSD | H4 | 5Y | 22 | -13.5 | -0.613 ±0.440 | 0.319 | 16.4 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | XAUUSD | H4 | 10Y | 40 | -11.5 | -0.287 ±0.343 | 0.59 | 16.4 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | NAS100 | M30 | 5Y | 76 | -9.9 | -0.131 ±0.298 | 0.799 | 16.6 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | NAS100 | M30 | 10Y | 112 | -18.1 | -0.161 ±0.239 | 0.753 | 30.3 |  |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | NAS100 | H1 | 5Y | 48 | +7.6 | +0.159 ±0.471 | 1.243 | 9.7 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | NAS100 | H1 | 10Y | 67 | +10.0 | +0.149 ±0.383 | 1.235 | 9.7 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | NAS100 | H4 | 5Y | 18 | +3.1 | +0.170 ±0.520 | 1.41 | 2.7 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | NAS100 | H4 | 10Y | 21 | +8.6 | +0.412 ±0.627 | 2.023 | 3.7 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | US500 | M30 | 5Y | 67 | -5.6 | -0.084 ±0.320 | 0.871 | 9.7 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | US500 | M30 | 10Y | 114 | -20.6 | -0.181 ±0.219 | 0.722 | 25.5 |  |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | US500 | H1 | 5Y | 42 | +11.3 | +0.268 ±0.601 | 1.436 | 9.1 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | US500 | H1 | 10Y | 66 | +9.8 | +0.149 ±0.423 | 1.238 | 14.5 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | US500 | H4 | 5Y | 13 | -3.2 | -0.248 ±0.768 | 0.681 | 6.4 | n<100 |
| ichimoku_tk_cloud@v2 | -d1_mom12_with | US500 | H4 | 10Y | 20 | +1.1 | +0.056 ±0.581 | 1.096 | 7.4 | n<100 |
| rsi_trend_pullback@v2 | base | EURUSD | H1 | 5Y | 347 | -31.7 | -0.091 ±0.152 | 0.858 | 35.8 |  |
| rsi_trend_pullback@v2 | base | EURUSD | H1 | 10Y | 709 | -29.7 | -0.042 ±0.111 | 0.933 | 50.5 |  |
| rsi_trend_pullback@v2 | base | EURUSD | H4 | 5Y | 109 | -4.6 | -0.042 ±0.212 | 0.92 | 15.0 |  |
| rsi_trend_pullback@v2 | base | EURUSD | H4 | 10Y | 209 | -12.4 | -0.059 ±0.149 | 0.89 | 20.6 |  |
| rsi_trend_pullback@v2 | base | GBPUSD | H1 | 5Y | 367 | -29.5 | -0.080 ±0.144 | 0.867 | 34.9 |  |
| rsi_trend_pullback@v2 | base | GBPUSD | H1 | 10Y | 722 | -3.9 | -0.005 ±0.111 | 0.991 | 43.8 |  |
| rsi_trend_pullback@v2 | base | GBPUSD | H4 | 5Y | 122 | -17.5 | -0.143 ±0.173 | 0.736 | 26.0 |  |
| rsi_trend_pullback@v2 | base | GBPUSD | H4 | 10Y | 241 | -16.3 | -0.067 ±0.126 | 0.868 | 27.4 |  |
| rsi_trend_pullback@v2 | base | USDJPY | H1 | 5Y | 418 | +33.7 | +0.081 ±0.151 | 1.137 | 23.3 |  |
| rsi_trend_pullback@v2 | base | USDJPY | H1 | 10Y | 746 | +6.6 | +0.009 ±0.105 | 1.015 | 68.1 |  |
| rsi_trend_pullback@v2 | base | USDJPY | H4 | 5Y | 148 | -1.8 | -0.012 ±0.167 | 0.976 | 15.0 |  |
| rsi_trend_pullback@v2 | base | USDJPY | H4 | 10Y | 226 | +4.1 | +0.018 ±0.141 | 1.035 | 15.0 |  |
| rsi_trend_pullback@v2 | base | XAUUSD | H1 | 5Y | 380 | +69.0 | +0.182 ±0.169 | 1.315 | 21.0 |  |
| rsi_trend_pullback@v2 | base | XAUUSD | H1 | 10Y | 733 | +15.0 | +0.020 ±0.112 | 1.034 | 83.7 |  |
| rsi_trend_pullback@v2 | base | XAUUSD | H4 | 5Y | 131 | +1.1 | +0.008 ±0.178 | 1.017 | 16.7 |  |
| rsi_trend_pullback@v2 | base | XAUUSD | H4 | 10Y | 243 | +23.0 | +0.094 ±0.134 | 1.202 | 16.7 |  |
| rsi_trend_pullback@v2 | base | NAS100 | H1 | 5Y | 402 | +0.3 | +0.001 ±0.144 | 1.001 | 30.7 |  |
| rsi_trend_pullback@v2 | base | NAS100 | H1 | 10Y | 824 | -51.0 | -0.062 ±0.092 | 0.901 | 79.7 |  |
| rsi_trend_pullback@v2 | base | NAS100 | H4 | 5Y | 144 | +4.2 | +0.029 ±0.180 | 1.053 | 13.9 |  |
| rsi_trend_pullback@v2 | base | NAS100 | H4 | 10Y | 290 | +7.6 | +0.026 ±0.123 | 1.05 | 14.0 |  |
| rsi_trend_pullback@v2 | base | GER40 | H1 | 5Y | 360 | +9.0 | +0.025 ±0.156 | 1.042 | 28.6 |  |
| rsi_trend_pullback@v2 | base | GER40 | H1 | 10Y | 750 | -80.7 | -0.108 ±0.099 | 0.828 | 121.8 |  |
| rsi_trend_pullback@v2 | base | GER40 | H4 | 5Y | 129 | -13.6 | -0.106 ±0.150 | 0.79 | 23.7 |  |
| rsi_trend_pullback@v2 | base | GER40 | H4 | 10Y | 278 | -29.1 | -0.105 ±0.106 | 0.798 | 32.2 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | EURUSD | H1 | 5Y | 206 | -2.6 | -0.012 ±0.217 | 0.98 | 17.8 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | EURUSD | H1 | 10Y | 373 | +20.5 | +0.055 ±0.168 | 1.089 | 21.5 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | EURUSD | H4 | 5Y | 80 | -1.4 | -0.017 ±0.225 | 0.965 | 7.4 | n<100 |
| rsi_trend_pullback@v2 | +d1_mom12_with | EURUSD | H4 | 10Y | 133 | -6.6 | -0.050 ±0.166 | 0.901 | 8.5 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | GBPUSD | H1 | 5Y | 192 | -17.7 | -0.092 ±0.209 | 0.852 | 36.9 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | GBPUSD | H1 | 10Y | 415 | -33.7 | -0.081 ±0.134 | 0.865 | 40.8 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | GBPUSD | H4 | 5Y | 72 | -15.1 | -0.209 ±0.204 | 0.622 | 23.2 | n<100 |
| rsi_trend_pullback@v2 | +d1_mom12_with | GBPUSD | H4 | 10Y | 149 | -15.6 | -0.105 ±0.153 | 0.798 | 26.4 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | USDJPY | H1 | 5Y | 372 | +7.6 | +0.020 ±0.158 | 1.033 | 25.0 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | USDJPY | H1 | 10Y | 491 | -28.5 | -0.058 ±0.128 | 0.906 | 68.3 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | USDJPY | H4 | 5Y | 130 | -11.2 | -0.086 ±0.169 | 0.839 | 20.1 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | USDJPY | H4 | 10Y | 164 | -16.3 | -0.099 ±0.151 | 0.818 | 20.1 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | XAUUSD | H1 | 5Y | 309 | +59.8 | +0.194 ±0.186 | 1.335 | 20.1 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | XAUUSD | H1 | 10Y | 513 | +15.0 | +0.029 ±0.137 | 1.048 | 65.2 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | XAUUSD | H4 | 5Y | 113 | -0.8 | -0.007 ±0.190 | 0.986 | 19.4 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | XAUUSD | H4 | 10Y | 174 | +12.3 | +0.071 ±0.152 | 1.155 | 19.4 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | NAS100 | H1 | 5Y | 328 | -3.6 | -0.011 ±0.158 | 0.982 | 26.4 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | NAS100 | H1 | 10Y | 652 | -31.5 | -0.048 ±0.104 | 0.922 | 57.7 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | NAS100 | H4 | 5Y | 121 | +1.6 | +0.013 ±0.192 | 1.024 | 15.4 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | NAS100 | H4 | 10Y | 238 | +11.7 | +0.049 ±0.136 | 1.095 | 15.4 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | GER40 | H1 | 5Y | 221 | +23.4 | +0.106 ±0.220 | 1.178 | 15.0 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | GER40 | H1 | 10Y | 487 | -50.7 | -0.104 ±0.127 | 0.836 | 90.7 |  |
| rsi_trend_pullback@v2 | +d1_mom12_with | GER40 | H4 | 5Y | 95 | -19.3 | -0.203 ±0.170 | 0.627 | 23.7 | n<100 |
| rsi_trend_pullback@v2 | +d1_mom12_with | GER40 | H4 | 10Y | 202 | -33.7 | -0.167 ±0.118 | 0.688 | 37.0 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | EURUSD | H1 | 5Y | 143 | -26.1 | -0.183 ±0.201 | 0.719 | 29.6 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | EURUSD | H1 | 10Y | 284 | -39.4 | -0.139 ±0.157 | 0.784 | 50.0 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | EURUSD | H4 | 5Y | 30 | +0.4 | +0.012 ±0.532 | 1.021 | 10.7 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | EURUSD | H4 | 10Y | 60 | +3.4 | +0.056 ±0.350 | 1.101 | 13.5 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | GBPUSD | H1 | 5Y | 168 | -11.6 | -0.069 ±0.202 | 0.882 | 34.0 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | GBPUSD | H1 | 10Y | 256 | +32.8 | +0.128 ±0.212 | 1.226 | 25.2 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | GBPUSD | H4 | 5Y | 40 | -2.2 | -0.055 ±0.351 | 0.899 | 9.1 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | GBPUSD | H4 | 10Y | 74 | +3.6 | +0.048 ±0.257 | 1.098 | 10.4 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | USDJPY | H1 | 5Y | 49 | +23.0 | +0.469 ±0.465 | 1.976 | 4.7 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | USDJPY | H1 | 10Y | 208 | +16.4 | +0.079 ±0.204 | 1.142 | 17.7 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | USDJPY | H4 | 5Y | 21 | +10.6 | +0.506 ±0.544 | 2.299 | 2.9 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | USDJPY | H4 | 10Y | 55 | +21.8 | +0.397 ±0.345 | 1.923 | 3.3 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | XAUUSD | H1 | 5Y | 73 | +7.1 | +0.098 ±0.393 | 1.168 | 15.7 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | XAUUSD | H1 | 10Y | 160 | -3.2 | -0.020 ±0.233 | 0.967 | 36.3 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | XAUUSD | H4 | 5Y | 18 | +1.9 | +0.105 ±0.519 | 1.226 | 3.5 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | XAUUSD | H4 | 10Y | 44 | +6.7 | +0.152 ±0.353 | 1.306 | 5.5 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | NAS100 | H1 | 5Y | 75 | +3.0 | +0.040 ±0.343 | 1.066 | 10.2 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | NAS100 | H1 | 10Y | 85 | +1.4 | +0.017 ±0.308 | 1.028 | 12.0 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | NAS100 | H4 | 5Y | 24 | +1.6 | +0.065 ±0.503 | 1.106 | 5.0 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | NAS100 | H4 | 10Y | 26 | +0.6 | +0.024 ±0.468 | 1.039 | 5.0 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | GER40 | H1 | 5Y | 67 | +1.8 | +0.027 ±0.323 | 1.05 | 9.7 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | GER40 | H1 | 10Y | 178 | +2.8 | +0.016 ±0.194 | 1.029 | 20.9 |  |
| rsi_trend_pullback@v2 | -d1_mom12_with | GER40 | H4 | 5Y | 8 | +6.7 | +0.843 ±0.655 | 6.677 | 0.7 | n<100 |
| rsi_trend_pullback@v2 | -d1_mom12_with | GER40 | H4 | 10Y | 38 | +5.0 | +0.131 ±0.303 | 1.316 | 7.8 | n<100 |
| index_trend_hold@v1 | base | NAS100 | H4 | 5Y | 103 | +5.5 | +0.053 ±0.115 | 1.356 | 2.9 |  |
| index_trend_hold@v1 | base | NAS100 | H4 | 10Y | 217 | +1.4 | +0.007 ±0.076 | 1.037 | 9.0 |  |
| index_trend_hold@v1 | base | US500 | H4 | 5Y | 109 | +2.7 | +0.025 ±0.080 | 1.212 | 3.5 |  |
| index_trend_hold@v1 | base | US500 | H4 | 10Y | 221 | -7.2 | -0.033 ±0.056 | 0.792 | 12.5 |  |
| index_trend_hold@v1 | base | GER40 | H4 | 5Y | 116 | +2.4 | +0.021 ±0.076 | 1.19 | 3.3 |  |
| index_trend_hold@v1 | base | GER40 | H4 | 10Y | 236 | -3.3 | -0.014 ±0.053 | 0.9 | 9.2 |  |
| index_trend_hold@v1 | base | UK100 | H4 | 5Y | 161 | -7.4 | -0.046 ±0.040 | 0.575 | 11.8 |  |
| index_trend_hold@v1 | base | UK100 | H4 | 10Y | 306 | -17.9 | -0.059 ±0.026 | 0.487 | 22.1 |  |
| index_trend_hold@v1 | base | JP225 | H4 | 5Y | 136 | -0.6 | -0.004 ±0.081 | 0.965 | 7.7 |  |
| index_trend_hold@v1 | base | JP225 | H4 | 10Y | 256 | -7.8 | -0.030 ±0.056 | 0.777 | 14.9 |  |
| index_trend_hold@v1 | +d1_mom12_with | NAS100 | H4 | 5Y | 88 | +6.0 | +0.068 ±0.123 | 1.482 | 2.3 | n<100 |
| index_trend_hold@v1 | +d1_mom12_with | NAS100 | H4 | 10Y | 169 | +7.8 | +0.046 ±0.089 | 1.287 | 4.8 |  |
| index_trend_hold@v1 | +d1_mom12_with | US500 | H4 | 5Y | 63 | +3.6 | +0.057 ±0.136 | 1.392 | 2.5 | n<100 |
| index_trend_hold@v1 | +d1_mom12_with | US500 | H4 | 10Y | 170 | -1.3 | -0.007 ±0.069 | 0.953 | 6.3 |  |
| index_trend_hold@v1 | +d1_mom12_with | GER40 | H4 | 5Y | 70 | +3.4 | +0.049 ±0.110 | 1.422 | 1.9 | n<100 |
| index_trend_hold@v1 | +d1_mom12_with | GER40 | H4 | 10Y | 157 | -2.3 | -0.014 ±0.066 | 0.898 | 10.2 |  |
| index_trend_hold@v1 | +d1_mom12_with | UK100 | H4 | 5Y | 119 | -5.4 | -0.045 ±0.052 | 0.614 | 9.5 |  |
| index_trend_hold@v1 | +d1_mom12_with | UK100 | H4 | 10Y | 224 | -15.1 | -0.067 ±0.032 | 0.443 | 19.2 |  |
| index_trend_hold@v1 | +d1_mom12_with | JP225 | H4 | 5Y | 72 | +3.7 | +0.052 ±0.157 | 1.319 | 3.3 | n<100 |
| index_trend_hold@v1 | +d1_mom12_with | JP225 | H4 | 10Y | 151 | +0.3 | +0.002 ±0.094 | 1.011 | 8.0 |  |
| index_trend_hold@v1 | -d1_mom12_with | NAS100 | H4 | 5Y | 15 | -0.6 | -0.043 ±0.156 | 0.713 | 1.7 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | NAS100 | H4 | 10Y | 21 | +0.7 | +0.036 ±0.173 | 1.274 | 1.7 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | US500 | H4 | 5Y | 22 | +0.7 | +0.031 ±0.172 | 1.325 | 1.7 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | US500 | H4 | 10Y | 33 | +1.1 | +0.033 ±0.140 | 1.346 | 2.6 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | GER40 | H4 | 5Y | 19 | +1.6 | +0.087 ±0.207 | 2.126 | 0.8 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | GER40 | H4 | 10Y | 55 | +2.4 | +0.043 ±0.103 | 1.501 | 2.6 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | UK100 | H4 | 5Y | 13 | +0.6 | +0.047 ±0.114 | 1.824 | 0.6 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | UK100 | H4 | 10Y | 73 | -5.0 | -0.068 ±0.049 | 0.426 | 6.1 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | JP225 | H4 | 5Y | 45 | -4.1 | -0.092 ±0.049 | 0.23 | 5.1 | n<100 |
| index_trend_hold@v1 | -d1_mom12_with | JP225 | H4 | 10Y | 77 | -1.6 | -0.021 ±0.081 | 0.808 | 4.3 | n<100 |
