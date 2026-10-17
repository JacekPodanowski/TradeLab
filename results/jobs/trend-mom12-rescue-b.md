# JOB trend-mom12-rescue-b | filter | lw_vol_breakout_f@v1, gaussian_macd_rsi@v1, ger40_ma_stack_rsi_engulf_long@v1, nas100_macd_session@v1, xauusd_h1_trend_follow_or@v1, gold_day_session_trend@v1, turtle_fixed_bracket@v2, xauusd_vwap_ema_regime@v1 | 2026-10-17 02:08 UTC | 54 runs in 393s
Q: Are the 10-year losses of eight single-market trend families the trades against the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| lw_vol_breakout_f@v1 | base | 5Y | 1210 | -36.5 | -0.030 ±0.077 | -0.63 |  |
| lw_vol_breakout_f@v1 | base | 10Y | 2350 | -5.2 | -0.002 ±0.056 | -0.06 |  |
| lw_vol_breakout_f@v1 | +d1_mom12_with | 5Y | 645 | -2.3 | -0.004 ±0.106 | -0.06 |  |
| lw_vol_breakout_f@v1 | +d1_mom12_with | 10Y | 1104 | +0.6 | +0.001 ±0.082 | +0.01 |  |
| lw_vol_breakout_f@v1 | -d1_mom12_with | 5Y | 568 | -33.3 | -0.059 ±0.112 | -0.84 |  |
| lw_vol_breakout_f@v1 | -d1_mom12_with | 10Y | 1026 | -36.3 | -0.035 ±0.084 | -0.68 |  |
| gaussian_macd_rsi@v1 | base | 5Y | 222 | -4.4 | -0.020 ±0.106 | -0.30 |  |
| gaussian_macd_rsi@v1 | base | 10Y | 455 | -3.9 | -0.009 ±0.074 | -0.19 |  |
| gaussian_macd_rsi@v1 | +d1_mom12_with | 5Y | 118 | -4.0 | -0.034 ±0.148 | -0.37 |  |
| gaussian_macd_rsi@v1 | +d1_mom12_with | 10Y | 220 | -6.3 | -0.029 ±0.106 | -0.44 |  |
| gaussian_macd_rsi@v1 | -d1_mom12_with | 5Y | 125 | +1.5 | +0.012 ±0.133 | +0.15 |  |
| gaussian_macd_rsi@v1 | -d1_mom12_with | 10Y | 236 | +4.3 | +0.018 ±0.100 | +0.30 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | base | 5Y | 285 | +25.0 | +0.088 ±0.094 | +1.54 | screen ✓ |
| ger40_ma_stack_rsi_engulf_long@v1 | base | 10Y | 537 | -1.9 | -0.003 ±0.067 | -0.09 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | +d1_mom12_with | 5Y | 191 | +18.8 | +0.098 ±0.116 | +1.42 | screen ✓ |
| ger40_ma_stack_rsi_engulf_long@v1 | +d1_mom12_with | 10Y | 366 | -1.8 | -0.005 ±0.081 | -0.10 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | -d1_mom12_with | 5Y | 46 | +13.5 | +0.293 ±0.228 | +2.03 | n<100 screen ✓ |
| ger40_ma_stack_rsi_engulf_long@v1 | -d1_mom12_with | 10Y | 129 | +10.9 | +0.084 ±0.138 | +0.99 | screen ✓ |
| nas100_macd_session@v1 | base | 5Y | 599 | +46.3 | +0.077 ±0.068 | +1.87 | screen ✓ |
| nas100_macd_session@v1 | base | 10Y | 1180 | -34.5 | -0.029 ±0.048 | -1.01 |  |
| nas100_macd_session@v1 | +d1_mom12_with | 5Y | 360 | +33.6 | +0.093 ±0.087 | +1.76 | screen ✓ |
| nas100_macd_session@v1 | +d1_mom12_with | 10Y | 648 | +20.6 | +0.032 ±0.064 | +0.82 |  |
| nas100_macd_session@v1 | -d1_mom12_with | 5Y | 337 | +22.6 | +0.067 ±0.091 | +1.20 | screen ✓ |
| nas100_macd_session@v1 | -d1_mom12_with | 10Y | 598 | -21.0 | -0.035 ±0.068 | -0.84 |  |
| xauusd_h1_trend_follow_or@v1 | base | 5Y | 1164 | -2.0 | -0.002 ±0.047 | -0.06 |  |
| xauusd_h1_trend_follow_or@v1 | base | 10Y | 2242 | -104.6 | -0.047 ±0.034 | -2.27 |  |
| xauusd_h1_trend_follow_or@v1 | +d1_mom12_with | 5Y | 946 | +10.7 | +0.011 ±0.052 | +0.37 |  |
| xauusd_h1_trend_follow_or@v1 | +d1_mom12_with | 10Y | 1592 | -76.0 | -0.048 ±0.040 | -1.94 |  |
| xauusd_h1_trend_follow_or@v1 | -d1_mom12_with | 5Y | 219 | -13.8 | -0.063 ±0.108 | -0.96 |  |
| xauusd_h1_trend_follow_or@v1 | -d1_mom12_with | 10Y | 451 | -20.6 | -0.046 ±0.074 | -1.00 |  |
| gold_day_session_trend@v1 | base | 5Y | 379 | +4.5 | +0.012 ±0.072 | +0.27 |  |
| gold_day_session_trend@v1 | base | 10Y | 870 | -28.0 | -0.032 ±0.047 | -1.13 |  |
| gold_day_session_trend@v1 | +d1_mom12_with | 5Y | 364 | +4.7 | +0.013 ±0.074 | +0.29 |  |
| gold_day_session_trend@v1 | +d1_mom12_with | 10Y | 748 | -16.2 | -0.022 ±0.052 | -0.70 |  |
| gold_day_session_trend@v1 | -d1_mom12_with | 5Y | 15 | -0.2 | -0.015 ±0.274 | -0.09 | n<100 |
| gold_day_session_trend@v1 | -d1_mom12_with | 10Y | 122 | -11.9 | -0.097 ±0.121 | -1.32 |  |
| turtle_fixed_bracket@v2 | base | 5Y | 459 | +15.2 | +0.033 ±0.136 | +0.37 |  |
| turtle_fixed_bracket@v2 | base | 10Y | 925 | -9.0 | -0.010 ±0.101 | -0.15 |  |
| turtle_fixed_bracket@v2 | +d1_mom12_with | 5Y | 227 | +48.9 | +0.215 ±0.231 | +1.40 | screen ✓ |
| turtle_fixed_bracket@v2 | +d1_mom12_with | 10Y | 482 | -0.3 | -0.001 ±0.162 | -0.01 |  |
| turtle_fixed_bracket@v2 | -d1_mom12_with | 5Y | 205 | -19.2 | -0.094 ±0.175 | -0.83 |  |
| turtle_fixed_bracket@v2 | -d1_mom12_with | 10Y | 415 | -39.3 | -0.095 ±0.119 | -1.22 |  |
| xauusd_vwap_ema_regime@v1 | base | 5Y | 2118 | -196.1 | -0.093 ±0.108 | -1.32 |  |
| xauusd_vwap_ema_regime@v1 | base | 10Y | 4237 | -395.0 | -0.093 ±0.077 | -1.87 |  |
| xauusd_vwap_ema_regime@v1 | +d1_mom12_with | 5Y | 1265 | +24.7 | +0.020 ±0.146 | +0.21 |  |
| xauusd_vwap_ema_regime@v1 | +d1_mom12_with | 10Y | 2228 | -91.1 | -0.041 ±0.109 | -0.61 |  |
| xauusd_vwap_ema_regime@v1 | -d1_mom12_with | 5Y | 1109 | -303.4 | -0.274 ±0.132 | -3.22 |  |
| xauusd_vwap_ema_regime@v1 | -d1_mom12_with | 10Y | 2022 | -425.8 | -0.211 ±0.102 | -3.24 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| lw_vol_breakout_f@v1 | base | XAUUSD | H1 | 5Y | 1210 | -36.5 | -0.030 ±0.077 | 0.958 | 84.6 |  |
| lw_vol_breakout_f@v1 | base | XAUUSD | H1 | 10Y | 2350 | -5.2 | -0.002 ±0.056 | 0.997 | 100.5 |  |
| lw_vol_breakout_f@v1 | +d1_mom12_with | XAUUSD | H1 | 5Y | 645 | -2.3 | -0.004 ±0.106 | 0.995 | 78.8 |  |
| lw_vol_breakout_f@v1 | +d1_mom12_with | XAUUSD | H1 | 10Y | 1104 | +0.6 | +0.001 ±0.082 | 1.001 | 83.1 |  |
| lw_vol_breakout_f@v1 | -d1_mom12_with | XAUUSD | H1 | 5Y | 568 | -33.3 | -0.059 ±0.112 | 0.92 | 60.9 |  |
| lw_vol_breakout_f@v1 | -d1_mom12_with | XAUUSD | H1 | 10Y | 1026 | -36.3 | -0.035 ±0.084 | 0.952 | 64.3 |  |
| gaussian_macd_rsi@v1 | base | XAUUSD | H4 | 5Y | 222 | -4.4 | -0.020 ±0.106 | 0.954 | 20.1 |  |
| gaussian_macd_rsi@v1 | base | XAUUSD | H4 | 10Y | 455 | -3.9 | -0.009 ±0.074 | 0.98 | 22.4 |  |
| gaussian_macd_rsi@v1 | +d1_mom12_with | XAUUSD | H4 | 5Y | 118 | -4.0 | -0.034 ±0.148 | 0.926 | 24.2 |  |
| gaussian_macd_rsi@v1 | +d1_mom12_with | XAUUSD | H4 | 10Y | 220 | -6.3 | -0.029 ±0.106 | 0.935 | 29.6 |  |
| gaussian_macd_rsi@v1 | -d1_mom12_with | XAUUSD | H4 | 5Y | 125 | +1.5 | +0.012 ±0.133 | 1.032 | 10.4 |  |
| gaussian_macd_rsi@v1 | -d1_mom12_with | XAUUSD | H4 | 10Y | 236 | +4.3 | +0.018 ±0.100 | 1.047 | 10.4 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | base | GER40 | H1 | 5Y | 285 | +25.0 | +0.088 ±0.094 | 1.213 | 10.4 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | base | GER40 | H1 | 10Y | 537 | -1.9 | -0.003 ±0.067 | 0.992 | 40.0 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | +d1_mom12_with | GER40 | H1 | 5Y | 191 | +18.8 | +0.098 ±0.116 | 1.24 | 8.8 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | +d1_mom12_with | GER40 | H1 | 10Y | 366 | -1.8 | -0.005 ±0.081 | 0.989 | 29.0 |  |
| ger40_ma_stack_rsi_engulf_long@v1 | -d1_mom12_with | GER40 | H1 | 5Y | 46 | +13.5 | +0.293 ±0.228 | 1.941 | 2.9 | n<100 |
| ger40_ma_stack_rsi_engulf_long@v1 | -d1_mom12_with | GER40 | H1 | 10Y | 129 | +10.9 | +0.084 ±0.138 | 1.211 | 14.9 |  |
| nas100_macd_session@v1 | base | NAS100 | H1 | 5Y | 599 | +46.3 | +0.077 ±0.068 | 1.174 | 13.5 |  |
| nas100_macd_session@v1 | base | NAS100 | H1 | 10Y | 1180 | -34.5 | -0.029 ±0.048 | 0.941 | 86.7 |  |
| nas100_macd_session@v1 | +d1_mom12_with | NAS100 | H1 | 5Y | 360 | +33.6 | +0.093 ±0.087 | 1.217 | 9.8 |  |
| nas100_macd_session@v1 | +d1_mom12_with | NAS100 | H1 | 10Y | 648 | +20.6 | +0.032 ±0.064 | 1.07 | 31.9 |  |
| nas100_macd_session@v1 | -d1_mom12_with | NAS100 | H1 | 5Y | 337 | +22.6 | +0.067 ±0.091 | 1.147 | 12.5 |  |
| nas100_macd_session@v1 | -d1_mom12_with | NAS100 | H1 | 10Y | 598 | -21.0 | -0.035 ±0.068 | 0.93 | 49.4 |  |
| xauusd_h1_trend_follow_or@v1 | base | XAUUSD | H1 | 5Y | 1164 | -2.0 | -0.002 ±0.047 | 0.996 | 46.8 |  |
| xauusd_h1_trend_follow_or@v1 | base | XAUUSD | H1 | 10Y | 2242 | -104.6 | -0.047 ±0.034 | 0.907 | 150.7 |  |
| xauusd_h1_trend_follow_or@v1 | +d1_mom12_with | XAUUSD | H1 | 5Y | 946 | +10.7 | +0.011 ±0.052 | 1.024 | 34.0 |  |
| xauusd_h1_trend_follow_or@v1 | +d1_mom12_with | XAUUSD | H1 | 10Y | 1592 | -76.0 | -0.048 ±0.040 | 0.906 | 119.1 |  |
| xauusd_h1_trend_follow_or@v1 | -d1_mom12_with | XAUUSD | H1 | 5Y | 219 | -13.8 | -0.063 ±0.108 | 0.877 | 26.6 |  |
| xauusd_h1_trend_follow_or@v1 | -d1_mom12_with | XAUUSD | H1 | 10Y | 451 | -20.6 | -0.046 ±0.074 | 0.908 | 42.2 |  |
| gold_day_session_trend@v1 | base | XAUUSD | H1 | 5Y | 379 | +4.5 | +0.012 ±0.072 | 1.036 | 29.7 |  |
| gold_day_session_trend@v1 | base | XAUUSD | H1 | 10Y | 870 | -28.0 | -0.032 ±0.047 | 0.908 | 60.3 |  |
| gold_day_session_trend@v1 | +d1_mom12_with | XAUUSD | H1 | 5Y | 364 | +4.7 | +0.013 ±0.074 | 1.039 | 29.7 |  |
| gold_day_session_trend@v1 | +d1_mom12_with | XAUUSD | H1 | 10Y | 748 | -16.2 | -0.022 ±0.052 | 0.937 | 50.5 |  |
| gold_day_session_trend@v1 | -d1_mom12_with | XAUUSD | H1 | 5Y | 15 | -0.2 | -0.015 ±0.274 | 0.947 | 3.2 | n<100 |
| gold_day_session_trend@v1 | -d1_mom12_with | XAUUSD | H1 | 10Y | 122 | -11.9 | -0.097 ±0.121 | 0.746 | 15.8 |  |
| turtle_fixed_bracket@v2 | base | XAUUSD | H4 | 5Y | 221 | +26.4 | +0.120 ±0.208 | 1.216 | 20.7 |  |
| turtle_fixed_bracket@v2 | base | XAUUSD | H4 | 10Y | 442 | +53.6 | +0.121 ±0.147 | 1.227 | 20.7 |  |
| turtle_fixed_bracket@v2 | base | XAGUSD | H4 | 5Y | 238 | -11.2 | -0.047 ±0.178 | 0.92 | 36.1 |  |
| turtle_fixed_bracket@v2 | base | XAGUSD | H4 | 10Y | 483 | -62.6 | -0.130 ±0.138 | 0.804 | 98.3 |  |
| turtle_fixed_bracket@v2 | +d1_mom12_with | XAUUSD | H4 | 5Y | 122 | +29.7 | +0.244 ±0.316 | 1.449 | 17.9 |  |
| turtle_fixed_bracket@v2 | +d1_mom12_with | XAUUSD | H4 | 10Y | 229 | +26.3 | +0.115 ±0.236 | 1.194 | 21.7 |  |
| turtle_fixed_bracket@v2 | +d1_mom12_with | XAGUSD | H4 | 5Y | 105 | +19.2 | +0.183 ±0.341 | 1.334 | 14.6 |  |
| turtle_fixed_bracket@v2 | +d1_mom12_with | XAGUSD | H4 | 10Y | 253 | -26.6 | -0.105 ±0.223 | 0.848 | 58.5 |  |
| turtle_fixed_bracket@v2 | -d1_mom12_with | XAUUSD | H4 | 5Y | 109 | +0.1 | +0.001 ±0.280 | 1.001 | 20.0 |  |
| turtle_fixed_bracket@v2 | -d1_mom12_with | XAUUSD | H4 | 10Y | 194 | +7.1 | +0.036 ±0.185 | 1.07 | 20.0 |  |
| turtle_fixed_bracket@v2 | -d1_mom12_with | XAGUSD | H4 | 5Y | 96 | -19.2 | -0.200 ±0.196 | 0.664 | 22.3 | n<100 |
| turtle_fixed_bracket@v2 | -d1_mom12_with | XAGUSD | H4 | 10Y | 221 | -46.3 | -0.210 ±0.151 | 0.676 | 57.3 |  |
| xauusd_vwap_ema_regime@v1 | base | XAUUSD | M15 | 5Y | 2118 | -196.1 | -0.093 ±0.108 | 0.897 | 374.6 |  |
| xauusd_vwap_ema_regime@v1 | base | XAUUSD | M15 | 10Y | 4237 | -395.0 | -0.093 ±0.077 | 0.898 | 578.1 |  |
| xauusd_vwap_ema_regime@v1 | +d1_mom12_with | XAUUSD | M15 | 5Y | 1265 | +24.7 | +0.020 ±0.146 | 1.022 | 287.1 |  |
| xauusd_vwap_ema_regime@v1 | +d1_mom12_with | XAUUSD | M15 | 10Y | 2228 | -91.1 | -0.041 ±0.109 | 0.955 | 383.2 |  |
| xauusd_vwap_ema_regime@v1 | -d1_mom12_with | XAUUSD | M15 | 5Y | 1109 | -303.4 | -0.274 ±0.132 | 0.7 | 333.7 |  |
| xauusd_vwap_ema_regime@v1 | -d1_mom12_with | XAUUSD | M15 | 10Y | 2022 | -425.8 | -0.211 ±0.102 | 0.771 | 456.1 |  |
