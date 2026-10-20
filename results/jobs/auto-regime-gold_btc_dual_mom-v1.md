# JOB auto-regime-gold_btc_dual_mom-v1 | filter | gold_btc_dual_mom@v1 | 2026-10-20 16:59 UTC | 36 runs in 437s
Q: Does gold_btc_dual_mom@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 | base | 5Y | 242 | +15.8 | +0.065 ±0.071 | +1.50 | screen ✓ |
| gold_btc_dual_mom@v1 | base | 10Y | 409 | +17.3 | +0.042 ±0.060 | +1.16 | screen ✓ |
| gold_btc_dual_mom@v1 | +vol_calm | 5Y | 78 | -6.2 | -0.080 ±0.133 | -0.97 | n<100 |
| gold_btc_dual_mom@v1 | +vol_calm | 10Y | 135 | +2.5 | +0.018 ±0.121 | +0.25 |  |
| gold_btc_dual_mom@v1 | -vol_calm | 5Y | 203 | +17.2 | +0.085 ±0.079 | +1.76 | screen ✓ |
| gold_btc_dual_mom@v1 | -vol_calm | 10Y | 338 | +19.3 | +0.057 ±0.063 | +1.50 | screen ✓ |
| gold_btc_dual_mom@v1 | +vol_expanding | 5Y | 87 | +12.4 | +0.142 ±0.119 | +1.94 | n<100 screen ✓ |
| gold_btc_dual_mom@v1 | +vol_expanding | 10Y | 158 | +11.6 | +0.073 ±0.093 | +1.28 | screen ✓ |
| gold_btc_dual_mom@v1 | -vol_expanding | 5Y | 181 | +3.3 | +0.018 ±0.084 | +0.36 |  |
| gold_btc_dual_mom@v1 | -vol_expanding | 10Y | 289 | +6.6 | +0.023 ±0.072 | +0.52 |  |
| gold_btc_dual_mom@v1 | +d1_uptrend | 5Y | 211 | +14.0 | +0.066 ±0.075 | +1.45 | screen ✓ |
| gold_btc_dual_mom@v1 | +d1_uptrend | 10Y | 324 | +19.5 | +0.060 ±0.064 | +1.55 | screen ✓ |
| gold_btc_dual_mom@v1 | -d1_uptrend | 5Y | 34 | +0.2 | +0.007 ±0.194 | +0.06 | n<100 |
| gold_btc_dual_mom@v1 | -d1_uptrend | 10Y | 66 | -5.8 | -0.089 ±0.164 | -0.88 | n<100 |
| gold_btc_dual_mom@v1 | +d1_mom12_with | 5Y | 211 | +18.3 | +0.087 ±0.077 | +1.84 | screen ✓ |
| gold_btc_dual_mom@v1 | +d1_mom12_with | 10Y | 315 | +17.7 | +0.056 ±0.065 | +1.43 | screen ✓ |
| gold_btc_dual_mom@v1 | -d1_mom12_with | 5Y | 34 | -3.0 | -0.088 ±0.169 | -0.87 | n<100 |
| gold_btc_dual_mom@v1 | -d1_mom12_with | 10Y | 74 | -2.2 | -0.030 ±0.159 | -0.31 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_btc_dual_mom@v1 | base | XAUUSD | H4 | 5Y | 115 | +19.1 | +0.166 ±0.100 | 1.929 | 3.1 |  |
| gold_btc_dual_mom@v1 | base | XAUUSD | H4 | 10Y | 171 | +19.0 | +0.111 ±0.083 | 1.565 | 5.3 |  |
| gold_btc_dual_mom@v1 | base | BTCUSD | H4 | 5Y | 127 | -3.3 | -0.026 ±0.100 | 0.905 | 10.9 |  |
| gold_btc_dual_mom@v1 | base | BTCUSD | H4 | 10Y | 238 | -1.7 | -0.007 ±0.083 | 0.975 | 11.9 | ! |
| gold_btc_dual_mom@v1 | +vol_calm | XAUUSD | H4 | 5Y | 42 | +7.3 | +0.173 ±0.173 | 1.94 | 2.0 | n<100 |
| gold_btc_dual_mom@v1 | +vol_calm | XAUUSD | H4 | 10Y | 61 | +15.3 | +0.251 ±0.159 | 2.411 | 2.0 | n<100 |
| gold_btc_dual_mom@v1 | +vol_calm | BTCUSD | H4 | 5Y | 36 | -13.5 | -0.375 ±0.178 | 0.251 | 14.4 | n<100 |
| gold_btc_dual_mom@v1 | +vol_calm | BTCUSD | H4 | 10Y | 74 | -12.9 | -0.174 ±0.171 | 0.592 | 14.4 | n<100 ! |
| gold_btc_dual_mom@v1 | -vol_calm | XAUUSD | H4 | 5Y | 96 | +14.7 | +0.153 ±0.115 | 1.778 | 4.3 | n<100 |
| gold_btc_dual_mom@v1 | -vol_calm | XAUUSD | H4 | 10Y | 145 | +12.5 | +0.086 ±0.089 | 1.409 | 6.1 |  |
| gold_btc_dual_mom@v1 | -vol_calm | BTCUSD | H4 | 5Y | 107 | +2.5 | +0.023 ±0.108 | 1.095 | 4.4 |  |
| gold_btc_dual_mom@v1 | -vol_calm | BTCUSD | H4 | 10Y | 193 | +6.8 | +0.035 ±0.087 | 1.136 | 7.6 | ! |
| gold_btc_dual_mom@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 39 | +8.7 | +0.223 ±0.189 | 2.178 | 2.1 | n<100 |
| gold_btc_dual_mom@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 54 | +6.5 | +0.121 ±0.161 | 1.526 | 4.4 | n<100 |
| gold_btc_dual_mom@v1 | +vol_expanding | BTCUSD | H4 | 5Y | 48 | +3.7 | +0.076 ±0.150 | 1.406 | 2.1 | n<100 |
| gold_btc_dual_mom@v1 | +vol_expanding | BTCUSD | H4 | 10Y | 104 | +5.0 | +0.048 ±0.115 | 1.209 | 5.9 | ! |
| gold_btc_dual_mom@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 91 | +14.8 | +0.163 ±0.111 | 1.925 | 3.1 | n<100 |
| gold_btc_dual_mom@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 138 | +17.1 | +0.124 ±0.093 | 1.648 | 4.3 |  |
| gold_btc_dual_mom@v1 | -vol_expanding | BTCUSD | H4 | 5Y | 90 | -11.6 | -0.129 ±0.121 | 0.625 | 13.9 | n<100 |
| gold_btc_dual_mom@v1 | -vol_expanding | BTCUSD | H4 | 10Y | 151 | -10.4 | -0.069 ±0.108 | 0.796 | 13.9 | ! |
| gold_btc_dual_mom@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 103 | +16.6 | +0.162 ±0.105 | 1.908 | 2.9 |  |
| gold_btc_dual_mom@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 149 | +16.6 | +0.111 ±0.090 | 1.566 | 5.2 |  |
| gold_btc_dual_mom@v1 | +d1_uptrend | BTCUSD | H4 | 5Y | 108 | -2.7 | -0.025 ±0.106 | 0.906 | 7.6 |  |
| gold_btc_dual_mom@v1 | +d1_uptrend | BTCUSD | H4 | 10Y | 175 | +3.0 | +0.017 ±0.091 | 1.065 | 7.6 | ! |
| gold_btc_dual_mom@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 14 | +1.9 | +0.137 ±0.255 | 1.761 | 1.4 | n<100 |
| gold_btc_dual_mom@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 24 | +1.9 | +0.079 ±0.196 | 1.403 | 2.1 | n<100 |
| gold_btc_dual_mom@v1 | -d1_uptrend | BTCUSD | H4 | 5Y | 20 | -1.7 | -0.085 ±0.278 | 0.752 | 5.6 | n<100 |
| gold_btc_dual_mom@v1 | -d1_uptrend | BTCUSD | H4 | 10Y | 42 | -7.8 | -0.185 ±0.231 | 0.559 | 8.2 | n<100 ! |
| gold_btc_dual_mom@v1 | +d1_mom12_with | XAUUSD | H4 | 5Y | 102 | +17.1 | +0.168 ±0.109 | 1.909 | 3.6 |  |
| gold_btc_dual_mom@v1 | +d1_mom12_with | XAUUSD | H4 | 10Y | 140 | +15.3 | +0.109 ±0.094 | 1.534 | 7.0 |  |
| gold_btc_dual_mom@v1 | +d1_mom12_with | BTCUSD | H4 | 5Y | 109 | +1.2 | +0.011 ±0.109 | 1.044 | 7.2 |  |
| gold_btc_dual_mom@v1 | +d1_mom12_with | BTCUSD | H4 | 10Y | 175 | +2.5 | +0.014 ±0.089 | 1.054 | 8.7 | ! |
| gold_btc_dual_mom@v1 | -d1_mom12_with | XAUUSD | H4 | 5Y | 16 | +1.5 | +0.092 ±0.200 | 1.627 | 0.7 | n<100 |
| gold_btc_dual_mom@v1 | -d1_mom12_with | XAUUSD | H4 | 10Y | 35 | +2.6 | +0.073 ±0.162 | 1.403 | 2.1 | n<100 |
| gold_btc_dual_mom@v1 | -d1_mom12_with | BTCUSD | H4 | 5Y | 18 | -4.5 | -0.249 ±0.254 | 0.394 | 4.7 | n<100 |
| gold_btc_dual_mom@v1 | -d1_mom12_with | BTCUSD | H4 | 10Y | 39 | -4.8 | -0.123 ±0.265 | 0.697 | 6.9 | n<100 ! |

Data warnings:
- gold_btc_dual_mom@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|+vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|-vol_calm|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|+vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|-vol_expanding|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|+d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|-d1_uptrend|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|+d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- gold_btc_dual_mom@v1|-d1_mom12_with|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
