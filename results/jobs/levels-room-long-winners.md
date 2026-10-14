# JOB levels-room-long-winners | filter | keltner_breakout@v6, golden_master@v7, ger40_h1_dual_ma_long_trend@v6 | 2026-10-14 12:51 UTC | 120 runs in 354s
Q: Do the long-only winners do better with 2 ATR of room to the next resistance, or right after breaking a 3-touch level?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| keltner_breakout@v6 | base | 5Y | 1860 | +176.7 | +0.095 ±0.062 | screen ✓ |
| keltner_breakout@v6 | base | 10Y | 3454 | +251.0 | +0.073 ±0.046 | screen ✓ |
| keltner_breakout@v6 | +room_2atr | 5Y | 98 | -0.7 | -0.008 | n<100 |
| keltner_breakout@v6 | +room_2atr | 10Y | 188 | -14.3 | -0.076 ±0.172 |  |
| keltner_breakout@v6 | -room_2atr | 5Y | 1137 | +65.1 | +0.057 ±0.080 | screen ✓ |
| keltner_breakout@v6 | -room_2atr | 10Y | 2054 | +66.1 | +0.032 ±0.058 | screen ✓ |
| keltner_breakout@v6 | +broke_strong | 5Y | 216 | +8.6 | +0.040 ±0.175 |  |
| keltner_breakout@v6 | +broke_strong | 10Y | 374 | +17.7 | +0.047 ±0.124 |  |
| keltner_breakout@v6 | -broke_strong | 5Y | 1735 | +166.4 | +0.096 ±0.064 | screen ✓ |
| keltner_breakout@v6 | -broke_strong | 10Y | 3222 | +214.4 | +0.067 ±0.047 | screen ✓ |
| golden_master@v7 | base | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | +room_2atr | 5Y | 10 | +5.0 | +0.499 ±1.181 | n<100 |
| golden_master@v7 | +room_2atr | 10Y | 18 | +4.1 | +0.227 ±0.774 | n<100 |
| golden_master@v7 | -room_2atr | 5Y | 222 | +76.0 | +0.342 ±0.211 | screen ✓ |
| golden_master@v7 | -room_2atr | 10Y | 419 | +48.1 | +0.115 ±0.144 | screen ✓ |
| golden_master@v7 | +broke_strong | 5Y | 42 | +16.9 | +0.403 ±0.508 | n<100 screen ✓ |
| golden_master@v7 | +broke_strong | 10Y | 74 | -3.0 | -0.041 ±0.336 | n<100 |
| golden_master@v7 | -broke_strong | 5Y | 190 | +59.1 | +0.311 ±0.226 | screen ✓ |
| golden_master@v7 | -broke_strong | 10Y | 365 | +50.5 | +0.138 ±0.155 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +room_2atr | 5Y | 7 | -3.4 | -0.480 ±0.697 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +room_2atr | 10Y | 24 | +4.4 | +0.183 ±0.449 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -room_2atr | 5Y | 360 | +81.8 | +0.227 ±0.127 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -room_2atr | 10Y | 736 | +88.1 | +0.120 ±0.081 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +broke_strong | 5Y | 65 | +23.0 | +0.354 ±0.339 | n<100 screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +broke_strong | 10Y | 131 | +49.1 | +0.375 ±0.223 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -broke_strong | 5Y | 412 | +68.7 | +0.167 ±0.113 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -broke_strong | 10Y | 819 | +70.3 | +0.086 ±0.073 | screen ✓ |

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
| keltner_breakout@v6 | +room_2atr | BTCUSD | H1 | 5Y | 11 | +4.0 | +0.361 ±0.664 | 1.85 | 2.3 | n<100 |
| keltner_breakout@v6 | +room_2atr | BTCUSD | H1 | 10Y | 27 | +4.7 | +0.174 ±0.434 | 1.372 | 4.7 | n<100 ! |
| keltner_breakout@v6 | +room_2atr | BTCUSD | H4 | 5Y | 10 | +4.9 | +0.494 ±1.561 | 1.83 | 3.2 | n<100 |
| keltner_breakout@v6 | +room_2atr | BTCUSD | H4 | 10Y | 14 | +4.0 | +0.285 ±1.119 | 1.515 | 5.0 | n<100 ! |
| keltner_breakout@v6 | +room_2atr | XAUUSD | H1 | 5Y | 24 | -13.4 | -0.556 ±0.310 | 0.24 | 13.6 | n<100 |
| keltner_breakout@v6 | +room_2atr | XAUUSD | H1 | 10Y | 47 | -16.4 | -0.349 ±0.256 | 0.447 | 18.4 | n<100 |
| keltner_breakout@v6 | +room_2atr | XAUUSD | H4 | 5Y | 12 | +0.1 | +0.009 ±0.753 | 1.018 | 4.9 | n<100 |
| keltner_breakout@v6 | +room_2atr | XAUUSD | H4 | 10Y | 15 | -0.0 | -0.001 ±0.598 | 0.997 | 4.9 | n<100 |
| keltner_breakout@v6 | +room_2atr | NAS100 | H1 | 5Y | 11 | -0.7 | -0.067 ±0.434 | 0.83 | 1.6 | n<100 |
| keltner_breakout@v6 | +room_2atr | NAS100 | H1 | 10Y | 23 | -6.2 | -0.269 ±0.279 | 0.471 | 7.0 | n<100 |
| keltner_breakout@v6 | +room_2atr | NAS100 | H4 | 5Y | 1 | -0.7 | -0.725 | 0.0 | 0.7 | n<100 |
| keltner_breakout@v6 | +room_2atr | NAS100 | H4 | 10Y | 6 | -2.7 | -0.451 ±0.545 | 0.3 | 2.7 | n<100 |
| keltner_breakout@v6 | +room_2atr | XTIUSD | H1 | 5Y | 14 | -5.6 | -0.401 ±0.614 | 0.454 | 9.7 | n<100 |
| keltner_breakout@v6 | +room_2atr | XTIUSD | H1 | 10Y | 22 | -3.6 | -0.166 ±0.446 | 0.695 | 9.7 | n<100 ! |
| keltner_breakout@v6 | +room_2atr | XTIUSD | H4 | 5Y | 4 | -2.0 | -0.510 ±0.353 | 0.0 | 2.0 | n<100 |
| keltner_breakout@v6 | +room_2atr | XTIUSD | H4 | 10Y | 4 | -2.0 | -0.510 ±0.353 | 0.0 | 2.0 | n<100 ! |
| keltner_breakout@v6 | +room_2atr | GER40 | H1 | 5Y | 11 | +12.7 | +1.154 ±1.236 | 3.862 | 1.7 | n<100 |
| keltner_breakout@v6 | +room_2atr | GER40 | H1 | 10Y | 28 | +9.8 | +0.352 ±0.608 | 1.63 | 6.4 | n<100 |
| keltner_breakout@v6 | +room_2atr | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| keltner_breakout@v6 | +room_2atr | GER40 | H4 | 10Y | 2 | -1.8 | -0.910 ±0.168 | 0.0 | 1.8 | n<100 |
| keltner_breakout@v6 | -room_2atr | BTCUSD | H1 | 5Y | 196 | +28.1 | +0.143 ±0.234 | 1.273 | 15.6 |  |
| keltner_breakout@v6 | -room_2atr | BTCUSD | H1 | 10Y | 311 | +18.4 | +0.059 ±0.180 | 1.107 | 17.6 | ! |
| keltner_breakout@v6 | -room_2atr | BTCUSD | H4 | 5Y | 47 | +37.3 | +0.795 ±0.630 | 2.574 | 4.9 | n<100 |
| keltner_breakout@v6 | -room_2atr | BTCUSD | H4 | 10Y | 89 | +42.1 | +0.473 ±0.409 | 1.853 | 9.8 | n<100 ! |
| keltner_breakout@v6 | -room_2atr | XAUUSD | H1 | 5Y | 175 | +2.4 | +0.014 ±0.196 | 1.025 | 18.1 |  |
| keltner_breakout@v6 | -room_2atr | XAUUSD | H1 | 10Y | 330 | +0.6 | +0.002 ±0.142 | 1.003 | 31.5 |  |
| keltner_breakout@v6 | -room_2atr | XAUUSD | H4 | 5Y | 46 | -1.6 | -0.035 ±0.354 | 0.929 | 10.5 | n<100 |
| keltner_breakout@v6 | -room_2atr | XAUUSD | H4 | 10Y | 102 | +6.4 | +0.063 ±0.242 | 1.129 | 12.9 |  |
| keltner_breakout@v6 | -room_2atr | NAS100 | H1 | 5Y | 195 | +42.7 | +0.219 ±0.216 | 1.431 | 18.4 |  |
| keltner_breakout@v6 | -room_2atr | NAS100 | H1 | 10Y | 359 | +44.7 | +0.125 ±0.145 | 1.245 | 18.4 |  |
| keltner_breakout@v6 | -room_2atr | NAS100 | H4 | 5Y | 52 | +4.5 | +0.087 ±0.248 | 1.228 | 8.1 | n<100 |
| keltner_breakout@v6 | -room_2atr | NAS100 | H4 | 10Y | 85 | +8.9 | +0.104 ±0.207 | 1.252 | 8.1 | n<100 |
| keltner_breakout@v6 | -room_2atr | XTIUSD | H1 | 5Y | 183 | -25.1 | -0.137 ±0.149 | 0.749 | 35.0 |  |
| keltner_breakout@v6 | -room_2atr | XTIUSD | H1 | 10Y | 302 | -40.3 | -0.134 ±0.123 | 0.764 | 54.7 | ! |
| keltner_breakout@v6 | -room_2atr | XTIUSD | H4 | 5Y | 37 | -1.6 | -0.044 ±0.295 | 0.91 | 5.0 | n<100 |
| keltner_breakout@v6 | -room_2atr | XTIUSD | H4 | 10Y | 67 | -0.1 | -0.001 ±0.225 | 0.998 | 9.3 | n<100 ! |
| keltner_breakout@v6 | -room_2atr | GER40 | H1 | 5Y | 160 | -20.3 | -0.127 ±0.182 | 0.776 | 21.6 |  |
| keltner_breakout@v6 | -room_2atr | GER40 | H1 | 10Y | 324 | -12.8 | -0.039 ±0.136 | 0.93 | 23.4 |  |
| keltner_breakout@v6 | -room_2atr | GER40 | H4 | 5Y | 46 | -1.4 | -0.030 ±0.304 | 0.941 | 9.3 | n<100 |
| keltner_breakout@v6 | -room_2atr | GER40 | H4 | 10Y | 85 | -1.8 | -0.021 ±0.206 | 0.956 | 16.5 | n<100 |
| keltner_breakout@v6 | +broke_strong | BTCUSD | H1 | 5Y | 41 | +9.4 | +0.229 ±0.503 | 1.463 | 6.7 | n<100 |
| keltner_breakout@v6 | +broke_strong | BTCUSD | H1 | 10Y | 64 | +7.5 | +0.118 ±0.360 | 1.239 | 6.7 | n<100 ! |
| keltner_breakout@v6 | +broke_strong | BTCUSD | H4 | 5Y | 7 | +5.3 | +0.759 ±1.826 | 2.295 | 2.1 | n<100 |
| keltner_breakout@v6 | +broke_strong | BTCUSD | H4 | 10Y | 11 | +2.9 | +0.266 ±1.222 | 1.382 | 2.4 | n<100 ! |
| keltner_breakout@v6 | +broke_strong | XAUUSD | H1 | 5Y | 30 | +0.5 | +0.017 ±0.486 | 1.028 | 6.2 | n<100 |
| keltner_breakout@v6 | +broke_strong | XAUUSD | H1 | 10Y | 52 | -2.3 | -0.044 ±0.329 | 0.923 | 7.2 | n<100 |
| keltner_breakout@v6 | +broke_strong | XAUUSD | H4 | 5Y | 4 | +2.7 | +0.668 ±1.903 | 2.892 | 1.4 | n<100 |
| keltner_breakout@v6 | +broke_strong | XAUUSD | H4 | 10Y | 15 | +2.0 | +0.132 ±0.614 | 1.289 | 5.1 | n<100 |
| keltner_breakout@v6 | +broke_strong | NAS100 | H1 | 5Y | 32 | +4.8 | +0.151 ±0.446 | 1.311 | 6.5 | n<100 |
| keltner_breakout@v6 | +broke_strong | NAS100 | H1 | 10Y | 55 | +7.3 | +0.133 ±0.325 | 1.282 | 6.5 | n<100 |
| keltner_breakout@v6 | +broke_strong | NAS100 | H4 | 5Y | 12 | -0.7 | -0.055 ±0.644 | 0.904 | 5.0 | n<100 |
| keltner_breakout@v6 | +broke_strong | NAS100 | H4 | 10Y | 19 | +0.7 | +0.036 ±0.463 | 1.075 | 5.1 | n<100 |
| keltner_breakout@v6 | +broke_strong | XTIUSD | H1 | 5Y | 35 | -12.7 | -0.363 ±0.315 | 0.46 | 14.5 | n<100 |
| keltner_breakout@v6 | +broke_strong | XTIUSD | H1 | 10Y | 59 | -5.5 | -0.093 ±0.296 | 0.836 | 14.5 | n<100 ! |
| keltner_breakout@v6 | +broke_strong | XTIUSD | H4 | 5Y | 7 | -0.3 | -0.037 ±0.741 | 0.933 | 2.0 | n<100 |
| keltner_breakout@v6 | +broke_strong | XTIUSD | H4 | 10Y | 9 | -0.5 | -0.055 ±0.620 | 0.898 | 2.3 | n<100 ! |
| keltner_breakout@v6 | +broke_strong | GER40 | H1 | 5Y | 37 | -7.8 | -0.211 ±0.314 | 0.625 | 11.0 | n<100 |
| keltner_breakout@v6 | +broke_strong | GER40 | H1 | 10Y | 70 | -2.8 | -0.039 ±0.253 | 0.925 | 11.4 | n<100 |
| keltner_breakout@v6 | +broke_strong | GER40 | H4 | 5Y | 11 | +7.4 | +0.671 ±0.552 | 4.207 | 1.0 | n<100 |
| keltner_breakout@v6 | +broke_strong | GER40 | H4 | 10Y | 20 | +8.3 | +0.416 ±0.395 | 2.534 | 3.9 | n<100 |
| keltner_breakout@v6 | -broke_strong | BTCUSD | H1 | 5Y | 247 | +54.7 | +0.222 ±0.199 | 1.453 | 14.8 |  |
| keltner_breakout@v6 | -broke_strong | BTCUSD | H1 | 10Y | 412 | +93.4 | +0.227 ±0.173 | 1.428 | 14.8 | ! |
| keltner_breakout@v6 | -broke_strong | BTCUSD | H4 | 5Y | 77 | +36.2 | +0.470 ±0.422 | 1.909 | 8.1 | n<100 |
| keltner_breakout@v6 | -broke_strong | BTCUSD | H4 | 10Y | 147 | +59.4 | +0.404 ±0.303 | 1.743 | 8.1 | ! |
| keltner_breakout@v6 | -broke_strong | XAUUSD | H1 | 5Y | 297 | +6.5 | +0.022 ±0.141 | 1.041 | 39.7 |  |
| keltner_breakout@v6 | -broke_strong | XAUUSD | H1 | 10Y | 539 | +29.1 | +0.054 ±0.114 | 1.098 | 40.4 |  |
| keltner_breakout@v6 | -broke_strong | XAUUSD | H4 | 5Y | 108 | +8.4 | +0.078 ±0.199 | 1.189 | 11.2 |  |
| keltner_breakout@v6 | -broke_strong | XAUUSD | H4 | 10Y | 183 | +18.9 | +0.103 ±0.169 | 1.235 | 11.3 |  |
| keltner_breakout@v6 | -broke_strong | NAS100 | H1 | 5Y | 282 | +62.9 | +0.223 ±0.173 | 1.441 | 18.8 |  |
| keltner_breakout@v6 | -broke_strong | NAS100 | H1 | 10Y | 570 | +39.1 | +0.069 ±0.108 | 1.13 | 35.4 |  |
| keltner_breakout@v6 | -broke_strong | NAS100 | H4 | 5Y | 95 | +4.1 | +0.043 ±0.185 | 1.105 | 8.8 | n<100 |
| keltner_breakout@v6 | -broke_strong | NAS100 | H4 | 10Y | 187 | -9.7 | -0.052 ±0.131 | 0.889 | 14.3 |  |
| keltner_breakout@v6 | -broke_strong | XTIUSD | H1 | 5Y | 262 | -45.6 | -0.174 ±0.122 | 0.688 | 50.1 |  |
| keltner_breakout@v6 | -broke_strong | XTIUSD | H1 | 10Y | 451 | -75.4 | -0.167 ±0.096 | 0.708 | 88.3 | ! |
| keltner_breakout@v6 | -broke_strong | XTIUSD | H4 | 5Y | 61 | -0.6 | -0.010 ±0.350 | 0.98 | 13.1 | n<100 |
| keltner_breakout@v6 | -broke_strong | XTIUSD | H4 | 10Y | 123 | -5.5 | -0.044 ±0.205 | 0.911 | 22.5 | ! |
| keltner_breakout@v6 | -broke_strong | GER40 | H1 | 5Y | 227 | +38.2 | +0.168 ±0.193 | 1.328 | 14.6 |  |
| keltner_breakout@v6 | -broke_strong | GER40 | H1 | 10Y | 465 | +50.6 | +0.109 ±0.130 | 1.198 | 23.5 |  |
| keltner_breakout@v6 | -broke_strong | GER40 | H4 | 5Y | 79 | +1.7 | +0.021 ±0.259 | 1.039 | 12.0 | n<100 |
| keltner_breakout@v6 | -broke_strong | GER40 | H4 | 10Y | 145 | +14.5 | +0.100 ±0.185 | 1.207 | 17.6 |  |
| golden_master@v7 | base | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | +room_2atr | XAUUSD | H1 | 5Y | 10 | +5.0 | +0.499 ±1.181 | 1.794 | 3.2 | n<100 |
| golden_master@v7 | +room_2atr | XAUUSD | H1 | 10Y | 18 | +4.1 | +0.227 ±0.774 | 1.353 | 5.6 | n<100 |
| golden_master@v7 | -room_2atr | XAUUSD | H1 | 5Y | 222 | +76.0 | +0.342 ±0.211 | 1.579 | 12.2 |  |
| golden_master@v7 | -room_2atr | XAUUSD | H1 | 10Y | 419 | +48.1 | +0.115 ±0.144 | 1.176 | 48.5 |  |
| golden_master@v7 | +broke_strong | XAUUSD | H1 | 5Y | 42 | +16.9 | +0.403 ±0.508 | 1.666 | 6.1 | n<100 |
| golden_master@v7 | +broke_strong | XAUUSD | H1 | 10Y | 74 | -3.0 | -0.041 ±0.336 | 0.943 | 25.8 | n<100 |
| golden_master@v7 | -broke_strong | XAUUSD | H1 | 5Y | 190 | +59.1 | +0.311 ±0.226 | 1.523 | 11.8 |  |
| golden_master@v7 | -broke_strong | XAUUSD | H1 | 10Y | 365 | +50.5 | +0.138 ±0.155 | 1.216 | 32.4 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +room_2atr | GER40 | H1 | 5Y | 7 | -3.4 | -0.480 ±0.697 | 0.369 | 3.4 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +room_2atr | GER40 | H1 | 10Y | 24 | +4.4 | +0.183 ±0.449 | 1.39 | 5.4 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -room_2atr | GER40 | H1 | 5Y | 360 | +81.8 | +0.227 ±0.127 | 1.478 | 12.4 |  |
| ger40_h1_dual_ma_long_trend@v6 | -room_2atr | GER40 | H1 | 10Y | 736 | +88.1 | +0.120 ±0.081 | 1.258 | 22.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +broke_strong | GER40 | H1 | 5Y | 65 | +23.0 | +0.354 ±0.339 | 1.73 | 10.9 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +broke_strong | GER40 | H1 | 10Y | 131 | +49.1 | +0.375 ±0.223 | 1.854 | 10.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -broke_strong | GER40 | H1 | 5Y | 412 | +68.7 | +0.167 ±0.113 | 1.351 | 20.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | -broke_strong | GER40 | H1 | 10Y | 819 | +70.3 | +0.086 ±0.073 | 1.186 | 24.9 |  |

Data warnings:
- keltner_breakout@v6|base|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|base|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|base|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+room_2atr|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+room_2atr|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+room_2atr|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+room_2atr|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-room_2atr|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-room_2atr|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-room_2atr|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-room_2atr|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+broke_strong|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+broke_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|+broke_strong|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|+broke_strong|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-broke_strong|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-broke_strong|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|-broke_strong|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|-broke_strong|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
