# JOB wide-breakouts-year-strength-apex | filter | apex_180d_breakout_wide@v1 | 2026-10-19 08:22 UTC | 180 runs in 2224s
Q: Does the year's strength (a 12-month move of > 0.5 of the yearly vol, or > 10%) rescue the two wide breakouts?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| apex_180d_breakout_wide@v1 | base | 3Y | 150 | +125.8 | +0.839 ±0.615 | +2.13 | screen ✓ |
| apex_180d_breakout_wide@v1 | base | 5Y | 199 | +92.8 | +0.466 ±0.475 | +1.55 | screen ✓ |
| apex_180d_breakout_wide@v1 | base | 10Y | 348 | +91.3 | +0.262 ±0.343 | +1.20 | screen ✓ |
| apex_180d_breakout_wide@v1 | +strong05 | 3Y | 125 | +76.8 | +0.614 | +1.58 |  |
| apex_180d_breakout_wide@v1 | +strong05 | 5Y | 151 | +96.1 | +0.637 ±0.584 | +1.70 | screen ✓ |
| apex_180d_breakout_wide@v1 | +strong05 | 10Y | 279 | +104.0 | +0.373 ±0.398 | +1.45 | screen ✓ |
| apex_180d_breakout_wide@v1 | -strong05 | 3Y | 31 | +29.4 | +0.949 | +1.18 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | 5Y | 40 | +65.1 | +1.628 ±1.579 | +1.66 | n<100 screen ✓ |
| apex_180d_breakout_wide@v1 | -strong05 | 10Y | 78 | +65.1 | +0.835 ±0.942 | +1.44 | n<100 screen ✓ |
| apex_180d_breakout_wide@v1 | +pct10 | 3Y | 133 | +92.7 | +0.697 ±0.617 | +1.82 | screen ✓ |
| apex_180d_breakout_wide@v1 | +pct10 | 5Y | 154 | +117.5 | +0.763 ±0.594 | +2.00 | screen ✓ |
| apex_180d_breakout_wide@v1 | +pct10 | 10Y | 286 | +118.9 | +0.416 ±0.404 | +1.60 | screen ✓ |
| apex_180d_breakout_wide@v1 | -pct10 | 3Y | 24 | +4.1 | +0.171 ±1.064 | +0.27 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | 5Y | 31 | +3.4 | +0.108 | +0.21 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | 10Y | 66 | -1.0 | -0.014 ±0.534 | -0.04 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| apex_180d_breakout_wide@v1 | base | BTCUSD | H4 | 3Y | 14 | +9.8 | +0.701 ±1.417 | 1.991 | 3.3 | n<100 |
| apex_180d_breakout_wide@v1 | base | BTCUSD | H4 | 5Y | 18 | +5.6 | +0.311 ±1.131 | 1.396 | 6.7 | n<100 |
| apex_180d_breakout_wide@v1 | base | BTCUSD | H4 | 10Y | 26 | +29.8 | +1.147 ±1.739 | 2.281 | 7.7 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | ETHUSD | H4 | 3Y | 9 | -5.2 | -0.581 ±0.539 | 0.264 | 5.2 | n<100 |
| apex_180d_breakout_wide@v1 | base | ETHUSD | H4 | 5Y | 12 | -8.1 | -0.674 ±0.408 | 0.188 | 8.1 | n<100 |
| apex_180d_breakout_wide@v1 | base | ETHUSD | H4 | 10Y | 20 | -5.5 | -0.274 ±1.271 | 0.737 | 10.8 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | XRPUSD | H4 | 3Y | 4 | +15.7 | +3.915 ±8.139 | 6.053 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | base | XRPUSD | H4 | 5Y | 6 | +13.8 | +2.308 ±5.412 | 3.821 | 2.9 | n<100 |
| apex_180d_breakout_wide@v1 | base | XRPUSD | H4 | 10Y | 7 | +13.7 | +1.956 ±4.611 | 3.703 | 3.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | SOLUSD | H4 | 3Y | 11 | +13.3 | +1.212 ±3.310 | 2.673 | 6.9 | n<100 |
| apex_180d_breakout_wide@v1 | base | SOLUSD | H4 | 5Y | 11 | +13.3 | +1.212 ±3.310 | 2.673 | 6.9 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | SOLUSD | H4 | 10Y | 11 | +13.3 | +1.212 ±3.310 | 2.673 | 6.9 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | XMRUSD | H4 | 3Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | XMRUSD | H4 | 5Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | XMRUSD | H4 | 10Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | base | XAUUSD | H4 | 3Y | 15 | +20.0 | +1.331 ±1.627 | 3.472 | 4.2 | n<100 |
| apex_180d_breakout_wide@v1 | base | XAUUSD | H4 | 5Y | 21 | +13.4 | +0.636 ±1.220 | 1.91 | 10.8 | n<100 |
| apex_180d_breakout_wide@v1 | base | XAUUSD | H4 | 10Y | 36 | +17.5 | +0.485 ±0.901 | 1.649 | 10.8 | n<100 |
| apex_180d_breakout_wide@v1 | base | XAGUSD | H4 | 3Y | 9 | +35.6 | +3.956 ±5.672 | 8.889 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | base | XAGUSD | H4 | 5Y | 9 | +35.6 | +3.956 ±5.672 | 8.889 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | base | XAGUSD | H4 | 10Y | 14 | +51.2 | +3.658 ±4.142 | 7.928 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | base | NAS100 | H4 | 3Y | 17 | +9.4 | +0.551 ±1.295 | 1.942 | 4.6 | n<100 |
| apex_180d_breakout_wide@v1 | base | NAS100 | H4 | 5Y | 23 | +9.1 | +0.396 ±1.014 | 1.631 | 4.6 | n<100 |
| apex_180d_breakout_wide@v1 | base | NAS100 | H4 | 10Y | 62 | -15.4 | -0.248 ±0.470 | 0.711 | 28.9 | n<100 |
| apex_180d_breakout_wide@v1 | base | US500 | H4 | 3Y | 20 | +7.8 | +0.392 ±1.365 | 1.444 | 10.6 | n<100 |
| apex_180d_breakout_wide@v1 | base | US500 | H4 | 5Y | 29 | +2.7 | +0.093 ±0.992 | 1.099 | 11.7 | n<100 |
| apex_180d_breakout_wide@v1 | base | US500 | H4 | 10Y | 57 | -8.2 | -0.143 ±0.675 | 0.863 | 20.0 | n<100 |
| apex_180d_breakout_wide@v1 | base | GER40 | H4 | 3Y | 23 | -3.6 | -0.156 ±0.960 | 0.818 | 8.6 | n<100 |
| apex_180d_breakout_wide@v1 | base | GER40 | H4 | 5Y | 31 | -7.6 | -0.244 ±0.732 | 0.711 | 12.6 | n<100 |
| apex_180d_breakout_wide@v1 | base | GER40 | H4 | 10Y | 47 | -11.9 | -0.252 ±0.533 | 0.704 | 17.9 | n<100 |
| apex_180d_breakout_wide@v1 | base | UK100 | H4 | 3Y | 13 | +6.5 | +0.502 ±1.702 | 1.703 | 6.0 | n<100 |
| apex_180d_breakout_wide@v1 | base | UK100 | H4 | 5Y | 24 | -1.6 | -0.065 ±0.960 | 0.922 | 14.0 | n<100 |
| apex_180d_breakout_wide@v1 | base | UK100 | H4 | 10Y | 38 | -17.3 | -0.454 ±0.618 | 0.515 | 29.7 | n<100 |
| apex_180d_breakout_wide@v1 | base | JP225 | H4 | 3Y | 13 | +17.7 | +1.359 ±1.995 | 2.939 | 5.7 | n<100 |
| apex_180d_breakout_wide@v1 | base | JP225 | H4 | 5Y | 13 | +17.7 | +1.359 ±1.995 | 2.939 | 5.7 | n<100 |
| apex_180d_breakout_wide@v1 | base | JP225 | H4 | 10Y | 28 | +25.1 | +0.896 ±1.223 | 2.131 | 8.0 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | BTCUSD | H4 | 3Y | 13 | +10.8 | +0.832 ±1.512 | 2.216 | 3.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | BTCUSD | H4 | 5Y | 13 | +10.8 | +0.832 ±1.512 | 2.216 | 3.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | BTCUSD | H4 | 10Y | 23 | +34.2 | +1.488 ±1.933 | 2.815 | 6.6 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | ETHUSD | H4 | 3Y | 1 | +1.9 | +1.877 | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | ETHUSD | H4 | 5Y | 5 | -1.6 | -0.319 ±0.952 | 0.54 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | ETHUSD | H4 | 10Y | 13 | +1.0 | +0.078 ±1.962 | 1.07 | 8.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | XRPUSD | H4 | 3Y | 3 | +13.6 | +4.518 ±9.122 | 7.592 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | XRPUSD | H4 | 5Y | 4 | +12.5 | +3.117 ±6.850 | 4.965 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | XRPUSD | H4 | 10Y | 6 | +11.6 | +1.931 ±4.506 | 3.88 | 2.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | SOLUSD | H4 | 3Y | 6 | -4.1 | -0.682 ±0.272 | 0.0 | 4.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | SOLUSD | H4 | 5Y | 6 | +17.7 | +2.945 ±6.046 | 5.863 | 3.6 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | SOLUSD | H4 | 10Y | 6 | +17.7 | +2.945 ±6.046 | 5.863 | 3.6 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | XMRUSD | H4 | 3Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | XMRUSD | H4 | 5Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | XMRUSD | H4 | 10Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +strong05 | XAUUSD | H4 | 3Y | 12 | +23.1 | +1.929 ±1.942 | 5.741 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | XAUUSD | H4 | 5Y | 16 | +19.0 | +1.190 ±1.539 | 3.116 | 5.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | XAUUSD | H4 | 10Y | 26 | +27.9 | +1.072 ±1.198 | 2.689 | 6.5 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | XAGUSD | H4 | 3Y | 8 | +35.5 | +4.443 ±6.366 | 8.764 | 3.6 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | XAGUSD | H4 | 5Y | 8 | +35.5 | +4.443 ±6.366 | 8.764 | 3.6 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | XAGUSD | H4 | 10Y | 11 | +45.7 | +4.151 ±4.827 | 8.336 | 3.6 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | NAS100 | H4 | 3Y | 19 | -5.4 | -0.286 ±0.578 | 0.591 | 10.5 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | NAS100 | H4 | 5Y | 25 | -5.7 | -0.228 ±0.539 | 0.679 | 10.5 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | NAS100 | H4 | 10Y | 57 | -26.5 | -0.464 ±0.354 | 0.463 | 26.5 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | US500 | H4 | 3Y | 19 | -1.0 | -0.051 ±1.208 | 0.943 | 17.0 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | US500 | H4 | 5Y | 19 | -1.0 | -0.051 ±1.208 | 0.943 | 17.0 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | US500 | H4 | 10Y | 49 | -7.9 | -0.161 ±0.715 | 0.841 | 17.9 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | GER40 | H4 | 3Y | 22 | -2.6 | -0.118 ±1.002 | 0.862 | 7.6 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | GER40 | H4 | 5Y | 30 | -10.1 | -0.337 ±0.740 | 0.615 | 15.1 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | GER40 | H4 | 10Y | 38 | -9.1 | -0.239 ±0.625 | 0.718 | 14.6 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | UK100 | H4 | 3Y | 14 | -0.1 | -0.004 ±1.573 | 0.996 | 12.4 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | UK100 | H4 | 5Y | 14 | -0.1 | -0.004 ±1.573 | 0.996 | 12.4 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | UK100 | H4 | 10Y | 29 | -16.1 | -0.556 ±0.764 | 0.434 | 28.5 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | JP225 | H4 | 3Y | 6 | +6.1 | +1.023 ±3.155 | 2.38 | 2.4 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | JP225 | H4 | 5Y | 9 | +20.2 | +2.242 ±2.677 | 4.61 | 3.2 | n<100 |
| apex_180d_breakout_wide@v1 | +strong05 | JP225 | H4 | 10Y | 19 | +26.7 | +1.406 ±1.672 | 2.782 | 5.2 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | BTCUSD | H4 | 3Y | 1 | -1.0 | -1.004 | 0.0 | 1.0 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | BTCUSD | H4 | 5Y | 2 | -2.1 | -1.074 ±0.114 | 0.0 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | BTCUSD | H4 | 10Y | 5 | -6.9 | -1.375 ±0.778 | 0.0 | 6.9 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | ETHUSD | H4 | 3Y | 4 | -3.6 | -0.907 ±0.247 | 0.0 | 3.6 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | ETHUSD | H4 | 5Y | 4 | -3.6 | -0.907 ±0.247 | 0.0 | 3.6 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | ETHUSD | H4 | 10Y | 7 | -6.5 | -0.926 ±0.146 | 0.0 | 6.5 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | XRPUSD | H4 | 3Y | 2 | +17.7 | +8.858 ±16.285 | 17.987 | 1.0 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | XRPUSD | H4 | 5Y | 2 | +17.7 | +8.858 ±16.285 | 17.987 | 1.0 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | XRPUSD | H4 | 10Y | 2 | +17.7 | +8.858 ±16.285 | 17.987 | 1.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | SOLUSD | H4 | 3Y | 4 | -3.2 | -0.812 ±0.359 | 0.0 | 3.2 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | SOLUSD | H4 | 5Y | 6 | +24.7 | +4.119 ±8.206 | 6.698 | 3.2 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | SOLUSD | H4 | 10Y | 6 | +24.7 | +4.119 ±8.206 | 6.698 | 3.2 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | XMRUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -strong05 | XAUUSD | H4 | 3Y | 3 | -3.2 | -1.064 ±0.063 | 0.0 | 3.2 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | XAUUSD | H4 | 5Y | 5 | -5.7 | -1.136 ±0.128 | 0.0 | 5.7 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | XAUUSD | H4 | 10Y | 10 | -10.4 | -1.041 ±0.162 | 0.0 | 10.4 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | XAGUSD | H4 | 3Y | 3 | -2.1 | -0.683 ±0.717 | 0.0 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | XAGUSD | H4 | 5Y | 3 | -2.1 | -0.683 ±0.717 | 0.0 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | XAGUSD | H4 | 10Y | 7 | +14.2 | +2.022 ±4.525 | 4.267 | 2.3 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | NAS100 | H4 | 3Y | 2 | +15.6 | +7.800 ±6.264 | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | NAS100 | H4 | 5Y | 2 | +15.6 | +7.800 ±6.264 | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | NAS100 | H4 | 10Y | 5 | +12.2 | +2.439 ±4.111 | 4.577 | 3.4 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | US500 | H4 | 3Y | 4 | +11.0 | +2.757 ±3.818 | 6.104 | 2.2 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | US500 | H4 | 5Y | 4 | +11.0 | +2.757 ±3.818 | 6.104 | 2.2 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | US500 | H4 | 10Y | 9 | +11.1 | +1.239 ±2.019 | 2.657 | 4.6 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | GER40 | H4 | 3Y | 1 | -1.0 | -1.005 | 0.0 | 1.0 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | GER40 | H4 | 5Y | 2 | +1.5 | +0.760 ±2.903 | 2.514 | 1.0 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | GER40 | H4 | 10Y | 7 | +0.5 | +0.076 ±1.284 | 1.095 | 3.4 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | UK100 | H4 | 3Y | 4 | +1.7 | +0.416 ±1.405 | 1.93 | 1.8 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | UK100 | H4 | 5Y | 5 | +4.2 | +0.833 ±1.286 | 3.325 | 1.8 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | UK100 | H4 | 10Y | 12 | -4.2 | -0.347 ±0.705 | 0.589 | 8.3 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | JP225 | H4 | 3Y | 3 | -2.5 | -0.822 ±0.460 | 0.0 | 2.5 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | JP225 | H4 | 5Y | 5 | +3.9 | +0.780 ±2.742 | 2.108 | 2.5 | n<100 |
| apex_180d_breakout_wide@v1 | -strong05 | JP225 | H4 | 10Y | 8 | +12.6 | +1.571 ±2.142 | 3.75 | 2.5 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | BTCUSD | H4 | 3Y | 14 | +9.8 | +0.701 ±1.417 | 1.991 | 3.3 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | BTCUSD | H4 | 5Y | 14 | +9.8 | +0.701 ±1.417 | 1.991 | 3.3 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | BTCUSD | H4 | 10Y | 24 | +31.3 | +1.305 ±1.877 | 2.439 | 6.7 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | ETHUSD | H4 | 3Y | 7 | -2.8 | -0.404 ±0.688 | 0.399 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | ETHUSD | H4 | 5Y | 7 | -2.8 | -0.404 ±0.688 | 0.399 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | ETHUSD | H4 | 10Y | 16 | -1.3 | -0.080 ±1.591 | 0.923 | 9.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | XRPUSD | H4 | 3Y | 4 | +15.7 | +3.915 ±8.139 | 6.053 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | XRPUSD | H4 | 5Y | 5 | +14.6 | +2.914 ±6.515 | 4.48 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | XRPUSD | H4 | 10Y | 7 | +13.7 | +1.956 ±4.611 | 3.703 | 3.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | SOLUSD | H4 | 3Y | 7 | -4.3 | -0.607 ±0.261 | 0.0 | 4.3 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | SOLUSD | H4 | 5Y | 7 | +17.5 | +2.502 ±5.161 | 5.621 | 3.8 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | SOLUSD | H4 | 10Y | 7 | +17.5 | +2.502 ±5.161 | 5.621 | 3.8 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | XMRUSD | H4 | 3Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | XMRUSD | H4 | 5Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | XMRUSD | H4 | 10Y | 2 | -1.1 | -0.573 ±0.760 | 0.0 | 1.1 | n<100 ! |
| apex_180d_breakout_wide@v1 | +pct10 | XAUUSD | H4 | 3Y | 13 | +22.1 | +1.702 ±1.825 | 4.745 | 2.1 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | XAUUSD | H4 | 5Y | 16 | +19.0 | +1.190 ±1.539 | 3.119 | 5.1 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | XAUUSD | H4 | 10Y | 28 | +18.0 | +0.643 ±1.019 | 1.956 | 8.6 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | XAGUSD | H4 | 3Y | 8 | +36.4 | +4.555 ±6.331 | 10.913 | 2.7 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | XAGUSD | H4 | 5Y | 8 | +36.4 | +4.555 ±6.331 | 10.913 | 2.7 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | XAGUSD | H4 | 10Y | 12 | +52.2 | +4.353 ±4.775 | 9.2 | 2.7 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | NAS100 | H4 | 3Y | 17 | +7.8 | +0.461 ±1.166 | 1.788 | 4.6 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | NAS100 | H4 | 5Y | 23 | +7.6 | +0.329 ±0.925 | 1.524 | 4.6 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | NAS100 | H4 | 10Y | 55 | -13.2 | -0.240 ±0.480 | 0.713 | 24.0 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | US500 | H4 | 3Y | 18 | +5.4 | +0.299 ±1.348 | 1.347 | 10.6 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | US500 | H4 | 5Y | 18 | +5.4 | +0.299 ±1.348 | 1.347 | 10.6 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | US500 | H4 | 10Y | 48 | -1.5 | -0.032 ±0.749 | 0.968 | 16.9 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | GER40 | H4 | 3Y | 23 | -3.6 | -0.156 ±0.960 | 0.818 | 8.6 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | GER40 | H4 | 5Y | 31 | -11.1 | -0.359 ±0.716 | 0.592 | 16.1 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | GER40 | H4 | 10Y | 39 | -10.1 | -0.258 ±0.610 | 0.697 | 15.6 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | UK100 | H4 | 3Y | 13 | +1.3 | +0.102 ±1.689 | 1.12 | 11.0 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | UK100 | H4 | 5Y | 13 | +1.3 | +0.102 ±1.689 | 1.12 | 11.0 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | UK100 | H4 | 10Y | 27 | -13.6 | -0.503 ±0.819 | 0.476 | 25.9 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | JP225 | H4 | 3Y | 7 | +5.9 | +0.846 ±2.683 | 2.267 | 2.4 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | JP225 | H4 | 5Y | 10 | +21.0 | +2.096 ±2.488 | 4.607 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | +pct10 | JP225 | H4 | 10Y | 21 | +26.9 | +1.283 ±1.559 | 2.654 | 5.2 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | BTCUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | BTCUSD | H4 | 5Y | 1 | -1.1 | -1.143 | 0.0 | 1.1 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | BTCUSD | H4 | 10Y | 2 | -1.5 | -0.753 ±0.642 | 0.0 | 1.5 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | ETHUSD | H4 | 3Y | 3 | -2.5 | -0.833 ±0.303 | 0.0 | 2.5 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | ETHUSD | H4 | 5Y | 3 | -2.5 | -0.833 ±0.303 | 0.0 | 2.5 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | ETHUSD | H4 | 10Y | 6 | -5.3 | -0.891 ±0.160 | 0.0 | 5.3 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | XRPUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | XRPUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | XRPUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | SOLUSD | H4 | 3Y | 4 | -4.2 | -1.051 ±0.035 | 0.0 | 4.2 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | SOLUSD | H4 | 5Y | 5 | -5.3 | -1.059 ±0.030 | 0.0 | 5.3 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | SOLUSD | H4 | 10Y | 5 | -5.3 | -1.059 ±0.030 | 0.0 | 5.3 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | XMRUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| apex_180d_breakout_wide@v1 | -pct10 | XAUUSD | H4 | 3Y | 2 | -2.2 | -1.083 ±0.094 | 0.0 | 2.2 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | XAUUSD | H4 | 5Y | 5 | -5.7 | -1.138 ±0.127 | 0.0 | 5.7 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | XAUUSD | H4 | 10Y | 11 | -1.6 | -0.148 ±1.478 | 0.844 | 5.7 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | XAGUSD | H4 | 3Y | 2 | -1.9 | -0.929 ±1.026 | 0.0 | 1.9 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | XAGUSD | H4 | 5Y | 2 | -1.9 | -0.929 ±1.026 | 0.0 | 1.9 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | XAGUSD | H4 | 10Y | 4 | -3.1 | -0.773 ±0.526 | 0.0 | 3.1 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | NAS100 | H4 | 3Y | 2 | +10.5 | +5.269 ±10.427 | 10.85 | 1.1 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | NAS100 | H4 | 5Y | 2 | +10.5 | +5.269 ±10.427 | 10.85 | 1.1 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | NAS100 | H4 | 10Y | 5 | +7.1 | +1.426 ±4.188 | 2.592 | 3.4 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | US500 | H4 | 3Y | 3 | +6.1 | +2.044 ±5.139 | 3.839 | 2.2 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | US500 | H4 | 5Y | 3 | +6.1 | +2.044 ±5.139 | 3.839 | 2.2 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | US500 | H4 | 10Y | 8 | +6.3 | +0.782 ±2.125 | 1.93 | 4.6 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | GER40 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | GER40 | H4 | 5Y | 1 | +2.5 | +2.526 | - | 0.0 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | GER40 | H4 | 10Y | 6 | +1.5 | +0.256 ±1.479 | 1.335 | 3.4 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | UK100 | H4 | 3Y | 4 | +1.7 | +0.416 ±1.405 | 1.93 | 1.8 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | UK100 | H4 | 5Y | 5 | +4.2 | +0.833 ±1.286 | 3.325 | 1.8 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | UK100 | H4 | 10Y | 12 | -4.2 | -0.347 ±0.705 | 0.589 | 8.3 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | JP225 | H4 | 3Y | 4 | -3.5 | -0.880 ±0.339 | 0.0 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | JP225 | H4 | 5Y | 4 | -3.5 | -0.880 ±0.339 | 0.0 | 3.5 | n<100 |
| apex_180d_breakout_wide@v1 | -pct10 | JP225 | H4 | 10Y | 7 | +5.2 | +0.736 ±1.897 | 2.127 | 3.5 | n<100 |

Data warnings:
- apex_180d_breakout_wide@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- apex_180d_breakout_wide@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- apex_180d_breakout_wide@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- apex_180d_breakout_wide@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|base|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- apex_180d_breakout_wide@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- apex_180d_breakout_wide@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- apex_180d_breakout_wide@v1|+strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- apex_180d_breakout_wide@v1|+strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- apex_180d_breakout_wide@v1|+strong05|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- apex_180d_breakout_wide@v1|+strong05|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|+strong05|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|+strong05|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- apex_180d_breakout_wide@v1|+strong05|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- apex_180d_breakout_wide@v1|+strong05|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- apex_180d_breakout_wide@v1|-strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- apex_180d_breakout_wide@v1|-strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- apex_180d_breakout_wide@v1|-strong05|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- apex_180d_breakout_wide@v1|-strong05|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|-strong05|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|-strong05|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- apex_180d_breakout_wide@v1|-strong05|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- apex_180d_breakout_wide@v1|-strong05|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- apex_180d_breakout_wide@v1|+pct10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- apex_180d_breakout_wide@v1|+pct10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- apex_180d_breakout_wide@v1|+pct10|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- apex_180d_breakout_wide@v1|+pct10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|+pct10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|+pct10|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- apex_180d_breakout_wide@v1|+pct10|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- apex_180d_breakout_wide@v1|+pct10|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- apex_180d_breakout_wide@v1|-pct10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- apex_180d_breakout_wide@v1|-pct10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- apex_180d_breakout_wide@v1|-pct10|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- apex_180d_breakout_wide@v1|-pct10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|-pct10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|-pct10|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- apex_180d_breakout_wide@v1|-pct10|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- apex_180d_breakout_wide@v1|-pct10|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
