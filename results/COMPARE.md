# Strategies against their yardsticks (2026-10-16 22:22 UTC)

PLAN.md direction 9 part 2 (src/tradelab/research/compare.py): each trading version and each candidate against what it must beat. A **long-only** version (`drift`) against holding its symbol (results/BASELINES.md); **every** version against its random entries (the timing placebo: the same filters, stop and exits, entering at any moment). Scores are swing scores (total ÷ (daily sd × √days)): at equal swing a higher score earns more, so a strategy's R and a symbol's points compare. A verdict needs ≥ 100 trades in each period; the periods end where the 6-month holdout begins.

## Every version

| version | kind | demo | against holding (long-only tracks) | random entries: real vs anytime R, p (5Y · 10Y) | against random entries | against luck |
|---|---|---|---|---|---|---|
| index_orb@v2 | trading | yes | – | +0.154 vs -0.006, p 0.001 · +0.155 vs -0.077, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v9 | trading | yes | – | +0.123 vs -0.012, p 0.001 · +0.110 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | drift | yes | beats holding: 1 (tracks) | +0.192 vs +0.037, p 0.003 · +0.126 vs +0.012, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| tokyo_fix_gotobi@v1 | trading | yes | – | +0.166 vs +0.166, p 1.000 · +0.078 vs +0.078, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y mixed |
| bb_rsi_mean_reversion_h4@v1 | trading |  | – | +0.032 vs -0.022, p 0.033 · +0.003 vs -0.026, p 0.102 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| bb_rsi_mean_reversion_h4@v2 | trading |  | – | +0.038 vs -0.022, p 0.018 · +0.013 vs -0.025, p 0.038 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| envelope_reversion_index@v1 | drift |  | under 100 trades | +0.045 vs -0.007, p 0.001 · +0.032 vs -0.012, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_four_ema_long@v1 | drift |  | beats holding: 2 (tracks) | +0.000 vs +0.000, p 0.025 · +0.000 vs +0.000, p 0.064 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| ger40_four_ema_long@v2 | drift |  | beats holding: 2 (tracks) | +0.016 vs +0.010, p 0.017 · +0.008 vs +0.003, p 0.007 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | drift |  | beats holding: 1 (tracks) | +0.284 vs +0.081, p 0.001 · +0.143 vs +0.023, p 0.002 | beats random entries | not measured yet |
| ger40_late_lunch_long@v1 | drift |  | beats holding: 1 (tracks) | +0.059 vs +0.011, p 0.062 · +0.036 vs -0.014, p 0.018 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v1 | drift |  | mixed: 1 (tracks) | +0.061 vs +0.061, p 1.000 · +0.058 vs +0.058, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| gold_h4_donchian_2r@v1 | drift |  | beats holding: 1 (tracks) | +0.113 vs +0.066, p 0.207 · +0.066 vs +0.002, p 0.077 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v1 | drift |  | mixed: 1 (tracks) | +0.208 vs -0.135, p 0.002 · +0.061 vs -0.193, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v10 | drift |  | beats holding: 1 (tracks) | +0.362 vs -0.144, p 0.001 · +0.178 vs -0.180, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v4 | drift |  | mixed: 1 (tracks) | +0.220 vs -0.152, p 0.001 · +0.061 vs -0.206, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v5 | drift |  | mixed: 1 (tracks) | +0.160 vs -0.157, p 0.002 · +0.025 vs -0.209, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v7 | drift |  | mixed: 1 (tracks) | +0.318 vs -0.161, p 0.001 · +0.102 vs -0.212, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ichimoku_gold_breakout@v1 | drift |  | mixed: 1 (tracks) | +0.057 vs +0.019, p 0.204 · +0.039 vs -0.009, p 0.074 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v4 | trading |  | – | +0.150 vs -0.016, p 0.001 · +0.153 vs -0.082, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v2 | drift |  | beats holding: 1, mixed: 1, holding is better: 1 (tracks) | +0.033 vs -0.014, p 0.036 · +0.022 vs -0.034, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v3 | drift |  | beats holding: 1, mixed: 3 (tracks) | +0.072 vs -0.020, p 0.001 · +0.049 vs -0.050, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v4 | drift |  | beats holding: 1, mixed: 3 (tracks) | +0.074 vs -0.018, p 0.001 · +0.053 vs -0.048, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v5 | drift |  | beats holding: 1, mixed: 4 (tracks) | +0.088 vs -0.024, p 0.001 · +0.066 vs -0.068, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v6 | drift |  | beats holding: 1, mixed: 1, holding is better: 1 (tracks) | +0.095 vs -0.018, p 0.001 · +0.073 vs -0.048, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v7 | trading |  | – | +0.040 vs -0.048, p 0.001 · +0.015 vs -0.082, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v8 | drift |  | beats holding: 1, mixed: 1, holding is better: 1 (tracks) | +0.095 vs -0.018, p 0.001 · +0.073 vs -0.048, p 0.001 | beats random entries | not measured yet |
| keltner_d1_trend@v1 | drift |  | under 100 trades | +0.281 vs +0.711, p 0.542 · +0.115 vs +0.256, p 0.465 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v2 | drift |  | under 100 trades | +0.285 vs +0.711, p 0.599 · +0.122 vs +0.256, p 0.510 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v3 | drift |  | under 100 trades | +0.321 vs +0.049, p 0.004 · +0.190 vs +0.026, p 0.011 | beats random entries | not measured yet |
| stoch_daily_breakout_xauusd_h1@v1 | trading |  | – | +0.053 vs -0.025, p 0.051 · +0.015 vs -0.034, p 0.056 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v10 | trading |  | – | +0.184 vs -0.007, p 0.001 · +0.137 vs -0.036, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v11 | trading |  | – | +0.234 vs -0.009, p 0.001 · +0.203 vs -0.044, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v12 | trading |  | – | +0.170 vs -0.012, p 0.001 · +0.182 vs -0.038, p 0.001 | beats random entries | not measured yet |
| supertrend_ema200_trend@v8 | trading |  | – | +0.159 vs -0.015, p 0.001 · +0.182 vs -0.044, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| tokyo_fix_gotobi@v2 | trading |  | – | +0.140 vs +0.140, p 1.000 · +0.137 vs +0.137, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y luck can explain it |
| tokyo_fix_gotobi@v3 | trading |  | – | +0.159 vs +0.159, p 1.000 · +0.077 vs +0.077, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y mixed |
| tokyo_fix_gotobi@v4 | trading |  | – | +0.127 vs +0.127, p 1.000 · +0.066 vs +0.066, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi@v5 | trading |  | – | +0.116 vs +0.116, p 1.000 · +0.059 vs +0.059, p 1.000 | not measurable: a fixed-time entry | not measured yet |
| usdjpy_spx_selloff_rebound@v1 | drift |  | mixed: 1 (tracks) | +0.062 vs +0.048, p 0.414 · +0.072 vs -0.005, p 0.047 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| volatility_regime_momentum@v1 | drift |  | under 100 trades | +0.043 vs +0.023, p 0.166 · +0.006 vs +0.002, p 0.415 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| vwap_trend_pullback@v1 | trading |  | – | +0.194 vs -0.045, p 0.001 · +0.072 vs -0.180, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| williams_r_trend_pullback@v1 | drift |  | mixed: 1, holding is better: 1 (tracks) | +0.029 vs +0.037, p 0.545 · +0.012 vs +0.013, p 0.490 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_d1_regime_pullback@v1 | drift |  | mixed: 1 (tracks) | +0.041 vs +0.028, p 0.213 · +0.007 vs +0.009, p 0.600 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v1 | drift |  | beats holding: 1 (tracks) | +0.272 vs +0.137, p 0.028 · +0.100 vs +0.074, p 0.289 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v2 | drift |  | beats holding: 1 (tracks) | +0.328 vs +0.132, p 0.009 · +0.170 vs +0.089, p 0.082 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v1 | drift |  | beats holding: 1 (tracks) | +0.318 vs +0.166, p 0.030 · +0.140 vs +0.080, p 0.144 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v5 | drift |  | beats holding: 1 (tracks) | +0.271 vs +0.135, p 0.032 · +0.151 vs +0.066, p 0.056 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v6 | drift |  | beats holding: 1 (tracks) | +0.398 vs +0.153, p 0.003 · +0.194 vs +0.087, p 0.062 | mixed | 5Y luck can explain it · 10Y luck can explain it |

## Long-only versions against holding their symbol

Each cell: **the version's score / holding's score · worst drawdown in days of swing, the version's / holding's**; `trend` = the best long-only trend rule's score (sma200, mom12) over the same period.

### ger40_h1_dual_ma_long_trend@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 477 · 950 | 3.57 / 0.70 · dd -12 / -18 · trend 0.62 | 3.03 / 0.33 · dd -21 / -27 · trend 0.24 | 3.01 / 0.26 · dd -27 / -45 · trend -0.05 | beats holding |
| whole version | 283 · 477 · 950 | 3.57 · dd -12 | 3.03 · dd -21 | 3.01 · dd -27 | no single yardstick |

### envelope_reversion_index@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H4 | 50 · 75 · 128 | 0.59 / 0.70 · dd -16 / -18 · trend 0.62 | 0.39 / 0.33 · dd -34 / -27 · trend 0.24 | 0.91 / 0.26 · dd -39 / -45 · trend -0.05 | under 100 trades |
| NAS100 H4 | 47 · 63 · 110 | 1.83 / 0.99 · dd -17 / -22 · trend 1.06 | 1.31 / 0.48 · dd -20 / -32 · trend 1.10 | 1.07 / 0.69 · dd -42 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 39 · 55 · 104 | 0.61 / 0.90 · dd -18 / -24 · trend 0.95 | 0.09 / 0.36 · dd -35 / -29 · trend 0.54 | -0.26 / 0.36 · dd -57 / -35 · trend 0.16 | under 100 trades |
| whole version | 136 · 193 · 342 | 1.38 · dd -21 | 0.80 · dd -33 | 0.76 · dd -47 | no single yardstick |

### ger40_four_ema_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 M1 | 435 · 722 · 1046 | 1.66 / 0.70 · dd -15 / -18 · trend 0.62 | 1.52 / 0.33 · dd -30 / -27 · trend 0.24 | 0.85 / 0.26 · dd -46 / -45 · trend -0.05 | beats holding |
| GER40 M5 | 607 · 1012 · 1864 | 2.99 / 0.70 · dd -24 / -18 · trend 0.62 | 2.23 / 0.33 · dd -31 / -27 · trend 0.24 | 0.81 / 0.26 · dd -67 / -45 · trend -0.05 | beats holding |
| whole version | 1042 · 1734 · 2910 | 2.80 · dd -18 | 2.23 · dd -27 | 1.03 · dd -58 | no single yardstick |

### ger40_four_ema_long@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 M1 | 435 · 722 · 1046 | 1.61 / 0.70 · dd -11 / -18 · trend 0.62 | 1.40 / 0.33 · dd -24 / -27 · trend 0.24 | 1.33 / 0.26 · dd -29 / -45 · trend -0.05 | beats holding |
| GER40 M5 | 607 · 1012 · 1864 | 3.05 / 0.70 · dd -18 / -18 · trend 0.62 | 2.54 / 0.33 · dd -28 / -27 · trend 0.24 | 1.49 / 0.26 · dd -61 / -45 · trend -0.05 | beats holding |
| whole version | 1042 · 1734 · 2910 | 2.77 · dd -14 | 2.33 · dd -22 | 1.71 · dd -43 | no single yardstick |

### ger40_h1_dual_ma_long_trend@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 300 · 642 | 3.57 / 0.70 · dd -12 / -18 · trend 0.62 | 3.35 / 0.33 · dd -15 / -27 · trend 0.24 | 2.84 / 0.26 · dd -25 / -45 · trend -0.05 | beats holding |
| whole version | 283 · 300 · 642 | 3.57 · dd -12 | 3.35 · dd -15 | 2.84 · dd -25 | no single yardstick |

### ger40_late_lunch_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 M30 | 243 · 425 · 808 | 0.89 / 0.70 · dd -26 / -18 · trend 0.62 | 1.32 / 0.33 · dd -26 / -27 · trend 0.24 | 1.08 / 0.26 · dd -42 / -45 · trend -0.05 | beats holding |
| whole version | 243 · 425 · 808 | 0.89 · dd -26 | 1.32 · dd -26 | 1.08 · dd -42 | no single yardstick |

### gold_friday_calendar_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 151 · 254 · 507 | 1.42 / 1.67 · dd -18 / -23 · trend 1.67 | 1.34 / 1.54 · dd -26 / -28 · trend 1.42 | 1.88 / 1.24 · dd -28 / -38 · trend 1.21 | mixed |
| whole version | 151 · 254 · 507 | 1.42 · dd -18 | 1.34 · dd -26 | 1.88 · dd -28 | no single yardstick |

### gold_h4_donchian_2r@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 154 · 226 · 405 | 3.42 / 1.67 · dd -10 / -23 · trend 1.67 | 1.76 / 1.54 · dd -45 / -28 · trend 1.42 | 1.34 / 1.24 · dd -77 / -38 · trend 1.21 | beats holding |
| whole version | 154 · 226 · 405 | 3.42 · dd -10 | 1.76 · dd -45 | 1.34 · dd -77 | no single yardstick |

### golden_master@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 141 · 228 · 429 | 2.10 / 1.67 · dd -16 / -23 · trend 1.67 | 1.86 / 1.54 · dd -17 / -28 · trend 1.42 | 0.78 / 1.24 · dd -72 / -38 · trend 1.21 | mixed |
| whole version | 141 · 228 · 429 | 2.10 · dd -16 | 1.86 · dd -17 | 0.78 · dd -72 | no single yardstick |

### golden_master@v10

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 141 · 183 · 311 | 2.54 / 1.67 · dd -10 / -23 · trend 1.67 | 2.50 / 1.54 · dd -12 / -28 · trend 1.42 | 1.68 / 1.24 · dd -61 / -38 · trend 1.21 | beats holding |
| whole version | 141 · 183 · 311 | 2.54 · dd -10 | 2.50 · dd -12 | 1.68 · dd -61 | no single yardstick |

### golden_master@v4

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 231 · 436 | 2.42 / 1.67 · dd -14 / -23 · trend 1.67 | 2.01 / 1.54 · dd -17 / -28 · trend 1.42 | 0.80 / 1.24 · dd -74 / -38 · trend 1.21 | mixed |
| whole version | 142 · 231 · 436 | 2.42 · dd -14 | 2.01 · dd -17 | 0.80 · dd -74 | no single yardstick |

### golden_master@v5

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 232 · 437 | 2.18 / 1.67 · dd -16 / -23 · trend 1.67 | 1.52 / 1.54 · dd -22 / -28 · trend 1.42 | 0.34 / 1.24 · dd -86 / -38 · trend 1.21 | mixed |
| whole version | 142 · 232 · 437 | 2.18 · dd -16 | 1.52 · dd -22 | 0.34 · dd -86 | no single yardstick |

### golden_master@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 230 · 435 | 2.67 / 1.67 · dd -10 / -23 · trend 1.67 | 2.47 / 1.54 · dd -16 / -28 · trend 1.42 | 1.17 / 1.24 · dd -76 / -38 · trend 1.21 | mixed |
| whole version | 142 · 230 · 435 | 2.67 · dd -10 | 2.47 · dd -16 | 1.17 · dd -76 | no single yardstick |

### ichimoku_gold_breakout@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 347 · 547 · 1050 | 2.03 / 1.67 · dd -25 / -23 · trend 1.67 | 0.97 / 1.54 · dd -69 / -28 · trend 1.42 | 0.92 / 1.24 · dd -72 / -38 · trend 1.21 | mixed |
| whole version | 347 · 547 · 1050 | 2.03 · dd -25 | 0.97 · dd -69 | 0.92 · dd -72 | no single yardstick |

### keltner_breakout@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 128 · 190 · 330 | 0.14 / 0.12 · dd -18 / -36 · trend 0.43 | 0.04 / -0.65 · dd -20 / -38 · trend -0.13 | 1.06 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 42 · 61 · 133 | 0.78 / 0.12 · dd -17 / -36 · trend 0.43 | 0.66 / -0.65 · dd -23 / -38 · trend -0.13 | 1.71 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 127 · 188 · 398 | 1.22 / 0.70 · dd -16 / -18 · trend 0.62 | 0.81 / 0.33 · dd -22 / -27 · trend 0.24 | 0.49 / 0.26 · dd -43 / -45 · trend -0.05 | beats holding |
| GER40 H4 | 47 · 69 · 141 | 1.28 / 0.70 · dd -20 / -18 · trend 0.62 | 0.66 / 0.33 · dd -29 / -27 · trend 0.24 | 1.29 / 0.26 · dd -36 / -45 · trend -0.05 | under 100 trades |
| NAS100 H1 | 173 · 254 · 550 | 0.66 / 0.99 · dd -27 / -22 · trend 1.06 | 0.91 / 0.48 · dd -29 / -32 · trend 1.10 | -0.80 / 0.69 · dd -94 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 75 · 112 · 238 | 0.50 / 0.99 · dd -26 / -22 · trend 1.06 | 0.65 / 0.48 · dd -29 / -32 · trend 1.10 | -0.93 / 0.69 · dd -94 / -40 · trend 1.09 | under 100 trades |
| XAUUSD H1 | 154 · 249 · 457 | 1.47 / 1.67 · dd -24 / -23 · trend 1.67 | 0.35 / 1.54 · dd -63 / -28 · trend 1.42 | 0.91 / 1.24 · dd -65 / -38 · trend 1.21 | holding is better |
| XAUUSD H4 | 60 · 93 · 179 | 1.80 / 1.67 · dd -19 / -23 · trend 1.67 | 1.30 / 1.54 · dd -33 / -28 · trend 1.42 | 0.95 / 1.24 · dd -42 / -38 · trend 1.21 | under 100 trades |
| XTIUSD H1 | 114 · 185 · 358 | -1.08 / 0.20 · dd -42 / -25 · trend 0.42 | -1.59 / 0.30 · dd -66 / -40 · trend 0.26 | -0.86 · history from 2017-07-16 | no yardstick |
| XTIUSD H4 | 37 · 63 · 143 | 0.73 / 0.20 · dd -14 / -25 · trend 0.42 | 0.29 / 0.30 · dd -34 / -40 · trend 0.26 | -0.63 · history from 2017-07-16 | under 100 trades |
| whole version | 957 · 1464 · 2927 | 1.89 · dd -16 | 0.96 · dd -41 | 0.89 · dd -39 | no single yardstick |

### keltner_breakout@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 263 · 399 · 638 | 0.36 / 0.12 · dd -19 / -36 · trend 0.43 | 0.82 / -0.65 · dd -20 / -38 · trend -0.13 | 1.33 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 82 · 117 · 221 | 1.31 / 0.12 · dd -13 / -36 · trend 0.43 | 1.72 / -0.65 · dd -14 / -38 · trend -0.13 | 2.34 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 239 · 385 · 760 | 1.37 / 0.70 · dd -15 / -18 · trend 0.62 | 1.54 / 0.33 · dd -17 / -27 · trend 0.24 | 1.15 / 0.26 · dd -54 / -45 · trend -0.05 | beats holding |
| GER40 H4 | 79 · 128 · 248 | 1.76 / 0.70 · dd -14 / -18 · trend 0.62 | 1.54 / 0.33 · dd -25 / -27 · trend 0.24 | 2.41 / 0.26 · dd -29 / -45 · trend -0.05 | under 100 trades |
| NAS100 H1 | 277 · 446 · 905 | 0.29 / 0.99 · dd -42 / -22 · trend 1.06 | 1.09 / 0.48 · dd -43 / -32 · trend 1.10 | -0.09 / 0.69 · dd -60 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 101 · 168 · 340 | 1.13 / 0.99 · dd -36 / -22 · trend 1.06 | 1.27 / 0.48 · dd -38 / -32 · trend 1.10 | -0.06 / 0.69 · dd -72 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 266 · 452 · 819 | 2.32 / 1.67 · dd -23 / -23 · trend 1.67 | 0.81 / 1.54 · dd -65 / -28 · trend 1.42 | 1.27 / 1.24 · dd -67 / -38 · trend 1.21 | mixed |
| XAUUSD H4 | 93 · 153 · 287 | 2.49 / 1.67 · dd -13 / -23 · trend 1.67 | 1.67 / 1.54 · dd -38 / -28 · trend 1.42 | 1.20 / 1.24 · dd -50 / -38 · trend 1.21 | under 100 trades |
| XTIUSD H1 | 272 · 448 · 750 | -1.84 / 0.20 · dd -68 / -25 · trend 0.42 | -1.93 / 0.30 · dd -95 / -40 · trend 0.26 | -1.68 · history from 2017-07-16 | no yardstick |
| XTIUSD H4 | 76 · 135 · 241 | 0.12 / 0.20 · dd -28 / -25 · trend 0.42 | -0.51 / 0.30 · dd -55 / -40 · trend 0.26 | -0.76 · history from 2017-07-16 | under 100 trades |
| whole version | 1748 · 2831 · 5209 | 2.14 · dd -17 | 1.82 · dd -27 | 1.72 · dd -46 | no single yardstick |

### keltner_breakout@v4

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 263 · 400 · 639 | 0.47 / 0.12 · dd -19 / -36 · trend 0.43 | 0.77 / -0.65 · dd -20 / -38 · trend -0.13 | 1.31 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 82 · 117 · 222 | 1.38 / 0.12 · dd -13 / -36 · trend 0.43 | 1.83 / -0.65 · dd -14 / -38 · trend -0.13 | 2.38 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 239 · 385 · 760 | 1.41 / 0.70 · dd -16 / -18 · trend 0.62 | 1.60 / 0.33 · dd -18 / -27 · trend 0.24 | 1.28 / 0.26 · dd -52 / -45 · trend -0.05 | beats holding |
| GER40 H4 | 79 · 128 · 248 | 1.77 / 0.70 · dd -14 / -18 · trend 0.62 | 1.55 / 0.33 · dd -25 / -27 · trend 0.24 | 2.49 / 0.26 · dd -29 / -45 · trend -0.05 | under 100 trades |
| NAS100 H1 | 278 · 447 · 908 | 0.33 / 0.99 · dd -43 / -22 · trend 1.06 | 1.13 / 0.48 · dd -45 / -32 · trend 1.10 | -0.06 / 0.69 · dd -62 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 101 · 168 · 340 | 1.32 / 0.99 · dd -34 / -22 · trend 1.06 | 1.42 / 0.48 · dd -35 / -32 · trend 1.10 | 0.08 / 0.69 · dd -74 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 268 · 454 · 822 | 2.29 / 1.67 · dd -23 / -23 · trend 1.67 | 0.91 / 1.54 · dd -60 / -28 · trend 1.42 | 1.46 / 1.24 · dd -62 / -38 · trend 1.21 | mixed |
| XAUUSD H4 | 95 · 155 · 289 | 2.35 / 1.67 · dd -12 / -23 · trend 1.67 | 1.52 / 1.54 · dd -39 / -28 · trend 1.42 | 1.15 / 1.24 · dd -50 / -38 · trend 1.21 | under 100 trades |
| XTIUSD H1 | 272 · 448 · 751 | -1.86 / 0.20 · dd -68 / -25 · trend 0.42 | -1.93 / 0.30 · dd -95 / -40 · trend 0.26 | -1.64 · history from 2017-07-16 | no yardstick |
| XTIUSD H4 | 76 · 135 · 241 | 0.14 / 0.20 · dd -28 / -25 · trend 0.42 | -0.49 / 0.30 · dd -54 / -40 · trend 0.26 | -0.75 · history from 2017-07-16 | under 100 trades |
| whole version | 1753 · 2837 · 5220 | 2.21 · dd -17 | 1.90 · dd -26 | 1.87 · dd -47 | no single yardstick |

### keltner_breakout@v5

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 285 · 436 · 708 | 0.81 / 0.12 · dd -19 / -36 · trend 0.43 | 0.86 / -0.65 · dd -20 / -38 · trend -0.13 | 0.75 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 88 · 124 · 237 | 1.61 / 0.12 · dd -8 / -36 · trend 0.43 | 2.10 / -0.65 · dd -10 / -38 · trend -0.13 | 2.67 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 264 · 424 · 834 | 1.36 / 0.70 · dd -16 / -18 · trend 0.62 | 1.49 / 0.33 · dd -18 / -27 · trend 0.24 | 1.46 / 0.26 · dd -45 / -45 · trend -0.05 | beats holding |
| GER40 H4 | 85 · 137 · 264 | 1.59 / 0.70 · dd -10 / -18 · trend 0.62 | 1.49 / 0.33 · dd -24 / -27 · trend 0.24 | 2.51 / 0.26 · dd -31 / -45 · trend -0.05 | under 100 trades |
| NAS100 H1 | 298 · 474 · 968 | 0.58 / 0.99 · dd -41 / -22 · trend 1.06 | 1.93 / 0.48 · dd -41 / -32 · trend 1.10 | 1.04 / 0.69 · dd -47 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 105 · 176 · 354 | 1.48 / 0.99 · dd -28 / -22 · trend 1.06 | 1.36 / 0.48 · dd -29 / -32 · trend 1.10 | 0.18 / 0.69 · dd -52 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 300 · 498 · 903 | 1.71 / 1.67 · dd -25 / -23 · trend 1.67 | 0.56 / 1.54 · dd -60 / -28 · trend 1.42 | 0.99 / 1.24 · dd -61 / -38 · trend 1.21 | mixed |
| XAUUSD H4 | 106 · 172 · 314 | 1.75 / 1.67 · dd -14 / -23 · trend 1.67 | 1.05 / 1.54 · dd -44 / -28 · trend 1.42 | 0.92 / 1.24 · dd -49 / -38 · trend 1.21 | mixed |
| XTIUSD H1 | 305 · 507 · 836 | -2.05 / 0.20 · dd -73 / -25 · trend 0.42 | -2.78 / 0.30 · dd -117 / -40 · trend 0.26 | -2.09 · history from 2017-07-16 | no yardstick |
| XTIUSD H4 | 83 · 145 · 256 | -0.02 / 0.20 · dd -40 / -25 · trend 0.42 | -0.45 / 0.30 · dd -58 / -40 · trend 0.26 | -0.64 · history from 2017-07-16 | under 100 trades |
| whole version | 1919 · 3093 · 5674 | 2.15 · dd -15 | 1.87 · dd -35 | 1.92 · dd -43 | no single yardstick |

### keltner_breakout@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 177 · 270 · 446 | 1.35 / 0.12 · dd -17 / -36 · trend 0.43 | 1.97 / -0.65 · dd -19 / -38 · trend -0.13 | 2.34 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 53 · 81 · 158 | 1.79 / 0.12 · dd -9 / -36 · trend 0.43 | 1.91 / -0.65 · dd -18 / -38 · trend -0.13 | 2.19 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 156 · 250 · 506 | 1.41 / 0.70 · dd -19 / -18 · trend 0.62 | 1.21 / 0.33 · dd -22 / -27 · trend 0.24 | 1.40 / 0.26 · dd -33 / -45 · trend -0.05 | beats holding |
| GER40 H4 | 57 · 85 · 157 | 0.95 / 0.70 · dd -21 / -18 · trend 0.62 | 0.52 / 0.33 · dd -31 / -27 · trend 0.24 | 1.23 / 0.26 · dd -56 / -45 · trend -0.05 | under 100 trades |
| NAS100 H1 | 183 · 299 · 602 | 0.99 / 0.99 · dd -27 / -22 · trend 1.06 | 2.13 / 0.48 · dd -29 / -32 · trend 1.10 | 1.18 / 0.69 · dd -44 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 64 · 104 · 200 | 0.57 / 0.99 · dd -30 / -22 · trend 1.06 | 0.42 / 0.48 · dd -34 / -32 · trend 1.10 | -0.50 / 0.69 · dd -51 / -40 · trend 1.09 | under 100 trades |
| XAUUSD H1 | 193 · 311 · 567 | 1.42 / 1.67 · dd -27 / -23 · trend 1.67 | 0.35 / 1.54 · dd -58 / -28 · trend 1.42 | 0.91 / 1.24 · dd -58 / -38 · trend 1.21 | holding is better |
| XAUUSD H4 | 79 · 111 · 196 | 1.09 / 1.67 · dd -18 / -23 · trend 1.67 | 0.60 / 1.54 · dd -37 / -28 · trend 1.42 | 0.88 / 1.24 · dd -40 / -38 · trend 1.21 | under 100 trades |
| XTIUSD H1 | 176 · 283 · 487 | -1.73 / 0.20 · dd -77 / -25 · trend 0.42 | -2.57 / 0.30 · dd -111 / -40 · trend 0.26 | -2.70 · history from 2017-07-16 | no yardstick |
| XTIUSD H4 | 42 · 66 · 135 | 0.64 / 0.20 · dd -16 / -25 · trend 0.42 | -0.05 / 0.30 · dd -42 / -40 · trend 0.26 | -0.31 · history from 2017-07-16 | under 100 trades |
| whole version | 1180 · 1860 · 3454 | 2.43 · dd -14 | 2.11 · dd -23 | 2.20 · dd -35 | no single yardstick |

### keltner_breakout@v8

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 177 · 270 · 446 | 1.35 / 0.12 · dd -17 / -36 · trend 0.43 | 1.97 / -0.65 · dd -19 / -38 · trend -0.13 | 2.34 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 53 · 81 · 158 | 1.79 / 0.12 · dd -9 / -36 · trend 0.43 | 1.91 / -0.65 · dd -18 / -38 · trend -0.13 | 2.19 · history from 2017-06-19 | under 100 trades |
| GER40 H1 | 156 · 250 · 506 | 1.41 / 0.70 · dd -19 / -18 · trend 0.62 | 1.21 / 0.33 · dd -22 / -27 · trend 0.24 | 1.40 / 0.26 · dd -33 / -45 · trend -0.05 | beats holding |
| GER40 H4 | 57 · 85 · 157 | 0.95 / 0.70 · dd -21 / -18 · trend 0.62 | 0.52 / 0.33 · dd -31 / -27 · trend 0.24 | 1.23 / 0.26 · dd -56 / -45 · trend -0.05 | under 100 trades |
| NAS100 H1 | 183 · 299 · 602 | 0.99 / 0.99 · dd -27 / -22 · trend 1.06 | 2.13 / 0.48 · dd -29 / -32 · trend 1.10 | 1.18 / 0.69 · dd -44 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 64 · 104 · 200 | 0.57 / 0.99 · dd -30 / -22 · trend 1.06 | 0.42 / 0.48 · dd -34 / -32 · trend 1.10 | -0.50 / 0.69 · dd -51 / -40 · trend 1.09 | under 100 trades |
| XAUUSD H1 | 193 · 311 · 567 | 1.42 / 1.67 · dd -27 / -23 · trend 1.67 | 0.35 / 1.54 · dd -58 / -28 · trend 1.42 | 0.91 / 1.24 · dd -58 / -38 · trend 1.21 | holding is better |
| XAUUSD H4 | 79 · 111 · 196 | 1.09 / 1.67 · dd -18 / -23 · trend 1.67 | 0.60 / 1.54 · dd -37 / -28 · trend 1.42 | 0.88 / 1.24 · dd -40 / -38 · trend 1.21 | under 100 trades |
| XTIUSD H1 | 176 · 283 · 487 | -1.73 / 0.20 · dd -77 / -25 · trend 0.42 | -2.57 / 0.30 · dd -111 / -40 · trend 0.26 | -2.70 · history from 2017-07-16 | no yardstick |
| XTIUSD H4 | 42 · 66 · 135 | 0.64 / 0.20 · dd -16 / -25 · trend 0.42 | -0.05 / 0.30 · dd -42 / -40 · trend 0.26 | -0.31 · history from 2017-07-16 | under 100 trades |
| whole version | 1180 · 1860 · 3454 | 2.43 · dd -14 | 2.11 · dd -23 | 2.20 · dd -35 | no single yardstick |

### keltner_d1_trend@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 16 · 24 · 45 | 1.24 / 0.12 · dd -7 / -36 · trend 0.43 | 1.51 / -0.65 · dd -8 / -38 · trend -0.13 | 1.99 · n<100; history from 2017-06-19 | under 100 trades |
| ETHUSD H4 | 17 · 28 · 49 | 0.79 / -0.41 · dd -17 / -33 · trend 0.06 | 1.17 / -0.56 · dd -19 / -47 · trend 0.14 | 0.89 · n<100; history from 2017-09-25 | under 100 trades |
| GER40 H4 | 15 · 20 · 45 | 0.30 / 0.70 · dd -17 / -18 · trend 0.62 | 0.37 / 0.33 · dd -21 / -27 · trend 0.24 | -0.82 / 0.26 · dd -82 / -45 · trend -0.05 | under 100 trades |
| NAS100 H4 | 15 · 24 · 51 | 0.65 / 0.99 · dd -13 / -22 · trend 1.06 | 0.39 / 0.48 · dd -16 / -32 · trend 1.10 | -0.96 / 0.69 · dd -90 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 13 · 21 · 47 | 0.95 / 0.90 · dd -15 / -24 · trend 0.95 | 0.49 / 0.36 · dd -19 / -29 · trend 0.54 | -0.78 / 0.36 · dd -85 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 19 · 30 · 44 | -1.39 / 1.01 · dd -44 / -24 · trend 0.51 | 0.45 / 1.53 · dd -20 / -26 · trend 1.12 | 0.54 / 1.25 · dd -26 / -30 · trend 0.77 | under 100 trades |
| XAGUSD H4 | 15 · 24 · 47 | 1.21 / 0.77 · dd -7 / -26 · trend 0.71 | 0.85 / 0.64 · dd -18 / -33 · trend 0.58 | 0.51 / 0.54 · dd -44 / -45 · trend 0.56 | under 100 trades |
| XAUUSD H4 | 21 · 26 · 49 | 0.56 / 1.67 · dd -13 / -23 · trend 1.67 | 1.07 / 1.54 · dd -16 / -28 · trend 1.42 | 0.90 / 1.24 · dd -28 / -38 · trend 1.21 | under 100 trades |
| whole version | 131 · 197 · 377 | 1.91 · dd -12 | 2.26 · dd -13 | 1.42 · dd -51 | no single yardstick |

### keltner_d1_trend@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 25 · 38 · 63 | 0.84 / 0.12 · dd -10 / -36 · trend 0.43 | 0.97 / -0.65 · dd -20 / -38 · trend -0.13 | 1.60 · n<100; history from 2017-06-19 | under 100 trades |
| ETHUSD H4 | 25 · 38 · 63 | 0.84 / -0.41 · dd -20 / -33 · trend 0.06 | 1.48 / -0.56 · dd -22 / -47 · trend 0.14 | 1.28 · n<100; history from 2017-09-25 | under 100 trades |
| GER40 H4 | 21 · 31 · 69 | 0.24 / 0.70 · dd -15 / -18 · trend 0.62 | 0.09 / 0.33 · dd -22 / -27 · trend 0.24 | -1.36 / 0.26 · dd -102 / -45 · trend -0.05 | under 100 trades |
| NAS100 H4 | 22 · 33 · 75 | 0.65 / 0.99 · dd -14 / -22 · trend 1.06 | 0.88 / 0.48 · dd -17 / -32 · trend 1.10 | -0.36 / 0.69 · dd -75 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 21 · 34 · 73 | 0.54 / 0.90 · dd -12 / -24 · trend 0.95 | 0.10 / 0.36 · dd -29 / -29 · trend 0.54 | -0.92 / 0.36 · dd -78 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 24 · 38 · 65 | -0.02 / 1.01 · dd -30 / -24 · trend 0.51 | 0.99 / 1.53 · dd -17 / -26 · trend 1.12 | 0.98 / 1.25 · dd -30 / -30 · trend 0.77 | under 100 trades |
| XAGUSD H4 | 18 · 29 · 61 | 1.24 / 0.77 · dd -5 / -26 · trend 0.71 | 1.16 / 0.64 · dd -10 / -33 · trend 0.58 | 0.92 / 0.54 · dd -36 / -45 · trend 0.56 | under 100 trades |
| XAUUSD H4 | 28 · 39 · 70 | 0.46 / 1.67 · dd -17 / -23 · trend 1.67 | 0.52 / 1.54 · dd -22 / -28 · trend 1.42 | 0.43 / 1.24 · dd -32 / -38 · trend 1.21 | under 100 trades |
| whole version | 184 · 280 · 539 | 1.82 · dd -11 | 2.22 · dd -12 | 1.48 · dd -53 | no single yardstick |

### keltner_d1_trend@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 15 · 16 · 33 | 1.32 / 0.12 · dd -5 / -36 · trend 0.43 | 1.26 / -0.65 · dd -8 / -38 · trend -0.13 | 1.58 · n<100; history from 2017-06-19 | under 100 trades |
| ETHUSD H4 | 10 · 17 · 34 | 0.62 / -0.41 · dd -15 / -33 · trend 0.06 | 0.23 / -0.56 · dd -19 / -47 · trend 0.14 | 0.66 · n<100; history from 2017-09-25 | under 100 trades |
| GER40 H4 | 15 · 16 · 34 | 0.30 / 0.70 · dd -17 / -18 · trend 0.62 | 0.22 / 0.33 · dd -26 / -27 · trend 0.24 | -0.74 / 0.26 · dd -81 / -45 · trend -0.05 | under 100 trades |
| NAS100 H4 | 14 · 20 · 43 | 0.79 / 0.99 · dd -13 / -22 · trend 1.06 | 0.53 / 0.48 · dd -16 / -32 · trend 1.10 | -0.79 / 0.69 · dd -79 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 13 · 14 · 41 | 0.95 / 0.90 · dd -15 / -24 · trend 0.95 | 0.78 / 0.36 · dd -20 / -29 · trend 0.54 | -0.55 / 0.36 · dd -79 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 16 · 27 · 34 | -1.06 / 1.01 · dd -35 / -24 · trend 0.51 | 0.60 / 1.53 · dd -14 / -26 · trend 1.12 | 0.55 / 1.25 · dd -20 / -30 · trend 0.77 | under 100 trades |
| XAGUSD H4 | 11 · 16 · 31 | 1.20 / 0.77 · dd -8 / -26 · trend 0.71 | 1.11 / 0.64 · dd -10 / -33 · trend 0.58 | 0.96 / 0.54 · dd -27 / -45 · trend 0.56 | under 100 trades |
| XAUUSD H4 | 21 · 26 · 38 | 0.56 / 1.67 · dd -13 / -23 · trend 1.67 | 0.79 / 1.54 · dd -16 / -28 · trend 1.42 | 1.04 / 1.24 · dd -20 / -38 · trend 1.21 | under 100 trades |
| whole version | 115 · 152 · 288 | 2.02 · dd -15 | 2.03 · dd -16 | 1.46 · dd -46 | no single yardstick |

### usdjpy_spx_selloff_rebound@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| USDJPY H1 | 179 · 311 · 593 | 1.27 / 1.01 · dd -16 / -24 · trend 0.51 | 0.87 / 1.53 · dd -36 / -26 · trend 1.12 | 1.36 / 1.25 · dd -46 / -30 · trend 0.77 | mixed |
| whole version | 179 · 311 · 593 | 1.27 · dd -16 | 0.87 · dd -36 | 1.36 · dd -46 | no single yardstick |

### volatility_regime_momentum@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| EURUSD H4 | 42 · 53 · 96 | 0.73 / -0.04 · dd -19 / -28 · trend -0.05 | 0.65 / -0.80 · dd -20 / -58 · trend -0.26 | 0.83 / -0.92 · dd -31 / -80 · trend -0.00 | under 100 trades |
| NAS100 H4 | 50 · 67 · 139 | 0.88 / 0.99 · dd -20 / -22 · trend 1.06 | 0.83 / 0.48 · dd -23 / -32 · trend 1.10 | 0.29 / 0.69 · dd -60 / -40 · trend 1.09 | under 100 trades |
| US500 H4 | 47 · 64 · 127 | 1.17 / 0.90 · dd -15 / -24 · trend 0.95 | 0.47 / 0.36 · dd -30 / -29 · trend 0.54 | -0.11 / 0.36 · dd -57 / -35 · trend 0.16 | under 100 trades |
| USDJPY H4 | 40 · 69 · 110 | -0.37 / 1.01 · dd -29 / -24 · trend 0.51 | 0.56 / 1.53 · dd -28 / -26 · trend 1.12 | -1.12 / 1.25 · dd -89 / -30 · trend 0.77 | under 100 trades |
| XAUUSD H4 | 60 · 82 · 137 | 1.50 / 1.67 · dd -15 / -23 · trend 1.67 | 1.00 / 1.54 · dd -30 / -28 · trend 1.42 | 0.05 / 1.24 · dd -73 / -38 · trend 1.21 | under 100 trades |
| XTIUSD H4 | 28 · 40 · 80 | 0.42 / 0.20 · dd -36 / -25 · trend 0.42 | 0.86 / 0.30 · dd -39 / -40 · trend 0.26 | 1.16 · n<100; history from 2017-07-16 | under 100 trades |
| whole version | 267 · 375 · 689 | 1.78 · dd -19 | 1.71 · dd -21 | 0.30 · dd -78 | no single yardstick |

### williams_r_trend_pullback@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 106 · 151 · 259 | 0.87 / 0.12 · dd -18 / -36 · trend 0.43 | 0.60 / -0.65 · dd -23 / -38 · trend -0.13 | 0.63 · history from 2017-06-19 | no yardstick |
| EURUSD H4 | 113 · 169 · 322 | -0.39 / -0.04 · dd -23 / -28 · trend -0.05 | -0.93 / -0.80 · dd -56 / -58 · trend -0.26 | -0.76 / -0.92 · dd -65 / -80 · trend -0.00 | mixed |
| XAUUSD H4 | 144 · 208 · 381 | 1.24 / 1.67 · dd -41 / -23 · trend 1.67 | 1.05 / 1.54 · dd -50 / -28 · trend 1.42 | 0.57 / 1.24 · dd -63 / -38 · trend 1.21 | holding is better |
| whole version | 363 · 528 · 962 | 0.95 · dd -31 | 0.45 · dd -51 | 0.26 · dd -64 | no single yardstick |

### xauusd_d1_regime_pullback@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 185 · 242 · 526 | 2.03 / 1.67 · dd -5 / -23 · trend 1.67 | 1.88 / 1.54 · dd -10 / -28 · trend 1.42 | 0.68 / 1.24 · dd -72 / -38 · trend 1.21 | mixed |
| whole version | 185 · 242 · 526 | 2.03 · dd -5 | 1.88 · dd -10 | 0.68 · dd -72 | no single yardstick |

### xauusd_h4_breakout_ema@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 114 · 168 · 325 | 2.76 / 1.67 · dd -11 / -23 · trend 1.67 | 2.50 / 1.54 · dd -16 / -28 · trend 1.42 | 1.32 / 1.24 · dd -42 / -38 · trend 1.21 | beats holding |
| whole version | 114 · 168 · 325 | 2.76 · dd -11 | 2.50 · dd -16 | 1.32 · dd -42 | no single yardstick |

### xauusd_h4_breakout_ema@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 114 · 142 · 241 | 2.76 / 1.67 · dd -12 / -23 · trend 1.67 | 2.73 / 1.54 · dd -21 / -28 · trend 1.42 | 1.91 / 1.24 · dd -30 / -38 · trend 1.21 | beats holding |
| whole version | 114 · 142 · 241 | 2.76 · dd -12 | 2.73 · dd -21 | 1.91 · dd -30 | no single yardstick |

### xauusd_h4_donchian@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 103 · 156 · 291 | 3.34 / 1.67 · dd -10 / -23 · trend 1.67 | 2.71 / 1.54 · dd -22 / -28 · trend 1.42 | 1.69 / 1.24 · dd -55 / -38 · trend 1.21 | beats holding |
| whole version | 103 · 156 · 291 | 3.34 · dd -10 | 2.71 · dd -22 | 1.69 · dd -55 | no single yardstick |

### xauusd_h4_donchian@v5

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 105 · 160 · 301 | 3.68 / 1.67 · dd -9 / -23 · trend 1.67 | 2.58 / 1.54 · dd -29 / -28 · trend 1.42 | 2.05 / 1.24 · dd -47 / -38 · trend 1.21 | beats holding |
| whole version | 105 · 160 · 301 | 3.68 · dd -9 | 2.58 · dd -29 | 2.05 · dd -47 | no single yardstick |

### xauusd_h4_donchian@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 103 · 131 · 215 | 3.34 / 1.67 · dd -11 / -23 · trend 1.67 | 3.07 / 1.54 · dd -23 / -28 · trend 1.42 | 2.00 / 1.24 · dd -38 / -38 · trend 1.21 | beats holding |
| whole version | 103 · 131 · 215 | 3.34 · dd -11 | 3.07 · dd -23 | 2.00 · dd -38 | no single yardstick |


## Against luck

Of everything we ever backfilled, would the best unskilled tries reach this? (research/luck.py) **DSR** = the Deflated Sharpe Ratio of the version's trades: P(its Sharpe per trade beats the best of N tries by luck), N = every family (one idea each) · every try (every version, the evolver's and the jobs' variants). **p** = the Reality Check's Romano-Wolf p (studentised, stationary bootstrap of the daily R) among every backfilled version and research-job sweep variant · among its own family's (the count in brackets: versions and sweep variants). `beats luck` = the DSR bar of commit.holdout at both N and the library p ≤ 0.05.

| version | period | trades | Sharpe/trade | DSR: families · every try (N) | p: library · family (versions) | verdict |
|---|---|---|---|---|---|---|
| index_orb@v2 | 5Y | 860 | +0.070 | 0.25 · 0.02 (155 · 12007) | 0.805 · 0.006 (206 · 4) | luck can explain it |
| index_orb@v2 | 10Y | 1676 | +0.069 | 0.56 · 0.12 (153 · 12005) | 0.301 · 0.005 (204 · 4) | luck can explain it |
| supertrend_ema200_trend@v9 | 5Y | 1202 | +0.089 | 0.68 · 0.17 (155 · 12007) | 0.239 · 0.030 (206 · 11) | luck can explain it |
| supertrend_ema200_trend@v9 | 10Y | 2135 | +0.072 | 0.76 · 0.25 (153 · 12005) | 0.169 · 0.010 (204 · 11) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 5Y | 477 | +0.135 | 0.61 · 0.15 (155 · 12007) | 0.229 · 0.017 (206 · 6) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 10Y | 950 | +0.095 | 0.61 · 0.15 (153 · 12005) | 0.218 · 0.003 (204 · 6) | luck can explain it |
| tokyo_fix_gotobi@v1 | 5Y | 813 | +0.264 | 1.00 · 1.00 (155 · 12007) | 0.008 · 0.002 (206 · 4) | beats luck |
| tokyo_fix_gotobi@v1 | 10Y | 1629 | +0.137 | 1.00 · 0.95 (153 · 12005) | 0.119 · 0.011 (204 · 4) | mixed |
| bb_rsi_mean_reversion_h4@v1 | 5Y | 630 | +0.038 | 0.04 · 0.00 (155 · 12007) | 1.000 · 0.233 (206 · 2) | luck can explain it |
| bb_rsi_mean_reversion_h4@v1 | 10Y | 1302 | +0.003 | 0.01 · 0.00 (153 · 12005) | 1.000 · 0.424 (204 · 2) | luck can explain it |
| bb_rsi_mean_reversion_h4@v2 | 5Y | 633 | +0.045 | 0.06 · 0.00 (155 · 12007) | 1.000 · 0.191 (206 · 2) | luck can explain it |
| bb_rsi_mean_reversion_h4@v2 | 10Y | 1319 | +0.015 | 0.02 · 0.00 (153 · 12005) | 1.000 · 0.331 (204 · 2) | luck can explain it |
| envelope_reversion_index@v1 | 5Y | 193 | +0.073 | 0.05 · 0.00 (155 · 12007) | 1.000 · 0.233 (206 · 1) | luck can explain it |
| envelope_reversion_index@v1 | 10Y | 342 | +0.053 | 0.05 · 0.00 (153 · 12005) | 1.000 · 0.242 (204 · 1) | luck can explain it |
| ger40_four_ema_long@v1 | 5Y | 1734 | +0.064 | 0.49 · 0.12 (155 · 12007) | 0.692 · 0.011 (206 · 2) | luck can explain it |
| ger40_four_ema_long@v1 | 10Y | 2910 | +0.022 | 0.07 · 0.00 (153 · 12005) | 1.000 · 0.152 (204 · 2) | luck can explain it |
| ger40_four_ema_long@v2 | 5Y | 1734 | +0.067 | 0.54 · 0.14 (155 · 12007) | 0.613 · 0.011 (206 · 2) | luck can explain it |
| ger40_four_ema_long@v2 | 10Y | 2910 | +0.037 | 0.26 · 0.03 (153 · 12005) | 0.943 · 0.065 (204 · 2) | luck can explain it |
| ger40_late_lunch_long@v1 | 5Y | 425 | +0.061 | 0.07 · 0.00 (155 · 12007) | 0.998 · 0.072 (206 · 1) | luck can explain it |
| ger40_late_lunch_long@v1 | 10Y | 808 | +0.037 | 0.05 · 0.00 (153 · 12005) | 1.000 · 0.106 (204 · 1) | luck can explain it |
| gold_friday_calendar_long@v1 | 5Y | 254 | +0.084 | 0.08 · 0.00 (155 · 12007) | 0.998 · 0.083 (206 · 1) | luck can explain it |
| gold_friday_calendar_long@v1 | 10Y | 507 | +0.084 | 0.21 · 0.02 (153 · 12005) | 0.867 · 0.024 (204 · 1) | luck can explain it |
| gold_h4_donchian_2r@v1 | 5Y | 226 | +0.115 | 0.17 · 0.02 (155 · 12007) | 0.943 · 0.083 (206 · 1) | luck can explain it |
| gold_h4_donchian_2r@v1 | 10Y | 405 | +0.066 | 0.09 · 0.01 (153 · 12005) | 0.998 · 0.113 (204 · 1) | luck can explain it |
| golden_master@v1 | 5Y | 228 | +0.125 | 0.20 · 0.02 (155 · 12007) | 0.897 · 0.072 (206 · 10) | luck can explain it |
| golden_master@v1 | 10Y | 429 | +0.038 | 0.03 · 0.00 (153 · 12005) | 1.000 · 0.455 (204 · 10) | luck can explain it |
| golden_master@v10 | 5Y | 183 | +0.190 | 0.45 · 0.07 (155 · 12007) | 0.524 · 0.016 (206 · 10) | luck can explain it |
| golden_master@v10 | 10Y | 311 | +0.097 | 0.15 · 0.01 (153 · 12005) | 0.948 · 0.160 (204 · 10) | luck can explain it |
| golden_master@v4 | 5Y | 231 | +0.134 | 0.25 · 0.02 (155 · 12007) | 0.831 · 0.055 (206 · 10) | luck can explain it |
| golden_master@v4 | 10Y | 436 | +0.039 | 0.03 · 0.00 (153 · 12005) | 1.000 · 0.445 (204 · 10) | luck can explain it |
| golden_master@v5 | 5Y | 232 | +0.101 | 0.12 · 0.01 (155 · 12007) | 0.986 · 0.129 (206 · 10) | luck can explain it |
| golden_master@v5 | 10Y | 437 | +0.016 | 0.01 · 0.00 (153 · 12005) | 1.000 · 0.634 (204 · 10) | luck can explain it |
| golden_master@v7 | 5Y | 230 | +0.167 | 0.43 · 0.07 (155 · 12007) | 0.535 · 0.016 (206 · 10) | luck can explain it |
| golden_master@v7 | 10Y | 435 | +0.057 | 0.06 · 0.00 (153 · 12005) | 0.999 · 0.306 (204 · 10) | luck can explain it |
| ichimoku_gold_breakout@v1 | 5Y | 547 | +0.042 | 0.04 · 0.00 (155 · 12007) | 1.000 · 0.205 (206 · 1) | luck can explain it |
| ichimoku_gold_breakout@v1 | 10Y | 1050 | +0.029 | 0.04 · 0.00 (153 · 12005) | 1.000 · 0.180 (204 · 1) | luck can explain it |
| index_orb@v4 | 5Y | 860 | +0.070 | 0.25 · 0.02 (155 · 12007) | 0.810 · 0.006 (206 · 4) | luck can explain it |
| index_orb@v4 | 10Y | 1676 | +0.069 | 0.56 · 0.12 (153 · 12005) | 0.300 · 0.005 (204 · 4) | luck can explain it |
| keltner_breakout@v2 | 5Y | 1464 | +0.029 | 0.05 · 0.00 (155 · 12007) | 1.000 · 0.182 (206 · 7) | luck can explain it |
| keltner_breakout@v2 | 10Y | 2927 | +0.019 | 0.05 · 0.00 (153 · 12005) | 1.000 · 0.272 (204 · 7) | luck can explain it |
| keltner_breakout@v3 | 5Y | 2831 | +0.044 | 0.36 · 0.05 (155 · 12007) | 0.914 · 0.075 (206 · 7) | luck can explain it |
| keltner_breakout@v3 | 10Y | 5209 | +0.030 | 0.31 · 0.04 (153 · 12005) | 0.943 · 0.089 (204 · 7) | luck can explain it |
| keltner_breakout@v4 | 5Y | 2837 | +0.046 | 0.40 · 0.06 (155 · 12007) | 0.883 · 0.058 (206 · 7) | luck can explain it |
| keltner_breakout@v4 | 10Y | 5220 | +0.033 | 0.37 · 0.05 (153 · 12005) | 0.875 · 0.064 (204 · 7) | luck can explain it |
| keltner_breakout@v5 | 5Y | 3093 | +0.042 | 0.37 · 0.05 (155 · 12007) | 0.892 · 0.065 (206 · 7) | luck can explain it |
| keltner_breakout@v5 | 10Y | 5674 | +0.032 | 0.38 · 0.06 (153 · 12005) | 0.857 · 0.064 (204 · 7) | luck can explain it |
| keltner_breakout@v6 | 5Y | 1860 | +0.059 | 0.43 · 0.07 (155 · 12007) | 0.773 · 0.045 (206 · 7) | luck can explain it |
| keltner_breakout@v6 | 10Y | 3454 | +0.045 | 0.48 · 0.09 (153 · 12005) | 0.708 · 0.039 (204 · 7) | luck can explain it |
| keltner_breakout@v7 | 5Y | 3667 | +0.025 | 0.11 · 0.01 (155 · 12007) | 0.999 · 0.146 (206 · 7) | luck can explain it |
| keltner_breakout@v7 | 10Y | 6812 | +0.009 | 0.03 · 0.00 (153 · 12005) | 1.000 · 0.272 (204 · 7) | luck can explain it |
| keltner_d1_trend@v1 | 5Y | 197 | +0.167 | 0.33 · 0.02 (155 · 12007) | 0.676 · 0.022 (206 · 2) | luck can explain it |
| keltner_d1_trend@v1 | 10Y | 377 | +0.075 | 0.09 · 0.00 (153 · 12005) | 0.993 · 0.107 (204 · 2) | luck can explain it |
| keltner_d1_trend@v2 | 5Y | 280 | +0.142 | 0.34 · 0.02 (155 · 12007) | 0.698 · 0.022 (206 · 2) | luck can explain it |
| keltner_d1_trend@v2 | 10Y | 539 | +0.068 | 0.10 · 0.00 (153 · 12005) | 0.983 · 0.107 (204 · 2) | luck can explain it |
| stoch_daily_breakout_xauusd_h1@v1 | 5Y | 344 | +0.070 | 0.08 · 0.00 (155 · 12007) | 0.998 · 0.101 (206 · 1) | luck can explain it |
| stoch_daily_breakout_xauusd_h1@v1 | 10Y | 659 | +0.021 | 0.02 · 0.00 (153 · 12005) | 1.000 · 0.281 (204 · 1) | luck can explain it |
| supertrend_ema200_trend@v10 | 5Y | 915 | +0.109 | 0.77 · 0.23 (155 · 12007) | 0.173 · 0.019 (206 · 11) | luck can explain it |
| supertrend_ema200_trend@v10 | 10Y | 1635 | +0.077 | 0.69 · 0.19 (153 · 12005) | 0.218 · 0.010 (204 · 11) | luck can explain it |
| supertrend_ema200_trend@v11 | 5Y | 381 | +0.134 | 0.47 · 0.06 (155 · 12007) | 0.456 · 0.047 (206 · 11) | luck can explain it |
| supertrend_ema200_trend@v11 | 10Y | 707 | +0.111 | 0.63 · 0.13 (153 · 12005) | 0.261 · 0.010 (204 · 11) | luck can explain it |
| supertrend_ema200_trend@v8 | 5Y | 755 | +0.076 | 0.24 · 0.02 (155 · 12007) | 0.781 · 0.098 (206 · 11) | luck can explain it |
| supertrend_ema200_trend@v8 | 10Y | 1312 | +0.077 | 0.56 · 0.09 (153 · 12005) | 0.402 · 0.012 (204 · 11) | luck can explain it |
| tokyo_fix_gotobi@v2 | 5Y | 1071 | +0.216 | 1.00 · 1.00 (155 · 12007) | 0.016 · 0.002 (206 · 4) | beats luck |
| tokyo_fix_gotobi@v2 | 10Y | 2139 | +0.047 | 0.01 · 0.00 (153 · 12005) | 0.908 · 0.049 (204 · 4) | luck can explain it |
| tokyo_fix_gotobi@v3 | 5Y | 873 | +0.252 | 1.00 · 1.00 (155 · 12007) | 0.009 · 0.002 (206 · 4) | beats luck |
| tokyo_fix_gotobi@v3 | 10Y | 1755 | +0.136 | 1.00 · 0.97 (153 · 12005) | 0.094 · 0.011 (204 · 4) | mixed |
| tokyo_fix_gotobi@v4 | 5Y | 813 | +0.175 | 0.99 · 0.87 (155 · 12007) | 0.227 · 0.009 (206 · 4) | mixed |
| tokyo_fix_gotobi@v4 | 10Y | 1629 | +0.099 | 0.91 · 0.53 (153 · 12005) | 0.526 · 0.026 (204 · 4) | luck can explain it |
| usdjpy_spx_selloff_rebound@v1 | 5Y | 311 | +0.050 | 0.03 · 0.00 (155 · 12007) | 1.000 · 0.210 (206 · 1) | luck can explain it |
| usdjpy_spx_selloff_rebound@v1 | 10Y | 593 | +0.056 | 0.09 · 0.00 (153 · 12005) | 0.995 · 0.091 (204 · 1) | luck can explain it |
| volatility_regime_momentum@v1 | 5Y | 375 | +0.093 | 0.19 · 0.02 (155 · 12007) | 0.959 · 0.037 (206 · 1) | luck can explain it |
| volatility_regime_momentum@v1 | 10Y | 689 | +0.012 | 0.01 · 0.00 (153 · 12005) | 1.000 · 0.357 (204 · 1) | luck can explain it |
| vwap_trend_pullback@v1 | 5Y | 785 | +0.087 | 0.38 · 0.03 (155 · 12007) | 0.710 · 0.008 (206 · 1) | luck can explain it |
| vwap_trend_pullback@v1 | 10Y | 1282 | +0.032 | 0.05 · 0.00 (153 · 12005) | 1.000 · 0.151 (204 · 1) | luck can explain it |
| williams_r_trend_pullback@v1 | 5Y | 528 | +0.021 | 0.01 · 0.00 (155 · 12007) | 1.000 · 0.317 (206 · 1) | luck can explain it |
| williams_r_trend_pullback@v1 | 10Y | 962 | +0.009 | 0.01 · 0.00 (153 · 12005) | 1.000 · 0.372 (204 · 1) | luck can explain it |
| xauusd_d1_regime_pullback@v1 | 5Y | 242 | +0.121 | 0.11 · 0.00 (155 · 12007) | 0.892 · 0.047 (206 · 1) | luck can explain it |
| xauusd_d1_regime_pullback@v1 | 10Y | 526 | +0.030 | 0.01 · 0.00 (153 · 12005) | 1.000 · 0.290 (204 · 1) | luck can explain it |
| xauusd_h4_breakout_ema@v1 | 5Y | 168 | +0.193 | 0.43 · 0.08 (155 · 12007) | 0.525 · 0.019 (206 · 2) | luck can explain it |
| xauusd_h4_breakout_ema@v1 | 10Y | 325 | +0.072 | 0.08 · 0.00 (153 · 12005) | 0.998 · 0.106 (204 · 2) | luck can explain it |
| xauusd_h4_breakout_ema@v2 | 5Y | 142 | +0.233 | 0.53 · 0.12 (155 · 12007) | 0.390 · 0.019 (206 · 2) | luck can explain it |
| xauusd_h4_breakout_ema@v2 | 10Y | 241 | +0.122 | 0.21 · 0.02 (153 · 12005) | 0.857 · 0.061 (204 · 2) | luck can explain it |
| xauusd_h4_donchian@v1 | 5Y | 156 | +0.217 | 0.51 · 0.11 (155 · 12007) | 0.401 · 0.037 (206 · 6) | luck can explain it |
| xauusd_h4_donchian@v1 | 10Y | 291 | +0.097 | 0.15 · 0.01 (153 · 12005) | 0.944 · 0.106 (204 · 6) | luck can explain it |
| xauusd_h4_donchian@v5 | 5Y | 160 | +0.204 | 0.46 · 0.09 (155 · 12007) | 0.467 · 0.049 (206 · 6) | luck can explain it |
| xauusd_h4_donchian@v5 | 10Y | 301 | +0.116 | 0.25 · 0.03 (153 · 12005) | 0.800 · 0.091 (204 · 6) | luck can explain it |
| xauusd_h4_donchian@v6 | 5Y | 131 | +0.273 | 0.67 · 0.21 (155 · 12007) | 0.219 · 0.028 (206 · 6) | luck can explain it |
| xauusd_h4_donchian@v6 | 10Y | 215 | +0.135 | 0.24 · 0.02 (153 · 12005) | 0.826 · 0.091 (204 · 6) | luck can explain it |

Numbers: results/data/compare.csv (one row per version × track × period). How a drift book and a day-trading book are scored together is the owner's (I-023; direction 9 part 4).
