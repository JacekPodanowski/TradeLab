# Strategies against their yardsticks (2026-10-19 00:01 UTC)

PLAN.md direction 9 part 2 (src/tradelab/research/compare.py): each trading version and each candidate against what it must beat. A **long-only** version (`drift`) against holding its symbol (results/BASELINES.md); **every** version against its random entries (the timing placebo: the same filters, stop and exits, entering at any moment). Scores are swing scores (total ÷ (daily sd × √days)): at equal swing a higher score earns more, so a strategy's R and a symbol's points compare. A verdict needs ≥ 100 trades in each period; the periods end where the 6-month holdout begins.

## Every version

| version | kind | demo | against holding (long-only tracks) | random entries: real vs anytime R, p (5Y · 10Y) | against random entries | against luck |
|---|---|---|---|---|---|---|
| index_orb@v2 | trading | yes | – | +0.154 vs -0.006, p 0.001 · +0.155 vs -0.077, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v9 | trading | yes | – | +0.123 vs -0.012, p 0.001 · +0.110 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | drift | yes | beats holding: 1 (tracks) | +0.192 vs +0.037, p 0.003 · +0.126 vs +0.012, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v6 | drift | yes | beats holding: 1, mixed: 1, holding is better: 1 (tracks) | +0.095 vs -0.018, p 0.001 · +0.073 vs -0.048, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| tokyo_fix_gotobi@v1 | trading | yes | – | +0.166 vs +0.166, p 1.000 · +0.078 vs +0.078, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y mixed |
| bb_rsi_mean_reversion_h4@v1 | trading |  | – | +0.032 vs -0.022, p 0.033 · +0.003 vs -0.026, p 0.102 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| bb_rsi_mean_reversion_h4@v2 | trading |  | – | +0.038 vs -0.022, p 0.018 · +0.013 vs -0.025, p 0.038 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| envelope_reversion_index@v1 | drift |  | under 100 trades | +0.045 vs -0.007, p 0.001 · +0.032 vs -0.012, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_four_ema_long@v1 | drift |  | beats holding: 2 (tracks) | +0.000 vs +0.000, p 0.025 · +0.000 vs +0.000, p 0.064 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| ger40_four_ema_long@v2 | drift |  | beats holding: 2 (tracks) | +0.016 vs +0.010, p 0.017 · +0.008 vs +0.003, p 0.007 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | drift |  | beats holding: 1 (tracks) | +0.284 vs +0.081, p 0.001 · +0.143 vs +0.023, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_late_lunch_long@v1 | drift |  | beats holding: 1 (tracks) | +0.059 vs +0.011, p 0.062 · +0.036 vs -0.014, p 0.018 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v1 | drift |  | mixed: 1 (tracks) | +0.061 vs +0.061, p 1.000 · +0.058 vs +0.058, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| gold_h4_donchian_2r@v1 | drift |  | beats holding: 1 (tracks) | +0.113 vs +0.066, p 0.207 · +0.066 vs +0.002, p 0.077 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v1 | drift |  | mixed: 1 (tracks) | +0.208 vs -0.135, p 0.002 · +0.061 vs -0.193, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v10 | drift |  | beats holding: 1 (tracks) | +0.362 vs -0.144, p 0.001 · +0.178 vs -0.180, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v4 | drift |  | mixed: 1 (tracks) | +0.220 vs -0.152, p 0.001 · +0.061 vs -0.206, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v5 | drift |  | mixed: 1 (tracks) | +0.160 vs -0.157, p 0.002 · +0.025 vs -0.209, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v7 | drift |  | mixed: 1 (tracks) | +0.318 vs -0.161, p 0.001 · +0.102 vs -0.212, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| h_ichimoku_tk_cloud@v1 | trading |  | – | +0.045 vs -0.039, p 0.001 · +0.020 vs -0.065, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ichimoku_gold_breakout@v1 | drift |  | mixed: 1 (tracks) | +0.057 vs +0.019, p 0.204 · +0.039 vs -0.009, p 0.074 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v4 | trading |  | – | +0.150 vs -0.016, p 0.001 · +0.153 vs -0.082, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v5 | trading |  | – | +0.174 vs +0.077, p 0.018 · +0.206 vs +0.090, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v10 | trading |  | – | +0.092 vs -0.031, p 0.001 · +0.074 vs -0.066, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v12 | drift |  | beats holding: 1, mixed: 2 (tracks) | +0.212 vs +0.009, p 0.001 · +0.156 vs -0.025, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v9 | drift |  | beats holding: 1, mixed: 1, holding is better: 1 (tracks) | +0.150 vs -0.005, p 0.001 · +0.122 vs -0.035, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v1 | drift |  | under 100 trades | +0.281 vs +0.711, p 0.542 · +0.115 vs +0.256, p 0.465 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v2 | drift |  | under 100 trades | +0.285 vs +0.711, p 0.599 · +0.122 vs +0.256, p 0.510 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v3 | drift |  | under 100 trades | +0.321 vs +0.049, p 0.004 · +0.190 vs +0.026, p 0.011 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v4 | trading |  | – | +0.202 vs +0.032, p 0.017 · +0.085 vs +0.000, p 0.051 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| nas100_macd_session@v3 | trading |  | – | +0.140 vs +0.004, p 0.017 · +0.093 vs -0.023, p 0.009 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| stoch_daily_breakout_xauusd_h1@v1 | trading |  | – | +0.053 vs -0.025, p 0.051 · +0.015 vs -0.034, p 0.056 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v10 | trading |  | – | +0.184 vs -0.007, p 0.001 · +0.137 vs -0.036, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v11 | trading |  | – | +0.234 vs -0.009, p 0.001 · +0.203 vs -0.044, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v12 | trading |  | – | +0.170 vs -0.012, p 0.001 · +0.182 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v13 | trading |  | – | +0.273 vs -0.012, p 0.001 · +0.271 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y mixed |
| supertrend_ema200_trend@v14 | trading |  | – | +0.275 vs -0.012, p 0.001 · +0.267 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v8 | trading |  | – | +0.159 vs -0.015, p 0.001 · +0.182 vs -0.044, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| tokyo_fix_gotobi@v2 | trading |  | – | +0.140 vs +0.140, p 1.000 · +0.137 vs +0.137, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi@v3 | trading |  | – | +0.159 vs +0.159, p 1.000 · +0.077 vs +0.077, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y mixed |
| tokyo_fix_gotobi@v4 | trading |  | – | +0.127 vs +0.127, p 1.000 · +0.066 vs +0.066, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi@v5 | trading |  | – | +0.116 vs +0.116, p 1.000 · +0.059 vs +0.059, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y mixed |
| usdjpy_spx_selloff_rebound@v1 | drift |  | mixed: 1 (tracks) | +0.062 vs +0.048, p 0.414 · +0.072 vs -0.005, p 0.047 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| volatility_regime_momentum@v1 | drift |  | under 100 trades | +0.043 vs +0.023, p 0.166 · +0.006 vs +0.002, p 0.415 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| vwap_trend_pullback@v1 | trading |  | – | +0.194 vs -0.045, p 0.001 · +0.072 vs -0.180, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| williams_r_trend_pullback@v1 | drift |  | mixed: 1, holding is better: 1 (tracks) | +0.029 vs +0.037, p 0.545 · +0.012 vs +0.013, p 0.490 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_d1_regime_pullback@v1 | drift |  | mixed: 1 (tracks) | +0.041 vs +0.028, p 0.213 · +0.007 vs +0.009, p 0.600 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v1 | drift |  | beats holding: 1 (tracks) | +0.272 vs +0.137, p 0.028 · +0.100 vs +0.074, p 0.289 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v2 | drift |  | beats holding: 1 (tracks) | +0.328 vs +0.132, p 0.009 · +0.170 vs +0.089, p 0.082 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v3 | drift |  | beats holding: 1 (tracks) | +0.416 vs +0.148, p 0.005 · +0.267 vs +0.138, p 0.038 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v1 | drift |  | beats holding: 1 (tracks) | +0.318 vs +0.166, p 0.030 · +0.140 vs +0.080, p 0.144 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v5 | drift |  | beats holding: 1 (tracks) | +0.271 vs +0.135, p 0.032 · +0.151 vs +0.066, p 0.056 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v6 | drift |  | beats holding: 1 (tracks) | +0.398 vs +0.153, p 0.003 · +0.194 vs +0.087, p 0.062 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xrp_d1_bb_breakout_wide@v1 | drift |  | under 100 trades | +0.254 vs -0.017, p 0.001 · +0.245 vs -0.023, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |

## Long-only versions against holding their symbol

Each cell: **the version's score / holding's score · worst drawdown in days of swing, the version's / holding's**; `trend` = the best long-only trend rule's score (sma200, mom12, mom12v) over the same period.

### ger40_h1_dual_ma_long_trend@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 477 · 950 | 3.57 / 0.70 · dd -12 / -18 · trend 0.62 | 3.03 / 0.33 · dd -21 / -27 · trend 0.30 | 3.01 / 0.26 · dd -27 / -45 · trend 0.20 | beats holding |
| whole version | 283 · 477 · 950 | 3.57 · dd -12 | 3.03 · dd -21 | 3.01 · dd -27 | no single yardstick |

### keltner_breakout@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 177 · 270 · 446 | 1.35 / 0.12 · dd -17 / -36 · trend 0.67 | 1.97 / -0.65 · dd -19 / -38 · trend 0.41 | 2.34 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 53 · 81 · 158 | 1.79 / 0.12 · dd -9 / -36 · trend 0.67 | 1.91 / -0.65 · dd -18 / -38 · trend 0.41 | 2.19 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 156 · 250 · 506 | 1.41 / 0.70 · dd -19 / -18 · trend 0.62 | 1.21 / 0.33 · dd -22 / -27 · trend 0.30 | 1.40 / 0.26 · dd -33 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 57 · 85 · 157 | 0.95 / 0.70 · dd -21 / -18 · trend 0.62 | 0.52 / 0.33 · dd -31 / -27 · trend 0.30 | 1.23 / 0.26 · dd -56 / -45 · trend 0.20 | under 100 trades |
| NAS100 H1 | 183 · 299 · 602 | 0.99 / 0.99 · dd -27 / -22 · trend 1.06 | 2.13 / 0.48 · dd -29 / -32 · trend 1.10 | 1.18 / 0.69 · dd -44 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 64 · 104 · 200 | 0.57 / 0.99 · dd -30 / -22 · trend 1.06 | 0.42 / 0.48 · dd -34 / -32 · trend 1.10 | -0.50 / 0.69 · dd -51 / -40 · trend 1.09 | under 100 trades |
| XAUUSD H1 | 193 · 311 · 567 | 1.42 / 1.67 · dd -27 / -23 · trend 1.72 | 0.35 / 1.54 · dd -58 / -28 · trend 1.68 | 0.91 / 1.24 · dd -58 / -38 · trend 1.46 | holding is better |
| XAUUSD H4 | 79 · 111 · 196 | 1.09 / 1.67 · dd -18 / -23 · trend 1.72 | 0.60 / 1.54 · dd -37 / -28 · trend 1.68 | 0.88 / 1.24 · dd -40 / -38 · trend 1.46 | under 100 trades |
| XTIUSD H1 | 176 · 283 · 487 | -1.73 / 0.20 · dd -77 / -25 · trend 0.42 | -2.57 / 0.30 · dd -111 / -40 · trend 0.44 | -2.70 · history from 2017-07-16 | no yardstick |
| XTIUSD H4 | 42 · 66 · 135 | 0.64 / 0.20 · dd -16 / -25 · trend 0.42 | -0.05 / 0.30 · dd -42 / -40 · trend 0.44 | -0.31 · history from 2017-07-16 | under 100 trades |
| whole version | 1180 · 1860 · 3454 | 2.43 · dd -14 | 2.11 · dd -23 | 2.20 · dd -35 | no single yardstick |

### envelope_reversion_index@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H4 | 50 · 75 · 128 | 0.59 / 0.70 · dd -16 / -18 · trend 0.62 | 0.39 / 0.33 · dd -34 / -27 · trend 0.30 | 0.91 / 0.26 · dd -39 / -45 · trend 0.20 | under 100 trades |
| NAS100 H4 | 47 · 63 · 110 | 1.83 / 0.99 · dd -17 / -22 · trend 1.06 | 1.31 / 0.48 · dd -20 / -32 · trend 1.10 | 1.07 / 0.69 · dd -42 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 39 · 55 · 104 | 0.61 / 0.90 · dd -18 / -24 · trend 0.95 | 0.09 / 0.36 · dd -35 / -29 · trend 0.54 | -0.26 / 0.36 · dd -57 / -35 · trend 0.16 | under 100 trades |
| whole version | 136 · 193 · 342 | 1.38 · dd -21 | 0.80 · dd -33 | 0.76 · dd -47 | no single yardstick |

### ger40_four_ema_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 M1 | 435 · 722 · 1046 | 1.66 / 0.70 · dd -15 / -18 · trend 0.62 | 1.52 / 0.33 · dd -30 / -27 · trend 0.30 | 0.85 / 0.26 · dd -46 / -45 · trend 0.20 | beats holding |
| GER40 M5 | 607 · 1012 · 1864 | 2.99 / 0.70 · dd -24 / -18 · trend 0.62 | 2.23 / 0.33 · dd -31 / -27 · trend 0.30 | 0.81 / 0.26 · dd -67 / -45 · trend 0.20 | beats holding |
| whole version | 1042 · 1734 · 2910 | 2.80 · dd -18 | 2.23 · dd -27 | 1.03 · dd -58 | no single yardstick |

### ger40_four_ema_long@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 M1 | 435 · 722 · 1046 | 1.61 / 0.70 · dd -11 / -18 · trend 0.62 | 1.40 / 0.33 · dd -24 / -27 · trend 0.30 | 1.33 / 0.26 · dd -29 / -45 · trend 0.20 | beats holding |
| GER40 M5 | 607 · 1012 · 1864 | 3.05 / 0.70 · dd -18 / -18 · trend 0.62 | 2.54 / 0.33 · dd -28 / -27 · trend 0.30 | 1.49 / 0.26 · dd -61 / -45 · trend 0.20 | beats holding |
| whole version | 1042 · 1734 · 2910 | 2.77 · dd -14 | 2.33 · dd -22 | 1.71 · dd -43 | no single yardstick |

### ger40_h1_dual_ma_long_trend@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 300 · 642 | 3.57 / 0.70 · dd -12 / -18 · trend 0.62 | 3.35 / 0.33 · dd -15 / -27 · trend 0.30 | 2.84 / 0.26 · dd -25 / -45 · trend 0.20 | beats holding |
| whole version | 283 · 300 · 642 | 3.57 · dd -12 | 3.35 · dd -15 | 2.84 · dd -25 | no single yardstick |

### ger40_late_lunch_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 M30 | 243 · 425 · 808 | 0.89 / 0.70 · dd -26 / -18 · trend 0.62 | 1.32 / 0.33 · dd -26 / -27 · trend 0.30 | 1.08 / 0.26 · dd -42 / -45 · trend 0.20 | beats holding |
| whole version | 243 · 425 · 808 | 0.89 · dd -26 | 1.32 · dd -26 | 1.08 · dd -42 | no single yardstick |

### gold_friday_calendar_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 151 · 254 · 507 | 1.42 / 1.67 · dd -18 / -23 · trend 1.72 | 1.34 / 1.54 · dd -26 / -28 · trend 1.68 | 1.88 / 1.24 · dd -28 / -38 · trend 1.46 | mixed |
| whole version | 151 · 254 · 507 | 1.42 · dd -18 | 1.34 · dd -26 | 1.88 · dd -28 | no single yardstick |

### gold_h4_donchian_2r@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 154 · 226 · 405 | 3.42 / 1.67 · dd -10 / -23 · trend 1.72 | 1.76 / 1.54 · dd -45 / -28 · trend 1.68 | 1.34 / 1.24 · dd -77 / -38 · trend 1.46 | beats holding |
| whole version | 154 · 226 · 405 | 3.42 · dd -10 | 1.76 · dd -45 | 1.34 · dd -77 | no single yardstick |

### golden_master@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 141 · 228 · 429 | 2.10 / 1.67 · dd -16 / -23 · trend 1.72 | 1.86 / 1.54 · dd -17 / -28 · trend 1.68 | 0.78 / 1.24 · dd -72 / -38 · trend 1.46 | mixed |
| whole version | 141 · 228 · 429 | 2.10 · dd -16 | 1.86 · dd -17 | 0.78 · dd -72 | no single yardstick |

### golden_master@v10

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 141 · 183 · 311 | 2.54 / 1.67 · dd -10 / -23 · trend 1.72 | 2.50 / 1.54 · dd -12 / -28 · trend 1.68 | 1.68 / 1.24 · dd -61 / -38 · trend 1.46 | beats holding |
| whole version | 141 · 183 · 311 | 2.54 · dd -10 | 2.50 · dd -12 | 1.68 · dd -61 | no single yardstick |

### golden_master@v4

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 231 · 436 | 2.42 / 1.67 · dd -14 / -23 · trend 1.72 | 2.01 / 1.54 · dd -17 / -28 · trend 1.68 | 0.80 / 1.24 · dd -74 / -38 · trend 1.46 | mixed |
| whole version | 142 · 231 · 436 | 2.42 · dd -14 | 2.01 · dd -17 | 0.80 · dd -74 | no single yardstick |

### golden_master@v5

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 232 · 437 | 2.18 / 1.67 · dd -16 / -23 · trend 1.72 | 1.52 / 1.54 · dd -22 / -28 · trend 1.68 | 0.34 / 1.24 · dd -86 / -38 · trend 1.46 | mixed |
| whole version | 142 · 232 · 437 | 2.18 · dd -16 | 1.52 · dd -22 | 0.34 · dd -86 | no single yardstick |

### golden_master@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 230 · 435 | 2.67 / 1.67 · dd -10 / -23 · trend 1.72 | 2.47 / 1.54 · dd -16 / -28 · trend 1.68 | 1.17 / 1.24 · dd -76 / -38 · trend 1.46 | mixed |
| whole version | 142 · 230 · 435 | 2.67 · dd -10 | 2.47 · dd -16 | 1.17 · dd -76 | no single yardstick |

### ichimoku_gold_breakout@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 347 · 547 · 1050 | 2.03 / 1.67 · dd -25 / -23 · trend 1.72 | 0.97 / 1.54 · dd -69 / -28 · trend 1.68 | 0.92 / 1.24 · dd -72 / -38 · trend 1.46 | mixed |
| whole version | 347 · 547 · 1050 | 2.03 · dd -25 | 0.97 · dd -69 | 0.92 · dd -72 | no single yardstick |

### keltner_breakout@v12

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 96 · 100 · 174 | 1.54 / 0.12 · dd -12 / -36 · trend 0.67 | 1.43 / -0.65 · dd -16 / -38 · trend 0.41 | 2.02 · history from 2017-06-19 | under 100 trades |
| BTCUSD H4 | 35 · 36 · 80 | 2.50 / 0.12 · dd -7 / -36 · trend 0.67 | 2.47 / -0.65 · dd -9 / -38 · trend 0.41 | 2.84 · n<100; history from 2017-06-19 | under 100 trades |
| GER40 H1 | 108 · 114 · 227 | 1.13 / 0.70 · dd -19 / -18 · trend 0.62 | 1.18 / 0.33 · dd -24 / -27 · trend 0.30 | 1.07 / 0.26 · dd -39 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 46 · 48 · 85 | 0.76 / 0.70 · dd -17 / -18 · trend 0.62 | 0.85 / 0.33 · dd -22 / -27 · trend 0.30 | 1.02 / 0.26 · dd -42 / -45 · trend 0.20 | under 100 trades |
| NAS100 H1 | 132 · 178 · 358 | 0.90 / 0.99 · dd -20 / -22 · trend 1.06 | 1.06 / 0.48 · dd -23 / -32 · trend 1.10 | 1.27 / 0.69 · dd -30 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 55 · 71 · 135 | 0.93 / 0.99 · dd -25 / -22 · trend 1.06 | 1.11 / 0.48 · dd -30 / -32 · trend 1.10 | 1.15 / 0.69 · dd -32 / -40 · trend 1.09 | under 100 trades |
| XAUUSD H1 | 134 · 177 · 261 | 2.06 / 1.67 · dd -19 / -23 · trend 1.72 | 0.93 / 1.54 · dd -54 / -28 · trend 1.68 | 1.21 / 1.24 · dd -58 / -38 · trend 1.46 | mixed |
| XAUUSD H4 | 71 · 85 · 118 | 0.88 / 1.67 · dd -24 / -23 · trend 1.72 | 0.44 / 1.54 · dd -36 / -28 · trend 1.68 | 1.11 / 1.24 · dd -37 / -38 · trend 1.46 | under 100 trades |
| XTIUSD H1 | 25 · 50 · 131 | -0.20 / 0.20 · dd -30 / -25 · trend 0.42 | 0.77 / 0.30 · dd -27 / -40 · trend 0.44 | -0.92 · history from 2017-07-16 | under 100 trades |
| XTIUSD H4 | 9 · 18 · 51 | 1.36 / 0.20 · dd -3 / -25 · trend 0.42 | 0.84 / 0.30 · dd -18 / -40 · trend 0.44 | -0.19 · n<100; history from 2017-07-16 | under 100 trades |
| whole version | 711 · 877 · 1620 | 3.64 · dd -10 | 3.27 · dd -20 | 3.31 · dd -27 | no single yardstick |

### keltner_breakout@v9

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 164 · 172 · 287 | 1.29 / 0.12 · dd -18 / -36 · trend 0.67 | 1.14 / -0.65 · dd -22 / -38 · trend 0.41 | 1.71 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 49 · 50 · 104 | 1.97 / 0.12 · dd -7 / -36 · trend 0.67 | 1.94 / -0.65 · dd -8 / -38 · trend 0.41 | 2.36 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 155 · 162 · 320 | 1.45 / 0.70 · dd -18 / -18 · trend 0.62 | 1.54 / 0.33 · dd -23 / -27 · trend 0.30 | 1.73 / 0.26 · dd -25 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 57 · 59 · 107 | 0.95 / 0.70 · dd -21 / -18 · trend 0.62 | 1.04 / 0.33 · dd -27 / -27 · trend 0.30 | 1.16 / 0.26 · dd -30 / -45 · trend 0.20 | under 100 trades |
| NAS100 H1 | 178 · 241 · 469 | 0.95 / 0.99 · dd -28 / -22 · trend 1.06 | 1.66 / 0.48 · dd -32 / -32 · trend 1.10 | 1.25 / 0.69 · dd -44 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 64 · 84 · 154 | 0.57 / 0.99 · dd -30 / -22 · trend 1.06 | 0.86 / 0.48 · dd -36 / -32 · trend 1.10 | 0.60 / 0.69 · dd -38 / -40 · trend 1.09 | under 100 trades |
| XAUUSD H1 | 193 · 245 · 382 | 1.42 / 1.67 · dd -27 / -23 · trend 1.72 | 0.28 / 1.54 · dd -68 / -28 · trend 1.68 | 1.08 / 1.24 · dd -72 / -38 · trend 1.46 | holding is better |
| XAUUSD H4 | 79 · 93 · 137 | 1.09 / 1.67 · dd -18 / -23 · trend 1.72 | 0.69 / 1.54 · dd -38 / -28 · trend 1.68 | 1.41 / 1.24 · dd -42 / -38 · trend 1.46 | under 100 trades |
| XTIUSD H1 | 31 · 86 · 187 | 0.10 / 0.20 · dd -24 / -25 · trend 0.42 | -0.98 / 0.30 · dd -62 / -40 · trend 0.44 | -1.57 · history from 2017-07-16 | under 100 trades |
| XTIUSD H4 | 11 · 20 · 58 | 1.27 / 0.20 · dd -4 / -25 · trend 0.42 | 0.76 / 0.30 · dd -18 / -40 · trend 0.44 | -0.08 · n<100; history from 2017-07-16 | under 100 trades |
| whole version | 981 · 1212 · 2205 | 3.13 · dd -13 | 2.68 · dd -30 | 2.98 · dd -33 | no single yardstick |

### keltner_d1_trend@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 16 · 24 · 45 | 1.24 / 0.12 · dd -7 / -36 · trend 0.67 | 1.51 / -0.65 · dd -8 / -38 · trend 0.41 | 1.99 · n<100; history from 2017-06-19 | under 100 trades |
| ETHUSD H4 | 17 · 28 · 49 | 0.79 / -0.41 · dd -17 / -33 · trend 0.06 | 1.17 / -0.56 · dd -19 / -47 · trend 0.14 | 0.89 · n<100; history from 2017-09-25 | under 100 trades |
| GER40 H4 | 15 · 20 · 45 | 0.30 / 0.70 · dd -17 / -18 · trend 0.62 | 0.37 / 0.33 · dd -21 / -27 · trend 0.30 | -0.82 / 0.26 · dd -82 / -45 · trend 0.20 | under 100 trades |
| NAS100 H4 | 15 · 24 · 51 | 0.65 / 0.99 · dd -13 / -22 · trend 1.06 | 0.39 / 0.48 · dd -16 / -32 · trend 1.10 | -0.96 / 0.69 · dd -90 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 13 · 21 · 47 | 0.95 / 0.90 · dd -15 / -24 · trend 0.95 | 0.49 / 0.36 · dd -19 / -29 · trend 0.54 | -0.78 / 0.36 · dd -85 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 19 · 30 · 44 | -1.39 / 1.01 · dd -44 / -24 · trend 0.51 | 0.45 / 1.53 · dd -20 / -26 · trend 1.12 | 0.54 / 1.25 · dd -26 / -30 · trend 1.06 | under 100 trades |
| XAGUSD H4 | 15 · 24 · 47 | 1.21 / 0.77 · dd -7 / -26 · trend 0.71 | 0.85 / 0.64 · dd -18 / -33 · trend 0.58 | 0.51 / 0.54 · dd -44 / -45 · trend 0.56 | under 100 trades |
| XAUUSD H4 | 21 · 26 · 49 | 0.56 / 1.67 · dd -13 / -23 · trend 1.72 | 1.07 / 1.54 · dd -16 / -28 · trend 1.68 | 0.90 / 1.24 · dd -28 / -38 · trend 1.46 | under 100 trades |
| whole version | 131 · 197 · 377 | 1.91 · dd -12 | 2.26 · dd -13 | 1.42 · dd -51 | no single yardstick |

### keltner_d1_trend@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 25 · 38 · 63 | 0.84 / 0.12 · dd -10 / -36 · trend 0.67 | 0.97 / -0.65 · dd -20 / -38 · trend 0.41 | 1.60 · n<100; history from 2017-06-19 | under 100 trades |
| ETHUSD H4 | 25 · 38 · 63 | 0.84 / -0.41 · dd -20 / -33 · trend 0.06 | 1.48 / -0.56 · dd -22 / -47 · trend 0.14 | 1.28 · n<100; history from 2017-09-25 | under 100 trades |
| GER40 H4 | 21 · 31 · 69 | 0.24 / 0.70 · dd -15 / -18 · trend 0.62 | 0.09 / 0.33 · dd -22 / -27 · trend 0.30 | -1.36 / 0.26 · dd -102 / -45 · trend 0.20 | under 100 trades |
| NAS100 H4 | 22 · 33 · 75 | 0.65 / 0.99 · dd -14 / -22 · trend 1.06 | 0.88 / 0.48 · dd -17 / -32 · trend 1.10 | -0.36 / 0.69 · dd -75 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 21 · 34 · 73 | 0.54 / 0.90 · dd -12 / -24 · trend 0.95 | 0.10 / 0.36 · dd -29 / -29 · trend 0.54 | -0.92 / 0.36 · dd -78 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 24 · 38 · 65 | -0.02 / 1.01 · dd -30 / -24 · trend 0.51 | 0.99 / 1.53 · dd -17 / -26 · trend 1.12 | 0.98 / 1.25 · dd -30 / -30 · trend 1.06 | under 100 trades |
| XAGUSD H4 | 18 · 29 · 61 | 1.24 / 0.77 · dd -5 / -26 · trend 0.71 | 1.16 / 0.64 · dd -10 / -33 · trend 0.58 | 0.92 / 0.54 · dd -36 / -45 · trend 0.56 | under 100 trades |
| XAUUSD H4 | 28 · 39 · 70 | 0.46 / 1.67 · dd -17 / -23 · trend 1.72 | 0.52 / 1.54 · dd -22 / -28 · trend 1.68 | 0.43 / 1.24 · dd -32 / -38 · trend 1.46 | under 100 trades |
| whole version | 184 · 280 · 539 | 1.82 · dd -11 | 2.22 · dd -12 | 1.48 · dd -53 | no single yardstick |

### keltner_d1_trend@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 15 · 16 · 33 | 1.32 / 0.12 · dd -5 / -36 · trend 0.67 | 1.26 / -0.65 · dd -8 / -38 · trend 0.41 | 1.58 · n<100; history from 2017-06-19 | under 100 trades |
| ETHUSD H4 | 10 · 17 · 34 | 0.62 / -0.41 · dd -15 / -33 · trend 0.06 | 0.23 / -0.56 · dd -19 / -47 · trend 0.14 | 0.66 · n<100; history from 2017-09-25 | under 100 trades |
| GER40 H4 | 15 · 16 · 34 | 0.30 / 0.70 · dd -17 / -18 · trend 0.62 | 0.22 / 0.33 · dd -26 / -27 · trend 0.30 | -0.74 / 0.26 · dd -81 / -45 · trend 0.20 | under 100 trades |
| NAS100 H4 | 14 · 20 · 43 | 0.79 / 0.99 · dd -13 / -22 · trend 1.06 | 0.53 / 0.48 · dd -16 / -32 · trend 1.10 | -0.79 / 0.69 · dd -79 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 13 · 14 · 41 | 0.95 / 0.90 · dd -15 / -24 · trend 0.95 | 0.78 / 0.36 · dd -20 / -29 · trend 0.54 | -0.55 / 0.36 · dd -79 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 16 · 27 · 34 | -1.06 / 1.01 · dd -35 / -24 · trend 0.51 | 0.60 / 1.53 · dd -14 / -26 · trend 1.12 | 0.55 / 1.25 · dd -20 / -30 · trend 1.06 | under 100 trades |
| XAGUSD H4 | 11 · 16 · 31 | 1.20 / 0.77 · dd -8 / -26 · trend 0.71 | 1.11 / 0.64 · dd -10 / -33 · trend 0.58 | 0.96 / 0.54 · dd -27 / -45 · trend 0.56 | under 100 trades |
| XAUUSD H4 | 21 · 26 · 38 | 0.56 / 1.67 · dd -13 / -23 · trend 1.72 | 0.79 / 1.54 · dd -16 / -28 · trend 1.68 | 1.04 / 1.24 · dd -20 / -38 · trend 1.46 | under 100 trades |
| whole version | 115 · 152 · 288 | 2.02 · dd -15 | 2.03 · dd -16 | 1.46 · dd -46 | no single yardstick |

### usdjpy_spx_selloff_rebound@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| USDJPY H1 | 179 · 311 · 593 | 1.27 / 1.01 · dd -16 / -24 · trend 0.51 | 0.87 / 1.53 · dd -36 / -26 · trend 1.12 | 1.36 / 1.25 · dd -46 / -30 · trend 1.06 | mixed |
| whole version | 179 · 311 · 593 | 1.27 · dd -16 | 0.87 · dd -36 | 1.36 · dd -46 | no single yardstick |

### volatility_regime_momentum@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| EURUSD H4 | 42 · 53 · 96 | 0.73 / -0.04 · dd -19 / -28 · trend -0.05 | 0.65 / -0.80 · dd -20 / -58 · trend -0.26 | 0.83 / -0.92 · dd -31 / -80 · trend -0.00 | under 100 trades |
| NAS100 H4 | 50 · 67 · 139 | 0.88 / 0.99 · dd -20 / -22 · trend 1.06 | 0.83 / 0.48 · dd -23 / -32 · trend 1.10 | 0.29 / 0.69 · dd -60 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 47 · 64 · 127 | 1.17 / 0.90 · dd -15 / -24 · trend 0.95 | 0.47 / 0.36 · dd -30 / -29 · trend 0.54 | -0.11 / 0.36 · dd -57 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 40 · 69 · 110 | -0.37 / 1.01 · dd -29 / -24 · trend 0.51 | 0.56 / 1.53 · dd -28 / -26 · trend 1.12 | -1.12 / 1.25 · dd -89 / -30 · trend 1.06 | under 100 trades |
| XAUUSD H4 | 60 · 82 · 137 | 1.50 / 1.67 · dd -15 / -23 · trend 1.72 | 1.00 / 1.54 · dd -30 / -28 · trend 1.68 | 0.05 / 1.24 · dd -73 / -38 · trend 1.46 | under 100 trades |
| XTIUSD H4 | 28 · 40 · 80 | 0.42 / 0.20 · dd -36 / -25 · trend 0.42 | 0.86 / 0.30 · dd -39 / -40 · trend 0.44 | 1.16 · n<100; history from 2017-07-16 | under 100 trades |
| whole version | 267 · 375 · 689 | 1.78 · dd -19 | 1.71 · dd -21 | 0.30 · dd -78 | no single yardstick |

### williams_r_trend_pullback@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 106 · 151 · 259 | 0.87 / 0.12 · dd -18 / -36 · trend 0.67 | 0.60 / -0.65 · dd -23 / -38 · trend 0.41 | 0.63 · history from 2017-06-19 | no yardstick |
| EURUSD H4 | 113 · 169 · 322 | -0.39 / -0.04 · dd -23 / -28 · trend -0.05 | -0.93 / -0.80 · dd -56 / -58 · trend -0.26 | -0.76 / -0.92 · dd -65 / -80 · trend -0.00 | mixed |
| XAUUSD H4 | 144 · 208 · 381 | 1.24 / 1.67 · dd -41 / -23 · trend 1.72 | 1.05 / 1.54 · dd -50 / -28 · trend 1.68 | 0.57 / 1.24 · dd -63 / -38 · trend 1.46 | holding is better |
| whole version | 363 · 528 · 962 | 0.95 · dd -31 | 0.45 · dd -51 | 0.26 · dd -64 | no single yardstick |

### xauusd_d1_regime_pullback@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 185 · 242 · 526 | 2.03 / 1.67 · dd -5 / -23 · trend 1.72 | 1.88 / 1.54 · dd -10 / -28 · trend 1.68 | 0.68 / 1.24 · dd -72 / -38 · trend 1.46 | mixed |
| whole version | 185 · 242 · 526 | 2.03 · dd -5 | 1.88 · dd -10 | 0.68 · dd -72 | no single yardstick |

### xauusd_h4_breakout_ema@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 114 · 168 · 325 | 2.76 / 1.67 · dd -11 / -23 · trend 1.72 | 2.50 / 1.54 · dd -16 / -28 · trend 1.68 | 1.32 / 1.24 · dd -42 / -38 · trend 1.46 | beats holding |
| whole version | 114 · 168 · 325 | 2.76 · dd -11 | 2.50 · dd -16 | 1.32 · dd -42 | no single yardstick |

### xauusd_h4_breakout_ema@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 114 · 142 · 241 | 2.76 / 1.67 · dd -12 / -23 · trend 1.72 | 2.73 / 1.54 · dd -21 / -28 · trend 1.68 | 1.91 / 1.24 · dd -30 / -38 · trend 1.46 | beats holding |
| whole version | 114 · 142 · 241 | 2.76 · dd -12 | 2.73 · dd -21 | 1.91 · dd -30 | no single yardstick |

### xauusd_h4_breakout_ema@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 106 · 111 · 178 | 3.14 / 1.67 · dd -12 / -23 · trend 1.72 | 2.94 / 1.54 · dd -16 / -28 · trend 1.68 | 2.51 / 1.24 · dd -40 / -38 · trend 1.46 | beats holding |
| whole version | 106 · 111 · 178 | 3.14 · dd -12 | 2.94 · dd -16 | 2.51 · dd -40 | no single yardstick |

### xauusd_h4_donchian@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 103 · 156 · 291 | 3.34 / 1.67 · dd -10 / -23 · trend 1.72 | 2.71 / 1.54 · dd -22 / -28 · trend 1.68 | 1.69 / 1.24 · dd -55 / -38 · trend 1.46 | beats holding |
| whole version | 103 · 156 · 291 | 3.34 · dd -10 | 2.71 · dd -22 | 1.69 · dd -55 | no single yardstick |

### xauusd_h4_donchian@v5

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 105 · 160 · 301 | 3.68 / 1.67 · dd -9 / -23 · trend 1.72 | 2.58 / 1.54 · dd -29 / -28 · trend 1.68 | 2.05 / 1.24 · dd -47 / -38 · trend 1.46 | beats holding |
| whole version | 105 · 160 · 301 | 3.68 · dd -9 | 2.58 · dd -29 | 2.05 · dd -47 | no single yardstick |

### xauusd_h4_donchian@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 103 · 131 · 215 | 3.34 / 1.67 · dd -11 / -23 · trend 1.72 | 3.07 / 1.54 · dd -23 / -28 · trend 1.68 | 2.00 / 1.24 · dd -38 / -38 · trend 1.46 | beats holding |
| whole version | 103 · 131 · 215 | 3.34 · dd -11 | 3.07 · dd -23 | 2.00 · dd -38 | no single yardstick |

### xrp_d1_bb_breakout_wide@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 29 · 41 · 68 | 0.37 / 0.12 · dd -15 / -36 · trend 0.67 | 0.78 / -0.65 · dd -17 / -38 · trend 0.41 | 1.32 · n<100; history from 2017-06-19 | under 100 trades |
| ETHUSD H4 | 28 · 40 · 70 | 0.29 / -0.41 · dd -18 / -33 · trend 0.06 | 0.44 / -0.56 · dd -23 / -47 · trend 0.14 | 0.29 · n<100; history from 2017-09-25 | under 100 trades |
| SOLUSD H4 | 22 · 27 · 27 | 1.49 / -0.10 · dd -5 / -35 · trend 0.82 | 1.07 · n<100; history from 2022-03-14 | 1.07 · n<100; history from 2022-03-14 | under 100 trades |
| XMRUSD H4 | 10 · 10 · 10 | 0.10 · n<100; history from 2024-12-09 | 0.10 · n<100; history from 2024-12-09 | 0.10 · n<100; history from 2024-12-09 | under 100 trades |
| XRPUSD H4 | 22 · 36 · 60 | 0.99 / -0.26 · dd -4 / -35 · trend 0.64 | 1.20 / -0.57 · dd -6 / -46 · trend 0.70 | 1.51 · n<100; history from 2016-05-16 | under 100 trades |
| whole version | 111 · 154 · 235 | 1.39 · dd -8 | 1.62 · dd -13 | 1.97 · dd -28 | no single yardstick |


## Against luck

Of everything we ever backfilled, would the best unskilled tries reach this? (research/luck.py) **DSR** = the Deflated Sharpe Ratio of the version's trades: P(its Sharpe per trade beats the best of N tries by luck), N = every family (one idea each) · every try (every version, the evolver's and the jobs' variants). **p** = the Reality Check's Romano-Wolf p (studentised, stationary bootstrap of the daily R) among every backfilled version and research-job sweep variant · among its own family's (the count in brackets: versions and sweep variants). `beats luck` = the DSR bar of commit.holdout at both N and the library p ≤ 0.05.

| version | period | trades | Sharpe/trade | DSR: families · every try (N) | p: library · family (versions) | verdict |
|---|---|---|---|---|---|---|
| index_orb@v2 | 5Y | 860 | +0.070 | 0.24 · 0.02 (174 · 14961) | 0.903 · 0.056 (450 · 18) | luck can explain it |
| index_orb@v2 | 10Y | 1676 | +0.069 | 0.54 · 0.11 (172 · 14959) | 0.493 · 0.017 (444 · 18) | luck can explain it |
| supertrend_ema200_trend@v9 | 5Y | 1202 | +0.089 | 0.66 · 0.16 (174 · 14961) | 0.364 · 0.063 (450 · 44) | luck can explain it |
| supertrend_ema200_trend@v9 | 10Y | 2135 | +0.072 | 0.75 · 0.24 (172 · 14959) | 0.302 · 0.056 (444 · 42) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 5Y | 477 | +0.135 | 0.59 · 0.14 (174 · 14961) | 0.345 · 0.049 (450 · 22) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 10Y | 950 | +0.095 | 0.59 · 0.14 (172 · 14959) | 0.374 · 0.030 (444 · 22) | luck can explain it |
| keltner_breakout@v6 | 5Y | 1860 | +0.059 | 0.42 · 0.06 (174 · 14961) | 0.876 · 0.292 (450 · 45) | luck can explain it |
| keltner_breakout@v6 | 10Y | 3454 | +0.045 | 0.46 · 0.08 (172 · 14959) | 0.843 · 0.178 (444 · 43) | luck can explain it |
| tokyo_fix_gotobi@v1 | 5Y | 813 | +0.264 | 1.00 · 1.00 (174 · 14961) | 0.037 · 0.005 (450 · 27) | beats luck |
| tokyo_fix_gotobi@v1 | 10Y | 1629 | +0.137 | 1.00 · 0.94 (172 · 14959) | 0.225 · 0.034 (444 · 27) | mixed |
| bb_rsi_mean_reversion_h4@v1 | 5Y | 630 | +0.038 | 0.04 · 0.00 (174 · 14961) | 1.000 · 0.233 (450 · 2) | luck can explain it |
| bb_rsi_mean_reversion_h4@v1 | 10Y | 1302 | +0.003 | 0.00 · 0.00 (172 · 14959) | 1.000 · 0.424 (444 · 2) | luck can explain it |
| bb_rsi_mean_reversion_h4@v2 | 5Y | 633 | +0.045 | 0.05 · 0.00 (174 · 14961) | 1.000 · 0.191 (450 · 2) | luck can explain it |
| bb_rsi_mean_reversion_h4@v2 | 10Y | 1319 | +0.015 | 0.01 · 0.00 (172 · 14959) | 1.000 · 0.331 (444 · 2) | luck can explain it |
| envelope_reversion_index@v1 | 5Y | 193 | +0.073 | 0.05 · 0.00 (174 · 14961) | 1.000 · 0.410 (450 · 5) | luck can explain it |
| envelope_reversion_index@v1 | 10Y | 342 | +0.053 | 0.04 · 0.00 (172 · 14959) | 1.000 · 0.402 (444 · 5) | luck can explain it |
| ger40_four_ema_long@v1 | 5Y | 1734 | +0.064 | 0.48 · 0.11 (174 · 14961) | 0.813 · 0.011 (450 · 2) | luck can explain it |
| ger40_four_ema_long@v1 | 10Y | 2910 | +0.022 | 0.07 · 0.00 (172 · 14959) | 1.000 · 0.152 (444 · 2) | luck can explain it |
| ger40_four_ema_long@v2 | 5Y | 1734 | +0.067 | 0.52 · 0.13 (174 · 14961) | 0.756 · 0.011 (450 · 2) | luck can explain it |
| ger40_four_ema_long@v2 | 10Y | 2910 | +0.037 | 0.24 · 0.03 (172 · 14959) | 0.980 · 0.065 (444 · 2) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 5Y | 300 | +0.190 | 0.73 · 0.23 (174 · 14961) | 0.231 · 0.026 (450 · 22) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 10Y | 642 | +0.110 | 0.53 · 0.10 (172 · 14959) | 0.479 · 0.043 (444 · 22) | luck can explain it |
| ger40_late_lunch_long@v1 | 5Y | 425 | +0.061 | 0.07 · 0.00 (174 · 14961) | 1.000 · 0.072 (450 · 1) | luck can explain it |
| ger40_late_lunch_long@v1 | 10Y | 808 | +0.037 | 0.05 · 0.00 (172 · 14959) | 0.999 · 0.106 (444 · 1) | luck can explain it |
| gold_friday_calendar_long@v1 | 5Y | 254 | +0.084 | 0.08 · 0.00 (174 · 14961) | 1.000 · 0.083 (450 · 1) | luck can explain it |
| gold_friday_calendar_long@v1 | 10Y | 507 | +0.084 | 0.20 · 0.02 (172 · 14959) | 0.954 · 0.024 (444 · 1) | luck can explain it |
| gold_h4_donchian_2r@v1 | 5Y | 226 | +0.115 | 0.17 · 0.01 (174 · 14961) | 0.981 · 0.083 (450 · 1) | luck can explain it |
| gold_h4_donchian_2r@v1 | 10Y | 405 | +0.066 | 0.09 · 0.00 (172 · 14959) | 0.997 · 0.113 (444 · 1) | luck can explain it |
| golden_master@v1 | 5Y | 228 | +0.125 | 0.19 · 0.01 (174 · 14961) | 0.971 · 0.115 (450 · 19) | luck can explain it |
| golden_master@v1 | 10Y | 429 | +0.038 | 0.02 · 0.00 (172 · 14959) | 1.000 · 0.541 (444 · 19) | luck can explain it |
| golden_master@v10 | 5Y | 183 | +0.190 | 0.43 · 0.06 (174 · 14961) | 0.653 · 0.030 (450 · 19) | luck can explain it |
| golden_master@v10 | 10Y | 311 | +0.097 | 0.14 · 0.01 (172 · 14959) | 0.987 · 0.224 (444 · 19) | luck can explain it |
| golden_master@v4 | 5Y | 231 | +0.134 | 0.24 · 0.02 (174 · 14961) | 0.924 · 0.085 (450 · 19) | luck can explain it |
| golden_master@v4 | 10Y | 436 | +0.039 | 0.03 · 0.00 (172 · 14959) | 1.000 · 0.531 (444 · 19) | luck can explain it |
| golden_master@v5 | 5Y | 232 | +0.101 | 0.11 · 0.01 (174 · 14961) | 0.999 · 0.164 (450 · 19) | luck can explain it |
| golden_master@v5 | 10Y | 437 | +0.016 | 0.01 · 0.00 (172 · 14959) | 1.000 · 0.710 (444 · 19) | luck can explain it |
| golden_master@v7 | 5Y | 230 | +0.167 | 0.42 · 0.06 (174 · 14961) | 0.666 · 0.033 (450 · 19) | luck can explain it |
| golden_master@v7 | 10Y | 435 | +0.057 | 0.06 · 0.00 (172 · 14959) | 0.998 · 0.395 (444 · 19) | luck can explain it |
| h_ichimoku_tk_cloud@v1 | 5Y | 3834 | +0.029 | 0.16 · 0.01 (174 · 14961) | 0.990 · 0.047 (450 · 5) | luck can explain it |
| h_ichimoku_tk_cloud@v1 | 10Y | 7282 | +0.013 | 0.05 · 0.00 (172 · 14959) | 1.000 · 0.241 (444 · 5) | luck can explain it |
| ichimoku_gold_breakout@v1 | 5Y | 547 | +0.042 | 0.04 · 0.00 (174 · 14961) | 1.000 · 0.205 (450 · 1) | luck can explain it |
| ichimoku_gold_breakout@v1 | 10Y | 1050 | +0.029 | 0.04 · 0.00 (172 · 14959) | 1.000 · 0.180 (444 · 1) | luck can explain it |
| index_orb@v4 | 5Y | 860 | +0.070 | 0.23 · 0.02 (174 · 14961) | 0.910 · 0.057 (450 · 18) | luck can explain it |
| index_orb@v4 | 10Y | 1676 | +0.069 | 0.54 · 0.11 (172 · 14959) | 0.488 · 0.017 (444 · 18) | luck can explain it |
| index_orb@v5 | 5Y | 628 | +0.088 | 0.28 · 0.03 (174 · 14961) | 0.842 · 0.044 (450 · 18) | luck can explain it |
| index_orb@v5 | 10Y | 1116 | +0.096 | 0.71 · 0.20 (172 · 14959) | 0.277 · 0.004 (444 · 18) | luck can explain it |
| keltner_breakout@v10 | 5Y | 1728 | +0.056 | 0.33 · 0.04 (174 · 14961) | 0.920 · 0.317 (450 · 45) | luck can explain it |
| keltner_breakout@v10 | 10Y | 3139 | +0.045 | 0.42 · 0.07 (172 · 14959) | 0.843 · 0.179 (444 · 43) | luck can explain it |
| keltner_breakout@v12 | 5Y | 877 | +0.120 | 0.83 · 0.31 (174 · 14961) | 0.257 · 0.054 (450 · 45) | luck can explain it |
| keltner_breakout@v12 | 10Y | 1620 | +0.092 | 0.86 · 0.39 (172 · 14959) | 0.241 · 0.024 (444 · 43) | luck can explain it |
| keltner_breakout@v9 | 5Y | 1212 | +0.087 | 0.63 · 0.15 (174 · 14961) | 0.550 · 0.118 (450 · 45) | luck can explain it |
| keltner_breakout@v9 | 10Y | 2205 | +0.073 | 0.78 · 0.27 (172 · 14959) | 0.405 · 0.044 (444 · 43) | luck can explain it |
| keltner_d1_trend@v1 | 5Y | 197 | +0.167 | 0.31 · 0.02 (174 · 14961) | 0.795 · 0.125 (450 · 19) | luck can explain it |
| keltner_d1_trend@v1 | 10Y | 377 | +0.075 | 0.08 · 0.00 (172 · 14959) | 0.996 · 0.332 (444 · 19) | luck can explain it |
| keltner_d1_trend@v2 | 5Y | 280 | +0.142 | 0.32 · 0.02 (174 · 14961) | 0.824 · 0.131 (450 · 19) | luck can explain it |
| keltner_d1_trend@v2 | 10Y | 539 | +0.068 | 0.10 · 0.00 (172 · 14959) | 0.996 · 0.325 (444 · 19) | luck can explain it |
| keltner_d1_trend@v3 | 5Y | 152 | +0.167 | 0.20 · 0.01 (174 · 14961) | 0.911 · 0.178 (450 · 19) | luck can explain it |
| keltner_d1_trend@v3 | 10Y | 288 | +0.087 | 0.08 · 0.00 (172 · 14959) | 0.996 · 0.329 (444 · 19) | luck can explain it |
| keltner_d1_trend@v4 | 5Y | 206 | +0.109 | 0.08 · 0.00 (174 · 14961) | 0.998 · 0.268 (450 · 19) | luck can explain it |
| keltner_d1_trend@v4 | 10Y | 400 | +0.037 | 0.02 · 0.00 (172 · 14959) | 1.000 · 0.473 (444 · 19) | luck can explain it |
| nas100_macd_session@v3 | 5Y | 187 | +0.140 | 0.21 · 0.02 (174 · 14961) | 0.950 · 0.077 (450 · 13) | luck can explain it |
| nas100_macd_session@v3 | 10Y | 337 | +0.095 | 0.16 · 0.01 (172 · 14959) | 0.975 · 0.177 (444 · 13) | luck can explain it |
| stoch_daily_breakout_xauusd_h1@v1 | 5Y | 344 | +0.070 | 0.08 · 0.00 (174 · 14961) | 1.000 · 0.101 (450 · 1) | luck can explain it |
| stoch_daily_breakout_xauusd_h1@v1 | 10Y | 659 | +0.021 | 0.01 · 0.00 (172 · 14959) | 1.000 · 0.281 (444 · 1) | luck can explain it |
| supertrend_ema200_trend@v10 | 5Y | 915 | +0.109 | 0.75 · 0.21 (174 · 14961) | 0.283 · 0.049 (450 · 44) | luck can explain it |
| supertrend_ema200_trend@v10 | 10Y | 1635 | +0.077 | 0.68 · 0.17 (172 · 14959) | 0.374 · 0.064 (444 · 42) | luck can explain it |
| supertrend_ema200_trend@v11 | 5Y | 381 | +0.134 | 0.45 · 0.05 (174 · 14961) | 0.589 · 0.124 (450 · 44) | luck can explain it |
| supertrend_ema200_trend@v11 | 10Y | 707 | +0.111 | 0.61 · 0.12 (172 · 14959) | 0.437 · 0.075 (444 · 42) | luck can explain it |
| supertrend_ema200_trend@v12 | 5Y | 672 | +0.115 | 0.62 · 0.12 (174 · 14961) | 0.452 · 0.089 (450 · 44) | luck can explain it |
| supertrend_ema200_trend@v12 | 10Y | 1114 | +0.108 | 0.85 · 0.33 (172 · 14959) | 0.221 · 0.035 (444 · 42) | luck can explain it |
| supertrend_ema200_trend@v13 | 5Y | 512 | +0.172 | 0.93 · 0.46 (174 · 14961) | 0.125 · 0.022 (450 · 44) | luck can explain it |
| supertrend_ema200_trend@v13 | 10Y | 815 | +0.148 | 0.97 · 0.63 (172 · 14959) | 0.099 · 0.012 (444 · 42) | mixed |
| supertrend_ema200_trend@v14 | 5Y | 438 | +0.172 | 0.87 · 0.33 (174 · 14961) | 0.171 · 0.027 (450 · 44) | luck can explain it |
| supertrend_ema200_trend@v14 | 10Y | 717 | +0.146 | 0.93 · 0.47 (172 · 14959) | 0.136 · 0.020 (444 · 42) | luck can explain it |
| supertrend_ema200_trend@v8 | 5Y | 755 | +0.076 | 0.23 · 0.01 (174 · 14961) | 0.885 · 0.172 (450 · 44) | luck can explain it |
| supertrend_ema200_trend@v8 | 10Y | 1312 | +0.077 | 0.54 · 0.08 (172 · 14959) | 0.599 · 0.108 (444 · 42) | luck can explain it |
| tokyo_fix_gotobi@v2 | 5Y | 1071 | +0.216 | 1.00 · 1.00 (174 · 14961) | 0.059 · 0.006 (450 · 27) | mixed |
| tokyo_fix_gotobi@v2 | 10Y | 2139 | +0.047 | 0.01 · 0.00 (172 · 14959) | 0.970 · 0.198 (444 · 27) | luck can explain it |
| tokyo_fix_gotobi@v3 | 5Y | 873 | +0.252 | 1.00 · 1.00 (174 · 14961) | 0.040 · 0.005 (450 · 27) | beats luck |
| tokyo_fix_gotobi@v3 | 10Y | 1755 | +0.136 | 1.00 · 0.96 (172 · 14959) | 0.196 · 0.030 (444 · 27) | mixed |
| tokyo_fix_gotobi@v4 | 5Y | 813 | +0.175 | 0.99 · 0.86 (174 · 14961) | 0.343 · 0.018 (450 · 27) | mixed |
| tokyo_fix_gotobi@v4 | 10Y | 1629 | +0.099 | 0.90 · 0.51 (172 · 14959) | 0.703 · 0.067 (444 · 27) | luck can explain it |
| tokyo_fix_gotobi@v5 | 5Y | 813 | +0.278 | 1.00 · 1.00 (174 · 14961) | 0.028 · 0.004 (450 · 27) | beats luck |
| tokyo_fix_gotobi@v5 | 10Y | 1629 | +0.156 | 1.00 · 0.99 (172 · 14959) | 0.120 · 0.016 (444 · 27) | mixed |
| usdjpy_spx_selloff_rebound@v1 | 5Y | 311 | +0.050 | 0.03 · 0.00 (174 · 14961) | 1.000 · 0.210 (450 · 1) | luck can explain it |
| usdjpy_spx_selloff_rebound@v1 | 10Y | 593 | +0.056 | 0.08 · 0.00 (172 · 14959) | 0.996 · 0.091 (444 · 1) | luck can explain it |
| volatility_regime_momentum@v1 | 5Y | 375 | +0.093 | 0.18 · 0.02 (174 · 14961) | 0.985 · 0.037 (450 · 1) | luck can explain it |
| volatility_regime_momentum@v1 | 10Y | 689 | +0.012 | 0.01 · 0.00 (172 · 14959) | 1.000 · 0.357 (444 · 1) | luck can explain it |
| vwap_trend_pullback@v1 | 5Y | 785 | +0.087 | 0.36 · 0.03 (174 · 14961) | 0.830 · 0.008 (450 · 1) | luck can explain it |
| vwap_trend_pullback@v1 | 10Y | 1282 | +0.032 | 0.04 · 0.00 (172 · 14959) | 1.000 · 0.151 (444 · 1) | luck can explain it |
| williams_r_trend_pullback@v1 | 5Y | 528 | +0.021 | 0.01 · 0.00 (174 · 14961) | 1.000 · 0.365 (450 · 4) | luck can explain it |
| williams_r_trend_pullback@v1 | 10Y | 962 | +0.009 | 0.01 · 0.00 (172 · 14959) | 1.000 · 0.451 (444 · 4) | luck can explain it |
| xauusd_d1_regime_pullback@v1 | 5Y | 242 | +0.121 | 0.10 · 0.00 (174 · 14961) | 0.965 · 0.047 (450 · 1) | luck can explain it |
| xauusd_d1_regime_pullback@v1 | 10Y | 526 | +0.030 | 0.01 · 0.00 (172 · 14959) | 1.000 · 0.290 (444 · 1) | luck can explain it |
| xauusd_h4_breakout_ema@v1 | 5Y | 168 | +0.193 | 0.41 · 0.07 (174 · 14961) | 0.653 · 0.072 (450 · 15) | luck can explain it |
| xauusd_h4_breakout_ema@v1 | 10Y | 325 | +0.072 | 0.08 · 0.00 (172 · 14959) | 0.997 · 0.206 (444 · 15) | luck can explain it |
| xauusd_h4_breakout_ema@v2 | 5Y | 142 | +0.233 | 0.52 · 0.11 (174 · 14961) | 0.520 · 0.062 (450 · 15) | luck can explain it |
| xauusd_h4_breakout_ema@v2 | 10Y | 241 | +0.122 | 0.20 · 0.02 (172 · 14959) | 0.944 · 0.185 (444 · 15) | luck can explain it |
| xauusd_h4_breakout_ema@v3 | 5Y | 111 | +0.291 | 0.63 · 0.18 (174 · 14961) | 0.393 · 0.047 (450 · 15) | luck can explain it |
| xauusd_h4_breakout_ema@v3 | 10Y | 178 | +0.190 | 0.42 · 0.07 (172 · 14959) | 0.672 · 0.105 (444 · 15) | luck can explain it |
| xauusd_h4_donchian@v1 | 5Y | 156 | +0.217 | 0.50 · 0.10 (174 · 14961) | 0.531 · 0.061 (450 · 13) | luck can explain it |
| xauusd_h4_donchian@v1 | 10Y | 291 | +0.097 | 0.14 · 0.01 (172 · 14959) | 0.985 · 0.166 (444 · 13) | luck can explain it |
| xauusd_h4_donchian@v5 | 5Y | 160 | +0.204 | 0.44 · 0.08 (174 · 14961) | 0.611 · 0.069 (450 · 13) | luck can explain it |
| xauusd_h4_donchian@v5 | 10Y | 301 | +0.116 | 0.24 · 0.02 (172 · 14959) | 0.908 · 0.150 (444 · 13) | luck can explain it |
| xauusd_h4_donchian@v6 | 5Y | 131 | +0.273 | 0.65 · 0.20 (174 · 14961) | 0.332 · 0.046 (450 · 13) | luck can explain it |
| xauusd_h4_donchian@v6 | 10Y | 215 | +0.135 | 0.22 · 0.02 (172 · 14959) | 0.923 · 0.150 (444 · 13) | luck can explain it |
| xrp_d1_bb_breakout_wide@v1 | 5Y | 154 | +0.131 | 0.01 · 0.00 (174 · 14961) | 0.994 · 0.196 (450 · 5) | luck can explain it |
| xrp_d1_bb_breakout_wide@v1 | 10Y | 235 | +0.132 | 0.12 · 0.00 (172 · 14959) | 0.929 · 0.113 (444 · 5) | luck can explain it |

Numbers: results/data/compare.csv (one row per version × track × period). How a drift book and a day-trading book are scored together is the owner's (I-023; direction 9 part 4).
