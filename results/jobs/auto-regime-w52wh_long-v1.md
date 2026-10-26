# JOB auto-regime-w52wh_long-v1 | filter | w52wh_long@v1 | 2026-10-26 20:14 UTC | 54 runs in 383s
Q: Does w52wh_long@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| w52wh_long@v1 | base | 5Y | 123 | +13.7 | +0.111 ±0.130 | +1.38 | screen ✓ |
| w52wh_long@v1 | base | 10Y | 227 | +18.9 | +0.083 ±0.093 | +1.43 | screen ✓ |
| w52wh_long@v1 | +vol_calm | 5Y | 84 | +3.8 | +0.046 ±0.151 | +0.50 | n<100 |
| w52wh_long@v1 | +vol_calm | 10Y | 157 | +5.7 | +0.036 ±0.110 | +0.54 |  |
| w52wh_long@v1 | -vol_calm | 5Y | 114 | +10.6 | +0.093 ±0.138 | +1.12 | screen ✓ |
| w52wh_long@v1 | -vol_calm | 10Y | 210 | +17.8 | +0.085 ±0.098 | +1.43 | screen ✓ |
| w52wh_long@v1 | +vol_expanding | 5Y | 70 | +8.7 | +0.125 ±0.191 | +1.07 | n<100 screen ✓ |
| w52wh_long@v1 | +vol_expanding | 10Y | 135 | +12.7 | +0.094 ±0.135 | +1.15 | screen ✓ |
| w52wh_long@v1 | -vol_expanding | 5Y | 114 | +11.8 | +0.103 ±0.131 | +1.27 | screen ✓ |
| w52wh_long@v1 | -vol_expanding | 10Y | 212 | +15.4 | +0.073 ±0.095 | +1.24 | screen ✓ |
| w52wh_long@v1 | +d1_uptrend | 5Y | 123 | +13.7 | +0.111 ±0.130 | +1.38 | screen ✓ |
| w52wh_long@v1 | +d1_uptrend | 10Y | 227 | +18.9 | +0.083 ±0.093 | +1.43 | screen ✓ |
| w52wh_long@v1 | -d1_uptrend | 5Y | 0 | +0.0 | - | - | n<100 |
| w52wh_long@v1 | -d1_uptrend | 10Y | 0 | +0.0 | - | - | n<100 |
| w52wh_long@v1 | +d1_mom12_with | 5Y | 122 | +11.8 | +0.097 ±0.129 | +1.21 | screen ✓ |
| w52wh_long@v1 | +d1_mom12_with | 10Y | 226 | +15.7 | +0.069 ±0.094 | +1.17 | screen ✓ |
| w52wh_long@v1 | -d1_mom12_with | 5Y | 4 | +2.2 | +0.551 | +1.17 | n<100 |
| w52wh_long@v1 | -d1_mom12_with | 10Y | 11 | +0.6 | +0.054 ±0.395 | +0.24 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| w52wh_long@v1 | base | NAS100 | H4 | 5Y | 54 | +1.8 | +0.034 ±0.184 | 1.101 | 4.6 | n<100 |
| w52wh_long@v1 | base | NAS100 | H4 | 10Y | 102 | +1.0 | +0.010 ±0.124 | 1.031 | 5.2 |  |
| w52wh_long@v1 | base | XAUUSD | H4 | 5Y | 38 | +12.7 | +0.333 ±0.269 | 2.458 | 2.0 | n<100 |
| w52wh_long@v1 | base | XAUUSD | H4 | 10Y | 63 | +15.7 | +0.250 ±0.220 | 1.908 | 3.7 | n<100 |
| w52wh_long@v1 | base | EURUSD | H4 | 5Y | 31 | -0.8 | -0.026 ±0.224 | 0.919 | 1.8 | n<100 |
| w52wh_long@v1 | base | EURUSD | H4 | 10Y | 62 | +2.2 | +0.036 ±0.156 | 1.128 | 3.3 | n<100 |
| w52wh_long@v1 | +vol_calm | NAS100 | H4 | 5Y | 39 | +0.4 | +0.010 ±0.194 | 1.034 | 3.0 | n<100 |
| w52wh_long@v1 | +vol_calm | NAS100 | H4 | 10Y | 80 | -5.2 | -0.065 ±0.139 | 0.814 | 7.4 | n<100 |
| w52wh_long@v1 | +vol_calm | XAUUSD | H4 | 5Y | 22 | +8.3 | +0.376 ±0.359 | 3.188 | 1.8 | n<100 |
| w52wh_long@v1 | +vol_calm | XAUUSD | H4 | 10Y | 36 | +12.4 | +0.345 ±0.289 | 2.748 | 1.8 | n<100 |
| w52wh_long@v1 | +vol_calm | EURUSD | H4 | 5Y | 23 | -4.8 | -0.210 ±0.254 | 0.513 | 4.9 | n<100 |
| w52wh_long@v1 | +vol_calm | EURUSD | H4 | 10Y | 41 | -1.5 | -0.037 ±0.191 | 0.885 | 5.7 | n<100 |
| w52wh_long@v1 | -vol_calm | NAS100 | H4 | 5Y | 46 | +1.2 | +0.026 ±0.204 | 1.074 | 3.9 | n<100 |
| w52wh_long@v1 | -vol_calm | NAS100 | H4 | 10Y | 90 | +2.8 | +0.031 ±0.141 | 1.092 | 4.6 | n<100 |
| w52wh_long@v1 | -vol_calm | XAUUSD | H4 | 5Y | 37 | +11.8 | +0.318 ±0.279 | 2.214 | 2.7 | n<100 |
| w52wh_long@v1 | -vol_calm | XAUUSD | H4 | 10Y | 59 | +15.4 | +0.260 ±0.221 | 1.924 | 3.7 | n<100 |
| w52wh_long@v1 | -vol_calm | EURUSD | H4 | 5Y | 31 | -2.3 | -0.076 ±0.223 | 0.775 | 2.8 | n<100 |
| w52wh_long@v1 | -vol_calm | EURUSD | H4 | 10Y | 61 | -0.3 | -0.005 ±0.151 | 0.982 | 4.1 | n<100 |
| w52wh_long@v1 | +vol_expanding | NAS100 | H4 | 5Y | 27 | -0.2 | -0.008 ±0.256 | 0.974 | 2.1 | n<100 |
| w52wh_long@v1 | +vol_expanding | NAS100 | H4 | 10Y | 57 | +3.7 | +0.066 ±0.195 | 1.202 | 5.7 | n<100 |
| w52wh_long@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 27 | +8.8 | +0.325 ±0.368 | 1.93 | 2.9 | n<100 |
| w52wh_long@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 43 | +7.2 | +0.168 ±0.283 | 1.434 | 4.5 | n<100 |
| w52wh_long@v1 | +vol_expanding | EURUSD | H4 | 5Y | 16 | +0.2 | +0.010 ±0.355 | 1.03 | 2.2 | n<100 |
| w52wh_long@v1 | +vol_expanding | EURUSD | H4 | 10Y | 35 | +1.8 | +0.051 ±0.231 | 1.167 | 5.1 | n<100 |
| w52wh_long@v1 | -vol_expanding | NAS100 | H4 | 5Y | 51 | +3.5 | +0.070 ±0.183 | 1.235 | 3.5 | n<100 |
| w52wh_long@v1 | -vol_expanding | NAS100 | H4 | 10Y | 98 | -0.4 | -0.004 ±0.129 | 0.987 | 6.4 | n<100 |
| w52wh_long@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 32 | +11.5 | +0.358 ±0.303 | 2.599 | 1.8 | n<100 |
| w52wh_long@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 53 | +16.8 | +0.316 ±0.244 | 2.301 | 3.5 | n<100 |
| w52wh_long@v1 | -vol_expanding | EURUSD | H4 | 5Y | 31 | -3.2 | -0.105 ±0.192 | 0.663 | 3.4 | n<100 |
| w52wh_long@v1 | -vol_expanding | EURUSD | H4 | 10Y | 61 | -0.9 | -0.015 ±0.142 | 0.942 | 5.5 | n<100 |
| w52wh_long@v1 | +d1_uptrend | NAS100 | H4 | 5Y | 54 | +1.8 | +0.034 ±0.184 | 1.101 | 4.6 | n<100 |
| w52wh_long@v1 | +d1_uptrend | NAS100 | H4 | 10Y | 102 | +1.0 | +0.010 ±0.124 | 1.031 | 5.2 |  |
| w52wh_long@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 38 | +12.7 | +0.333 ±0.269 | 2.458 | 2.0 | n<100 |
| w52wh_long@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 63 | +15.7 | +0.250 ±0.220 | 1.908 | 3.7 | n<100 |
| w52wh_long@v1 | +d1_uptrend | EURUSD | H4 | 5Y | 31 | -0.8 | -0.026 ±0.224 | 0.919 | 1.8 | n<100 |
| w52wh_long@v1 | +d1_uptrend | EURUSD | H4 | 10Y | 62 | +2.2 | +0.036 ±0.156 | 1.128 | 3.3 | n<100 |
| w52wh_long@v1 | -d1_uptrend | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_uptrend | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_uptrend | EURUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_uptrend | EURUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | +d1_mom12_with | NAS100 | H4 | 5Y | 54 | +1.8 | +0.034 ±0.184 | 1.101 | 4.6 | n<100 |
| w52wh_long@v1 | +d1_mom12_with | NAS100 | H4 | 10Y | 102 | +0.6 | +0.006 ±0.126 | 1.019 | 5.5 |  |
| w52wh_long@v1 | +d1_mom12_with | XAUUSD | H4 | 5Y | 38 | +11.9 | +0.314 ±0.269 | 2.378 | 2.3 | n<100 |
| w52wh_long@v1 | +d1_mom12_with | XAUUSD | H4 | 10Y | 63 | +14.0 | +0.223 ±0.222 | 1.77 | 4.2 | n<100 |
| w52wh_long@v1 | +d1_mom12_with | EURUSD | H4 | 5Y | 30 | -1.9 | -0.064 ±0.217 | 0.802 | 2.9 | n<100 |
| w52wh_long@v1 | +d1_mom12_with | EURUSD | H4 | 10Y | 61 | +1.0 | +0.017 ±0.157 | 1.058 | 4.3 | n<100 |
| w52wh_long@v1 | -d1_mom12_with | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_mom12_with | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_mom12_with | XAUUSD | H4 | 5Y | 1 | +0.7 | +0.740 | - | 0.0 | n<100 |
| w52wh_long@v1 | -d1_mom12_with | XAUUSD | H4 | 10Y | 3 | -0.7 | -0.221 ±0.919 | 0.528 | 1.4 | n<100 |
| w52wh_long@v1 | -d1_mom12_with | EURUSD | H4 | 5Y | 3 | +1.5 | +0.488 ±1.019 | 4.656 | 0.4 | n<100 |
| w52wh_long@v1 | -d1_mom12_with | EURUSD | H4 | 10Y | 8 | +1.3 | +0.157 ±0.448 | 1.875 | 1.0 | n<100 |
