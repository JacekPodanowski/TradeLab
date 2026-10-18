# JOB auto-regime-xrp_d1_bb_breakout_wide-v1 | filter | xrp_d1_bb_breakout_wide@v1 | 2026-10-18 11:18 UTC | 90 runs in 851s
Q: Does xrp_d1_bb_breakout_wide@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | 5Y | 154 | +39.2 | +0.254 ±0.257 | +1.62 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | base | 10Y | 235 | +57.7 | +0.245 ±0.200 | +1.97 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | 5Y | 62 | +6.9 | +0.111 ±0.174 | +1.01 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | 10Y | 99 | +3.5 | +0.035 ±0.151 | +0.38 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | 5Y | 100 | +34.9 | +0.349 ±0.383 | +1.49 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | 10Y | 155 | +65.7 | +0.424 ±0.295 | +2.30 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | 5Y | 53 | +27.9 | +0.527 ±0.697 | +1.24 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | 10Y | 87 | +50.6 | +0.582 ±0.492 | +1.91 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | 5Y | 108 | +9.3 | +0.086 ±0.121 | +1.13 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | 10Y | 167 | +12.1 | +0.072 ±0.119 | +0.97 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | 5Y | 88 | +28.2 | +0.320 ±0.430 | +1.22 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | 10Y | 143 | +58.6 | +0.410 ±0.316 | +2.09 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | 5Y | 54 | +1.9 | +0.036 ±0.155 | +0.38 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | 10Y | 85 | -4.7 | -0.055 ±0.125 | -0.71 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | 5Y | 96 | +18.6 | +0.194 ±0.223 | +1.42 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | 10Y | 151 | +46.9 | +0.311 ±0.208 | +2.40 | screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | 5Y | 42 | +22.2 | +0.529 ±0.862 | +1.01 | n<100 screen ✓ |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | 10Y | 70 | +14.1 | +0.202 ±0.525 | +0.63 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 5Y | 41 | +4.1 | +0.100 ±0.212 | 1.466 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | BTCUSD | H4 | 10Y | 68 | +10.0 | +0.147 ±0.183 | 1.65 | 3.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 5Y | 40 | +2.4 | +0.059 ±0.223 | 1.262 | 3.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | ETHUSD | H4 | 10Y | 70 | +2.0 | +0.028 ±0.162 | 1.105 | 4.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 5Y | 36 | +26.6 | +0.738 ±1.007 | 4.971 | 3.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | base | XRPUSD | H4 | 10Y | 60 | +39.5 | +0.659 ±0.712 | 3.229 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 5Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | SOLUSD | H4 | 10Y | 27 | +5.9 | +0.219 ±0.337 | 2.334 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 5Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | base | XMRUSD | H4 | 10Y | 10 | +0.2 | +0.023 ±0.395 | 1.088 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | BTCUSD | H4 | 5Y | 17 | +3.3 | +0.194 ±0.401 | 2.032 | 1.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | BTCUSD | H4 | 10Y | 29 | +5.5 | +0.189 ±0.295 | 1.854 | 2.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | ETHUSD | H4 | 5Y | 16 | +3.5 | +0.220 ±0.476 | 2.021 | 1.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | ETHUSD | H4 | 10Y | 27 | -0.5 | -0.018 ±0.312 | 0.942 | 5.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | XRPUSD | H4 | 5Y | 11 | -0.5 | -0.048 ±0.123 | 0.592 | 1.1 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | XRPUSD | H4 | 10Y | 25 | -2.1 | -0.086 ±0.334 | 0.715 | 6.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | SOLUSD | H4 | 5Y | 13 | +1.4 | +0.105 ±0.274 | 1.76 | 0.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | SOLUSD | H4 | 10Y | 13 | +1.4 | +0.105 ±0.274 | 1.76 | 0.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | XMRUSD | H4 | 5Y | 5 | -0.8 | -0.152 ±0.207 | 0.275 | 0.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_calm | XMRUSD | H4 | 10Y | 5 | -0.8 | -0.152 ±0.207 | 0.275 | 0.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | BTCUSD | H4 | 5Y | 25 | +4.4 | +0.176 ±0.283 | 1.898 | 1.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | BTCUSD | H4 | 10Y | 46 | +10.6 | +0.230 ±0.246 | 2.069 | 2.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | ETHUSD | H4 | 5Y | 25 | +2.1 | +0.086 ±0.302 | 1.37 | 3.6 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | ETHUSD | H4 | 10Y | 47 | +4.5 | +0.096 ±0.207 | 1.381 | 3.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | XRPUSD | H4 | 5Y | 27 | +21.8 | +0.808 ±1.330 | 4.207 | 3.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | XRPUSD | H4 | 10Y | 39 | +44.1 | +1.132 ±1.072 | 4.81 | 3.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | SOLUSD | H4 | 5Y | 17 | +5.3 | +0.312 ±0.511 | 2.72 | 1.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | SOLUSD | H4 | 10Y | 17 | +5.3 | +0.312 ±0.511 | 2.72 | 1.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | XMRUSD | H4 | 5Y | 6 | +1.2 | +0.202 ±0.641 | 1.777 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_calm | XMRUSD | H4 | 10Y | 6 | +1.2 | +0.202 ±0.641 | 1.777 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 11 | -0.3 | -0.032 ±0.322 | 0.876 | 1.6 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 23 | +3.4 | +0.147 ±0.343 | 1.63 | 1.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | ETHUSD | H4 | 5Y | 9 | -0.2 | -0.027 ±0.226 | 0.852 | 1.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | ETHUSD | H4 | 10Y | 22 | +3.2 | +0.146 ±0.269 | 1.618 | 1.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | XRPUSD | H4 | 5Y | 20 | +21.2 | +1.061 ±1.790 | 5.287 | 2.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | XRPUSD | H4 | 10Y | 29 | +36.7 | +1.266 ±1.397 | 5.168 | 2.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | SOLUSD | H4 | 5Y | 8 | +7.1 | +0.882 ±1.005 | 7.122 | 0.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | SOLUSD | H4 | 10Y | 8 | +7.1 | +0.882 ±1.005 | 7.122 | 0.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | XMRUSD | H4 | 5Y | 5 | +0.2 | +0.047 ±0.720 | 1.15 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +vol_expanding | XMRUSD | H4 | 10Y | 5 | +0.2 | +0.047 ±0.720 | 1.15 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 31 | +5.3 | +0.170 ±0.253 | 1.995 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 50 | +9.8 | +0.197 ±0.214 | 1.977 | 2.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | ETHUSD | H4 | 5Y | 31 | +3.1 | +0.100 ±0.280 | 1.441 | 2.0 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | ETHUSD | H4 | 10Y | 51 | -2.1 | -0.042 ±0.191 | 0.855 | 6.2 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | XRPUSD | H4 | 5Y | 20 | -0.2 | -0.010 ±0.191 | 0.943 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | XRPUSD | H4 | 10Y | 40 | +3.3 | +0.082 ±0.326 | 1.295 | 6.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | SOLUSD | H4 | 5Y | 20 | +0.1 | +0.003 ±0.190 | 1.02 | 1.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | SOLUSD | H4 | 10Y | 20 | +0.1 | +0.003 ±0.190 | 1.02 | 1.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | XMRUSD | H4 | 5Y | 6 | +1.0 | +0.174 ±0.451 | 1.997 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -vol_expanding | XMRUSD | H4 | 10Y | 6 | +1.0 | +0.174 ±0.451 | 1.997 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | BTCUSD | H4 | 5Y | 26 | +1.1 | +0.041 ±0.211 | 1.195 | 1.6 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | BTCUSD | H4 | 10Y | 45 | +6.8 | +0.150 ±0.203 | 1.713 | 1.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | ETHUSD | H4 | 5Y | 17 | +1.9 | +0.115 ±0.444 | 1.481 | 2.2 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | ETHUSD | H4 | 10Y | 38 | +2.5 | +0.065 ±0.253 | 1.242 | 3.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | XRPUSD | H4 | 5Y | 22 | +18.4 | +0.835 ±1.632 | 4.238 | 5.4 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | XRPUSD | H4 | 10Y | 37 | +42.6 | +1.152 ±1.131 | 5.132 | 5.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | SOLUSD | H4 | 5Y | 16 | +7.7 | +0.479 ±0.532 | 5.476 | 0.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | SOLUSD | H4 | 10Y | 16 | +7.7 | +0.479 ±0.532 | 5.476 | 0.6 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | XMRUSD | H4 | 5Y | 7 | -0.9 | -0.128 ±0.323 | 0.538 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_uptrend | XMRUSD | H4 | 10Y | 7 | -0.9 | -0.128 ±0.323 | 0.538 | 1.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | BTCUSD | H4 | 5Y | 11 | +1.9 | +0.171 ±0.578 | 1.843 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | BTCUSD | H4 | 10Y | 21 | +0.8 | +0.039 ±0.330 | 1.162 | 3.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | ETHUSD | H4 | 5Y | 19 | -0.6 | -0.029 ±0.237 | 0.881 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | ETHUSD | H4 | 10Y | 27 | -2.5 | -0.094 ±0.197 | 0.679 | 3.9 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | XRPUSD | H4 | 5Y | 15 | +1.1 | +0.073 ±0.205 | 1.487 | 1.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | XRPUSD | H4 | 10Y | 28 | -2.5 | -0.089 ±0.216 | 0.711 | 6.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | SOLUSD | H4 | 5Y | 9 | -0.5 | -0.054 ±0.201 | 0.669 | 0.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | SOLUSD | H4 | 10Y | 9 | -0.5 | -0.054 ±0.201 | 0.669 | 0.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_uptrend | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | BTCUSD | H4 | 5Y | 28 | +1.4 | +0.049 ±0.198 | 1.239 | 1.8 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | BTCUSD | H4 | 10Y | 45 | +9.8 | +0.217 ±0.201 | 2.228 | 2.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | ETHUSD | H4 | 5Y | 23 | +1.1 | +0.049 ±0.349 | 1.186 | 2.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | ETHUSD | H4 | 10Y | 46 | +1.3 | +0.028 ±0.220 | 1.1 | 3.1 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | XRPUSD | H4 | 5Y | 23 | +9.0 | +0.389 ±0.745 | 2.628 | 2.5 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | XRPUSD | H4 | 10Y | 38 | +28.6 | +0.754 ±0.701 | 3.959 | 2.7 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | SOLUSD | H4 | 5Y | 16 | +7.8 | +0.489 ±0.531 | 6.167 | 0.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | SOLUSD | H4 | 10Y | 16 | +7.8 | +0.489 ±0.531 | 6.167 | 0.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | XMRUSD | H4 | 5Y | 6 | -0.6 | -0.106 ±0.380 | 0.621 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +d1_mom12_with | XMRUSD | H4 | 10Y | 6 | -0.6 | -0.106 ±0.380 | 0.621 | 1.3 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | BTCUSD | H4 | 5Y | 9 | +1.6 | +0.176 ±0.708 | 1.779 | 1.7 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | BTCUSD | H4 | 10Y | 18 | -1.6 | -0.088 ±0.376 | 0.73 | 4.8 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | ETHUSD | H4 | 5Y | 12 | +0.1 | +0.006 ±0.299 | 1.028 | 1.9 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | ETHUSD | H4 | 10Y | 19 | -0.5 | -0.027 ±0.247 | 0.9 | 2.5 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | XRPUSD | H4 | 5Y | 13 | +20.7 | +1.595 ±2.738 | 10.574 | 1.3 | n<100 |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | XRPUSD | H4 | 10Y | 25 | +16.4 | +0.655 ±1.439 | 3.228 | 5.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | SOLUSD | H4 | 5Y | 8 | -0.2 | -0.020 ±0.202 | 0.867 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | SOLUSD | H4 | 10Y | 8 | -0.2 | -0.020 ±0.202 | 0.867 | 0.4 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | -d1_mom12_with | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout_wide@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|+vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|+vol_calm|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|+vol_calm|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+vol_calm|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+vol_calm|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+vol_calm|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|-vol_calm|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|-vol_calm|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|-vol_calm|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-vol_calm|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-vol_calm|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-vol_calm|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|+vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|+vol_expanding|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|+vol_expanding|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+vol_expanding|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+vol_expanding|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+vol_expanding|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|-vol_expanding|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|-vol_expanding|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|-vol_expanding|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-vol_expanding|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-vol_expanding|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-vol_expanding|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|+d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|+d1_uptrend|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|+d1_uptrend|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+d1_uptrend|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+d1_uptrend|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+d1_uptrend|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|-d1_uptrend|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|-d1_uptrend|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|-d1_uptrend|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-d1_uptrend|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-d1_uptrend|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-d1_uptrend|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|+d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|+d1_mom12_with|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|+d1_mom12_with|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+d1_mom12_with|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|+d1_mom12_with|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|+d1_mom12_with|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|-d1_mom12_with|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|-d1_mom12_with|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|-d1_mom12_with|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-d1_mom12_with|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|-d1_mom12_with|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|-d1_mom12_with|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
