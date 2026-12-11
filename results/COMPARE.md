# Strategies against their yardsticks (2026-12-01 00:04 UTC)

PLAN.md direction 9 part 2 (src/tradelab/research/compare.py): each trading version and each candidate against what it must beat. A **long-only** version (`drift`) against holding its symbol (results/BASELINES.md); **every** version against its random entries (the timing placebo: the same filters, stop and exits, entering at any moment). Scores are swing scores (total ÷ (daily sd × √days)): at equal swing a higher score earns more, so a strategy's R and a symbol's points compare. A verdict needs ≥ 50 trades in each period; the periods end where the 6-month holdout begins.

## Every version

| version | kind | demo | against holding (long-only tracks) | random entries: real vs anytime R, p (5Y · 10Y) | against random entries | against luck |
|---|---|---|---|---|---|---|
| index_orb@v5 | trading | yes | – | +0.174 vs +0.077, p 0.018 · +0.206 vs +0.090, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v13 | trading | yes | – | +0.273 vs -0.012, p 0.001 · +0.271 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_donchian@v8 | drift | yes | no yardstick | +0.505 vs +0.122, p 0.001 · +0.342 vs +0.097, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | drift | yes | no yardstick | +0.192 vs +0.037, p 0.003 · +0.126 vs +0.012, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v13 | drift | yes | not judged | +0.195 vs +0.017, p 0.001 · +0.185 vs -0.009, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| tokyo_fix_gotobi@v5 | trading | yes | – | +0.116 vs +0.116, p 1.000 · +0.059 vs +0.059, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y mixed |
| eu_close_selloff_continuation_f@v2 | trading |  | – | +0.044 vs -0.097, p 0.004 · +0.061 vs -0.172, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v4 | trading |  | – | +0.061 vs -0.076, p 0.020 · +0.143 vs -0.139, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| eu_close_selloff_continuation_f@v6 | trading |  | – | +0.099 vs -0.076, p 0.006 · +0.155 vs -0.139, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | drift |  | no yardstick | +0.284 vs +0.081, p 0.001 · +0.143 vs +0.023, p 0.002 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v1 | drift |  | no yardstick | +0.061 vs +0.061, p 1.000 · +0.058 vs +0.058, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v2 | drift |  | no yardstick | +0.086 vs +0.086, p 1.000 · +0.058 vs +0.058, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| gold_friday_calendar_long@v3 | drift |  | no yardstick | +0.109 vs +0.109, p 1.000 · +0.087 vs +0.087, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v1 | drift |  | no yardstick | +0.208 vs -0.135, p 0.002 · +0.061 vs -0.193, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v10 | drift |  | no yardstick | +0.335 vs +0.057, p 0.046 · +0.211 vs +0.028, p 0.085 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v4 | drift |  | no yardstick | +0.220 vs -0.152, p 0.001 · +0.061 vs -0.206, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| golden_master@v7 | drift |  | no yardstick | +0.318 vs -0.161, p 0.001 · +0.102 vs -0.212, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v4 | trading |  | – | +0.150 vs -0.016, p 0.001 · +0.153 vs -0.082, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v6 | trading |  | – | +0.328 vs +0.163, p 0.004 · +0.341 vs +0.167, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| index_orb@v7 | trading |  | – | +0.558 vs +0.288, p 0.001 · +0.485 vs +0.261, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v10 | trading |  | – | +0.092 vs -0.031, p 0.001 · +0.074 vs -0.066, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v12 | drift |  | not judged | +0.212 vs +0.009, p 0.001 · +0.156 vs -0.025, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_breakout@v9 | drift |  | not judged | +0.150 vs -0.005, p 0.001 · +0.122 vs -0.035, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v1 | drift |  | under 50 trades | +0.281 vs +0.711, p 0.542 · +0.115 vs +0.256, p 0.465 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v2 | drift |  | under 50 trades | +0.285 vs +0.711, p 0.599 · +0.122 vs +0.256, p 0.510 | no better than random entries: the filters' drift | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v3 | drift |  | under 50 trades | +0.321 vs +0.049, p 0.004 · +0.190 vs +0.026, p 0.011 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v4 | trading |  | – | +0.202 vs +0.032, p 0.017 · +0.085 vs +0.000, p 0.051 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v5 | drift |  | under 50 trades | +0.399 vs +0.064, p 0.004 · +0.265 vs +0.045, p 0.003 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v6 | drift |  | under 50 trades | +0.142 vs +0.010, p 0.007 · +0.087 vs +0.000, p 0.017 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v7 | drift |  | under 50 trades | +0.519 vs +0.001, p 0.001 · +0.347 vs -0.016, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| keltner_d1_trend@v8 | drift |  | under 50 trades | +0.656 vs -0.004, p 0.001 · +0.447 vs -0.021, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v14 | trading |  | – | +0.275 vs -0.012, p 0.001 · +0.267 vs -0.038, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| supertrend_ema200_trend@v15 | trading |  | – | +0.425 vs -0.009, p 0.001 · +0.453 vs -0.038, p 0.001 | beats random entries | 5Y mixed · 10Y mixed |
| tokyo_fix_gotobi@v2 | trading |  | – | +0.140 vs +0.140, p 1.000 · +0.137 vs +0.137, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi@v3 | trading |  | – | +0.159 vs +0.159, p 1.000 · +0.077 vs +0.077, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y mixed |
| tokyo_fix_gotobi@v4 | trading |  | – | +0.127 vs +0.127, p 1.000 · +0.066 vs +0.066, p 1.000 | not measurable: a fixed-time entry | 5Y mixed · 10Y luck can explain it |
| tokyo_fix_gotobi_fade@v1 | trading |  | – | +0.168 vs -0.041, p 0.001 · +0.091 vs -0.056, p 0.001 | beats random entries | 5Y mixed · 10Y mixed |
| us_index_preopen_high_opening_drive@v1 | drift |  | no yardstick | +0.174 vs +0.073, p 0.049 · +0.077 vs +0.024, p 0.049 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| usdjpy_h1_donchian_engine@v1 | drift |  | no yardstick | +0.433 vs +0.093, p 0.001 · +0.294 vs +0.022, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| usdjpy_spx_selloff_rebound@v1 | drift |  | no yardstick | +0.062 vs +0.048, p 0.414 · +0.072 vs -0.005, p 0.047 | mixed | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_friday_drift_long@v1 | drift |  | no yardstick | +0.213 vs +0.213, p 1.000 · +0.119 vs +0.119, p 1.000 | not measurable: a fixed-time entry | 5Y luck can explain it · 10Y luck can explain it |
| xauusd_h4_breakout_ema@v4 | drift |  | no yardstick | +0.429 vs +0.138, p 0.001 · +0.283 vs +0.113, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| xrp_d1_bb_breakout_wide@v1 | drift |  | under 50 trades | +0.254 vs -0.017, p 0.001 · +0.245 vs -0.023, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |
| xrp_d1_bb_breakout_wide@v2 | drift |  | under 50 trades | +0.789 vs -0.074, p 0.001 · +0.679 vs -0.089, p 0.001 | beats random entries | 5Y luck can explain it · 10Y luck can explain it |

## Long-only versions against holding their symbol

Each cell: **the version's score / holding's score · worst drawdown in days of swing, the version's / holding's**; `trend` = the best long-only trend rule's score (sma200, mom12, mom12v) over the same period.

### xauusd_h4_donchian@v8

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 112 · 117 · 189 | 4.25 · baseline from 2023-06-01: not this period | 4.26 · baseline from 2021-06-01: not this period | 3.74 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 112 · 117 · 189 | 4.25 · dd -10 | 4.26 · dd -12 | 3.74 · dd -30 | no single yardstick |

### ger40_h1_dual_ma_long_trend@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 477 · 950 | 3.57 · baseline from 2023-06-01: not this period | 3.03 · baseline from 2021-06-01: not this period | 3.01 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 283 · 477 · 950 | 3.57 · dd -12 | 3.03 · dd -21 | 3.01 · dd -27 | no single yardstick |

### keltner_breakout@v13

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 131 · 131 · 232 | 1.66 · baseline from 2023-06-01: not this period | 1.66 · baseline from 2021-06-01: not this period | 2.44 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 43 · 44 · 92 | 2.03 · n<100; baseline from 2023-06-01: not this period | 1.96 · n<100; baseline from 2021-06-01: not this period | 2.40 · n<100; history from 2017-06-19 | under 50 trades |
| GER40 H1 | 143 · 146 · 256 | 1.29 · baseline from 2023-06-01: not this period | 1.32 · baseline from 2021-06-01: not this period | 1.96 · baseline from 2016-06-01: not this period | no yardstick |
| GER40 H4 | 56 · 57 · 91 | 0.59 · n<100; baseline from 2023-06-01: not this period | 0.58 · n<100; baseline from 2021-06-01: not this period | 1.06 · n<100; baseline from 2016-06-01: not this period | no yardstick |
| NAS100 H1 | 154 · 204 · 380 | 0.75 · baseline from 2023-06-01: not this period | 1.35 · baseline from 2021-06-01: not this period | 1.58 · baseline from 2016-06-01: not this period | no yardstick |
| NAS100 H4 | 55 · 71 · 129 | 0.65 · n<100; baseline from 2023-06-01: not this period | 0.90 · n<100; baseline from 2021-06-01: not this period | 0.79 · baseline from 2016-06-01: not this period | no yardstick |
| XAUUSD H1 | 174 · 183 · 282 | 1.83 · baseline from 2023-06-01: not this period | 1.56 · baseline from 2021-06-01: not this period | 2.25 · baseline from 2016-06-01: not this period | no yardstick |
| XAUUSD H4 | 76 · 79 · 113 | 1.37 · n<100; baseline from 2023-06-01: not this period | 1.10 · n<100; baseline from 2021-06-01: not this period | 1.58 · baseline from 2016-06-01: not this period | no yardstick |
| XTIUSD H1 | 3 · 18 · 110 | -0.69 · n<100; baseline from 2023-06-01: not this period | -1.72 · n<100; baseline from 2021-06-01: not this period | -2.15 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 2 · 4 · 36 | -1.41 · n<100; baseline from 2023-06-01: not this period | -1.81 · n<100; baseline from 2021-06-01: not this period | -2.67 · n<100; history from 2017-07-16 | under 50 trades |
| whole version | 821 · 921 · 1694 | – · dd – | – · dd – | – · dd – | no single yardstick |

### ger40_h1_dual_ma_long_trend@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| GER40 H1 | 283 · 300 · 642 | 3.57 · baseline from 2023-06-01: not this period | 3.35 · baseline from 2021-06-01: not this period | 2.84 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 283 · 300 · 642 | 3.57 · dd -12 | 3.35 · dd -15 | 2.84 · dd -25 | no single yardstick |

### gold_friday_calendar_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 151 · 254 · 507 | 1.42 · baseline from 2023-06-01: not this period | 1.34 · baseline from 2021-06-01: not this period | 1.88 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 151 · 254 · 507 | 1.42 · dd -18 | 1.34 · dd -26 | 1.88 · dd -28 | no single yardstick |

### gold_friday_calendar_long@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 130 · 138 · 234 | 1.45 · baseline from 2023-06-01: not this period | 1.35 · baseline from 2021-06-01: not this period | 1.29 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 130 · 138 · 234 | 1.45 · dd -18 | 1.35 · dd -23 | 1.29 · dd -27 | no single yardstick |

### gold_friday_calendar_long@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 108 · 184 · 358 | 2.11 · baseline from 2023-06-01: not this period | 1.92 · baseline from 2021-06-01: not this period | 2.28 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 108 · 184 · 358 | 2.11 · dd -15 | 1.92 · dd -23 | 2.28 · dd -26 | no single yardstick |

### golden_master@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 141 · 228 · 429 | 2.10 · baseline from 2023-06-01: not this period | 1.86 · baseline from 2021-06-01: not this period | 0.78 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 141 · 228 · 429 | 2.10 · dd -16 | 1.86 · dd -17 | 0.78 · dd -72 | no single yardstick |

### golden_master@v10

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 141 · 183 · 311 | 2.54 · baseline from 2023-06-01: not this period | 2.50 · baseline from 2021-06-01: not this period | 1.68 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 141 · 183 · 311 | 2.54 · dd -10 | 2.50 · dd -12 | 1.68 · dd -61 | no single yardstick |

### golden_master@v4

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 231 · 436 | 2.42 · baseline from 2023-06-01: not this period | 2.01 · baseline from 2021-06-01: not this period | 0.80 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 142 · 231 · 436 | 2.42 · dd -14 | 2.01 · dd -17 | 0.80 · dd -74 | no single yardstick |

### golden_master@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 142 · 230 · 435 | 2.67 · baseline from 2023-06-01: not this period | 2.47 · baseline from 2021-06-01: not this period | 1.17 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 142 · 230 · 435 | 2.67 · dd -10 | 2.47 · dd -16 | 1.17 · dd -76 | no single yardstick |

### keltner_breakout@v12

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 96 · 100 · 174 | 1.54 · n<100; baseline from 2023-06-01: not this period | 1.43 · baseline from 2021-06-01: not this period | 2.02 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 35 · 36 · 80 | 2.50 · n<100; baseline from 2023-06-01: not this period | 2.47 · n<100; baseline from 2021-06-01: not this period | 2.84 · n<100; history from 2017-06-19 | under 50 trades |
| GER40 H1 | 108 · 114 · 227 | 1.13 · baseline from 2023-06-01: not this period | 1.18 · baseline from 2021-06-01: not this period | 1.07 · baseline from 2016-06-01: not this period | no yardstick |
| GER40 H4 | 46 · 48 · 85 | 0.76 · n<100; baseline from 2023-06-01: not this period | 0.85 · n<100; baseline from 2021-06-01: not this period | 1.02 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H1 | 132 · 178 · 358 | 0.90 · baseline from 2023-06-01: not this period | 1.06 · baseline from 2021-06-01: not this period | 1.27 · baseline from 2016-06-01: not this period | no yardstick |
| NAS100 H4 | 55 · 71 · 135 | 0.93 · n<100; baseline from 2023-06-01: not this period | 1.11 · n<100; baseline from 2021-06-01: not this period | 1.15 · baseline from 2016-06-01: not this period | no yardstick |
| XAUUSD H1 | 134 · 177 · 261 | 2.06 · baseline from 2023-06-01: not this period | 0.93 · baseline from 2021-06-01: not this period | 1.21 · baseline from 2016-06-01: not this period | no yardstick |
| XAUUSD H4 | 71 · 85 · 118 | 0.88 · n<100; baseline from 2023-06-01: not this period | 0.44 · n<100; baseline from 2021-06-01: not this period | 1.11 · baseline from 2016-06-01: not this period | no yardstick |
| XTIUSD H1 | 25 · 50 · 131 | -0.20 · n<100; baseline from 2023-06-01: not this period | 0.77 · n<100; baseline from 2021-06-01: not this period | -0.92 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 9 · 18 · 51 | 1.36 · n<100; baseline from 2023-06-01: not this period | 0.84 · n<100; baseline from 2021-06-01: not this period | -0.19 · n<100; history from 2017-07-16 | under 50 trades |
| whole version | 692 · 858 · 1590 | – · dd – | – · dd – | – · dd – | no single yardstick |

### keltner_breakout@v9

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H1 | 164 · 172 · 287 | 1.29 · baseline from 2023-06-01: not this period | 1.14 · baseline from 2021-06-01: not this period | 1.71 · history from 2017-06-19 | no yardstick |
| BTCUSD H4 | 49 · 50 · 104 | 1.97 · n<100; baseline from 2023-06-01: not this period | 1.94 · n<100; baseline from 2021-06-01: not this period | 2.36 · history from 2017-06-19 | under 50 trades |
| GER40 H1 | 155 · 162 · 320 | 1.45 · baseline from 2023-06-01: not this period | 1.54 · baseline from 2021-06-01: not this period | 1.73 · baseline from 2016-06-01: not this period | no yardstick |
| GER40 H4 | 57 · 59 · 107 | 0.95 · n<100; baseline from 2023-06-01: not this period | 1.04 · n<100; baseline from 2021-06-01: not this period | 1.16 · baseline from 2016-06-01: not this period | no yardstick |
| NAS100 H1 | 178 · 241 · 469 | 0.95 · baseline from 2023-06-01: not this period | 1.66 · baseline from 2021-06-01: not this period | 1.25 · baseline from 2016-06-01: not this period | no yardstick |
| NAS100 H4 | 64 · 84 · 154 | 0.57 · n<100; baseline from 2023-06-01: not this period | 0.86 · n<100; baseline from 2021-06-01: not this period | 0.60 · baseline from 2016-06-01: not this period | no yardstick |
| XAUUSD H1 | 193 · 245 · 382 | 1.42 · baseline from 2023-06-01: not this period | 0.28 · baseline from 2021-06-01: not this period | 1.08 · baseline from 2016-06-01: not this period | no yardstick |
| XAUUSD H4 | 79 · 93 · 137 | 1.09 · n<100; baseline from 2023-06-01: not this period | 0.69 · n<100; baseline from 2021-06-01: not this period | 1.41 · baseline from 2016-06-01: not this period | no yardstick |
| XTIUSD H1 | 31 · 86 · 187 | 0.10 · n<100; baseline from 2023-06-01: not this period | -0.98 · n<100; baseline from 2021-06-01: not this period | -1.57 · history from 2017-07-16 | under 50 trades |
| XTIUSD H4 | 11 · 20 · 58 | 1.27 · n<100; baseline from 2023-06-01: not this period | 0.76 · n<100; baseline from 2021-06-01: not this period | -0.08 · n<100; history from 2017-07-16 | under 50 trades |
| whole version | 963 · 1194 · 2174 | – · dd – | – · dd – | – · dd – | no single yardstick |

### keltner_d1_trend@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 16 · 24 · 45 | 1.24 · n<100; baseline from 2023-06-01: not this period | 1.51 · n<100; baseline from 2021-06-01: not this period | 1.99 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 17 · 28 · 49 | 0.79 · n<100; baseline from 2023-06-01: not this period | 1.17 · n<100; baseline from 2021-06-01: not this period | 0.89 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 15 · 20 · 45 | 0.30 · n<100; baseline from 2023-06-01: not this period | 0.37 · n<100; baseline from 2021-06-01: not this period | -0.82 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H4 | 15 · 24 · 51 | 0.65 · n<100; baseline from 2023-06-01: not this period | 0.39 · n<100; baseline from 2021-06-01: not this period | -0.96 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| US500 H4 | 13 · 21 · 47 | 0.95 · n<100; baseline from 2023-06-01: not this period | 0.49 · n<100; baseline from 2021-06-01: not this period | -0.78 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| USDJPY H4 | 19 · 30 · 44 | -1.39 · n<100; baseline from 2023-06-01: not this period | 0.45 · n<100; baseline from 2021-06-01: not this period | 0.54 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAGUSD H4 | 15 · 24 · 47 | 1.21 · n<100; baseline from 2023-06-01: not this period | 0.85 · n<100; baseline from 2021-06-01: not this period | 0.51 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAUUSD H4 | 21 · 26 · 49 | 0.56 · n<100; baseline from 2023-06-01: not this period | 1.07 · n<100; baseline from 2021-06-01: not this period | 0.90 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 131 · 197 · 377 | 1.91 · dd -12 | 2.26 · dd -13 | 1.42 · dd -51 | no single yardstick |

### keltner_d1_trend@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 25 · 38 · 63 | 0.84 · n<100; baseline from 2023-06-01: not this period | 0.97 · n<100; baseline from 2021-06-01: not this period | 1.60 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 25 · 38 · 63 | 0.84 · n<100; baseline from 2023-06-01: not this period | 1.48 · n<100; baseline from 2021-06-01: not this period | 1.28 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 21 · 31 · 69 | 0.24 · n<100; baseline from 2023-06-01: not this period | 0.09 · n<100; baseline from 2021-06-01: not this period | -1.36 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H4 | 22 · 33 · 75 | 0.65 · n<100; baseline from 2023-06-01: not this period | 0.88 · n<100; baseline from 2021-06-01: not this period | -0.36 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| US500 H4 | 21 · 34 · 73 | 0.54 · n<100; baseline from 2023-06-01: not this period | 0.10 · n<100; baseline from 2021-06-01: not this period | -0.92 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| USDJPY H4 | 24 · 38 · 65 | -0.02 · n<100; baseline from 2023-06-01: not this period | 0.99 · n<100; baseline from 2021-06-01: not this period | 0.98 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAGUSD H4 | 18 · 29 · 61 | 1.24 · n<100; baseline from 2023-06-01: not this period | 1.16 · n<100; baseline from 2021-06-01: not this period | 0.92 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAUUSD H4 | 28 · 39 · 70 | 0.46 · n<100; baseline from 2023-06-01: not this period | 0.52 · n<100; baseline from 2021-06-01: not this period | 0.43 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 184 · 280 · 539 | 1.82 · dd -11 | 2.22 · dd -12 | 1.48 · dd -53 | no single yardstick |

### keltner_d1_trend@v3

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 15 · 16 · 33 | 1.32 · n<100; baseline from 2023-06-01: not this period | 1.26 · n<100; baseline from 2021-06-01: not this period | 1.58 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 10 · 17 · 34 | 0.62 · n<100; baseline from 2023-06-01: not this period | 0.23 · n<100; baseline from 2021-06-01: not this period | 0.66 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 15 · 16 · 34 | 0.30 · n<100; baseline from 2023-06-01: not this period | 0.22 · n<100; baseline from 2021-06-01: not this period | -0.74 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H4 | 14 · 20 · 43 | 0.79 · n<100; baseline from 2023-06-01: not this period | 0.53 · n<100; baseline from 2021-06-01: not this period | -0.79 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| US500 H4 | 13 · 14 · 41 | 0.95 · n<100; baseline from 2023-06-01: not this period | 0.78 · n<100; baseline from 2021-06-01: not this period | -0.55 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| USDJPY H4 | 16 · 27 · 34 | -1.06 · n<100; baseline from 2023-06-01: not this period | 0.60 · n<100; baseline from 2021-06-01: not this period | 0.55 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAGUSD H4 | 11 · 16 · 31 | 1.20 · n<100; baseline from 2023-06-01: not this period | 1.11 · n<100; baseline from 2021-06-01: not this period | 0.96 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAUUSD H4 | 21 · 26 · 38 | 0.56 · n<100; baseline from 2023-06-01: not this period | 0.79 · n<100; baseline from 2021-06-01: not this period | 1.04 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 115 · 152 · 288 | 2.02 · dd -15 | 2.03 · dd -16 | 1.46 · dd -46 | no single yardstick |

### keltner_d1_trend@v5

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 22 · 25 · 39 | 0.97 · n<100; baseline from 2023-06-01: not this period | 1.14 · n<100; baseline from 2021-06-01: not this period | 1.42 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 14 · 14 · 30 | 0.03 · n<100; baseline from 2023-06-01: not this period | 0.03 · n<100; baseline from 2021-06-01: not this period | 0.95 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 21 · 26 · 39 | -0.30 · n<100; baseline from 2023-06-01: not this period | -0.74 · n<100; baseline from 2021-06-01: not this period | -1.17 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H4 | 19 · 25 · 55 | 0.12 · n<100; baseline from 2023-06-01: not this period | 0.46 · n<100; baseline from 2021-06-01: not this period | -0.53 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| US500 H4 | 17 · 17 · 48 | 0.76 · n<100; baseline from 2023-06-01: not this period | 0.76 · n<100; baseline from 2021-06-01: not this period | -0.17 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| USDJPY H4 | 9 · 20 · 23 | 0.11 · n<100; baseline from 2023-06-01: not this period | 1.28 · n<100; baseline from 2021-06-01: not this period | 1.32 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAGUSD H4 | 13 · 14 · 23 | 1.15 · n<100; baseline from 2023-06-01: not this period | 1.17 · n<100; baseline from 2021-06-01: not this period | 0.92 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAUUSD H4 | 26 · 29 · 42 | 0.60 · n<100; baseline from 2023-06-01: not this period | 0.40 · n<100; baseline from 2021-06-01: not this period | 0.53 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 141 · 170 · 299 | 1.54 · dd -11 | 1.90 · dd -13 | 1.62 · dd -36 | no single yardstick |

### keltner_d1_trend@v6

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 18 · 28 · 45 | 0.43 · n<100; baseline from 2023-06-01: not this period | -0.02 · n<100; baseline from 2021-06-01: not this period | 1.03 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 19 · 27 · 40 | 0.29 · n<100; baseline from 2023-06-01: not this period | 0.56 · n<100; baseline from 2021-06-01: not this period | 0.92 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 15 · 24 · 47 | 0.39 · n<100; baseline from 2023-06-01: not this period | -0.30 · n<100; baseline from 2021-06-01: not this period | -0.85 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H4 | 18 · 27 · 55 | 0.40 · n<100; baseline from 2023-06-01: not this period | 0.04 · n<100; baseline from 2021-06-01: not this period | -0.80 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| US500 H4 | 16 · 25 · 52 | 0.68 · n<100; baseline from 2023-06-01: not this period | -0.17 · n<100; baseline from 2021-06-01: not this period | -1.01 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| USDJPY H4 | 13 · 24 · 47 | 1.78 · n<100; baseline from 2023-06-01: not this period | 1.80 · n<100; baseline from 2021-06-01: not this period | 0.76 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAGUSD H4 | 13 · 21 · 41 | 1.29 · n<100; baseline from 2023-06-01: not this period | 0.91 · n<100; baseline from 2021-06-01: not this period | 0.94 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAUUSD H4 | 17 · 27 · 48 | 0.90 · n<100; baseline from 2023-06-01: not this period | 0.56 · n<100; baseline from 2021-06-01: not this period | 0.48 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 129 · 203 · 375 | 1.89 · dd -17 | 1.27 · dd -32 | 1.15 · dd -46 | no single yardstick |

### keltner_d1_trend@v7

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 30 · 43 · 70 | 1.07 · n<100; baseline from 2023-06-01: not this period | 1.40 · n<100; baseline from 2021-06-01: not this period | 2.01 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 29 · 44 · 73 | 0.98 · n<100; baseline from 2023-06-01: not this period | 1.55 · n<100; baseline from 2021-06-01: not this period | 1.30 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 22 · 33 · 72 | 0.60 · n<100; baseline from 2023-06-01: not this period | 0.46 · n<100; baseline from 2021-06-01: not this period | -0.55 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H4 | 24 · 38 · 82 | 0.74 · n<100; baseline from 2023-06-01: not this period | 0.71 · n<100; baseline from 2021-06-01: not this period | -0.39 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| US500 H4 | 21 · 35 · 79 | 1.02 · n<100; baseline from 2023-06-01: not this period | 0.57 · n<100; baseline from 2021-06-01: not this period | -0.79 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| USDJPY H4 | 26 · 43 · 70 | 0.03 · n<100; baseline from 2023-06-01: not this period | 1.02 · n<100; baseline from 2021-06-01: not this period | 1.15 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAGUSD H4 | 25 · 39 · 78 | 1.05 · n<100; baseline from 2023-06-01: not this period | 0.83 · n<100; baseline from 2021-06-01: not this period | 0.63 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAUUSD H4 | 30 · 44 · 78 | 0.99 · n<100; baseline from 2023-06-01: not this period | 1.01 · n<100; baseline from 2021-06-01: not this period | 1.09 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 207 · 319 · 602 | 2.23 · dd -9 | 2.53 · dd -10 | 2.06 · dd -42 | no single yardstick |

### keltner_d1_trend@v8

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 30 · 45 · 74 | 1.29 · n<100; baseline from 2023-06-01: not this period | 1.61 · n<100; baseline from 2021-06-01: not this period | 2.18 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 31 · 48 · 82 | 1.00 · n<100; baseline from 2023-06-01: not this period | 1.21 · n<100; baseline from 2021-06-01: not this period | 1.21 · n<100; history from 2017-09-25 | under 50 trades |
| GER40 H4 | 25 · 37 · 80 | 0.46 · n<100; baseline from 2023-06-01: not this period | 0.37 · n<100; baseline from 2021-06-01: not this period | -0.59 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| NAS100 H4 | 25 · 40 · 90 | 1.25 · n<100; baseline from 2023-06-01: not this period | 1.10 · n<100; baseline from 2021-06-01: not this period | -0.20 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| US500 H4 | 21 · 35 · 82 | 1.50 · n<100; baseline from 2023-06-01: not this period | 1.00 · n<100; baseline from 2021-06-01: not this period | -0.22 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| USDJPY H4 | 28 · 45 · 77 | 0.12 · n<100; baseline from 2023-06-01: not this period | 1.11 · n<100; baseline from 2021-06-01: not this period | 1.09 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAGUSD H4 | 27 · 44 · 85 | 1.06 · n<100; baseline from 2023-06-01: not this period | 0.77 · n<100; baseline from 2021-06-01: not this period | 0.60 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| XAUUSD H4 | 30 · 44 · 81 | 1.13 · n<100; baseline from 2023-06-01: not this period | 1.27 · n<100; baseline from 2021-06-01: not this period | 1.33 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 217 · 338 · 651 | 2.59 · dd -8 | 2.75 · dd -9 | 2.29 · dd -39 | no single yardstick |

### us_index_preopen_high_opening_drive@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| NAS100 M15 | 281 · 473 · 1032 | 2.21 · baseline from 2023-06-01: not this period | 2.29 · baseline from 2021-06-01: not this period | 1.85 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 281 · 473 · 1032 | 2.21 · dd -12 | 2.29 · dd -12 | 1.85 · dd -39 | no single yardstick |

### usdjpy_h1_donchian_engine@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| USDJPY H1 | 197 · 332 · 638 | 2.15 · baseline from 2023-06-01: not this period | 3.64 · baseline from 2021-06-01: not this period | 3.49 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 197 · 332 · 638 | 2.15 · dd -16 | 3.64 · dd -15 | 3.49 · dd -24 | no single yardstick |

### usdjpy_spx_selloff_rebound@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| USDJPY H1 | 179 · 311 · 593 | 1.27 · baseline from 2023-06-01: not this period | 0.87 · baseline from 2021-06-01: not this period | 1.36 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 179 · 311 · 593 | 1.27 · dd -16 | 0.87 · dd -36 | 1.36 · dd -46 | no single yardstick |

### xauusd_friday_drift_long@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H1 | 152 · 253 · 507 | 1.14 · baseline from 2023-06-01: not this period | 1.35 · baseline from 2021-06-01: not this period | 1.12 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 152 · 253 · 507 | 1.14 · dd -18 | 1.35 · dd -28 | 1.12 · dd -46 | no single yardstick |

### xauusd_h4_breakout_ema@v4

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| XAUUSD H4 | 129 · 134 · 212 | 3.97 · baseline from 2023-06-01: not this period | 4.00 · baseline from 2021-06-01: not this period | 3.37 · baseline from 2016-06-01: not this period | no yardstick |
| whole version | 129 · 134 · 212 | 3.97 · dd -8 | 4.00 · dd -11 | 3.37 · dd -32 | no single yardstick |

### xrp_d1_bb_breakout_wide@v1

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 29 · 41 · 68 | 0.37 · n<100; baseline from 2023-06-01: not this period | 0.78 · n<100; baseline from 2021-06-01: not this period | 1.32 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 28 · 40 · 70 | 0.29 · n<100; baseline from 2023-06-01: not this period | 0.44 · n<100; baseline from 2021-06-01: not this period | 0.29 · n<100; history from 2017-09-25 | under 50 trades |
| SOLUSD H4 | 22 · 27 · 27 | 1.49 · n<100; baseline from 2023-06-01: not this period | 1.07 · n<100; history from 2022-03-14 | 1.07 · n<100; history from 2022-03-14 | under 50 trades |
| XMRUSD H4 | 10 · 10 · 10 | 0.10 · n<100; history from 2024-12-09 | 0.10 · n<100; history from 2024-12-09 | 0.10 · n<100; history from 2024-12-09 | under 50 trades |
| XRPUSD H4 | 22 · 36 · 60 | 0.99 · n<100; baseline from 2023-06-01: not this period | 1.20 · n<100; baseline from 2021-06-01: not this period | 1.51 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 111 · 154 · 235 | 1.39 · dd -8 | 1.62 · dd -13 | 1.97 · dd -28 | no single yardstick |

### xrp_d1_bb_breakout_wide@v2

| track | trades 3Y · 5Y · 10Y | 3Y | 5Y | 10Y | verdict |
|---|---|---|---|---|---|
| BTCUSD H4 | 29 · 41 · 70 | 1.17 · n<100; baseline from 2023-06-01: not this period | 1.45 · n<100; baseline from 2021-06-01: not this period | 1.67 · n<100; history from 2017-06-19 | under 50 trades |
| ETHUSD H4 | 28 · 40 · 72 | 0.75 · n<100; baseline from 2023-06-01: not this period | 0.79 · n<100; baseline from 2021-06-01: not this period | 0.87 · n<100; history from 2017-09-25 | under 50 trades |
| SOLUSD H4 | 22 · 28 · 28 | 1.11 · n<100; baseline from 2023-06-01: not this period | 0.72 · n<100; history from 2022-03-14 | 0.72 · n<100; history from 2022-03-14 | under 50 trades |
| XMRUSD H4 | 11 · 11 · 11 | 0.18 · n<100; history from 2024-12-09 | 0.18 · n<100; history from 2024-12-09 | 0.18 · n<100; history from 2024-12-09 | under 50 trades |
| XRPUSD H4 | 25 · 40 · 68 | 0.90 · n<100; baseline from 2023-06-01: not this period | 0.90 · n<100; baseline from 2021-06-01: not this period | 1.11 · n<100; baseline from 2016-06-01: not this period | under 50 trades |
| whole version | 115 · 160 · 249 | 1.44 · dd -5 | 1.51 · dd -14 | 1.83 · dd -23 | no single yardstick |


## Against luck

Of everything we ever backfilled, would the best unskilled tries reach this? (research/luck.py) **DSR** = the Deflated Sharpe Ratio of the version's trades: P(its Sharpe per trade beats the best of N tries by luck), N = every family (one idea each) · every try (every version, the evolver's and the jobs' variants). **p** = the Reality Check's Romano-Wolf p (studentised, stationary bootstrap of the daily R) among every backfilled version and research-job sweep variant · among its own family's (the count in brackets: versions and sweep variants). `beats luck` = the DSR bar of commit.holdout at both N and the library p ≤ 0.05.

| version | period | trades | Sharpe/trade | DSR: families · every try (N) | p: library · family (versions) | verdict |
|---|---|---|---|---|---|---|
| index_orb@v5 | 5Y | 628 | +0.088 | 0.19 · 0.02 (424 · 20665) | 0.938 · 0.048 (933 · 33) | luck can explain it |
| index_orb@v5 | 10Y | 1116 | +0.096 | 0.59 · 0.18 (416 · 20657) | 0.403 · 0.007 (905 · 31) | luck can explain it |
| supertrend_ema200_trend@v13 | 5Y | 512 | +0.172 | 0.87 · 0.42 (424 · 20665) | 0.190 · 0.030 (933 · 62) | luck can explain it |
| supertrend_ema200_trend@v13 | 10Y | 815 | +0.148 | 0.94 · 0.59 (416 · 20657) | 0.117 · 0.012 (905 · 58) | luck can explain it |
| xauusd_h4_donchian@v8 | 5Y | 117 | +0.421 | 0.92 · 0.67 (424 · 20665) | 0.086 · 0.013 (933 · 23) | luck can explain it |
| xauusd_h4_donchian@v8 | 10Y | 189 | +0.281 | 0.79 · 0.43 (416 · 20657) | 0.167 · 0.025 (905 · 21) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 5Y | 477 | +0.135 | 0.47 · 0.12 (424 · 20665) | 0.519 · 0.050 (933 · 29) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v6 | 10Y | 950 | +0.095 | 0.47 · 0.12 (416 · 20657) | 0.498 · 0.032 (905 · 27) | luck can explain it |
| keltner_breakout@v13 | 5Y | 937 | +0.116 | 0.74 · 0.28 (424 · 20665) | 0.399 · 0.073 (933 · 58) | luck can explain it |
| keltner_breakout@v13 | 10Y | 1721 | +0.106 | 0.95 · 0.67 (416 · 20657) | 0.133 · 0.008 (905 · 54) | luck can explain it |
| tokyo_fix_gotobi@v5 | 5Y | 813 | +0.278 | 1.00 · 1.00 (424 · 20665) | 0.052 · 0.012 (933 · 35) | mixed |
| tokyo_fix_gotobi@v5 | 10Y | 1629 | +0.156 | 1.00 · 0.99 (416 · 20657) | 0.152 · 0.022 (905 · 35) | mixed |
| eu_close_selloff_continuation_f@v2 | 5Y | 516 | +0.038 | 0.01 · 0.00 (424 · 20665) | 1.000 · 0.801 (933 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v2 | 10Y | 881 | +0.051 | 0.06 · 0.01 (416 · 20657) | 1.000 · 0.462 (905 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v4 | 5Y | 329 | +0.055 | 0.02 · 0.00 (424 · 20665) | 1.000 · 0.724 (933 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v4 | 10Y | 575 | +0.125 | 0.50 · 0.14 (416 · 20657) | 0.808 · 0.123 (905 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v6 | 5Y | 258 | +0.089 | 0.05 · 0.00 (424 · 20665) | 1.000 · 0.408 (933 · 26) | luck can explain it |
| eu_close_selloff_continuation_f@v6 | 10Y | 438 | +0.136 | 0.43 · 0.11 (416 · 20657) | 0.849 · 0.126 (905 · 26) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 5Y | 300 | +0.190 | 0.62 · 0.20 (424 · 20665) | 0.327 · 0.027 (933 · 29) | luck can explain it |
| ger40_h1_dual_ma_long_trend@v7 | 10Y | 642 | +0.110 | 0.41 · 0.09 (416 · 20657) | 0.605 · 0.044 (905 · 27) | luck can explain it |
| gold_friday_calendar_long@v1 | 5Y | 254 | +0.084 | 0.04 · 0.00 (424 · 20665) | 1.000 · 0.340 (933 · 20) | luck can explain it |
| gold_friday_calendar_long@v1 | 10Y | 507 | +0.084 | 0.13 · 0.01 (416 · 20657) | 0.988 · 0.144 (905 · 20) | luck can explain it |
| gold_friday_calendar_long@v2 | 5Y | 138 | +0.115 | 0.04 · 0.00 (424 · 20665) | 1.000 · 0.338 (933 · 20) | luck can explain it |
| gold_friday_calendar_long@v2 | 10Y | 234 | +0.084 | 0.04 · 0.00 (416 · 20657) | 1.000 · 0.328 (905 · 20) | luck can explain it |
| gold_friday_calendar_long@v3 | 5Y | 184 | +0.143 | 0.13 · 0.01 (424 · 20665) | 0.992 · 0.131 (933 · 20) | luck can explain it |
| gold_friday_calendar_long@v3 | 10Y | 358 | +0.121 | 0.23 · 0.04 (416 · 20657) | 0.895 · 0.078 (905 · 20) | luck can explain it |
| golden_master@v1 | 5Y | 228 | +0.125 | 0.12 · 0.01 (424 · 20665) | 0.996 · 0.150 (933 · 22) | luck can explain it |
| golden_master@v1 | 10Y | 429 | +0.038 | 0.01 · 0.00 (416 · 20657) | 1.000 · 0.631 (905 · 22) | luck can explain it |
| golden_master@v10 | 5Y | 183 | +0.190 | 0.32 · 0.05 (424 · 20665) | 0.829 · 0.043 (933 · 22) | luck can explain it |
| golden_master@v10 | 10Y | 311 | +0.097 | 0.09 · 0.01 (416 · 20657) | 0.999 · 0.258 (905 · 22) | luck can explain it |
| golden_master@v4 | 5Y | 231 | +0.134 | 0.15 · 0.02 (424 · 20665) | 0.985 · 0.111 (933 · 22) | luck can explain it |
| golden_master@v4 | 10Y | 436 | +0.039 | 0.01 · 0.00 (416 · 20657) | 1.000 · 0.622 (905 · 22) | luck can explain it |
| golden_master@v7 | 5Y | 230 | +0.167 | 0.30 · 0.05 (424 · 20665) | 0.845 · 0.047 (933 · 22) | luck can explain it |
| golden_master@v7 | 10Y | 435 | +0.057 | 0.03 · 0.00 (416 · 20657) | 1.000 · 0.457 (905 · 22) | luck can explain it |
| index_orb@v4 | 5Y | 860 | +0.070 | 0.15 · 0.02 (424 · 20665) | 0.979 · 0.065 (933 · 33) | luck can explain it |
| index_orb@v4 | 10Y | 1676 | +0.069 | 0.42 · 0.09 (416 · 20657) | 0.616 · 0.019 (905 · 31) | luck can explain it |
| index_orb@v6 | 5Y | 400 | +0.143 | 0.43 · 0.09 (424 · 20665) | 0.602 · 0.014 (933 · 33) | luck can explain it |
| index_orb@v6 | 10Y | 706 | +0.138 | 0.77 · 0.33 (416 · 20657) | 0.212 · 0.003 (905 · 31) | luck can explain it |
| index_orb@v7 | 5Y | 261 | +0.241 | 0.86 · 0.43 (424 · 20665) | 0.165 · 0.002 (933 · 33) | luck can explain it |
| index_orb@v7 | 10Y | 464 | +0.184 | 0.87 · 0.46 (416 · 20657) | 0.124 · 0.002 (905 · 31) | luck can explain it |
| keltner_breakout@v10 | 5Y | 1728 | +0.056 | 0.23 · 0.03 (424 · 20665) | 0.984 · 0.333 (933 · 58) | luck can explain it |
| keltner_breakout@v10 | 10Y | 3139 | +0.045 | 0.31 · 0.06 (416 · 20657) | 0.921 · 0.194 (905 · 54) | luck can explain it |
| keltner_breakout@v12 | 5Y | 877 | +0.120 | 0.73 · 0.28 (424 · 20665) | 0.369 · 0.069 (933 · 58) | luck can explain it |
| keltner_breakout@v12 | 10Y | 1620 | +0.092 | 0.78 · 0.36 (416 · 20657) | 0.337 · 0.024 (905 · 54) | luck can explain it |
| keltner_breakout@v9 | 5Y | 1212 | +0.087 | 0.51 · 0.13 (424 · 20665) | 0.716 · 0.141 (933 · 58) | luck can explain it |
| keltner_breakout@v9 | 10Y | 2205 | +0.073 | 0.67 · 0.25 (416 · 20657) | 0.522 · 0.046 (905 · 54) | luck can explain it |
| keltner_d1_trend@v1 | 5Y | 197 | +0.167 | 0.20 · 0.02 (424 · 20665) | 0.925 · 0.180 (933 · 57) | luck can explain it |
| keltner_d1_trend@v1 | 10Y | 377 | +0.075 | 0.04 · 0.00 (416 · 20657) | 1.000 · 0.488 (905 · 55) | luck can explain it |
| keltner_d1_trend@v2 | 5Y | 280 | +0.142 | 0.20 · 0.01 (424 · 20665) | 0.936 · 0.194 (933 · 57) | luck can explain it |
| keltner_d1_trend@v2 | 10Y | 539 | +0.068 | 0.05 · 0.00 (416 · 20657) | 1.000 · 0.466 (905 · 55) | luck can explain it |
| keltner_d1_trend@v3 | 5Y | 152 | +0.167 | 0.11 · 0.01 (424 · 20665) | 0.981 · 0.242 (933 · 57) | luck can explain it |
| keltner_d1_trend@v3 | 10Y | 288 | +0.087 | 0.04 · 0.00 (416 · 20657) | 1.000 · 0.471 (905 · 55) | luck can explain it |
| keltner_d1_trend@v4 | 5Y | 206 | +0.109 | 0.04 · 0.00 (424 · 20665) | 1.000 · 0.396 (933 · 57) | luck can explain it |
| keltner_d1_trend@v4 | 10Y | 400 | +0.037 | 0.01 · 0.00 (416 · 20657) | 1.000 · 0.647 (905 · 55) | luck can explain it |
| keltner_d1_trend@v5 | 5Y | 170 | +0.151 | 0.07 · 0.00 (424 · 20665) | 0.994 · 0.283 (933 · 57) | luck can explain it |
| keltner_d1_trend@v5 | 10Y | 299 | +0.097 | 0.05 · 0.00 (416 · 20657) | 1.000 · 0.428 (905 · 55) | luck can explain it |
| keltner_d1_trend@v6 | 5Y | 203 | +0.094 | 0.04 · 0.00 (424 · 20665) | 1.000 · 0.482 (933 · 57) | luck can explain it |
| keltner_d1_trend@v6 | 10Y | 375 | +0.062 | 0.02 · 0.00 (416 · 20657) | 1.000 · 0.545 (905 · 55) | luck can explain it |
| keltner_d1_trend@v7 | 5Y | 319 | +0.152 | 0.34 · 0.03 (424 · 20665) | 0.813 · 0.120 (933 · 57) | luck can explain it |
| keltner_d1_trend@v7 | 10Y | 602 | +0.089 | 0.16 · 0.01 (416 · 20657) | 0.965 · 0.276 (905 · 55) | luck can explain it |
| keltner_d1_trend@v8 | 5Y | 338 | +0.160 | 0.47 · 0.06 (424 · 20665) | 0.658 · 0.082 (933 · 57) | luck can explain it |
| keltner_d1_trend@v8 | 10Y | 651 | +0.095 | 0.24 · 0.02 (416 · 20657) | 0.890 · 0.196 (905 · 55) | luck can explain it |
| supertrend_ema200_trend@v14 | 5Y | 438 | +0.172 | 0.78 · 0.29 (424 · 20665) | 0.253 · 0.035 (933 · 62) | luck can explain it |
| supertrend_ema200_trend@v14 | 10Y | 717 | +0.146 | 0.88 · 0.44 (416 · 20657) | 0.179 · 0.022 (905 · 58) | luck can explain it |
| supertrend_ema200_trend@v15 | 5Y | 297 | +0.246 | 0.96 · 0.61 (424 · 20665) | 0.115 · 0.011 (933 · 62) | mixed |
| supertrend_ema200_trend@v15 | 10Y | 440 | +0.219 | 0.99 · 0.78 (416 · 20657) | 0.059 · 0.008 (905 · 58) | mixed |
| tokyo_fix_gotobi@v2 | 5Y | 1071 | +0.216 | 1.00 · 1.00 (424 · 20665) | 0.094 · 0.017 (933 · 35) | mixed |
| tokyo_fix_gotobi@v2 | 10Y | 2139 | +0.047 | 0.00 · 0.00 (416 · 20657) | 0.998 · 0.261 (905 · 35) | luck can explain it |
| tokyo_fix_gotobi@v3 | 5Y | 873 | +0.252 | 1.00 · 1.00 (424 · 20665) | 0.070 · 0.014 (933 · 35) | mixed |
| tokyo_fix_gotobi@v3 | 10Y | 1755 | +0.136 | 1.00 · 0.96 (416 · 20657) | 0.279 · 0.038 (905 · 35) | mixed |
| tokyo_fix_gotobi@v4 | 5Y | 813 | +0.175 | 0.98 · 0.84 (424 · 20665) | 0.505 · 0.062 (933 · 35) | mixed |
| tokyo_fix_gotobi@v4 | 10Y | 1629 | +0.099 | 0.85 · 0.48 (416 · 20657) | 0.829 · 0.092 (905 · 35) | luck can explain it |
| tokyo_fix_gotobi_fade@v1 | 5Y | 1164 | +0.263 | 1.00 · 1.00 (424 · 20665) | 0.059 · 0.012 (933 · 7) | mixed |
| tokyo_fix_gotobi_fade@v1 | 10Y | 2340 | +0.162 | 1.00 · 1.00 (416 · 20657) | 0.098 · 0.012 (905 · 7) | mixed |
| us_index_preopen_high_opening_drive@v1 | 5Y | 473 | +0.106 | 0.23 · 0.03 (424 · 20665) | 0.914 · 0.015 (933 · 7) | luck can explain it |
| us_index_preopen_high_opening_drive@v1 | 10Y | 1032 | +0.058 | 0.12 · 0.01 (416 · 20657) | 0.992 · 0.050 (905 · 7) | luck can explain it |
| usdjpy_h1_donchian_engine@v1 | 5Y | 332 | +0.201 | 0.78 · 0.33 (424 · 20665) | 0.208 · 0.002 (933 · 7) | luck can explain it |
| usdjpy_h1_donchian_engine@v1 | 10Y | 638 | +0.138 | 0.71 · 0.26 (416 · 20657) | 0.267 · 0.005 (905 · 7) | luck can explain it |
| usdjpy_spx_selloff_rebound@v1 | 5Y | 311 | +0.050 | 0.01 · 0.00 (424 · 20665) | 1.000 · 0.305 (933 · 5) | luck can explain it |
| usdjpy_spx_selloff_rebound@v1 | 10Y | 593 | +0.056 | 0.05 · 0.00 (416 · 20657) | 1.000 · 0.190 (905 · 5) | luck can explain it |
| xauusd_friday_drift_long@v1 | 5Y | 253 | +0.085 | 0.03 · 0.00 (424 · 20665) | 1.000 · 0.231 (933 · 7) | luck can explain it |
| xauusd_friday_drift_long@v1 | 10Y | 507 | +0.050 | 0.02 · 0.00 (416 · 20657) | 1.000 · 0.389 (905 · 7) | luck can explain it |
| xauusd_h4_breakout_ema@v4 | 5Y | 134 | +0.359 | 0.86 · 0.54 (424 · 20665) | 0.130 · 0.014 (933 · 24) | luck can explain it |
| xauusd_h4_breakout_ema@v4 | 10Y | 212 | +0.235 | 0.66 · 0.27 (416 · 20657) | 0.310 · 0.035 (905 · 22) | luck can explain it |
| xrp_d1_bb_breakout_wide@v1 | 5Y | 154 | +0.131 | 0.00 · 0.00 (424 · 20665) | 0.999 · 0.300 (933 · 19) | luck can explain it |
| xrp_d1_bb_breakout_wide@v1 | 10Y | 235 | +0.132 | 0.05 · 0.00 (416 · 20657) | 0.980 · 0.177 (905 · 19) | luck can explain it |
| xrp_d1_bb_breakout_wide@v2 | 5Y | 160 | +0.120 | 0.00 · 0.00 (424 · 20665) | 1.000 · 0.329 (933 · 19) | luck can explain it |
| xrp_d1_bb_breakout_wide@v2 | 10Y | 249 | +0.119 | 0.02 · 0.00 (416 · 20657) | 0.995 · 0.177 (905 · 19) | luck can explain it |

Numbers: results/data/compare.csv (one row per version × track × period). How a drift book and a day-trading book are scored together is the owner's (I-023; direction 9 part 4).
