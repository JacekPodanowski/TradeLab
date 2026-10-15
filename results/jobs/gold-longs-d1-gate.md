# JOB gold-longs-d1-gate | filter | golden_master@v7, xauusd_h4_donchian@v1, xauusd_h4_breakout_ema@v1, keltner_breakout@v6, keltner_d1_trend@v1 | 2026-10-15 13:39 UTC | 90 runs in 537s
Q: Does a daily trend gate (close above the D1 SMA 200, or a positive 12-month return) keep the gold longs out of the 2020-22 fall?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v7 | base | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | base | 2020-08-07..2022-09-30 | 84 | -10.0 | -0.118 ±0.290 | n<100 |
| golden_master@v7 | +d1_above_sma200 | 5Y | 183 | +66.2 | +0.362 ±0.231 | screen ✓ |
| golden_master@v7 | +d1_above_sma200 | 10Y | 311 | +55.4 | +0.178 ±0.171 | screen ✓ |
| golden_master@v7 | +d1_above_sma200 | 2020-08-07..2022-09-30 | 29 | +2.0 | +0.069 ±0.516 | n<100 |
| golden_master@v7 | -d1_above_sma200 | 5Y | 48 | +5.9 | +0.124 ±0.455 | n<100 |
| golden_master@v7 | -d1_above_sma200 | 10Y | 100 | -2.1 | -0.021 ±0.281 |  |
| golden_master@v7 | -d1_above_sma200 | 2020-08-07..2022-09-30 | 28 | -4.1 | -0.147 ±0.519 | n<100 |
| golden_master@v7 | +d1_mom12_up | 5Y | 191 | +64.8 | +0.339 ±0.227 | screen ✓ |
| golden_master@v7 | +d1_mom12_up | 10Y | 306 | +40.8 | +0.133 ±0.172 | screen ✓ |
| golden_master@v7 | +d1_mom12_up | 2020-08-07..2022-09-30 | 20 | -1.8 | -0.092 ±0.635 | n<100 |
| golden_master@v7 | -d1_mom12_up | 5Y | 39 | +8.4 | +0.216 ±0.506 | n<100 |
| golden_master@v7 | -d1_mom12_up | 10Y | 87 | +10.2 | +0.117 ±0.319 | n<100 |
| golden_master@v7 | -d1_mom12_up | 2020-08-07..2022-09-30 | 26 | +5.1 | +0.198 ±0.606 | n<100 |
| xauusd_h4_donchian@v1 | base | 5Y | 156 | +49.5 | +0.318 ±0.192 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 10Y | 291 | +40.7 | +0.140 ±0.138 | screen ✓ |
| xauusd_h4_donchian@v1 | base | 2020-08-07..2022-09-30 | 47 | -10.7 | -0.227 ±0.312 | n<100 |
| xauusd_h4_donchian@v1 | +d1_above_sma200 | 5Y | 140 | +48.8 | +0.349 ±0.203 | screen ✓ |
| xauusd_h4_donchian@v1 | +d1_above_sma200 | 10Y | 241 | +44.8 | +0.186 ±0.153 | screen ✓ |
| xauusd_h4_donchian@v1 | +d1_above_sma200 | 2020-08-07..2022-09-30 | 20 | -0.3 | -0.015 ±0.513 | n<100 |
| xauusd_h4_donchian@v1 | -d1_above_sma200 | 5Y | 17 | -0.3 | -0.017 ±0.571 | n<100 |
| xauusd_h4_donchian@v1 | -d1_above_sma200 | 10Y | 36 | -3.7 | -0.102 ±0.381 | n<100 |
| xauusd_h4_donchian@v1 | -d1_above_sma200 | 2020-08-07..2022-09-30 | 7 | -4.9 | -0.701 ±0.671 | n<100 |
| xauusd_h4_donchian@v1 | +d1_mom12_up | 5Y | 131 | +52.2 | +0.398 ±0.210 | screen ✓ |
| xauusd_h4_donchian@v1 | +d1_mom12_up | 10Y | 215 | +41.8 | +0.194 ±0.162 | screen ✓ |
| xauusd_h4_donchian@v1 | +d1_mom12_up | 2020-08-07..2022-09-30 | 12 | +4.4 | +0.365 ±0.695 | n<100 |
| xauusd_h4_donchian@v1 | -d1_mom12_up | 5Y | 27 | -1.8 | -0.068 ±0.448 | n<100 |
| xauusd_h4_donchian@v1 | -d1_mom12_up | 10Y | 59 | -8.0 | -0.135 ±0.300 | n<100 |
| xauusd_h4_donchian@v1 | -d1_mom12_up | 2020-08-07..2022-09-30 | 13 | -4.2 | -0.322 ±0.586 | n<100 |
| xauusd_h4_breakout_ema@v1 | base | 5Y | 168 | +45.7 | +0.272 ±0.178 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | base | 10Y | 325 | +32.6 | +0.100 ±0.127 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | base | 2020-08-07..2022-09-30 | 48 | -9.2 | -0.191 ±0.291 | n<100 |
| xauusd_h4_breakout_ema@v1 | +d1_above_sma200 | 5Y | 156 | +40.2 | +0.258 ±0.185 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +d1_above_sma200 | 10Y | 273 | +38.2 | +0.140 ±0.138 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +d1_above_sma200 | 2020-08-07..2022-09-30 | 24 | -2.3 | -0.096 ±0.433 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_above_sma200 | 5Y | 17 | +0.4 | +0.022 ±0.552 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_above_sma200 | 10Y | 39 | -5.8 | -0.148 ±0.346 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_above_sma200 | 2020-08-07..2022-09-30 | 7 | -4.9 | -0.702 ±0.671 | n<100 |
| xauusd_h4_breakout_ema@v1 | +d1_mom12_up | 5Y | 142 | +46.6 | +0.328 ±0.195 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +d1_mom12_up | 10Y | 241 | +40.9 | +0.170 ±0.147 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +d1_mom12_up | 2020-08-07..2022-09-30 | 13 | +3.2 | +0.243 ±0.656 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_mom12_up | 5Y | 28 | -0.4 | -0.014 ±0.421 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_mom12_up | 10Y | 63 | -8.2 | -0.131 ±0.279 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_mom12_up | 2020-08-07..2022-09-30 | 14 | -3.1 | -0.224 ±0.526 | n<100 |
| keltner_breakout@v6 | base | 5Y | 422 | +17.0 | +0.040 ±0.115 |  |
| keltner_breakout@v6 | base | 10Y | 763 | +51.6 | +0.068 ±0.092 | screen ✓ |
| keltner_breakout@v6 | base | 2020-08-07..2022-09-30 | 133 | -35.8 | -0.269 ±0.163 |  |
| keltner_breakout@v6 | +d1_above_sma200 | 5Y | 364 | -4.0 | -0.011 ±0.112 |  |
| keltner_breakout@v6 | +d1_above_sma200 | 10Y | 593 | +43.3 | +0.073 ±0.103 | screen ✓ |
| keltner_breakout@v6 | +d1_above_sma200 | 2020-08-07..2022-09-30 | 57 | -21.7 | -0.381 ±0.205 | n<100 |
| keltner_breakout@v6 | -d1_above_sma200 | 5Y | 63 | +22.6 | +0.359 ±0.417 | n<100 screen ✓ |
| keltner_breakout@v6 | -d1_above_sma200 | 10Y | 124 | +16.9 | +0.136 ±0.254 | screen ✓ |
| keltner_breakout@v6 | -d1_above_sma200 | 2020-08-07..2022-09-30 | 33 | -10.6 | -0.322 ±0.280 | n<100 |
| keltner_breakout@v6 | +d1_mom12_up | 5Y | 338 | +15.2 | +0.045 ±0.129 |  |
| keltner_breakout@v6 | +d1_mom12_up | 10Y | 519 | +60.4 | +0.116 ±0.118 | screen ✓ |
| keltner_breakout@v6 | +d1_mom12_up | 2020-08-07..2022-09-30 | 76 | -18.2 | -0.240 ±0.240 | n<100 |
| keltner_breakout@v6 | -d1_mom12_up | 5Y | 85 | +0.8 | +0.010 ±0.246 | n<100 |
| keltner_breakout@v6 | -d1_mom12_up | 10Y | 174 | -0.8 | -0.005 ±0.170 |  |
| keltner_breakout@v6 | -d1_mom12_up | 2020-08-07..2022-09-30 | 57 | -17.6 | -0.309 ±0.207 | n<100 |
| keltner_d1_trend@v1 | base | 5Y | 26 | +9.5 | +0.366 ±0.562 | n<100 |
| keltner_d1_trend@v1 | base | 10Y | 49 | +9.7 | +0.199 ±0.365 | n<100 screen ✓ |
| keltner_d1_trend@v1 | base | 2020-08-07..2022-09-30 | 4 | -0.1 | -0.035 ±0.962 | n<100 |
| keltner_d1_trend@v1 | +d1_above_sma200 | 5Y | 26 | +6.5 | +0.250 ±0.571 | n<100 |
| keltner_d1_trend@v1 | +d1_above_sma200 | 10Y | 41 | +11.4 | +0.279 ±0.430 | n<100 screen ✓ |
| keltner_d1_trend@v1 | +d1_above_sma200 | 2020-08-07..2022-09-30 | 4 | -0.3 | -0.069 ±0.955 | n<100 |
| keltner_d1_trend@v1 | -d1_above_sma200 | 5Y | 3 | +3.2 | +1.074 ±1.002 | n<100 |
| keltner_d1_trend@v1 | -d1_above_sma200 | 10Y | 7 | +1.6 | +0.231 ±0.629 | n<100 |
| keltner_d1_trend@v1 | -d1_above_sma200 | 2020-08-07..2022-09-30 | 1 | +0.3 | +0.255 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_up | 5Y | 26 | +7.0 | +0.269 ±0.564 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_up | 10Y | 38 | +10.5 | +0.277 ±0.437 | n<100 screen ✓ |
| keltner_d1_trend@v1 | +d1_mom12_up | 2020-08-07..2022-09-30 | 4 | -0.4 | -0.089 ±1.006 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_up | 5Y | 3 | +2.5 | +0.845 ±1.487 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_up | 10Y | 9 | +6.2 | +0.692 ±0.990 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_up | 2020-08-07..2022-09-30 | 1 | -0.8 | -0.836 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v7 | base | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | base | XAUUSD | H1 | 2020-08-07..2022-09-30 | 84 | -10.0 | -0.118 ±0.290 | 0.828 | 19.4 | n<100 |
| golden_master@v7 | +d1_above_sma200 | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v7 | +d1_above_sma200 | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v7 | +d1_above_sma200 | XAUUSD | H1 | 2020-08-07..2022-09-30 | 29 | +2.0 | +0.069 ±0.516 | 1.114 | 8.2 | n<100 |
| golden_master@v7 | -d1_above_sma200 | XAUUSD | H1 | 5Y | 48 | +5.9 | +0.124 ±0.455 | 1.177 | 10.0 | n<100 |
| golden_master@v7 | -d1_above_sma200 | XAUUSD | H1 | 10Y | 100 | -2.1 | -0.021 ±0.281 | 0.97 | 17.7 |  |
| golden_master@v7 | -d1_above_sma200 | XAUUSD | H1 | 2020-08-07..2022-09-30 | 28 | -4.1 | -0.147 ±0.519 | 0.796 | 9.9 | n<100 |
| golden_master@v7 | +d1_mom12_up | XAUUSD | H1 | 5Y | 191 | +64.8 | +0.339 ±0.227 | 1.58 | 10.6 |  |
| golden_master@v7 | +d1_mom12_up | XAUUSD | H1 | 10Y | 306 | +40.8 | +0.133 ±0.172 | 1.207 | 35.7 |  |
| golden_master@v7 | +d1_mom12_up | XAUUSD | H1 | 2020-08-07..2022-09-30 | 20 | -1.8 | -0.092 ±0.635 | 0.866 | 10.6 | n<100 |
| golden_master@v7 | -d1_mom12_up | XAUUSD | H1 | 5Y | 39 | +8.4 | +0.216 ±0.506 | 1.33 | 9.3 | n<100 |
| golden_master@v7 | -d1_mom12_up | XAUUSD | H1 | 10Y | 87 | +10.2 | +0.117 ±0.319 | 1.173 | 21.7 | n<100 |
| golden_master@v7 | -d1_mom12_up | XAUUSD | H1 | 2020-08-07..2022-09-30 | 26 | +5.1 | +0.198 ±0.606 | 1.313 | 6.2 | n<100 |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 5Y | 156 | +49.5 | +0.318 ±0.192 | 1.574 | 11.3 |  |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 10Y | 291 | +40.7 | +0.140 ±0.138 | 1.225 | 25.9 |  |
| xauusd_h4_donchian@v1 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 47 | -10.7 | -0.227 ±0.312 | 0.693 | 16.8 | n<100 |
| xauusd_h4_donchian@v1 | +d1_above_sma200 | XAUUSD | H4 | 5Y | 140 | +48.8 | +0.349 ±0.203 | 1.643 | 10.3 |  |
| xauusd_h4_donchian@v1 | +d1_above_sma200 | XAUUSD | H4 | 10Y | 241 | +44.8 | +0.186 ±0.153 | 1.307 | 15.9 |  |
| xauusd_h4_donchian@v1 | +d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 20 | -0.3 | -0.015 ±0.513 | 0.978 | 4.7 | n<100 |
| xauusd_h4_donchian@v1 | -d1_above_sma200 | XAUUSD | H4 | 5Y | 17 | -0.3 | -0.017 ±0.571 | 0.974 | 7.3 | n<100 |
| xauusd_h4_donchian@v1 | -d1_above_sma200 | XAUUSD | H4 | 10Y | 36 | -3.7 | -0.102 ±0.381 | 0.856 | 14.7 | n<100 |
| xauusd_h4_donchian@v1 | -d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 7 | -4.9 | -0.701 ±0.671 | 0.262 | 6.6 | n<100 |
| xauusd_h4_donchian@v1 | +d1_mom12_up | XAUUSD | H4 | 5Y | 131 | +52.2 | +0.398 ±0.210 | 1.764 | 10.0 |  |
| xauusd_h4_donchian@v1 | +d1_mom12_up | XAUUSD | H4 | 10Y | 215 | +41.8 | +0.194 ±0.162 | 1.324 | 14.4 |  |
| xauusd_h4_donchian@v1 | +d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 12 | +4.4 | +0.365 ±0.695 | 1.708 | 2.1 | n<100 |
| xauusd_h4_donchian@v1 | -d1_mom12_up | XAUUSD | H4 | 5Y | 27 | -1.8 | -0.068 ±0.448 | 0.903 | 9.0 | n<100 |
| xauusd_h4_donchian@v1 | -d1_mom12_up | XAUUSD | H4 | 10Y | 59 | -8.0 | -0.135 ±0.300 | 0.818 | 17.5 | n<100 |
| xauusd_h4_donchian@v1 | -d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 13 | -4.2 | -0.322 ±0.586 | 0.585 | 6.7 | n<100 |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 5Y | 168 | +45.7 | +0.272 ±0.178 | 1.508 | 7.8 |  |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 10Y | 325 | +32.6 | +0.100 ±0.127 | 1.166 | 20.1 |  |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 48 | -9.2 | -0.191 ±0.291 | 0.716 | 14.1 | n<100 |
| xauusd_h4_breakout_ema@v1 | +d1_above_sma200 | XAUUSD | H4 | 5Y | 156 | +40.2 | +0.258 ±0.185 | 1.476 | 11.7 |  |
| xauusd_h4_breakout_ema@v1 | +d1_above_sma200 | XAUUSD | H4 | 10Y | 273 | +38.2 | +0.140 ±0.138 | 1.239 | 15.3 |  |
| xauusd_h4_breakout_ema@v1 | +d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 24 | -2.3 | -0.096 ±0.433 | 0.851 | 5.5 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_above_sma200 | XAUUSD | H4 | 5Y | 17 | +0.4 | +0.022 ±0.552 | 1.035 | 7.0 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_above_sma200 | XAUUSD | H4 | 10Y | 39 | -5.8 | -0.148 ±0.346 | 0.785 | 15.3 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 7 | -4.9 | -0.702 ±0.671 | 0.261 | 6.7 | n<100 |
| xauusd_h4_breakout_ema@v1 | +d1_mom12_up | XAUUSD | H4 | 5Y | 142 | +46.6 | +0.328 ±0.195 | 1.636 | 9.2 |  |
| xauusd_h4_breakout_ema@v1 | +d1_mom12_up | XAUUSD | H4 | 10Y | 241 | +40.9 | +0.170 ±0.147 | 1.296 | 11.5 |  |
| xauusd_h4_breakout_ema@v1 | +d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 13 | +3.2 | +0.243 ±0.656 | 1.437 | 2.4 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_mom12_up | XAUUSD | H4 | 5Y | 28 | -0.4 | -0.014 ±0.421 | 0.978 | 7.8 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_mom12_up | XAUUSD | H4 | 10Y | 63 | -8.2 | -0.131 ±0.279 | 0.815 | 18.5 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 14 | -3.1 | -0.224 ±0.526 | 0.657 | 5.5 | n<100 |
| keltner_breakout@v6 | base | XAUUSD | H1 | 5Y | 311 | +9.0 | +0.029 ±0.139 | 1.055 | 37.8 |  |
| keltner_breakout@v6 | base | XAUUSD | H1 | 10Y | 567 | +34.7 | +0.061 ±0.111 | 1.112 | 39.8 |  |
| keltner_breakout@v6 | base | XAUUSD | H1 | 2020-08-07..2022-09-30 | 108 | -24.9 | -0.231 ±0.191 | 0.634 | 29.3 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 5Y | 111 | +8.0 | +0.072 ±0.198 | 1.174 | 12.7 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 10Y | 196 | +16.9 | +0.086 ±0.162 | 1.193 | 14.0 |  |
| keltner_breakout@v6 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 25 | -10.9 | -0.437 ±0.257 | 0.29 | 11.7 | n<100 |
| keltner_breakout@v6 | +d1_above_sma200 | XAUUSD | H1 | 5Y | 264 | -2.8 | -0.010 ±0.138 | 0.98 | 49.5 |  |
| keltner_breakout@v6 | +d1_above_sma200 | XAUUSD | H1 | 10Y | 436 | +26.7 | +0.061 ±0.124 | 1.116 | 54.7 |  |
| keltner_breakout@v6 | +d1_above_sma200 | XAUUSD | H1 | 2020-08-07..2022-09-30 | 45 | -15.0 | -0.333 ±0.242 | 0.442 | 15.1 | n<100 |
| keltner_breakout@v6 | +d1_above_sma200 | XAUUSD | H4 | 5Y | 100 | -1.2 | -0.012 ±0.190 | 0.972 | 15.3 |  |
| keltner_breakout@v6 | +d1_above_sma200 | XAUUSD | H4 | 10Y | 157 | +16.6 | +0.106 ±0.182 | 1.24 | 17.8 |  |
| keltner_breakout@v6 | +d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 12 | -6.7 | -0.561 ±0.356 | 0.197 | 6.7 | n<100 |
| keltner_breakout@v6 | -d1_above_sma200 | XAUUSD | H1 | 5Y | 50 | +11.3 | +0.226 ±0.469 | 1.391 | 10.7 | n<100 |
| keltner_breakout@v6 | -d1_above_sma200 | XAUUSD | H1 | 10Y | 97 | +9.7 | +0.100 ±0.293 | 1.171 | 12.4 | n<100 |
| keltner_breakout@v6 | -d1_above_sma200 | XAUUSD | H1 | 2020-08-07..2022-09-30 | 29 | -8.7 | -0.300 ±0.309 | 0.523 | 8.7 | n<100 |
| keltner_breakout@v6 | -d1_above_sma200 | XAUUSD | H4 | 5Y | 13 | +11.3 | +0.868 ±0.905 | 4.034 | 2.5 | n<100 |
| keltner_breakout@v6 | -d1_above_sma200 | XAUUSD | H4 | 10Y | 27 | +7.2 | +0.266 ±0.508 | 1.621 | 5.6 | n<100 |
| keltner_breakout@v6 | -d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 4 | -1.9 | -0.486 ±0.648 | 0.234 | 2.5 | n<100 |
| keltner_breakout@v6 | +d1_mom12_up | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v6 | +d1_mom12_up | XAUUSD | H1 | 10Y | 382 | +35.4 | +0.093 ±0.141 | 1.175 | 42.3 |  |
| keltner_breakout@v6 | +d1_mom12_up | XAUUSD | H1 | 2020-08-07..2022-09-30 | 62 | -12.4 | -0.200 ±0.283 | 0.694 | 16.8 | n<100 |
| keltner_breakout@v6 | +d1_mom12_up | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v6 | +d1_mom12_up | XAUUSD | H4 | 10Y | 137 | +25.0 | +0.182 ±0.212 | 1.426 | 13.3 |  |
| keltner_breakout@v6 | +d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 14 | -5.8 | -0.414 ±0.359 | 0.324 | 5.9 | n<100 |
| keltner_breakout@v6 | -d1_mom12_up | XAUUSD | H1 | 5Y | 66 | +2.5 | +0.038 ±0.295 | 1.068 | 13.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_up | XAUUSD | H1 | 10Y | 134 | +2.1 | +0.016 ±0.206 | 1.028 | 15.4 |  |
| keltner_breakout@v6 | -d1_mom12_up | XAUUSD | H1 | 2020-08-07..2022-09-30 | 46 | -12.5 | -0.271 ±0.240 | 0.547 | 13.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_up | XAUUSD | H4 | 5Y | 19 | -1.7 | -0.089 ±0.415 | 0.815 | 5.7 | n<100 |
| keltner_breakout@v6 | -d1_mom12_up | XAUUSD | H4 | 10Y | 40 | -2.9 | -0.073 ±0.277 | 0.849 | 8.1 | n<100 |
| keltner_breakout@v6 | -d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 11 | -5.1 | -0.468 ±0.381 | 0.248 | 5.7 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 5Y | 26 | +9.5 | +0.366 ±0.562 | 1.896 | 3.6 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 10Y | 49 | +9.7 | +0.199 ±0.365 | 1.456 | 5.4 | n<100 |
| keltner_d1_trend@v1 | base | XAUUSD | H4 | 2020-08-07..2022-09-30 | 4 | -0.1 | -0.035 ±0.962 | 0.927 | 1.6 | n<100 |
| keltner_d1_trend@v1 | +d1_above_sma200 | XAUUSD | H4 | 5Y | 26 | +6.5 | +0.250 ±0.571 | 1.517 | 3.7 | n<100 |
| keltner_d1_trend@v1 | +d1_above_sma200 | XAUUSD | H4 | 10Y | 41 | +11.4 | +0.279 ±0.430 | 1.614 | 3.7 | n<100 |
| keltner_d1_trend@v1 | +d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 4 | -0.3 | -0.069 ±0.955 | 0.855 | 1.8 | n<100 |
| keltner_d1_trend@v1 | -d1_above_sma200 | XAUUSD | H4 | 5Y | 3 | +3.2 | +1.074 ±1.002 | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | -d1_above_sma200 | XAUUSD | H4 | 10Y | 7 | +1.6 | +0.231 ±0.629 | 2.008 | 1.6 | n<100 |
| keltner_d1_trend@v1 | -d1_above_sma200 | XAUUSD | H4 | 2020-08-07..2022-09-30 | 1 | +0.3 | +0.255 | - | 0.0 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_up | XAUUSD | H4 | 5Y | 26 | +7.0 | +0.269 ±0.564 | 1.593 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_up | XAUUSD | H4 | 10Y | 38 | +10.5 | +0.277 ±0.437 | 1.623 | 3.6 | n<100 |
| keltner_d1_trend@v1 | +d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 4 | -0.4 | -0.089 ±1.006 | 0.832 | 1.9 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_up | XAUUSD | H4 | 5Y | 3 | +2.5 | +0.845 ±1.487 | 4.031 | 0.8 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_up | XAUUSD | H4 | 10Y | 9 | +6.2 | +0.692 ±0.990 | 3.225 | 1.0 | n<100 |
| keltner_d1_trend@v1 | -d1_mom12_up | XAUUSD | H4 | 2020-08-07..2022-09-30 | 1 | -0.8 | -0.836 | 0.0 | 0.8 | n<100 |
