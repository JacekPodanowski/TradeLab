# Strategies against their yardsticks (2026-10-27 00:02 UTC)

PLAN.md direction 9 part 2 (src/tradelab/research/compare.py): each trading version and each candidate against what it must beat. A **long-only** version (`drift`) against holding its symbol (results/BASELINES.md); **every** version against its random entries (the timing placebo: the same filters, stop and exits, entering at any moment). Scores are swing scores (total ÷ (daily sd × √days)): at equal swing a higher score earns more, so a strategy's R and a symbol's points compare. A verdict needs ≥ 50 trades in each period; the periods end where the 6-month holdout begins.

## Every version

| version | kind | demo | against holding (long-only tracks) | random entries: real vs anytime R, p (5Y · 10Y) | against random entries | against luck |
|---|---|---|---|---|---|---|
| index_orb@v5 | trading | yes | – | +0.174 vs +0.077, p 0.018 · +0.206 vs +0.090, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v13 | trading | yes | – | +0.273 vs -0.012, p 0.001 · +0.271 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y mixed |
| xauusd_h4_donchian@v8 | drift | yes | beats holding: 1 (tracks) | +0.505 vs +0.122, p 0.001 · +0.342 vs +0.097, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v4 | drift | yes | beats holding: 1 (tracks) | +0.429 vs +0.138, p 0.001 · +0.283 vs +0.113, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | drift | yes | beats holding: 1 (tracks) | +0.192 vs +0.037, p 0.003 · +0.126 vs +0.012, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v13 | drift | yes | beats holding: 2, mixed: 4 (tracks) | +0.195 vs +0.017, p 0.001 · +0.185 vs -0.009, p 0.001 | beats random entries | 5Y luck can explain it · 10Y mixed |
| tokyo_fix_gotobi@v5 | trading | yes | – | +0.116 vs +0.116, p 1.000 · +0.059 vs +0.059, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y mixed |
| band_ibs_daily_reversion@v1 | drift |  | under 50 trades | +0.055 vs +0.030, p 0.121 · +0.037 vs +0.015, p 0.090 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| crypto_donchian_trend@v2 | drift |  | under 50 trades | +0.539 vs -0.019, p 0.001 · +0.538 vs -0.096, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| crypto_donchian_trend@v4 | trading |  | – | +0.360 vs -0.038, p 0.001 · +0.338 vs -0.156, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v1 | trading |  | – | +0.128 vs -0.097, p 0.011 · +0.206 vs -0.172, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v2 | trading |  | – | +0.044 vs -0.097, p 0.004 · +0.061 vs -0.172, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v3 | trading |  | – | +0.161 vs -0.097, p 0.003 · +0.193 vs -0.172, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v4 | trading |  | – | +0.061 vs -0.076, p 0.020 · +0.143 vs -0.139, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v5 | trading |  | – | +0.221 vs -0.097, p 0.001 · +0.250 vs -0.172, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | drift |  | beats holding: 1 (tracks) | +0.284 vs +0.081, p 0.001 · +0.143 vs +0.023, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v1 | drift |  | mixed: 1 (tracks) | +0.061 vs +0.061, p 1.000 · +0.058 vs +0.058, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v1 | drift |  | mixed: 1 (tracks) | +0.208 vs -0.135, p 0.002 · +0.061 vs -0.193, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v10 | drift |  | beats holding: 1 (tracks) | +0.362 vs -0.144, p 0.001 · +0.178 vs -0.180, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v4 | drift |  | mixed: 1 (tracks) | +0.220 vs -0.152, p 0.001 · +0.061 vs -0.206, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v7 | drift |  | mixed: 1 (tracks) | +0.318 vs -0.161, p 0.001 · +0.102 vs -0.212, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| h_turnaround_tuesday@v1 | drift |  | under 50 trades | +0.103 vs -0.006, p 0.004 · +0.066 vs -0.024, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v4 | trading |  | – | +0.150 vs -0.016, p 0.001 · +0.153 vs -0.082, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v6 | trading |  | – | +0.328 vs +0.163, p 0.004 · +0.341 vs +0.167, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v10 | trading |  | – | +0.092 vs -0.031, p 0.001 · +0.074 vs -0.066, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v12 | drift |  | beats holding: 1, mixed: 3, holding is better: 1 (tracks) | +0.212 vs +0.009, p 0.001 · +0.156 vs -0.025, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v9 | drift |  | beats holding: 2, mixed: 3, holding is better: 1 (tracks) | +0.150 vs -0.005, p 0.001 · +0.122 vs -0.035, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| nas100_macd_session@v3 | trading |  | – | +0.140 vs +0.004, p 0.017 · +0.093 vs -0.023, p 0.009 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v14 | trading |  | – | +0.275 vs -0.012, p 0.001 · +0.267 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v15 | trading |  | – | +0.425 vs -0.009, p 0.001 · +0.453 vs -0.038, p 0.001 | beats random entries | 5Y mixed · 10Y mixed |
| tokyo_fix_gotobi@v2 | trading |  | – | +0.140 vs +0.140, p 1.000 · +0.137 vs +0.137, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi@v3 | trading |  | – | +0.159 vs +0.159, p 1.000 · +0.077 vs +0.077, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y mixed |
| tokyo_fix_gotobi@v4 | trading |  | – | +0.127 vs +0.127, p 1.000 · +0.066 vs +0.066, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| w52wh_long@v1 | drift |  | under 50 trades | +0.120 vs +0.043, p 0.132 · +0.083 vs +0.002, p 0.035 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v7 | drift |  | beats holding: 1 (tracks) | +0.526 vs +0.188, p 0.001 · +0.312 vs +0.153, p 0.024 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |

## Long-only versions against holding their symbol

Each cell: **the version's score / holding's score · worst drawdown in days of swing, the version's / holding's**; `trend` = the best long-only trend rule's score (sma200, mom12, mom12v) over the same period.

### xauusd_h4_donchian@v8

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 112 · 117 · 189 | 4.25 / 1.67 · dd -10 / -23 · trend 1.72 | 4.26 / 1.54 · dd -12 / -28 · trend 1.68 | 3.74 / 1.24 · dd -30 / -38 · trend 1.46 | beats holding |
| whole version | 112 · 117 · 189 | 4.25 · dd -10 | 4.26 · dd -12 | 3.74 · dd -30 | no single yardstick |

### xauusd_h4_breakout_ema@v4

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 129 · 134 · 212 | 3.97 / 1.67 · dd -8 / -23 · trend 1.72 | 4.00 / 1.54 · dd -11 / -28 · trend 1.68 | 3.37 / 1.24 · dd -32 / -38 · trend 1.46 | beats holding |
| whole version | 129 · 134 · 212 | 3.97 · dd -8 | 4.00 · dd -11 | 3.37 · dd -32 | no single yardstick |

### ger40_h1_dual_ma_long_trend@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 477 · 950 | 3.57 / 0.70 · dd -12 / -18 · trend 0.62 | 3.03 / 0.33 · dd -21 / -27 · trend 0.30 | 3.01 / 0.26 · dd -27 / -45 · trend 0.20 | beats holding |
| whole version | 283 · 477 · 950 | 3.57 · dd -12 | 3.03 · dd -21 | 3.01 · dd -27 | no single yardstick |

### keltner_breakout@v13

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 131 · 131 · 232 | 1.66 / 0.12 · dd -16 / -36 · trend 0.67 | 1.66 / -0.65 · dd -20 / -38 · trend 0.41 | 2.44 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 43 · 44 · 92 | 2.03 / 0.12 · dd -7 / -36 · trend 0.67 | 1.96 / -0.65 · dd -8 / -38 · trend 0.41 | 2.40 · history from 2017-06-19 | under 50 trades |
| GER40 H1 | 143 · 146 · 256 | 1.29 / 0.70 · dd -17 / -18 · trend 0.62 | 1.32 / 0.33 · dd -22 / -27 · trend 0.30 | 1.96 / 0.26 · dd -25 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 56 · 57 · 91 | 0.59 / 0.70 · dd -22 / -18 · trend 0.62 | 0.58 / 0.33 · dd -28 / -27 · trend 0.30 | 1.06 / 0.26 · dd -33 / -45 · trend 0.20 | mixed |
| NAS100 H1 | 154 · 204 · 380 | 0.75 / 0.99 · dd -28 / -22 · trend 1.06 | 1.35 / 0.48 · dd -32 / -32 · trend 1.10 | 1.58 / 0.69 · dd -36 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 55 · 71 · 129 | 0.65 / 0.99 · dd -29 / -22 · trend 1.06 | 0.90 / 0.48 · dd -34 / -32 · trend 1.10 | 0.79 / 0.69 · dd -37 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 174 · 183 · 282 | 1.83 / 1.67 · dd -23 / -23 · trend 1.72 | 1.56 / 1.54 · dd -30 / -28 · trend 1.68 | 2.25 / 1.24 · dd -30 / -38 · trend 1.46 | beats holding |
| XAUUSD H4 | 76 · 79 · 113 | 1.37 / 1.67 · dd -18 / -23 · trend 1.72 | 1.10 / 1.54 · dd -23 / -28 · trend 1.68 | 1.58 / 1.24 · dd -30 / -38 · trend 1.46 | mixed |
| XTIUSD H1 | 3 · 18 · 110 | -0.69 / 0.20 · dd -27 / -25 · trend 0.42 | -1.72 / 0.30 · dd -80 / -40 · trend 0.44 | -2.15 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 2 · 4 · 36 | -1.41 / 0.20 · dd -43 / -25 · trend 0.42 | -1.81 / 0.30 · dd -71 / -40 · trend 0.44 | -2.67 · n<50; history from 2017-07-16 | under 50 trades |
| whole version | 837 · 937 · 1721 | 3.24 · dd -12 | 3.21 · dd -15 | 3.87 · dd -16 | no single yardstick |

### band_ibs_daily_reversion@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| NAS100 H4 | 41 · 82 · 152 | 1.31 / 0.99 · dd -15 / -22 · trend 1.06 | 1.92 / 0.48 · dd -23 / -32 · trend 1.10 | 2.31 / 0.69 · dd -33 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 41 · 77 · 137 | 0.95 / 0.90 · dd -21 / -24 · trend 0.95 | 1.22 / 0.36 · dd -24 / -29 · trend 0.54 | 0.44 / 0.36 · dd -58 / -35 · trend 0.16 | under 50 trades |
| whole version | 82 · 159 · 289 | 1.27 · dd -18 | 1.75 · dd -20 | 1.57 · dd -41 | no single yardstick |

### crypto_donchian_trend@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 27 · 41 · 68 | 0.92 / 0.12 · dd -10 / -36 · trend 0.67 | 0.89 / -0.65 · dd -16 / -38 · trend 0.41 | 1.62 · history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 23 · 34 · 58 | 1.07 / -0.41 · dd -12 / -33 · trend 0.06 | 1.74 / -0.56 · dd -13 / -47 · trend 0.14 | 1.60 · history from 2017-09-25 | under 50 trades |
| whole version | 50 · 75 · 126 | 1.39 · dd -14 | 1.80 · dd -15 | 2.20 · dd -25 | no single yardstick |

### ger40_h1_dual_ma_long_trend@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 300 · 642 | 3.57 / 0.70 · dd -12 / -18 · trend 0.62 | 3.35 / 0.33 · dd -15 / -27 · trend 0.30 | 2.84 / 0.26 · dd -25 / -45 · trend 0.20 | beats holding |
| whole version | 283 · 300 · 642 | 3.57 · dd -12 | 3.35 · dd -15 | 2.84 · dd -25 | no single yardstick |

### gold_friday_calendar_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 151 · 254 · 507 | 1.42 / 1.67 · dd -18 / -23 · trend 1.72 | 1.34 / 1.54 · dd -26 / -28 · trend 1.68 | 1.88 / 1.24 · dd -28 / -38 · trend 1.46 | mixed |
| whole version | 151 · 254 · 507 | 1.42 · dd -18 | 1.34 · dd -26 | 1.88 · dd -28 | no single yardstick |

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

### golden_master@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 230 · 435 | 2.67 / 1.67 · dd -10 / -23 · trend 1.72 | 2.47 / 1.54 · dd -16 / -28 · trend 1.68 | 1.17 / 1.24 · dd -76 / -38 · trend 1.46 | mixed |
| whole version | 142 · 230 · 435 | 2.67 · dd -10 | 2.47 · dd -16 | 1.17 · dd -76 | no single yardstick |

### h_turnaround_tuesday@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| NAS100 H4 | 43 · 85 · 172 | 1.30 / 0.99 · dd -23 / -22 · trend 1.06 | 2.17 / 0.48 · dd -20 / -32 · trend 1.10 | 2.18 / 0.69 · dd -24 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 42 · 86 · 178 | 0.30 / 0.90 · dd -24 / -24 · trend 0.95 | 1.30 / 0.36 · dd -22 / -29 · trend 0.54 | 0.98 / 0.36 · dd -46 / -35 · trend 0.16 | under 50 trades |
| whole version | 85 · 171 · 350 | 0.89 · dd -26 | 1.92 · dd -23 | 1.81 · dd -29 | no single yardstick |

### keltner_breakout@v12

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 96 · 100 · 174 | 1.54 / 0.12 · dd -12 / -36 · trend 0.67 | 1.43 / -0.65 · dd -16 / -38 · trend 0.41 | 2.02 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 35 · 36 · 80 | 2.50 / 0.12 · dd -7 / -36 · trend 0.67 | 2.47 / -0.65 · dd -9 / -38 · trend 0.41 | 2.84 · history from 2017-06-19 | under 50 trades |
| GER40 H1 | 108 · 114 · 227 | 1.13 / 0.70 · dd -19 / -18 · trend 0.62 | 1.18 / 0.33 · dd -24 / -27 · trend 0.30 | 1.07 / 0.26 · dd -39 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 46 · 48 · 85 | 0.76 / 0.70 · dd -17 / -18 · trend 0.62 | 0.85 / 0.33 · dd -22 / -27 · trend 0.30 | 1.02 / 0.26 · dd -42 / -45 · trend 0.20 | under 50 trades |
| NAS100 H1 | 132 · 178 · 358 | 0.90 / 0.99 · dd -20 / -22 · trend 1.06 | 1.06 / 0.48 · dd -23 / -32 · trend 1.10 | 1.27 / 0.69 · dd -30 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 55 · 71 · 135 | 0.93 / 0.99 · dd -25 / -22 · trend 1.06 | 1.11 / 0.48 · dd -30 / -32 · trend 1.10 | 1.15 / 0.69 · dd -32 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 134 · 177 · 261 | 2.06 / 1.67 · dd -19 / -23 · trend 1.72 | 0.93 / 1.54 · dd -54 / -28 · trend 1.68 | 1.21 / 1.24 · dd -58 / -38 · trend 1.46 | mixed |
| XAUUSD H4 | 71 · 85 · 118 | 0.88 / 1.67 · dd -24 / -23 · trend 1.72 | 0.44 / 1.54 · dd -36 / -28 · trend 1.68 | 1.11 / 1.24 · dd -37 / -38 · trend 1.46 | holding is better |
| XTIUSD H1 | 25 · 50 · 131 | -0.20 / 0.20 · dd -30 / -25 · trend 0.42 | 0.77 / 0.30 · dd -27 / -40 · trend 0.44 | -0.92 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 9 · 18 · 51 | 1.36 / 0.20 · dd -3 / -25 · trend 0.42 | 0.84 / 0.30 · dd -18 / -40 · trend 0.44 | -0.19 · history from 2017-07-16 | under 50 trades |
| whole version | 711 · 877 · 1620 | 3.64 · dd -10 | 3.27 · dd -20 | 3.31 · dd -27 | no single yardstick |

### keltner_breakout@v9

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 164 · 172 · 287 | 1.29 / 0.12 · dd -18 / -36 · trend 0.67 | 1.14 / -0.65 · dd -22 / -38 · trend 0.41 | 1.71 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 49 · 50 · 104 | 1.97 / 0.12 · dd -7 / -36 · trend 0.67 | 1.94 / -0.65 · dd -8 / -38 · trend 0.41 | 2.36 · history from 2017-06-19 | under 50 trades |
| GER40 H1 | 155 · 162 · 320 | 1.45 / 0.70 · dd -18 / -18 · trend 0.62 | 1.54 / 0.33 · dd -23 / -27 · trend 0.30 | 1.73 / 0.26 · dd -25 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 57 · 59 · 107 | 0.95 / 0.70 · dd -21 / -18 · trend 0.62 | 1.04 / 0.33 · dd -27 / -27 · trend 0.30 | 1.16 / 0.26 · dd -30 / -45 · trend 0.20 | beats holding |
| NAS100 H1 | 178 · 241 · 469 | 0.95 / 0.99 · dd -28 / -22 · trend 1.06 | 1.66 / 0.48 · dd -32 / -32 · trend 1.10 | 1.25 / 0.69 · dd -44 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 64 · 84 · 154 | 0.57 / 0.99 · dd -30 / -22 · trend 1.06 | 0.86 / 0.48 · dd -36 / -32 · trend 1.10 | 0.60 / 0.69 · dd -38 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 193 · 245 · 382 | 1.42 / 1.67 · dd -27 / -23 · trend 1.72 | 0.28 / 1.54 · dd -68 / -28 · trend 1.68 | 1.08 / 1.24 · dd -72 / -38 · trend 1.46 | holding is better |
| XAUUSD H4 | 79 · 93 · 137 | 1.09 / 1.67 · dd -18 / -23 · trend 1.72 | 0.69 / 1.54 · dd -38 / -28 · trend 1.68 | 1.41 / 1.24 · dd -42 / -38 · trend 1.46 | mixed |
| XTIUSD H1 | 31 · 86 · 187 | 0.10 / 0.20 · dd -24 / -25 · trend 0.42 | -0.98 / 0.30 · dd -62 / -40 · trend 0.44 | -1.57 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 11 · 20 · 58 | 1.27 / 0.20 · dd -4 / -25 · trend 0.42 | 0.76 / 0.30 · dd -18 / -40 · trend 0.44 | -0.08 · history from 2017-07-16 | under 50 trades |
| whole version | 981 · 1212 · 2205 | 3.13 · dd -13 | 2.68 · dd -30 | 2.98 · dd -33 | no single yardstick |

### w52wh_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| EURUSD H4 | 21 · 28 · 62 | 0.08 / -0.04 · dd -12 / -28 · trend -0.05 | -0.02 / -0.80 · dd -15 / -58 · trend -0.26 | 0.38 / -0.92 · dd -29 / -80 · trend -0.00 | under 50 trades |
| NAS100 H4 | 29 · 41 · 102 | -0.72 / 0.99 · dd -30 / -22 · trend 1.06 | 0.38 / 0.48 · dd -32 / -32 · trend 1.10 | 0.13 / 0.69 · dd -35 / -40 · trend 1.09 | under 50 trades |
| XAUUSD H4 | 35 · 36 · 63 | 1.89 / 1.67 · dd -9 / -23 · trend 1.72 | 1.94 / 1.54 · dd -12 / -28 · trend 1.68 | 1.83 / 1.24 · dd -22 / -38 · trend 1.46 | under 50 trades |
| whole version | 85 · 105 · 227 | 1.02 · dd -13 | 1.50 · dd -15 | 1.43 · dd -33 | no single yardstick |

### xauusd_h4_donchian@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 95 · 100 · 160 | 3.61 / 1.67 · dd -11 / -23 · trend 1.72 | 3.40 / 1.54 · dd -14 / -28 · trend 1.68 | 2.69 / 1.24 · dd -37 / -38 · trend 1.46 | beats holding |
| whole version | 95 · 100 · 160 | 3.61 · dd -11 | 3.40 · dd -14 | 2.69 · dd -37 | no single yardstick |


## Against luck

Of everything we ever backfilled, would the best unskilled tries reach this? (research/luck.py) **DSR** = the Deflated Sharpe Ratio of the version's trades: P(its Sharpe per trade beats the best of N tries by luck), N = every family (one idea each) · every try (every version, the evolver's and the jobs' variants). **p** = the Reality Check's Romano-Wolf p (studentised, stationary bootstrap of the daily R) among every backfilled version and research-job sweep variant · among its own family's (the count in brackets: versions and sweep variants). `beats luck` = the DSR bar of commit.holdout at both N and the library p ≤ 0.05.

| version | period | trades | Sharpe/trade | DSR: families · every try (N) | p: library · family (versions) | verdict |
|---|---|---|---|---|---|---|
| index_orb@v5 | 5Y | 628 | +0.088 | 0.26 · 0.03 (211 · 16547) | 0.881 · 0.047 (598 · 26) | luck can explain it |
| index_orb@v5 | 10Y | 1116 | +0.096 | 0.68 · 0.20 (209 · 16545) | 0.314 · 0.006 (576 · 24) | luck can explain it |
| supertrend_ema200_trend@v13 | 5Y | 512 | +0.172 | 0.92 · 0.45 (211 · 16547) | 0.165 · 0.030 (598 · 58) | luck can explain it |
| supertrend_ema200_trend@v13 | 10Y | 815 | +0.148 | 0.97 · 0.62 (209 · 16545) | 0.107 · 0.012 (576 · 54) | mixed |
| xauusd_h4_donchian@v8 | 5Y | 117 | +0.421 | 0.94 · 0.69 (211 · 16547) | 0.069 · 0.013 (598 · 21) | luck can explain it |
| xauusd_h4_donchian@v8 | 10Y | 189 | +0.281 | 0.85 · 0.45 (209 · 16545) | 0.149 · 0.025 (576 · 19) | luck can explain it |
| xauusd_h4_breakout_ema@v4 | 5Y | 134 | +0.359 | 0.90 · 0.56 (211 · 16547) | 0.112 · 0.014 (598 · 22) | luck can explain it |
| xauusd_h4_breakout_ema@v4 | 10Y | 212 | +0.235 | 0.73 · 0.29 (209 · 16545) | 0.248 · 0.033 (576 · 20) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 5Y | 477 | +0.135 | 0.57 · 0.13 (211 · 16547) | 0.412 · 0.050 (598 · 25) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 10Y | 950 | +0.095 | 0.56 · 0.13 (209 · 16545) | 0.422 · 0.031 (576 · 23) | luck can explain it |
| keltner_breakout@v13 | 5Y | 937 | +0.116 | 0.81 · 0.31 (211 · 16547) | 0.340 · 0.073 (598 · 54) | luck can explain it |
| keltner_breakout@v13 | 10Y | 1721 | +0.106 | 0.97 · 0.69 (209 · 16545) | 0.124 · 0.008 (576 · 50) | mixed |
| tokyo_fix_gotobi@v5 | 5Y | 813 | +0.278 | 1.00 · 1.00 (211 · 16547) | 0.041 · 0.012 (598 · 33) | beats luck |
| tokyo_fix_gotobi@v5 | 10Y | 1629 | +0.156 | 1.00 · 0.99 (209 · 16545) | 0.138 · 0.022 (576 · 33) | mixed |
| band_ibs_daily_reversion@v1 | 5Y | 159 | +0.175 | 0.31 · 0.06 (211 · 16547) | 0.993 · 0.046 (598 · 5) | luck can explain it |
| band_ibs_daily_reversion@v1 | 10Y | 289 | +0.112 | 0.21 · 0.03 (209 · 16545) | 0.995 · 0.076 (576 · 5) | luck can explain it |
| crypto_donchian_trend@v2 | 5Y | 75 | +0.212 | 0.11 · 0.00 (211 · 16547) | 0.991 · 0.282 (598 · 17) | luck can explain it |
| crypto_donchian_trend@v2 | 10Y | 126 | +0.203 | 0.26 · 0.02 (209 · 16545) | 0.888 · 0.128 (576 · 15) | luck can explain it |
| crypto_donchian_trend@v4 | 5Y | 100 | +0.155 | 0.07 · 0.00 (211 · 16547) | 0.999 · 0.329 (598 · 17) | luck can explain it |
| crypto_donchian_trend@v4 | 10Y | 163 | +0.138 | 0.11 · 0.00 (209 · 16545) | 0.989 · 0.214 (576 · 15) | luck can explain it |
| eu_close_selloff_continuation_f@v1 | 5Y | 183 | +0.107 | 0.08 · 0.00 (211 · 16547) | 1.000 · 0.379 (598 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v1 | 10Y | 313 | +0.168 | 0.58 · 0.15 (209 · 16545) | 0.737 · 0.078 (576 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v2 | 5Y | 516 | +0.038 | 0.03 · 0.00 (211 · 16547) | 1.000 · 0.783 (598 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v2 | 10Y | 881 | +0.051 | 0.10 · 0.01 (209 · 16545) | 0.999 · 0.446 (576 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v3 | 5Y | 192 | +0.135 | 0.17 · 0.01 (211 · 16547) | 0.999 · 0.231 (598 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v3 | 10Y | 334 | +0.159 | 0.55 · 0.13 (209 · 16545) | 0.811 · 0.095 (576 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v4 | 5Y | 329 | +0.055 | 0.04 · 0.00 (211 · 16547) | 1.000 · 0.712 (598 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v4 | 10Y | 575 | +0.125 | 0.58 · 0.15 (209 · 16545) | 0.725 · 0.078 (576 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v5 | 5Y | 140 | +0.186 | 0.27 · 0.03 (211 · 16547) | 0.989 · 0.126 (598 · 19) | luck can explain it |
| eu_close_selloff_continuation_f@v5 | 10Y | 237 | +0.204 | 0.64 · 0.19 (209 · 16545) | 0.653 · 0.066 (576 · 19) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 5Y | 300 | +0.190 | 0.71 · 0.22 (211 · 16547) | 0.282 · 0.027 (598 · 25) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 10Y | 642 | +0.110 | 0.50 · 0.10 (209 · 16545) | 0.535 · 0.044 (576 · 23) | luck can explain it |
| gold_friday_calendar_long@v1 | 5Y | 254 | +0.084 | 0.07 · 0.00 (211 · 16547) | 1.000 · 0.083 (598 · 1) | luck can explain it |
| gold_friday_calendar_long@v1 | 10Y | 507 | +0.084 | 0.18 · 0.02 (209 · 16545) | 0.973 · 0.024 (576 · 1) | luck can explain it |
| golden_master@v1 | 5Y | 228 | +0.125 | 0.17 · 0.01 (211 · 16547) | 0.986 · 0.150 (598 · 20) | luck can explain it |
| golden_master@v1 | 10Y | 429 | +0.038 | 0.02 · 0.00 (209 · 16545) | 1.000 · 0.631 (576 · 20) | luck can explain it |
| golden_master@v10 | 5Y | 183 | +0.190 | 0.41 · 0.06 (211 · 16547) | 0.714 · 0.043 (598 · 20) | luck can explain it |
| golden_master@v10 | 10Y | 311 | +0.097 | 0.13 · 0.01 (209 · 16545) | 0.991 · 0.258 (576 · 20) | luck can explain it |
| golden_master@v4 | 5Y | 231 | +0.134 | 0.22 · 0.02 (211 · 16547) | 0.949 · 0.111 (598 · 20) | luck can explain it |
| golden_master@v4 | 10Y | 436 | +0.039 | 0.02 · 0.00 (209 · 16545) | 1.000 · 0.622 (576 · 20) | luck can explain it |
| golden_master@v7 | 5Y | 230 | +0.167 | 0.39 · 0.06 (211 · 16547) | 0.732 · 0.047 (598 · 20) | luck can explain it |
| golden_master@v7 | 10Y | 435 | +0.057 | 0.05 · 0.00 (209 · 16545) | 0.999 · 0.457 (576 · 20) | luck can explain it |
| h_turnaround_tuesday@v1 | 5Y | 171 | +0.190 | 0.39 · 0.08 (211 · 16547) | 0.973 · 0.108 (598 · 5) | luck can explain it |
| h_turnaround_tuesday@v1 | 10Y | 350 | +0.120 | 0.31 · 0.05 (209 · 16545) | 0.978 · 0.089 (576 · 5) | luck can explain it |
| index_orb@v4 | 5Y | 860 | +0.070 | 0.21 · 0.02 (211 · 16547) | 0.939 · 0.063 (598 · 26) | luck can explain it |
| index_orb@v4 | 10Y | 1676 | +0.069 | 0.52 · 0.10 (209 · 16545) | 0.545 · 0.019 (576 · 24) | luck can explain it |
| index_orb@v6 | 5Y | 400 | +0.143 | 0.53 · 0.10 (211 · 16547) | 0.514 · 0.012 (598 · 26) | luck can explain it |
| index_orb@v6 | 10Y | 706 | +0.138 | 0.84 · 0.35 (209 · 16545) | 0.167 · 0.002 (576 · 24) | luck can explain it |
| keltner_breakout@v10 | 5Y | 1728 | +0.056 | 0.30 · 0.04 (211 · 16547) | 0.947 · 0.333 (598 · 54) | luck can explain it |
| keltner_breakout@v10 | 10Y | 3139 | +0.045 | 0.40 · 0.06 (209 · 16545) | 0.888 · 0.194 (576 · 50) | luck can explain it |
| keltner_breakout@v12 | 5Y | 877 | +0.120 | 0.81 · 0.30 (211 · 16547) | 0.314 · 0.069 (598 · 54) | luck can explain it |
| keltner_breakout@v12 | 10Y | 1620 | +0.092 | 0.85 · 0.38 (209 · 16545) | 0.277 · 0.024 (576 · 50) | luck can explain it |
| keltner_breakout@v9 | 5Y | 1212 | +0.087 | 0.61 · 0.14 (211 · 16547) | 0.601 · 0.141 (598 · 54) | luck can explain it |
| keltner_breakout@v9 | 10Y | 2205 | +0.073 | 0.75 · 0.27 (209 · 16545) | 0.451 · 0.046 (576 · 50) | luck can explain it |
| nas100_macd_session@v3 | 5Y | 187 | +0.140 | 0.19 · 0.02 (211 · 16547) | 0.971 · 0.077 (598 · 13) | luck can explain it |
| nas100_macd_session@v3 | 10Y | 337 | +0.095 | 0.15 · 0.01 (209 · 16545) | 0.985 · 0.177 (576 · 13) | luck can explain it |
| supertrend_ema200_trend@v14 | 5Y | 438 | +0.172 | 0.85 · 0.32 (211 · 16547) | 0.219 · 0.035 (598 · 58) | luck can explain it |
| supertrend_ema200_trend@v14 | 10Y | 717 | +0.146 | 0.92 · 0.46 (209 · 16545) | 0.156 · 0.022 (576 · 54) | luck can explain it |
| supertrend_ema200_trend@v15 | 5Y | 297 | +0.246 | 0.98 · 0.64 (211 · 16547) | 0.090 · 0.010 (598 · 58) | mixed |
| supertrend_ema200_trend@v15 | 10Y | 440 | +0.219 | 1.00 · 0.81 (209 · 16545) | 0.055 · 0.008 (576 · 54) | mixed |
| tokyo_fix_gotobi@v2 | 5Y | 1071 | +0.216 | 1.00 · 1.00 (211 · 16547) | 0.078 · 0.017 (598 · 33) | mixed |
| tokyo_fix_gotobi@v2 | 10Y | 2139 | +0.047 | 0.00 · 0.00 (209 · 16545) | 0.982 · 0.261 (576 · 33) | luck can explain it |
| tokyo_fix_gotobi@v3 | 5Y | 873 | +0.252 | 1.00 · 1.00 (211 · 16547) | 0.056 · 0.014 (598 · 33) | mixed |
| tokyo_fix_gotobi@v3 | 10Y | 1755 | +0.136 | 1.00 · 0.96 (209 · 16545) | 0.223 · 0.038 (576 · 33) | mixed |
| tokyo_fix_gotobi@v4 | 5Y | 813 | +0.175 | 0.99 · 0.85 (211 · 16547) | 0.411 · 0.062 (598 · 33) | mixed |
| tokyo_fix_gotobi@v4 | 10Y | 1629 | +0.099 | 0.89 · 0.50 (209 · 16545) | 0.752 · 0.092 (576 · 33) | luck can explain it |
| w52wh_long@v1 | 5Y | 105 | +0.150 | 0.10 · 0.01 (211 · 16547) | 0.999 · 0.111 (598 · 5) | luck can explain it |
| w52wh_long@v1 | 10Y | 227 | +0.098 | 0.09 · 0.00 (209 · 16545) | 0.998 · 0.124 (576 · 5) | luck can explain it |
| xauusd_h4_donchian@v7 | 5Y | 100 | +0.358 | 0.78 · 0.34 (211 · 16547) | 0.260 · 0.033 (598 · 21) | luck can explain it |
| xauusd_h4_donchian@v7 | 10Y | 160 | +0.214 | 0.47 · 0.10 (209 · 16545) | 0.637 · 0.083 (576 · 19) | luck can explain it |

Numbers: results/data/compare.csv (one row per version × track × period). How a drift book and a day-trading book are scored together is the owner's (I-023; direction 9 part 4).
