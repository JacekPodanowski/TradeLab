# JOB auto-regime-keltner_breakout-v7 | filter | keltner_breakout@v7 | 2026-10-15 13:01 UTC | 140 runs in 880s
Q: Does keltner_breakout@v7 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v7 | base | 5Y | 3667 | +146.8 | +0.040 ±0.044 | screen ✓ |
| keltner_breakout@v7 | base | 10Y | 6812 | +103.5 | +0.015 ±0.032 |  |
| keltner_breakout@v7 | +vol_calm | 5Y | 720 | +30.5 | +0.042 ±0.107 |  |
| keltner_breakout@v7 | +vol_calm | 10Y | 1427 | +91.2 | +0.064 ±0.079 | screen ✓ |
| keltner_breakout@v7 | -vol_calm | 5Y | 3166 | +138.8 | +0.044 ±0.046 | screen ✓ |
| keltner_breakout@v7 | -vol_calm | 10Y | 5778 | +73.3 | +0.013 ±0.034 |  |
| keltner_breakout@v7 | +vol_expanding | 5Y | 1744 | +12.9 | +0.007 ±0.060 |  |
| keltner_breakout@v7 | +vol_expanding | 10Y | 3149 | -79.7 | -0.025 ±0.044 |  |
| keltner_breakout@v7 | -vol_expanding | 5Y | 2274 | +68.0 | +0.030 ±0.057 | screen ✓ |
| keltner_breakout@v7 | -vol_expanding | 10Y | 4260 | +52.6 | +0.012 ±0.042 |  |
| keltner_breakout@v7 | +d1_uptrend | 5Y | 2332 | +125.0 | +0.054 ±0.057 | screen ✓ |
| keltner_breakout@v7 | +d1_uptrend | 10Y | 4266 | +121.4 | +0.028 ±0.041 | screen ✓ |
| keltner_breakout@v7 | -d1_uptrend | 5Y | 1201 | +3.3 | +0.003 ±0.071 |  |
| keltner_breakout@v7 | -d1_uptrend | 10Y | 2071 | -0.8 | -0.000 ±0.057 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v7 | base | BTCUSD | H1 | 5Y | 538 | +88.5 | +0.164 ±0.129 | 1.333 | 24.6 |  |
| keltner_breakout@v7 | base | BTCUSD | H1 | 10Y | 892 | +113.6 | +0.127 ±0.109 | 1.231 | 26.7 | ! |
| keltner_breakout@v7 | base | BTCUSD | H4 | 5Y | 160 | +45.0 | +0.281 ±0.257 | 1.554 | 8.2 |  |
| keltner_breakout@v7 | base | BTCUSD | H4 | 10Y | 292 | +76.5 | +0.262 ±0.195 | 1.489 | 10.0 | ! |
| keltner_breakout@v7 | base | XAUUSD | H1 | 5Y | 554 | -4.2 | -0.008 ±0.107 | 0.986 | 48.8 |  |
| keltner_breakout@v7 | base | XAUUSD | H1 | 10Y | 1049 | -7.6 | -0.007 ±0.079 | 0.987 | 54.8 |  |
| keltner_breakout@v7 | base | XAUUSD | H4 | 5Y | 174 | +2.0 | +0.011 ±0.172 | 1.024 | 20.2 |  |
| keltner_breakout@v7 | base | XAUUSD | H4 | 10Y | 322 | +5.6 | +0.017 ±0.127 | 1.035 | 21.0 |  |
| keltner_breakout@v7 | base | NAS100 | H1 | 5Y | 626 | +57.0 | +0.091 ±0.107 | 1.171 | 28.9 |  |
| keltner_breakout@v7 | base | NAS100 | H1 | 10Y | 1237 | -26.5 | -0.021 ±0.072 | 0.962 | 96.6 |  |
| keltner_breakout@v7 | base | NAS100 | H4 | 5Y | 212 | -17.8 | -0.084 ±0.132 | 0.828 | 22.9 |  |
| keltner_breakout@v7 | base | NAS100 | H4 | 10Y | 388 | -41.1 | -0.106 ±0.100 | 0.795 | 44.4 |  |
| keltner_breakout@v7 | base | XTIUSD | H1 | 5Y | 563 | -57.6 | -0.102 ±0.097 | 0.817 | 62.4 |  |
| keltner_breakout@v7 | base | XTIUSD | H1 | 10Y | 972 | -86.5 | -0.089 ±0.077 | 0.845 | 97.5 | ! |
| keltner_breakout@v7 | base | XTIUSD | H4 | 5Y | 149 | -26.8 | -0.180 ±0.182 | 0.686 | 38.8 |  |
| keltner_breakout@v7 | base | XTIUSD | H4 | 10Y | 283 | -18.3 | -0.065 ±0.132 | 0.878 | 41.4 | ! |
| keltner_breakout@v7 | base | GER40 | H1 | 5Y | 519 | +65.0 | +0.125 ±0.134 | 1.235 | 16.3 |  |
| keltner_breakout@v7 | base | GER40 | H1 | 10Y | 1046 | +77.1 | +0.074 ±0.089 | 1.13 | 34.0 |  |
| keltner_breakout@v7 | base | GER40 | H4 | 5Y | 172 | -4.2 | -0.024 ±0.162 | 0.953 | 22.8 |  |
| keltner_breakout@v7 | base | GER40 | H4 | 10Y | 331 | +10.9 | +0.033 ±0.136 | 1.064 | 27.8 |  |
| keltner_breakout@v7 | +vol_calm | BTCUSD | H1 | 5Y | 100 | +0.3 | +0.003 ±0.286 | 1.004 | 13.4 |  |
| keltner_breakout@v7 | +vol_calm | BTCUSD | H1 | 10Y | 200 | +10.2 | +0.051 ±0.220 | 1.087 | 14.7 | ! |
| keltner_breakout@v7 | +vol_calm | BTCUSD | H4 | 5Y | 41 | +6.4 | +0.155 ±0.628 | 1.233 | 9.3 | n<100 |
| keltner_breakout@v7 | +vol_calm | BTCUSD | H4 | 10Y | 95 | +15.9 | +0.167 ±0.386 | 1.26 | 10.8 | n<100 ! |
| keltner_breakout@v7 | +vol_calm | XAUUSD | H1 | 5Y | 79 | +18.4 | +0.234 ±0.391 | 1.409 | 16.3 | n<100 |
| keltner_breakout@v7 | +vol_calm | XAUUSD | H1 | 10Y | 152 | +29.9 | +0.196 ±0.274 | 1.333 | 20.8 |  |
| keltner_breakout@v7 | +vol_calm | XAUUSD | H4 | 5Y | 25 | -6.7 | -0.267 ±0.402 | 0.551 | 13.0 | n<100 |
| keltner_breakout@v7 | +vol_calm | XAUUSD | H4 | 10Y | 49 | +9.9 | +0.202 ±0.439 | 1.37 | 14.0 | n<100 |
| keltner_breakout@v7 | +vol_calm | NAS100 | H1 | 5Y | 143 | -4.7 | -0.033 ±0.215 | 0.946 | 27.2 |  |
| keltner_breakout@v7 | +vol_calm | NAS100 | H1 | 10Y | 290 | -17.0 | -0.059 ±0.154 | 0.904 | 27.2 |  |
| keltner_breakout@v7 | +vol_calm | NAS100 | H4 | 5Y | 49 | -5.0 | -0.103 ±0.271 | 0.797 | 7.9 | n<100 |
| keltner_breakout@v7 | +vol_calm | NAS100 | H4 | 10Y | 103 | -10.5 | -0.102 ±0.178 | 0.798 | 11.8 |  |
| keltner_breakout@v7 | +vol_calm | XTIUSD | H1 | 5Y | 105 | +1.5 | +0.015 ±0.277 | 1.024 | 17.7 |  |
| keltner_breakout@v7 | +vol_calm | XTIUSD | H1 | 10Y | 181 | +8.1 | +0.045 ±0.226 | 1.073 | 31.8 | ! |
| keltner_breakout@v7 | +vol_calm | XTIUSD | H4 | 5Y | 24 | -15.3 | -0.636 ±0.225 | 0.107 | 15.3 | n<100 |
| keltner_breakout@v7 | +vol_calm | XTIUSD | H4 | 10Y | 48 | -7.3 | -0.152 ±0.294 | 0.726 | 16.4 | n<100 ! |
| keltner_breakout@v7 | +vol_calm | GER40 | H1 | 5Y | 112 | +23.8 | +0.213 ±0.308 | 1.412 | 10.2 |  |
| keltner_breakout@v7 | +vol_calm | GER40 | H1 | 10Y | 237 | +35.8 | +0.151 ±0.211 | 1.255 | 21.4 |  |
| keltner_breakout@v7 | +vol_calm | GER40 | H4 | 5Y | 42 | +11.7 | +0.279 ±0.379 | 1.668 | 7.0 | n<100 |
| keltner_breakout@v7 | +vol_calm | GER40 | H4 | 10Y | 72 | +16.2 | +0.225 ±0.290 | 1.488 | 7.7 | n<100 |
| keltner_breakout@v7 | -vol_calm | BTCUSD | H1 | 5Y | 469 | +90.5 | +0.193 ±0.139 | 1.404 | 15.5 |  |
| keltner_breakout@v7 | -vol_calm | BTCUSD | H1 | 10Y | 752 | +91.6 | +0.122 ±0.118 | 1.222 | 32.2 | ! |
| keltner_breakout@v7 | -vol_calm | BTCUSD | H4 | 5Y | 121 | +40.3 | +0.333 ±0.276 | 1.727 | 5.2 |  |
| keltner_breakout@v7 | -vol_calm | BTCUSD | H4 | 10Y | 206 | +76.9 | +0.373 ±0.230 | 1.778 | 6.6 | ! |
| keltner_breakout@v7 | -vol_calm | XAUUSD | H1 | 5Y | 506 | -20.9 | -0.041 ±0.104 | 0.925 | 45.2 |  |
| keltner_breakout@v7 | -vol_calm | XAUUSD | H1 | 10Y | 954 | -31.1 | -0.033 ±0.079 | 0.942 | 56.1 |  |
| keltner_breakout@v7 | -vol_calm | XAUUSD | H4 | 5Y | 153 | +9.4 | +0.061 ±0.189 | 1.132 | 14.6 |  |
| keltner_breakout@v7 | -vol_calm | XAUUSD | H4 | 10Y | 280 | +3.5 | +0.013 ±0.129 | 1.027 | 15.9 |  |
| keltner_breakout@v7 | -vol_calm | NAS100 | H1 | 5Y | 525 | +60.5 | +0.115 ±0.118 | 1.223 | 24.6 |  |
| keltner_breakout@v7 | -vol_calm | NAS100 | H1 | 10Y | 1024 | -2.7 | -0.003 ±0.079 | 0.995 | 78.9 |  |
| keltner_breakout@v7 | -vol_calm | NAS100 | H4 | 5Y | 172 | -14.3 | -0.083 ±0.147 | 0.829 | 21.4 |  |
| keltner_breakout@v7 | -vol_calm | NAS100 | H4 | 10Y | 302 | -32.2 | -0.107 ±0.115 | 0.793 | 39.3 |  |
| keltner_breakout@v7 | -vol_calm | XTIUSD | H1 | 5Y | 501 | -55.9 | -0.112 ±0.097 | 0.796 | 63.9 |  |
| keltner_breakout@v7 | -vol_calm | XTIUSD | H1 | 10Y | 859 | -81.3 | -0.095 ±0.080 | 0.833 | 88.1 | ! |
| keltner_breakout@v7 | -vol_calm | XTIUSD | H4 | 5Y | 127 | -14.5 | -0.114 ±0.208 | 0.796 | 26.8 |  |
| keltner_breakout@v7 | -vol_calm | XTIUSD | H4 | 10Y | 241 | -15.5 | -0.065 ±0.145 | 0.879 | 29.6 | ! |
| keltner_breakout@v7 | -vol_calm | GER40 | H1 | 5Y | 451 | +51.2 | +0.114 ±0.144 | 1.207 | 19.7 |  |
| keltner_breakout@v7 | -vol_calm | GER40 | H1 | 10Y | 885 | +60.5 | +0.068 ±0.095 | 1.122 | 28.1 |  |
| keltner_breakout@v7 | -vol_calm | GER40 | H4 | 5Y | 141 | -7.5 | -0.053 ±0.169 | 0.898 | 19.8 |  |
| keltner_breakout@v7 | -vol_calm | GER40 | H4 | 10Y | 275 | +3.6 | +0.013 ±0.147 | 1.026 | 24.1 |  |
| keltner_breakout@v7 | +vol_expanding | BTCUSD | H1 | 5Y | 270 | +60.1 | +0.223 ±0.170 | 1.493 | 10.2 |  |
| keltner_breakout@v7 | +vol_expanding | BTCUSD | H1 | 10Y | 429 | +35.7 | +0.083 ±0.139 | 1.154 | 31.5 | ! |
| keltner_breakout@v7 | +vol_expanding | BTCUSD | H4 | 5Y | 62 | +1.0 | +0.016 ±0.304 | 1.03 | 7.6 | n<100 |
| keltner_breakout@v7 | +vol_expanding | BTCUSD | H4 | 10Y | 115 | +12.3 | +0.107 ±0.259 | 1.21 | 10.3 | ! |
| keltner_breakout@v7 | +vol_expanding | XAUUSD | H1 | 5Y | 297 | -21.4 | -0.072 ±0.135 | 0.869 | 27.6 |  |
| keltner_breakout@v7 | +vol_expanding | XAUUSD | H1 | 10Y | 534 | -15.8 | -0.030 ±0.100 | 0.945 | 27.6 |  |
| keltner_breakout@v7 | +vol_expanding | XAUUSD | H4 | 5Y | 75 | +8.4 | +0.112 ±0.252 | 1.267 | 9.0 | n<100 |
| keltner_breakout@v7 | +vol_expanding | XAUUSD | H4 | 10Y | 128 | -0.5 | -0.004 ±0.177 | 0.991 | 16.5 |  |
| keltner_breakout@v7 | +vol_expanding | NAS100 | H1 | 5Y | 316 | +17.8 | +0.056 ±0.147 | 1.108 | 24.8 |  |
| keltner_breakout@v7 | +vol_expanding | NAS100 | H1 | 10Y | 601 | -35.3 | -0.059 ±0.101 | 0.895 | 69.5 |  |
| keltner_breakout@v7 | +vol_expanding | NAS100 | H4 | 5Y | 76 | -14.0 | -0.184 ±0.181 | 0.61 | 14.0 | n<100 |
| keltner_breakout@v7 | +vol_expanding | NAS100 | H4 | 10Y | 146 | -16.9 | -0.116 ±0.167 | 0.771 | 17.0 |  |
| keltner_breakout@v7 | +vol_expanding | XTIUSD | H1 | 5Y | 278 | -35.8 | -0.129 ±0.127 | 0.755 | 38.8 |  |
| keltner_breakout@v7 | +vol_expanding | XTIUSD | H1 | 10Y | 479 | -56.8 | -0.119 ±0.102 | 0.782 | 61.3 | ! |
| keltner_breakout@v7 | +vol_expanding | XTIUSD | H4 | 5Y | 59 | -0.2 | -0.004 ±0.383 | 0.993 | 13.7 | n<100 |
| keltner_breakout@v7 | +vol_expanding | XTIUSD | H4 | 10Y | 113 | -7.2 | -0.063 ±0.242 | 0.886 | 23.5 | ! |
| keltner_breakout@v7 | +vol_expanding | GER40 | H1 | 5Y | 245 | +15.0 | +0.061 ±0.182 | 1.114 | 15.8 |  |
| keltner_breakout@v7 | +vol_expanding | GER40 | H1 | 10Y | 473 | +14.6 | +0.031 ±0.119 | 1.057 | 17.4 |  |
| keltner_breakout@v7 | +vol_expanding | GER40 | H4 | 5Y | 66 | -18.0 | -0.272 ±0.241 | 0.563 | 21.4 | n<100 |
| keltner_breakout@v7 | +vol_expanding | GER40 | H4 | 10Y | 131 | -9.8 | -0.075 ±0.244 | 0.866 | 25.2 |  |
| keltner_breakout@v7 | -vol_expanding | BTCUSD | H1 | 5Y | 321 | +39.1 | +0.122 ±0.182 | 1.23 | 27.1 |  |
| keltner_breakout@v7 | -vol_expanding | BTCUSD | H1 | 10Y | 557 | +79.0 | +0.142 ±0.149 | 1.252 | 35.0 | ! |
| keltner_breakout@v7 | -vol_expanding | BTCUSD | H4 | 5Y | 113 | +37.3 | +0.330 ±0.329 | 1.627 | 7.4 |  |
| keltner_breakout@v7 | -vol_expanding | BTCUSD | H4 | 10Y | 197 | +61.5 | +0.312 ±0.250 | 1.564 | 13.1 | ! |
| keltner_breakout@v7 | -vol_expanding | XAUUSD | H1 | 5Y | 321 | +11.8 | +0.037 ±0.149 | 1.066 | 45.8 |  |
| keltner_breakout@v7 | -vol_expanding | XAUUSD | H1 | 10Y | 634 | -15.7 | -0.025 ±0.106 | 0.959 | 71.4 |  |
| keltner_breakout@v7 | -vol_expanding | XAUUSD | H4 | 5Y | 108 | -6.8 | -0.063 ±0.222 | 0.881 | 23.8 |  |
| keltner_breakout@v7 | -vol_expanding | XAUUSD | H4 | 10Y | 209 | +6.2 | +0.030 ±0.166 | 1.059 | 23.8 |  |
| keltner_breakout@v7 | -vol_expanding | NAS100 | H1 | 5Y | 385 | +29.3 | +0.076 ±0.140 | 1.135 | 25.0 |  |
| keltner_breakout@v7 | -vol_expanding | NAS100 | H1 | 10Y | 769 | -18.1 | -0.024 ±0.094 | 0.96 | 54.6 |  |
| keltner_breakout@v7 | -vol_expanding | NAS100 | H4 | 5Y | 143 | -3.9 | -0.027 ±0.171 | 0.943 | 13.5 |  |
| keltner_breakout@v7 | -vol_expanding | NAS100 | H4 | 10Y | 252 | -26.0 | -0.103 ±0.120 | 0.8 | 33.5 |  |
| keltner_breakout@v7 | -vol_expanding | XTIUSD | H1 | 5Y | 360 | -62.3 | -0.173 ±0.121 | 0.719 | 68.3 |  |
| keltner_breakout@v7 | -vol_expanding | XTIUSD | H1 | 10Y | 612 | -74.3 | -0.121 ±0.099 | 0.803 | 101.7 | ! |
| keltner_breakout@v7 | -vol_expanding | XTIUSD | H4 | 5Y | 94 | -31.1 | -0.331 ±0.161 | 0.442 | 32.2 | n<100 |
| keltner_breakout@v7 | -vol_expanding | XTIUSD | H4 | 10Y | 176 | -20.0 | -0.114 ±0.145 | 0.787 | 32.2 | ! |
| keltner_breakout@v7 | -vol_expanding | GER40 | H1 | 5Y | 319 | +44.7 | +0.140 ±0.176 | 1.261 | 17.9 |  |
| keltner_breakout@v7 | -vol_expanding | GER40 | H1 | 10Y | 648 | +45.3 | +0.070 ±0.118 | 1.118 | 34.9 |  |
| keltner_breakout@v7 | -vol_expanding | GER40 | H4 | 5Y | 110 | +10.0 | +0.091 ±0.208 | 1.192 | 11.6 |  |
| keltner_breakout@v7 | -vol_expanding | GER40 | H4 | 10Y | 206 | +14.7 | +0.071 ±0.155 | 1.143 | 25.1 |  |
| keltner_breakout@v7 | +d1_uptrend | BTCUSD | H1 | 5Y | 283 | +48.3 | +0.171 ±0.200 | 1.332 | 22.2 |  |
| keltner_breakout@v7 | +d1_uptrend | BTCUSD | H1 | 10Y | 466 | +62.4 | +0.134 ±0.151 | 1.251 | 23.5 | ! |
| keltner_breakout@v7 | +d1_uptrend | BTCUSD | H4 | 5Y | 84 | +32.8 | +0.390 ±0.382 | 1.714 | 7.4 | n<100 |
| keltner_breakout@v7 | +d1_uptrend | BTCUSD | H4 | 10Y | 156 | +52.5 | +0.336 ±0.262 | 1.645 | 7.4 | ! |
| keltner_breakout@v7 | +d1_uptrend | XAUUSD | H1 | 5Y | 443 | -13.9 | -0.031 ±0.112 | 0.942 | 60.5 |  |
| keltner_breakout@v7 | +d1_uptrend | XAUUSD | H1 | 10Y | 737 | +20.0 | +0.027 ±0.094 | 1.05 | 60.5 |  |
| keltner_breakout@v7 | +d1_uptrend | XAUUSD | H4 | 5Y | 144 | -4.1 | -0.029 ±0.175 | 0.939 | 22.5 |  |
| keltner_breakout@v7 | +d1_uptrend | XAUUSD | H4 | 10Y | 229 | +8.3 | +0.036 ±0.151 | 1.076 | 22.5 |  |
| keltner_breakout@v7 | +d1_uptrend | NAS100 | H1 | 5Y | 466 | +28.7 | +0.062 ±0.127 | 1.114 | 27.5 |  |
| keltner_breakout@v7 | +d1_uptrend | NAS100 | H1 | 10Y | 927 | -28.2 | -0.030 ±0.083 | 0.946 | 73.2 |  |
| keltner_breakout@v7 | +d1_uptrend | NAS100 | H4 | 5Y | 158 | -10.2 | -0.065 ±0.164 | 0.872 | 15.8 |  |
| keltner_breakout@v7 | +d1_uptrend | NAS100 | H4 | 10Y | 284 | -13.0 | -0.046 ±0.125 | 0.91 | 18.4 |  |
| keltner_breakout@v7 | +d1_uptrend | XTIUSD | H1 | 5Y | 167 | -19.1 | -0.114 ±0.171 | 0.799 | 23.7 |  |
| keltner_breakout@v7 | +d1_uptrend | XTIUSD | H1 | 10Y | 404 | -31.6 | -0.078 ±0.123 | 0.863 | 60.1 | ! |
| keltner_breakout@v7 | +d1_uptrend | XTIUSD | H4 | 5Y | 47 | -2.1 | -0.045 ±0.436 | 0.925 | 16.9 | n<100 |
| keltner_breakout@v7 | +d1_uptrend | XTIUSD | H4 | 10Y | 126 | -11.4 | -0.091 ±0.213 | 0.839 | 26.6 | ! |
| keltner_breakout@v7 | +d1_uptrend | GER40 | H1 | 5Y | 407 | +56.0 | +0.138 ±0.156 | 1.253 | 16.3 |  |
| keltner_breakout@v7 | +d1_uptrend | GER40 | H1 | 10Y | 707 | +52.4 | +0.074 ±0.111 | 1.13 | 30.1 |  |
| keltner_breakout@v7 | +d1_uptrend | GER40 | H4 | 5Y | 133 | +8.7 | +0.065 ±0.192 | 1.132 | 13.1 |  |
| keltner_breakout@v7 | +d1_uptrend | GER40 | H4 | 10Y | 230 | +10.1 | +0.044 ±0.168 | 1.085 | 16.4 |  |
| keltner_breakout@v7 | -d1_uptrend | BTCUSD | H1 | 5Y | 206 | +13.6 | +0.066 ±0.169 | 1.134 | 24.4 |  |
| keltner_breakout@v7 | -d1_uptrend | BTCUSD | H1 | 10Y | 368 | +46.8 | +0.127 ±0.164 | 1.231 | 24.4 | ! |
| keltner_breakout@v7 | -d1_uptrend | BTCUSD | H4 | 5Y | 58 | +8.0 | +0.137 ±0.421 | 1.279 | 8.2 | n<100 |
| keltner_breakout@v7 | -d1_uptrend | BTCUSD | H4 | 10Y | 119 | +20.4 | +0.171 ±0.313 | 1.311 | 10.0 | ! |
| keltner_breakout@v7 | -d1_uptrend | XAUUSD | H1 | 5Y | 119 | +7.6 | +0.064 ±0.279 | 1.108 | 19.8 |  |
| keltner_breakout@v7 | -d1_uptrend | XAUUSD | H1 | 10Y | 242 | -22.1 | -0.091 ±0.168 | 0.854 | 48.9 |  |
| keltner_breakout@v7 | -d1_uptrend | XAUUSD | H4 | 5Y | 34 | +11.7 | +0.346 ±0.514 | 1.701 | 10.4 | n<100 |
| keltner_breakout@v7 | -d1_uptrend | XAUUSD | H4 | 10Y | 76 | +3.2 | +0.042 ±0.271 | 1.081 | 18.0 | n<100 |
| keltner_breakout@v7 | -d1_uptrend | NAS100 | H1 | 5Y | 164 | +25.1 | +0.153 ±0.194 | 1.299 | 11.3 |  |
| keltner_breakout@v7 | -d1_uptrend | NAS100 | H1 | 10Y | 216 | +16.4 | +0.076 ±0.161 | 1.147 | 13.0 |  |
| keltner_breakout@v7 | -d1_uptrend | NAS100 | H4 | 5Y | 54 | -7.5 | -0.140 ±0.195 | 0.681 | 8.5 | n<100 |
| keltner_breakout@v7 | -d1_uptrend | NAS100 | H4 | 10Y | 74 | -13.8 | -0.186 ±0.166 | 0.605 | 13.9 | n<100 |
| keltner_breakout@v7 | -d1_uptrend | XTIUSD | H1 | 5Y | 330 | -38.9 | -0.118 ±0.124 | 0.789 | 39.1 |  |
| keltner_breakout@v7 | -d1_uptrend | XTIUSD | H1 | 10Y | 502 | -58.6 | -0.117 ±0.103 | 0.798 | 61.2 | ! |
| keltner_breakout@v7 | -d1_uptrend | XTIUSD | H4 | 5Y | 80 | -16.4 | -0.204 ±0.202 | 0.629 | 17.3 | n<100 |
| keltner_breakout@v7 | -d1_uptrend | XTIUSD | H4 | 10Y | 136 | -7.5 | -0.055 ±0.173 | 0.889 | 20.3 | ! |
| keltner_breakout@v7 | -d1_uptrend | GER40 | H1 | 5Y | 115 | +13.1 | +0.114 ±0.253 | 1.232 | 7.7 |  |
| keltner_breakout@v7 | -d1_uptrend | GER40 | H1 | 10Y | 253 | +11.7 | +0.046 ±0.163 | 1.085 | 30.0 |  |
| keltner_breakout@v7 | -d1_uptrend | GER40 | H4 | 5Y | 41 | -13.1 | -0.318 ±0.265 | 0.446 | 15.4 | n<100 |
| keltner_breakout@v7 | -d1_uptrend | GER40 | H4 | 10Y | 85 | +2.7 | +0.032 ±0.253 | 1.066 | 18.1 | n<100 |

Data warnings:
- keltner_breakout@v7|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|+vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|+vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|+vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|-vol_calm|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|-vol_calm|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|-vol_calm|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|+vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|+vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|+vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|-vol_expanding|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|-vol_expanding|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|-vol_expanding|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|+d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|+d1_uptrend|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|+d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|-d1_uptrend|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|-d1_uptrend|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|-d1_uptrend|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
