# JOB auto-regime-xrp_d1_bb_breakout_wide-v2 | filter | xrp_d1_bb_breakout_wide@v2 | 2026-11-01 09:06 UTC | 90 runs in 524s
Q: Does xrp_d1_bb_breakout_wide@v2 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | base | 5Y | 160 | +126.3 | +0.789 ±0.852 | +1.51 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | base | 10Y | 249 | +169.0 | +0.679 ±0.596 | +1.83 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | 5Y | 62 | +28.5 | +0.459 ±0.665 | +1.09 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | 10Y | 99 | +15.2 | +0.153 ±0.479 | +0.51 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | 5Y | 109 | +118.9 | +1.091 ±1.221 | +1.46 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | 10Y | 168 | +184.5 | +1.098 ±0.860 | +2.05 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | 5Y | 56 | +90.3 | +1.613 ±2.279 | +1.16 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | 10Y | 94 | +111.7 | +1.188 ±1.407 | +1.38 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | 5Y | 113 | +36.6 | +0.324 ±0.434 | +1.18 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | 10Y | 173 | +62.2 | +0.359 ±0.408 | +1.41 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | 5Y | 93 | +100.7 | +1.083 ±1.416 | +1.25 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | 10Y | 150 | +161.6 | +1.078 ±0.952 | +1.82 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | 5Y | 61 | +11.6 | +0.191 ±0.517 | +0.60 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | 10Y | 92 | -4.6 | -0.051 ±0.401 | -0.20 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | 5Y | 104 | +37.4 | +0.359 ±0.475 | +1.23 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | 10Y | 160 | +92.8 | +0.580 ±0.451 | +1.98 | screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | 5Y | 47 | +76.2 | +1.621 ±2.689 | +0.99 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | 10Y | 76 | +53.1 | +0.699 ±1.680 | +0.69 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v2 | base | BTCUSD | H4 | 5Y | 41 | +28.3 | +0.690 ±0.771 | 2.26 | 7.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | BTCUSD | H4 | 10Y | 70 | +43.8 | +0.625 ±0.609 | 1.959 | 12.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | ETHUSD | H4 | 5Y | 40 | +16.1 | +0.402 ±0.845 | 1.575 | 7.9 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | ETHUSD | H4 | 10Y | 72 | +21.4 | +0.297 ±0.566 | 1.377 | 11.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XRPUSD | H4 | 5Y | 40 | +68.2 | +1.705 ±3.133 | 3.203 | 15.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | base | XRPUSD | H4 | 10Y | 68 | +90.1 | +1.325 ±1.958 | 2.53 | 20.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | SOLUSD | H4 | 5Y | 28 | +12.3 | +0.440 ±1.019 | 1.707 | 6.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | SOLUSD | H4 | 10Y | 28 | +12.3 | +0.440 ±1.019 | 1.707 | 6.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XMRUSD | H4 | 5Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | base | XMRUSD | H4 | 10Y | 11 | +1.4 | +0.125 ±1.210 | 1.161 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | BTCUSD | H4 | 5Y | 17 | +15.5 | +0.909 ±1.497 | 2.6 | 4.5 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | BTCUSD | H4 | 10Y | 29 | +27.0 | +0.930 ±1.082 | 2.434 | 7.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | ETHUSD | H4 | 5Y | 16 | +15.1 | +0.945 ±1.847 | 2.246 | 5.6 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | ETHUSD | H4 | 10Y | 27 | +4.8 | +0.179 ±1.168 | 1.183 | 14.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | XRPUSD | H4 | 5Y | 11 | -4.3 | -0.387 ±0.509 | 0.381 | 6.3 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | XRPUSD | H4 | 10Y | 25 | -18.8 | -0.750 ±0.283 | 0.144 | 18.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | SOLUSD | H4 | 5Y | 13 | +4.3 | +0.327 ±1.006 | 1.641 | 3.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | SOLUSD | H4 | 10Y | 13 | +4.3 | +0.327 ±1.006 | 1.641 | 3.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | XMRUSD | H4 | 5Y | 5 | -2.1 | -0.423 ±0.635 | 0.319 | 2.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_calm | XMRUSD | H4 | 10Y | 5 | -2.1 | -0.423 ±0.635 | 0.319 | 2.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | BTCUSD | H4 | 5Y | 26 | +24.0 | +0.921 ±0.993 | 2.872 | 3.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | BTCUSD | H4 | 10Y | 48 | +40.0 | +0.834 ±0.805 | 2.332 | 10.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | ETHUSD | H4 | 5Y | 25 | +14.5 | +0.581 ±1.134 | 1.901 | 9.7 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | ETHUSD | H4 | 10Y | 48 | +27.6 | +0.575 ±0.724 | 1.83 | 12.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | XRPUSD | H4 | 5Y | 32 | +69.2 | +2.161 ±3.915 | 3.525 | 14.3 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | XRPUSD | H4 | 10Y | 46 | +105.6 | +2.295 ±2.870 | 3.621 | 14.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | SOLUSD | H4 | 5Y | 19 | +7.0 | +0.370 ±1.372 | 1.526 | 5.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | SOLUSD | H4 | 10Y | 19 | +7.0 | +0.370 ±1.372 | 1.526 | 5.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | XMRUSD | H4 | 5Y | 7 | +4.3 | +0.609 ±1.862 | 1.782 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_calm | XMRUSD | H4 | 10Y | 7 | +4.3 | +0.609 ±1.862 | 1.782 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | BTCUSD | H4 | 5Y | 11 | +3.6 | +0.327 ±1.109 | 1.586 | 2.6 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | BTCUSD | H4 | 10Y | 24 | +8.8 | +0.365 ±0.959 | 1.572 | 6.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | ETHUSD | H4 | 5Y | 8 | +0.7 | +0.092 ±0.792 | 1.175 | 3.4 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | ETHUSD | H4 | 10Y | 22 | +17.7 | +0.803 ±0.870 | 2.363 | 4.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | XRPUSD | H4 | 5Y | 22 | +71.3 | +3.241 ±5.670 | 4.794 | 10.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | XRPUSD | H4 | 10Y | 33 | +70.6 | +2.138 ±3.844 | 3.159 | 13.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | SOLUSD | H4 | 5Y | 9 | +14.0 | +1.557 ±2.810 | 3.539 | 2.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | SOLUSD | H4 | 10Y | 9 | +14.0 | +1.557 ±2.810 | 3.539 | 2.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | XMRUSD | H4 | 5Y | 6 | +0.7 | +0.118 ±1.986 | 1.129 | 4.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +vol_expanding | XMRUSD | H4 | 10Y | 6 | +0.7 | +0.118 ±1.986 | 1.129 | 4.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | BTCUSD | H4 | 5Y | 32 | +23.9 | +0.748 ±0.922 | 2.381 | 7.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | BTCUSD | H4 | 10Y | 51 | +45.2 | +0.885 ±0.787 | 2.411 | 10.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | ETHUSD | H4 | 5Y | 32 | +17.1 | +0.535 ±1.038 | 1.751 | 6.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | ETHUSD | H4 | 10Y | 52 | +3.4 | +0.065 ±0.692 | 1.075 | 18.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | XRPUSD | H4 | 5Y | 22 | -7.6 | -0.343 ±0.589 | 0.545 | 12.4 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | XRPUSD | H4 | 10Y | 43 | +10.5 | +0.245 ±0.998 | 1.299 | 15.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | SOLUSD | H4 | 5Y | 21 | -1.2 | -0.057 ±0.657 | 0.907 | 4.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | SOLUSD | H4 | 10Y | 21 | -1.2 | -0.057 ±0.657 | 0.907 | 4.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | XMRUSD | H4 | 5Y | 6 | +4.3 | +0.717 ±1.532 | 2.385 | 1.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -vol_expanding | XMRUSD | H4 | 10Y | 6 | +4.3 | +0.717 ±1.532 | 2.385 | 1.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | BTCUSD | H4 | 5Y | 29 | +15.0 | +0.516 ±0.721 | 1.972 | 5.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | BTCUSD | H4 | 10Y | 45 | +36.0 | +0.801 ±0.743 | 2.384 | 5.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | ETHUSD | H4 | 5Y | 17 | +10.9 | +0.644 ±1.712 | 1.863 | 6.7 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | ETHUSD | H4 | 10Y | 38 | +17.1 | +0.450 ±0.916 | 1.569 | 7.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | XRPUSD | H4 | 5Y | 23 | +60.1 | +2.613 ±5.435 | 3.837 | 17.9 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | XRPUSD | H4 | 10Y | 43 | +93.8 | +2.181 ±3.067 | 3.359 | 19.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | SOLUSD | H4 | 5Y | 16 | +17.3 | +1.080 ±1.716 | 2.96 | 4.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | SOLUSD | H4 | 10Y | 16 | +17.3 | +1.080 ±1.716 | 2.96 | 4.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | XMRUSD | H4 | 5Y | 8 | -2.6 | -0.320 ±0.948 | 0.596 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_uptrend | XMRUSD | H4 | 10Y | 8 | -2.6 | -0.320 ±0.948 | 0.596 | 4.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | BTCUSD | H4 | 5Y | 13 | +13.6 | +1.043 ±1.872 | 2.921 | 6.1 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | BTCUSD | H4 | 10Y | 22 | +7.1 | +0.321 ±1.172 | 1.441 | 9.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | ETHUSD | H4 | 5Y | 20 | +2.7 | +0.136 ±0.808 | 1.205 | 6.5 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | ETHUSD | H4 | 10Y | 29 | -4.1 | -0.142 ±0.650 | 0.831 | 13.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | XRPUSD | H4 | 5Y | 18 | -1.6 | -0.091 ±0.606 | 0.863 | 7.7 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | XRPUSD | H4 | 10Y | 31 | -4.6 | -0.149 ±0.589 | 0.815 | 12.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | SOLUSD | H4 | 5Y | 10 | -3.0 | -0.299 ±0.616 | 0.55 | 3.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | SOLUSD | H4 | 10Y | 10 | -3.0 | -0.299 ±0.616 | 0.55 | 3.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_uptrend | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | BTCUSD | H4 | 5Y | 31 | +20.0 | +0.644 ±0.712 | 2.212 | 6.2 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | BTCUSD | H4 | 10Y | 45 | +47.3 | +1.052 ±0.741 | 3.168 | 6.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | ETHUSD | H4 | 5Y | 23 | +10.9 | +0.473 ±1.323 | 1.629 | 7.4 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | ETHUSD | H4 | 10Y | 47 | +9.4 | +0.199 ±0.771 | 1.234 | 12.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | XRPUSD | H4 | 5Y | 27 | -9.4 | -0.347 ±0.571 | 0.587 | 14.7 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | XRPUSD | H4 | 10Y | 45 | +20.2 | +0.449 ±0.997 | 1.559 | 15.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | SOLUSD | H4 | 5Y | 16 | +17.5 | +1.096 ±1.712 | 3.068 | 5.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | SOLUSD | H4 | 10Y | 16 | +17.5 | +1.096 ±1.712 | 3.068 | 5.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | XMRUSD | H4 | 5Y | 7 | -1.6 | -0.234 ±1.082 | 0.698 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | +d1_mom12_with | XMRUSD | H4 | 10Y | 7 | -1.6 | -0.234 ±1.082 | 0.698 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | BTCUSD | H4 | 5Y | 10 | +8.4 | +0.835 ±2.363 | 2.392 | 5.0 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | BTCUSD | H4 | 10Y | 19 | -2.5 | -0.133 ±1.308 | 0.862 | 15.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | ETHUSD | H4 | 5Y | 13 | +2.0 | +0.154 ±1.024 | 1.232 | 6.5 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | ETHUSD | H4 | 10Y | 20 | +1.8 | +0.088 ±0.823 | 1.114 | 7.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | XRPUSD | H4 | 5Y | 15 | +68.3 | +4.552 ±8.283 | 7.576 | 7.4 | n<100 |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | XRPUSD | H4 | 10Y | 28 | +56.3 | +2.011 ±4.456 | 3.276 | 17.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | SOLUSD | H4 | 5Y | 9 | -2.4 | -0.270 ±0.685 | 0.605 | 2.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | SOLUSD | H4 | 10Y | 9 | -2.4 | -0.270 ±0.685 | 0.605 | 2.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v2 | -d1_mom12_with | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v2|base|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|base|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|base|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|base|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+vol_calm|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|+vol_calm|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|+vol_calm|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|+vol_calm|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+vol_calm|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+vol_calm|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+vol_calm|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-vol_calm|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|-vol_calm|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|-vol_calm|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|-vol_calm|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-vol_calm|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-vol_calm|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-vol_calm|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+vol_expanding|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|+vol_expanding|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|+vol_expanding|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|+vol_expanding|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+vol_expanding|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+vol_expanding|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+vol_expanding|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-vol_expanding|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|-vol_expanding|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|-vol_expanding|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|-vol_expanding|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-vol_expanding|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-vol_expanding|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-vol_expanding|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+d1_uptrend|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|+d1_uptrend|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|+d1_uptrend|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|+d1_uptrend|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+d1_uptrend|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+d1_uptrend|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+d1_uptrend|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-d1_uptrend|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|-d1_uptrend|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|-d1_uptrend|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|-d1_uptrend|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-d1_uptrend|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-d1_uptrend|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-d1_uptrend|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+d1_mom12_with|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|+d1_mom12_with|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|+d1_mom12_with|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|+d1_mom12_with|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+d1_mom12_with|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|+d1_mom12_with|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|+d1_mom12_with|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-d1_mom12_with|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|-d1_mom12_with|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|-d1_mom12_with|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|-d1_mom12_with|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-d1_mom12_with|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|-d1_mom12_with|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|-d1_mom12_with|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
