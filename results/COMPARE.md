# Strategies against their yardsticks (2026-10-31 22:15 UTC)

PLAN.md direction 9 part 2 (src/tradelab/research/compare.py): each trading version and each candidate against what it must beat. A **long-only** version (`drift`) against holding its symbol (results/BASELINES.md); **every** version against its random entries (the timing placebo: the same filters, stop and exits, entering at any moment). Scores are swing scores (total ÷ (daily sd × √days)): at equal swing a higher score earns more, so a strategy's R and a symbol's points compare. A verdict needs ≥ 50 trades in each period; the periods end where the 6-month holdout begins.

## Every version

| version | kind | demo | against holding (long-only tracks) | random entries: real vs anytime R, p (5Y · 10Y) | against random entries | against luck |
|---|---|---|---|---|---|---|
| index_orb@v5 | trading | yes | – | +0.174 vs +0.077, p 0.018 · +0.206 vs +0.090, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v13 | trading | yes | – | +0.273 vs -0.012, p 0.001 · +0.271 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y mixed |
| xauusd_h4_donchian@v8 | drift | yes | beats holding: 1 (tracks) | +0.505 vs +0.122, p 0.001 · +0.342 vs +0.097, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | drift | yes | beats holding: 1 (tracks) | +0.192 vs +0.037, p 0.003 · +0.126 vs +0.012, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v13 | drift | yes | beats holding: 2, mixed: 4 (tracks) | +0.195 vs +0.017, p 0.001 · +0.185 vs -0.009, p 0.001 | beats random entries | 5Y luck can explain it · 10Y mixed |
| tokyo_fix_gotobi@v5 | trading | yes | – | +0.116 vs +0.116, p 1.000 · +0.059 vs +0.059, p 1.000 | not measurable: a fixed-time entry | 5Y beats luck · 10Y mixed |
| eu_close_selloff_continuation_f@v2 | trading |  | – | +0.044 vs -0.097, p 0.004 · +0.061 vs -0.172, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v4 | trading |  | – | +0.061 vs -0.076, p 0.020 · +0.143 vs -0.139, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v6 | trading |  | – | +0.099 vs -0.076, p 0.006 · +0.155 vs -0.139, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | drift |  | beats holding: 1 (tracks) | +0.284 vs +0.081, p 0.001 · +0.143 vs +0.023, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v1 | drift |  | mixed: 1 (tracks) | +0.061 vs +0.061, p 1.000 · +0.058 vs +0.058, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v2 | drift |  | mixed: 1 (tracks) | +0.086 vs +0.086, p 1.000 · +0.058 vs +0.058, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v3 | drift |  | beats holding: 1 (tracks) | +0.109 vs +0.109, p 1.000 · +0.087 vs +0.087, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v1 | drift |  | mixed: 1 (tracks) | +0.208 vs -0.135, p 0.002 · +0.061 vs -0.193, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v10 | drift |  | beats holding: 1 (tracks) | +0.362 vs -0.144, p 0.001 · +0.178 vs -0.180, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v4 | drift |  | mixed: 1 (tracks) | +0.220 vs -0.152, p 0.001 · +0.061 vs -0.206, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v7 | drift |  | mixed: 1 (tracks) | +0.318 vs -0.161, p 0.001 · +0.102 vs -0.212, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v4 | trading |  | – | +0.150 vs -0.016, p 0.001 · +0.153 vs -0.082, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v6 | trading |  | – | +0.328 vs +0.163, p 0.004 · +0.341 vs +0.167, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v7 | trading |  | – | +0.558 vs +0.288, p 0.001 · +0.485 vs +0.261, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v10 | trading |  | – | +0.092 vs -0.031, p 0.001 · +0.074 vs -0.066, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v12 | drift |  | beats holding: 1, mixed: 3, holding is better: 1 (tracks) | +0.212 vs +0.009, p 0.001 · +0.156 vs -0.025, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v9 | drift |  | beats holding: 2, mixed: 3, holding is better: 1 (tracks) | +0.150 vs -0.005, p 0.001 · +0.122 vs -0.035, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v1 | drift |  | under 50 trades | +0.281 vs +0.711, p 0.542 · +0.115 vs +0.256, p 0.465 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v2 | drift |  | under 50 trades | +0.285 vs +0.711, p 0.599 · +0.122 vs +0.256, p 0.510 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v3 | drift |  | under 50 trades | +0.321 vs +0.049, p 0.004 · +0.190 vs +0.026, p 0.011 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v4 | trading |  | – | +0.202 vs +0.032, p 0.017 · +0.085 vs +0.000, p 0.051 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v5 | drift |  | under 50 trades | +0.399 vs +0.064, p 0.004 · +0.265 vs +0.045, p 0.003 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v6 | drift |  | under 50 trades | +0.142 vs +0.010, p 0.007 · +0.087 vs +0.000, p 0.017 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v7 | drift |  | under 50 trades | +0.519 vs +0.001, p 0.001 · +0.347 vs -0.016, p 0.001 | beats random entries | not measured yet |
| supertrend_ema200_trend@v14 | trading |  | – | +0.275 vs -0.012, p 0.001 · +0.267 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v15 | trading |  | – | +0.425 vs -0.009, p 0.001 · +0.453 vs -0.038, p 0.001 | beats random entries | 5Y mixed · 10Y mixed |
| tokyo_fix_gotobi@v2 | trading |  | – | +0.140 vs +0.140, p 1.000 · +0.137 vs +0.137, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi@v3 | trading |  | – | +0.159 vs +0.159, p 1.000 · +0.077 vs +0.077, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y mixed |
| tokyo_fix_gotobi@v4 | trading |  | – | +0.127 vs +0.127, p 1.000 · +0.066 vs +0.066, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi_fade@v1 | trading |  | – | +0.168 vs -0.041, p 0.001 · +0.091 vs -0.056, p 0.001 | beats random entries | 5Y mixed · 10Y mixed |
| usdjpy_spx_selloff_rebound@v1 | drift |  | mixed: 1 (tracks) | +0.062 vs +0.048, p 0.414 · +0.072 vs -0.005, p 0.047 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v4 | drift |  | beats holding: 1 (tracks) | +0.429 vs +0.138, p 0.001 · +0.283 vs +0.113, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |

## Long-only versions against holding their symbol

Each cell: **the version's score / holding's score · worst drawdown in days of swing, the version's / holding's**; `trend` = the best long-only trend rule's score (sma200, mom12, mom12v) over the same period.

### xauusd_h4_donchian@v8

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 112 · 117 · 189 | 4.25 / 1.67 · dd -10 / -23 · trend 1.72 | 4.26 / 1.54 · dd -12 / -28 · trend 1.68 | 3.74 / 1.24 · dd -30 / -38 · trend 1.46 | beats holding |
| whole version | 112 · 117 · 189 | 4.25 · dd -10 | 4.26 · dd -12 | 3.74 · dd -30 | no single yardstick |

### ger40_h1_dual_ma_long_trend@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 477 · 950 | 3.57 / 0.70 · dd -12 / -18 · trend 0.62 | 3.03 / 0.33 · dd -21 / -27 · trend 0.30 | 3.01 / 0.26 · dd -27 / -45 · trend 0.20 | beats holding |
| whole version | 283 · 477 · 950 | 3.57 · dd -12 | 3.03 · dd -21 | 3.01 · dd -27 | no single yardstick |

### keltner_breakout@v13

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 131 · 131 · 232 | 1.66 / 0.12 · dd -16 / -36 · trend 0.67 | 1.66 / -0.65 · dd -20 / -38 · trend 0.41 | 2.44 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 43 · 44 · 92 | 2.03 / 0.12 · dd -7 / -36 · trend 0.67 | 1.96 / -0.65 · dd -8 / -38 · trend 0.41 | 2.40 · n<100; history from 2017-06-19 | under 50 trades |
| GER40 H1 | 143 · 146 · 256 | 1.29 / 0.70 · dd -17 / -18 · trend 0.62 | 1.32 / 0.33 · dd -22 / -27 · trend 0.30 | 1.96 / 0.26 · dd -25 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 56 · 57 · 91 | 0.59 / 0.70 · dd -22 / -18 · trend 0.62 | 0.58 / 0.33 · dd -28 / -27 · trend 0.30 | 1.06 / 0.26 · dd -33 / -45 · trend 0.20 | mixed |
| NAS100 H1 | 154 · 204 · 380 | 0.75 / 0.99 · dd -28 / -22 · trend 1.06 | 1.35 / 0.48 · dd -32 / -32 · trend 1.10 | 1.58 / 0.69 · dd -36 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 55 · 71 · 129 | 0.65 / 0.99 · dd -29 / -22 · trend 1.06 | 0.90 / 0.48 · dd -34 / -32 · trend 1.10 | 0.79 / 0.69 · dd -37 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 174 · 183 · 282 | 1.83 / 1.67 · dd -23 / -23 · trend 1.72 | 1.56 / 1.54 · dd -30 / -28 · trend 1.68 | 2.25 / 1.24 · dd -30 / -38 · trend 1.46 | beats holding |
| XAUUSD H4 | 76 · 79 · 113 | 1.37 / 1.67 · dd -18 / -23 · trend 1.72 | 1.10 / 1.54 · dd -23 / -28 · trend 1.68 | 1.58 / 1.24 · dd -30 / -38 · trend 1.46 | mixed |
| XTIUSD H1 | 3 · 18 · 110 | -0.69 / 0.20 · dd -27 / -25 · trend 0.42 | -1.72 / 0.30 · dd -80 / -40 · trend 0.44 | -2.15 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 2 · 4 · 36 | -1.41 / 0.20 · dd -43 / -25 · trend 0.42 | -1.81 / 0.30 · dd -71 / -40 · trend 0.44 | -2.67 · n<100; history from 2017-07-16 | under 50 trades |
| whole version | 821 · 921 · 1694 | – · dd – | – · dd – | – · dd – | no single yardstick |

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

### gold_friday_calendar_long@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 130 · 138 · 234 | 1.45 / 1.67 · dd -18 / -23 · trend 1.72 | 1.35 / 1.54 · dd -23 / -28 · trend 1.68 | 1.29 / 1.24 · dd -27 / -38 · trend 1.46 | mixed |
| whole version | 130 · 138 · 234 | 1.45 · dd -18 | 1.35 · dd -23 | 1.29 · dd -27 | no single yardstick |

### gold_friday_calendar_long@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 108 · 184 · 358 | 2.11 / 1.67 · dd -15 / -23 · trend 1.72 | 1.92 / 1.54 · dd -23 / -28 · trend 1.68 | 2.28 / 1.24 · dd -26 / -38 · trend 1.46 | beats holding |
| whole version | 108 · 184 · 358 | 2.11 · dd -15 | 1.92 · dd -23 | 2.28 · dd -26 | no single yardstick |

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

### keltner_breakout@v12

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 96 · 100 · 174 | 1.54 / 0.12 · dd -12 / -36 · trend 0.67 | 1.43 / -0.65 · dd -16 / -38 · trend 0.41 | 2.02 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 35 · 36 · 80 | 2.50 / 0.12 · dd -7 / -36 · trend 0.67 | 2.47 / -0.65 · dd -9 / -38 · trend 0.41 | 2.84 · n<100; history from 2017-06-19 | under 50 trades |
| GER40 H1 | 108 · 114 · 227 | 1.13 / 0.70 · dd -19 / -18 · trend 0.62 | 1.18 / 0.33 · dd -24 / -27 · trend 0.30 | 1.07 / 0.26 · dd -39 / -45 · trend 0.20 | beats holding |
| GER40 H4 | 46 · 48 · 85 | 0.76 / 0.70 · dd -17 / -18 · trend 0.62 | 0.85 / 0.33 · dd -22 / -27 · trend 0.30 | 1.02 / 0.26 · dd -42 / -45 · trend 0.20 | under 50 trades |
| NAS100 H1 | 132 · 178 · 358 | 0.90 / 0.99 · dd -20 / -22 · trend 1.06 | 1.06 / 0.48 · dd -23 / -32 · trend 1.10 | 1.27 / 0.69 · dd -30 / -40 · trend 1.09 | mixed |
| NAS100 H4 | 55 · 71 · 135 | 0.93 / 0.99 · dd -25 / -22 · trend 1.06 | 1.11 / 0.48 · dd -30 / -32 · trend 1.10 | 1.15 / 0.69 · dd -32 / -40 · trend 1.09 | mixed |
| XAUUSD H1 | 134 · 177 · 261 | 2.06 / 1.67 · dd -19 / -23 · trend 1.72 | 0.93 / 1.54 · dd -54 / -28 · trend 1.68 | 1.21 / 1.24 · dd -58 / -38 · trend 1.46 | mixed |
| XAUUSD H4 | 71 · 85 · 118 | 0.88 / 1.67 · dd -24 / -23 · trend 1.72 | 0.44 / 1.54 · dd -36 / -28 · trend 1.68 | 1.11 / 1.24 · dd -37 / -38 · trend 1.46 | holding is better |
| XTIUSD H1 | 25 · 50 · 131 | -0.20 / 0.20 · dd -30 / -25 · trend 0.42 | 0.77 / 0.30 · dd -27 / -40 · trend 0.44 | -0.92 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 9 · 18 · 51 | 1.36 / 0.20 · dd -3 / -25 · trend 0.42 | 0.84 / 0.30 · dd -18 / -40 · trend 0.44 | -0.19 · n<100; history from 2017-07-16 | under 50 trades |
| whole version | 692 · 858 · 1590 | – · dd – | – · dd – | – · dd – | no single yardstick |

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
| XTIUSD H4 | 11 · 20 · 58 | 1.27 / 0.20 · dd -4 / -25 · trend 0.42 | 0.76 / 0.30 · dd -18 / -40 · trend 0.44 | -0.08 · n<100; history from 2017-07-16 | under 50 trades |
| whole version | 963 · 1194 · 2174 | – · dd – | – · dd – | – · dd – | no single yardstick |

### keltner_d1_trend@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 16 · 24 · 45 | 1.24 / 0.12 · dd -7 / -36 · trend 0.67 | 1.51 / -0.65 · dd -8 / -38 · trend 0.41 | 1.99 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 17 · 28 · 49 | 0.79 / -0.41 · dd -17 / -33 · trend 0.06 | 1.17 / -0.56 · dd -19 / -47 · trend 0.14 | 0.89 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 15 · 20 · 45 | 0.30 / 0.70 · dd -17 / -18 · trend 0.62 | 0.37 / 0.33 · dd -21 / -27 · trend 0.30 | -0.82 / 0.26 · dd -82 / -45 · trend 0.20 | under 50 trades |
| NAS100 H4 | 15 · 24 · 51 | 0.65 / 0.99 · dd -13 / -22 · trend 1.06 | 0.39 / 0.48 · dd -16 / -32 · trend 1.10 | -0.96 / 0.69 · dd -90 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 13 · 21 · 47 | 0.95 / 0.90 · dd -15 / -24 · trend 0.95 | 0.49 / 0.36 · dd -19 / -29 · trend 0.54 | -0.78 / 0.36 · dd -85 / -35 · trend 0.16 | under 50 trades |
| USDJPY H4 | 19 · 30 · 44 | -1.39 / 1.01 · dd -44 / -24 · trend 0.51 | 0.45 / 1.53 · dd -20 / -26 · trend 1.12 | 0.54 / 1.25 · dd -26 / -30 · trend 1.06 | under 50 trades |
| XAGUSD H4 | 15 · 24 · 47 | 1.21 / 0.77 · dd -7 / -26 · trend 0.71 | 0.85 / 0.64 · dd -18 / -33 · trend 0.58 | 0.51 / 0.54 · dd -44 / -45 · trend 0.56 | under 50 trades |
| XAUUSD H4 | 21 · 26 · 49 | 0.56 / 1.67 · dd -13 / -23 · trend 1.72 | 1.07 / 1.54 · dd -16 / -28 · trend 1.68 | 0.90 / 1.24 · dd -28 / -38 · trend 1.46 | under 50 trades |
| whole version | 131 · 197 · 377 | 1.91 · dd -12 | 2.26 · dd -13 | 1.42 · dd -51 | no single yardstick |

### keltner_d1_trend@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 25 · 38 · 63 | 0.84 / 0.12 · dd -10 / -36 · trend 0.67 | 0.97 / -0.65 · dd -20 / -38 · trend 0.41 | 1.60 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 25 · 38 · 63 | 0.84 / -0.41 · dd -20 / -33 · trend 0.06 | 1.48 / -0.56 · dd -22 / -47 · trend 0.14 | 1.28 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 21 · 31 · 69 | 0.24 / 0.70 · dd -15 / -18 · trend 0.62 | 0.09 / 0.33 · dd -22 / -27 · trend 0.30 | -1.36 / 0.26 · dd -102 / -45 · trend 0.20 | under 50 trades |
| NAS100 H4 | 22 · 33 · 75 | 0.65 / 0.99 · dd -14 / -22 · trend 1.06 | 0.88 / 0.48 · dd -17 / -32 · trend 1.10 | -0.36 / 0.69 · dd -75 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 21 · 34 · 73 | 0.54 / 0.90 · dd -12 / -24 · trend 0.95 | 0.10 / 0.36 · dd -29 / -29 · trend 0.54 | -0.92 / 0.36 · dd -78 / -35 · trend 0.16 | under 50 trades |
| USDJPY H4 | 24 · 38 · 65 | -0.02 / 1.01 · dd -30 / -24 · trend 0.51 | 0.99 / 1.53 · dd -17 / -26 · trend 1.12 | 0.98 / 1.25 · dd -30 / -30 · trend 1.06 | under 50 trades |
| XAGUSD H4 | 18 · 29 · 61 | 1.24 / 0.77 · dd -5 / -26 · trend 0.71 | 1.16 / 0.64 · dd -10 / -33 · trend 0.58 | 0.92 / 0.54 · dd -36 / -45 · trend 0.56 | under 50 trades |
| XAUUSD H4 | 28 · 39 · 70 | 0.46 / 1.67 · dd -17 / -23 · trend 1.72 | 0.52 / 1.54 · dd -22 / -28 · trend 1.68 | 0.43 / 1.24 · dd -32 / -38 · trend 1.46 | under 50 trades |
| whole version | 184 · 280 · 539 | 1.82 · dd -11 | 2.22 · dd -12 | 1.48 · dd -53 | no single yardstick |

### keltner_d1_trend@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 15 · 16 · 33 | 1.32 / 0.12 · dd -5 / -36 · trend 0.67 | 1.26 / -0.65 · dd -8 / -38 · trend 0.41 | 1.58 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 10 · 17 · 34 | 0.62 / -0.41 · dd -15 / -33 · trend 0.06 | 0.23 / -0.56 · dd -19 / -47 · trend 0.14 | 0.66 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 15 · 16 · 34 | 0.30 / 0.70 · dd -17 / -18 · trend 0.62 | 0.22 / 0.33 · dd -26 / -27 · trend 0.30 | -0.74 / 0.26 · dd -81 / -45 · trend 0.20 | under 50 trades |
| NAS100 H4 | 14 · 20 · 43 | 0.79 / 0.99 · dd -13 / -22 · trend 1.06 | 0.53 / 0.48 · dd -16 / -32 · trend 1.10 | -0.79 / 0.69 · dd -79 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 13 · 14 · 41 | 0.95 / 0.90 · dd -15 / -24 · trend 0.95 | 0.78 / 0.36 · dd -20 / -29 · trend 0.54 | -0.55 / 0.36 · dd -79 / -35 · trend 0.16 | under 50 trades |
| USDJPY H4 | 16 · 27 · 34 | -1.06 / 1.01 · dd -35 / -24 · trend 0.51 | 0.60 / 1.53 · dd -14 / -26 · trend 1.12 | 0.55 / 1.25 · dd -20 / -30 · trend 1.06 | under 50 trades |
| XAGUSD H4 | 11 · 16 · 31 | 1.20 / 0.77 · dd -8 / -26 · trend 0.71 | 1.11 / 0.64 · dd -10 / -33 · trend 0.58 | 0.96 / 0.54 · dd -27 / -45 · trend 0.56 | under 50 trades |
| XAUUSD H4 | 21 · 26 · 38 | 0.56 / 1.67 · dd -13 / -23 · trend 1.72 | 0.79 / 1.54 · dd -16 / -28 · trend 1.68 | 1.04 / 1.24 · dd -20 / -38 · trend 1.46 | under 50 trades |
| whole version | 115 · 152 · 288 | 2.02 · dd -15 | 2.03 · dd -16 | 1.46 · dd -46 | no single yardstick |

### keltner_d1_trend@v5

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 22 · 25 · 39 | 0.97 / 0.12 · dd -7 / -36 · trend 0.67 | 1.14 / -0.65 · dd -9 / -38 · trend 0.41 | 1.42 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 14 · 14 · 30 | 0.03 / -0.41 · dd -24 / -33 · trend 0.06 | 0.03 / -0.56 · dd -30 / -47 · trend 0.14 | 0.95 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 21 · 26 · 39 | -0.30 / 0.70 · dd -23 / -18 · trend 0.62 | -0.74 / 0.33 · dd -46 / -27 · trend 0.30 | -1.17 / 0.26 · dd -85 / -45 · trend 0.20 | under 50 trades |
| NAS100 H4 | 19 · 25 · 55 | 0.12 / 0.99 · dd -28 / -22 · trend 1.06 | 0.46 / 0.48 · dd -32 / -32 · trend 1.10 | -0.53 / 0.69 · dd -60 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 17 · 17 · 48 | 0.76 / 0.90 · dd -17 / -24 · trend 0.95 | 0.76 / 0.36 · dd -22 / -29 · trend 0.54 | -0.17 / 0.36 · dd -59 / -35 · trend 0.16 | under 50 trades |
| USDJPY H4 | 9 · 20 · 23 | 0.11 / 1.01 · dd -13 / -24 · trend 0.51 | 1.28 / 1.53 · dd -10 / -26 · trend 1.12 | 1.32 / 1.25 · dd -14 / -30 · trend 1.06 | under 50 trades |
| XAGUSD H4 | 13 · 14 · 23 | 1.15 / 0.77 · dd -4 / -26 · trend 0.71 | 1.17 / 0.64 · dd -5 / -33 · trend 0.58 | 0.92 / 0.54 · dd -21 / -45 · trend 0.56 | under 50 trades |
| XAUUSD H4 | 26 · 29 · 42 | 0.60 / 1.67 · dd -13 / -23 · trend 1.72 | 0.40 / 1.54 · dd -24 / -28 · trend 1.68 | 0.53 / 1.24 · dd -46 / -38 · trend 1.46 | under 50 trades |
| whole version | 141 · 170 · 299 | 1.54 · dd -11 | 1.90 · dd -13 | 1.62 · dd -36 | no single yardstick |

### keltner_d1_trend@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 18 · 28 · 45 | 0.43 / 0.12 · dd -24 / -36 · trend 0.67 | -0.02 / -0.65 · dd -28 / -38 · trend 0.41 | 1.03 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 19 · 27 · 40 | 0.29 / -0.41 · dd -18 / -33 · trend 0.06 | 0.56 / -0.56 · dd -22 / -47 · trend 0.14 | 0.92 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 15 · 24 · 47 | 0.39 / 0.70 · dd -18 / -18 · trend 0.62 | -0.30 / 0.33 · dd -39 / -27 · trend 0.30 | -0.85 / 0.26 · dd -85 / -45 · trend 0.20 | under 50 trades |
| NAS100 H4 | 18 · 27 · 55 | 0.40 / 0.99 · dd -27 / -22 · trend 1.06 | 0.04 / 0.48 · dd -33 / -32 · trend 1.10 | -0.80 / 0.69 · dd -74 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 16 · 25 · 52 | 0.68 / 0.90 · dd -16 / -24 · trend 0.95 | -0.17 / 0.36 · dd -38 / -29 · trend 0.54 | -1.01 / 0.36 · dd -89 / -35 · trend 0.16 | under 50 trades |
| USDJPY H4 | 13 · 24 · 47 | 1.78 / 1.01 · dd -5 / -24 · trend 0.51 | 1.80 / 1.53 · dd -9 / -26 · trend 1.12 | 0.76 / 1.25 · dd -55 / -30 · trend 1.06 | under 50 trades |
| XAGUSD H4 | 13 · 21 · 41 | 1.29 / 0.77 · dd -9 / -26 · trend 0.71 | 0.91 / 0.64 · dd -25 / -33 · trend 0.58 | 0.94 / 0.54 · dd -40 / -45 · trend 0.56 | under 50 trades |
| XAUUSD H4 | 17 · 27 · 48 | 0.90 / 1.67 · dd -19 / -23 · trend 1.72 | 0.56 / 1.54 · dd -34 / -28 · trend 1.68 | 0.48 / 1.24 · dd -50 / -38 · trend 1.46 | under 50 trades |
| whole version | 129 · 203 · 375 | 1.89 · dd -17 | 1.27 · dd -32 | 1.15 · dd -46 | no single yardstick |

### keltner_d1_trend@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 30 · 43 · 70 | 1.07 / 0.12 · dd -9 / -36 · trend 0.67 | 1.40 / -0.65 · dd -12 / -38 · trend 0.41 | 2.01 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 29 · 44 · 73 | 0.98 / -0.41 · dd -14 / -33 · trend 0.06 | 1.55 / -0.56 · dd -15 / -47 · trend 0.14 | 1.30 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 22 · 33 · 72 | 0.60 / 0.70 · dd -11 / -18 · trend 0.62 | 0.46 / 0.33 · dd -21 / -27 · trend 0.30 | -0.55 / 0.26 · dd -75 / -45 · trend 0.20 | under 50 trades |
| NAS100 H4 | 24 · 38 · 82 | 0.74 / 0.99 · dd -10 / -22 · trend 1.06 | 0.71 / 0.48 · dd -17 / -32 · trend 1.10 | -0.39 / 0.69 · dd -69 / -40 · trend 1.09 | under 50 trades |
| US500 H4 | 21 · 35 · 79 | 1.02 / 0.90 · dd -10 / -24 · trend 0.95 | 0.57 / 0.36 · dd -25 / -29 · trend 0.54 | -0.79 / 0.36 · dd -87 / -35 · trend 0.16 | under 50 trades |
| USDJPY H4 | 26 · 43 · 70 | 0.03 / 1.01 · dd -20 / -24 · trend 0.51 | 1.02 / 1.53 · dd -9 / -26 · trend 1.12 | 1.15 / 1.25 · dd -22 / -30 · trend 1.06 | under 50 trades |
| XAGUSD H4 | 25 · 39 · 78 | 1.05 / 0.77 · dd -8 / -26 · trend 0.71 | 0.83 / 0.64 · dd -18 / -33 · trend 0.58 | 0.63 / 0.54 · dd -41 / -45 · trend 0.56 | under 50 trades |
| XAUUSD H4 | 30 · 44 · 78 | 0.99 / 1.67 · dd -11 / -23 · trend 1.72 | 1.01 / 1.54 · dd -13 / -28 · trend 1.68 | 1.09 / 1.24 · dd -22 / -38 · trend 1.46 | under 50 trades |
| whole version | 207 · 319 · 602 | 2.23 · dd -9 | 2.53 · dd -10 | 2.06 · dd -42 | no single yardstick |

### usdjpy_spx_selloff_rebound@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| USDJPY H1 | 179 · 311 · 593 | 1.27 / 1.01 · dd -16 / -24 · trend 0.51 | 0.87 / 1.53 · dd -36 / -26 · trend 1.12 | 1.36 / 1.25 · dd -46 / -30 · trend 1.06 | mixed |
| whole version | 179 · 311 · 593 | 1.27 · dd -16 | 0.87 · dd -36 | 1.36 · dd -46 | no single yardstick |

### xauusd_h4_breakout_ema@v4

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 129 · 134 · 212 | 3.97 / 1.67 · dd -8 / -23 · trend 1.72 | 4.00 / 1.54 · dd -11 / -28 · trend 1.68 | 3.37 / 1.24 · dd -32 / -38 · trend 1.46 | beats holding |
| whole version | 129 · 134 · 212 | 3.97 · dd -8 | 4.00 · dd -11 | 3.37 · dd -32 | no single yardstick |


## Against luck

Of everything we ever backfilled, would the best unskilled tries reach this? (research/luck.py) **DSR** = the Deflated Sharpe Ratio of the version's trades: P(its Sharpe per trade beats the best of N tries by luck), N = every family (one idea each) · every try (every version, the evolver's and the jobs' variants). **p** = the Reality Check's Romano-Wolf p (studentised, stationary bootstrap of the daily R) among every backfilled version and research-job sweep variant · among its own family's (the count in brackets: versions and sweep variants). `beats luck` = the DSR bar of commit.holdout at both N and the library p ≤ 0.05.

| version | period | trades | Sharpe/trade | DSR: families · every try (N) | p: library · family (versions) | verdict |
|---|---|---|---|---|---|---|
| index_orb@v5 | 5Y | 628 | +0.088 | 0.25 · 0.03 (238 · 16947) | 0.896 · 0.048 (706 · 33) | luck can explain it |
| index_orb@v5 | 10Y | 1116 | +0.096 | 0.67 · 0.19 (234 · 16943) | 0.343 · 0.007 (682 · 31) | luck can explain it |
| supertrend_ema200_trend@v13 | 5Y | 512 | +0.172 | 0.91 · 0.44 (238 · 16947) | 0.177 · 0.030 (706 · 62) | luck can explain it |
| supertrend_ema200_trend@v13 | 10Y | 815 | +0.148 | 0.96 · 0.62 (234 · 16943) | 0.126 · 0.012 (682 · 58) | mixed |
| xauusd_h4_donchian@v8 | 5Y | 117 | +0.421 | 0.94 · 0.69 (238 · 16947) | 0.074 · 0.013 (706 · 23) | luck can explain it |
| xauusd_h4_donchian@v8 | 10Y | 189 | +0.281 | 0.84 · 0.45 (234 · 16943) | 0.166 · 0.025 (682 · 21) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 5Y | 477 | +0.135 | 0.55 · 0.13 (238 · 16947) | 0.435 · 0.050 (706 · 29) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 10Y | 950 | +0.095 | 0.55 · 0.13 (234 · 16943) | 0.445 · 0.032 (682 · 27) | luck can explain it |
| keltner_breakout@v13 | 5Y | 937 | +0.116 | 0.80 · 0.30 (238 · 16947) | 0.364 · 0.073 (706 · 58) | luck can explain it |
| keltner_breakout@v13 | 10Y | 1721 | +0.106 | 0.97 · 0.69 (234 · 16943) | 0.140 · 0.008 (682 · 54) | mixed |
| tokyo_fix_gotobi@v5 | 5Y | 813 | +0.278 | 1.00 · 1.00 (238 · 16947) | 0.042 · 0.012 (706 · 35) | beats luck |
| tokyo_fix_gotobi@v5 | 10Y | 1629 | +0.156 | 1.00 · 0.99 (234 · 16943) | 0.155 · 0.022 (682 · 35) | mixed |
| eu_close_selloff_continuation_f@v2 | 5Y | 516 | +0.038 | 0.02 · 0.00 (238 · 16947) | 1.000 · 0.801 (706 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v2 | 10Y | 881 | +0.051 | 0.09 · 0.01 (234 · 16943) | 0.999 · 0.462 (682 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v4 | 5Y | 329 | +0.055 | 0.03 · 0.00 (238 · 16947) | 1.000 · 0.724 (706 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v4 | 10Y | 575 | +0.125 | 0.57 · 0.15 (234 · 16943) | 0.749 · 0.123 (682 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v6 | 5Y | 258 | +0.089 | 0.08 · 0.00 (238 · 16947) | 1.000 · 0.408 (706 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v6 | 10Y | 438 | +0.136 | 0.51 · 0.12 (234 · 16943) | 0.809 · 0.126 (682 · 26) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 5Y | 300 | +0.190 | 0.69 · 0.22 (238 · 16947) | 0.303 · 0.027 (706 · 29) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 10Y | 642 | +0.110 | 0.48 · 0.10 (234 · 16943) | 0.556 · 0.044 (682 · 27) | luck can explain it |
| gold_friday_calendar_long@v1 | 5Y | 254 | +0.084 | 0.06 · 0.00 (238 · 16947) | 1.000 · 0.340 (706 · 20) | luck can explain it |
| gold_friday_calendar_long@v1 | 10Y | 507 | +0.084 | 0.17 · 0.01 (234 · 16943) | 0.977 · 0.144 (682 · 20) | luck can explain it |
| gold_friday_calendar_long@v2 | 5Y | 138 | +0.115 | 0.06 · 0.00 (238 · 16947) | 1.000 · 0.338 (706 · 20) | luck can explain it |
| gold_friday_calendar_long@v2 | 10Y | 234 | +0.084 | 0.06 · 0.00 (234 · 16943) | 0.999 · 0.328 (682 · 20) | luck can explain it |
| gold_friday_calendar_long@v3 | 5Y | 184 | +0.143 | 0.18 · 0.02 (238 · 16947) | 0.976 · 0.131 (706 · 20) | luck can explain it |
| gold_friday_calendar_long@v3 | 10Y | 358 | +0.121 | 0.29 · 0.04 (234 · 16943) | 0.869 · 0.078 (682 · 20) | luck can explain it |
| golden_master@v1 | 5Y | 228 | +0.125 | 0.16 · 0.01 (238 · 16947) | 0.987 · 0.150 (706 · 22) | luck can explain it |
| golden_master@v1 | 10Y | 429 | +0.038 | 0.02 · 0.00 (234 · 16943) | 1.000 · 0.631 (682 · 22) | luck can explain it |
| golden_master@v10 | 5Y | 183 | +0.190 | 0.39 · 0.06 (238 · 16947) | 0.737 · 0.043 (706 · 22) | luck can explain it |
| golden_master@v10 | 10Y | 311 | +0.097 | 0.12 · 0.01 (234 · 16943) | 0.991 · 0.258 (682 · 22) | luck can explain it |
| golden_master@v4 | 5Y | 231 | +0.134 | 0.20 · 0.02 (238 · 16947) | 0.960 · 0.111 (706 · 22) | luck can explain it |
| golden_master@v4 | 10Y | 436 | +0.039 | 0.02 · 0.00 (234 · 16943) | 1.000 · 0.622 (682 · 22) | luck can explain it |
| golden_master@v7 | 5Y | 230 | +0.167 | 0.37 · 0.06 (238 · 16947) | 0.755 · 0.047 (706 · 22) | luck can explain it |
| golden_master@v7 | 10Y | 435 | +0.057 | 0.05 · 0.00 (234 · 16943) | 0.999 · 0.457 (682 · 22) | luck can explain it |
| index_orb@v4 | 5Y | 860 | +0.070 | 0.20 · 0.02 (238 · 16947) | 0.950 · 0.065 (706 · 33) | luck can explain it |
| index_orb@v4 | 10Y | 1676 | +0.069 | 0.50 · 0.10 (234 · 16943) | 0.566 · 0.019 (682 · 31) | luck can explain it |
| index_orb@v6 | 5Y | 400 | +0.143 | 0.52 · 0.10 (238 · 16947) | 0.540 · 0.014 (706 · 33) | luck can explain it |
| index_orb@v6 | 10Y | 706 | +0.138 | 0.83 · 0.35 (234 · 16943) | 0.184 · 0.003 (682 · 31) | luck can explain it |
| index_orb@v7 | 5Y | 261 | +0.241 | 0.90 · 0.45 (238 · 16947) | 0.154 · 0.002 (706 · 33) | luck can explain it |
| index_orb@v7 | 10Y | 464 | +0.184 | 0.91 · 0.48 (234 · 16943) | 0.133 · 0.002 (682 · 31) | luck can explain it |
| keltner_breakout@v10 | 5Y | 1728 | +0.056 | 0.29 · 0.03 (238 · 16947) | 0.958 · 0.333 (706 · 58) | luck can explain it |
| keltner_breakout@v10 | 10Y | 3139 | +0.045 | 0.38 · 0.06 (234 · 16943) | 0.903 · 0.194 (682 · 54) | luck can explain it |
| keltner_breakout@v12 | 5Y | 877 | +0.120 | 0.80 · 0.30 (238 · 16947) | 0.338 · 0.069 (706 · 58) | luck can explain it |
| keltner_breakout@v12 | 10Y | 1620 | +0.092 | 0.84 · 0.37 (234 · 16943) | 0.305 · 0.024 (682 · 54) | luck can explain it |
| keltner_breakout@v9 | 5Y | 1212 | +0.087 | 0.59 · 0.14 (238 · 16947) | 0.627 · 0.141 (706 · 58) | luck can explain it |
| keltner_breakout@v9 | 10Y | 2205 | +0.073 | 0.74 · 0.26 (234 · 16943) | 0.470 · 0.046 (682 · 54) | luck can explain it |
| keltner_d1_trend@v1 | 5Y | 197 | +0.167 | 0.27 · 0.02 (238 · 16947) | 0.860 · 0.163 (706 · 40) | luck can explain it |
| keltner_d1_trend@v1 | 10Y | 377 | +0.075 | 0.07 · 0.00 (234 · 16943) | 0.999 · 0.481 (682 · 38) | luck can explain it |
| keltner_d1_trend@v2 | 5Y | 280 | +0.142 | 0.27 · 0.02 (238 · 16947) | 0.882 · 0.172 (706 · 40) | luck can explain it |
| keltner_d1_trend@v2 | 10Y | 539 | +0.068 | 0.08 · 0.00 (234 · 16943) | 0.999 · 0.455 (682 · 38) | luck can explain it |
| keltner_d1_trend@v3 | 5Y | 152 | +0.167 | 0.16 · 0.01 (238 · 16947) | 0.951 · 0.239 (706 · 40) | luck can explain it |
| keltner_d1_trend@v3 | 10Y | 288 | +0.087 | 0.06 · 0.00 (234 · 16943) | 0.999 · 0.463 (682 · 38) | luck can explain it |
| keltner_d1_trend@v4 | 5Y | 206 | +0.109 | 0.07 · 0.00 (238 · 16947) | 0.999 · 0.389 (706 · 40) | luck can explain it |
| keltner_d1_trend@v4 | 10Y | 400 | +0.037 | 0.01 · 0.00 (234 · 16943) | 1.000 · 0.652 (682 · 38) | luck can explain it |
| keltner_d1_trend@v5 | 5Y | 170 | +0.151 | 0.12 · 0.00 (238 · 16947) | 0.981 · 0.276 (706 · 40) | luck can explain it |
| keltner_d1_trend@v5 | 10Y | 299 | +0.097 | 0.08 · 0.00 (234 · 16943) | 0.995 · 0.377 (682 · 38) | luck can explain it |
| keltner_d1_trend@v6 | 5Y | 203 | +0.094 | 0.06 · 0.00 (238 · 16947) | 1.000 · 0.515 (706 · 40) | luck can explain it |
| keltner_d1_trend@v6 | 10Y | 375 | +0.062 | 0.04 · 0.00 (234 · 16943) | 0.999 · 0.541 (682 · 38) | luck can explain it |
| supertrend_ema200_trend@v14 | 5Y | 438 | +0.172 | 0.84 · 0.31 (238 · 16947) | 0.238 · 0.035 (706 · 62) | luck can explain it |
| supertrend_ema200_trend@v14 | 10Y | 717 | +0.146 | 0.92 · 0.46 (234 · 16943) | 0.174 · 0.022 (682 · 58) | luck can explain it |
| supertrend_ema200_trend@v15 | 5Y | 297 | +0.246 | 0.97 · 0.64 (238 · 16947) | 0.098 · 0.011 (706 · 62) | mixed |
| supertrend_ema200_trend@v15 | 10Y | 440 | +0.219 | 0.99 · 0.80 (234 · 16943) | 0.062 · 0.008 (682 · 58) | mixed |
| tokyo_fix_gotobi@v2 | 5Y | 1071 | +0.216 | 1.00 · 1.00 (238 · 16947) | 0.083 · 0.017 (706 · 35) | mixed |
| tokyo_fix_gotobi@v2 | 10Y | 2139 | +0.047 | 0.00 · 0.00 (234 · 16943) | 0.985 · 0.261 (682 · 35) | luck can explain it |
| tokyo_fix_gotobi@v3 | 5Y | 873 | +0.252 | 1.00 · 1.00 (238 · 16947) | 0.060 · 0.014 (706 · 35) | mixed |
| tokyo_fix_gotobi@v3 | 10Y | 1755 | +0.136 | 1.00 · 0.96 (234 · 16943) | 0.242 · 0.038 (682 · 35) | mixed |
| tokyo_fix_gotobi@v4 | 5Y | 813 | +0.175 | 0.99 · 0.85 (238 · 16947) | 0.432 · 0.062 (706 · 35) | mixed |
| tokyo_fix_gotobi@v4 | 10Y | 1629 | +0.099 | 0.89 · 0.50 (234 · 16943) | 0.774 · 0.092 (682 · 35) | luck can explain it |
| tokyo_fix_gotobi_fade@v1 | 5Y | 1164 | +0.263 | 1.00 · 1.00 (238 · 16947) | 0.051 · 0.012 (706 · 7) | mixed |
| tokyo_fix_gotobi_fade@v1 | 10Y | 2340 | +0.162 | 1.00 · 1.00 (234 · 16943) | 0.107 · 0.012 (682 · 7) | mixed |
| usdjpy_spx_selloff_rebound@v1 | 5Y | 311 | +0.050 | 0.02 · 0.00 (238 · 16947) | 1.000 · 0.305 (706 · 5) | luck can explain it |
| usdjpy_spx_selloff_rebound@v1 | 10Y | 593 | +0.056 | 0.07 · 0.00 (234 · 16943) | 0.999 · 0.190 (682 · 5) | luck can explain it |
| xauusd_h4_breakout_ema@v4 | 5Y | 134 | +0.359 | 0.89 · 0.56 (238 · 16947) | 0.119 · 0.014 (706 · 24) | luck can explain it |
| xauusd_h4_breakout_ema@v4 | 10Y | 212 | +0.235 | 0.72 · 0.29 (234 · 16943) | 0.275 · 0.035 (682 · 22) | luck can explain it |

Numbers: results/data/compare.csv (one row per version × track × period). How a drift book and a day-trading book are scored together is the owner's (I-023; direction 9 part 4).
