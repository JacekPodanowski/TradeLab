# JOB auto-regime-envelope_reversion_index-v1 | filter | envelope_reversion_index@v1 | 2026-10-17 06:47 UTC | 54 runs in 651s
Q: Does envelope_reversion_index@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 | base | 5Y | 193 | +8.7 | +0.045 ±0.073 | +0.80 | screen ✓ |
| envelope_reversion_index@v1 | base | 10Y | 342 | +10.8 | +0.032 ±0.053 | +0.76 | screen ✓ |
| envelope_reversion_index@v1 | +vol_calm | 5Y | 29 | -6.5 | -0.224 ±0.198 | -1.65 | n<100 |
| envelope_reversion_index@v1 | +vol_calm | 10Y | 54 | -5.4 | -0.100 ±0.133 | -1.16 | n<100 |
| envelope_reversion_index@v1 | -vol_calm | 5Y | 161 | +9.5 | +0.059 ±0.080 | +0.98 | screen ✓ |
| envelope_reversion_index@v1 | -vol_calm | 10Y | 336 | +13.7 | +0.041 ±0.054 | +0.97 | screen ✓ |
| envelope_reversion_index@v1 | +vol_expanding | 5Y | 131 | +14.1 | +0.108 ±0.093 | +1.50 | screen ✓ |
| envelope_reversion_index@v1 | +vol_expanding | 10Y | 274 | +16.8 | +0.061 ±0.064 | +1.21 | screen ✓ |
| envelope_reversion_index@v1 | -vol_expanding | 5Y | 114 | +4.9 | +0.043 ±0.087 | +0.75 |  |
| envelope_reversion_index@v1 | -vol_expanding | 10Y | 211 | +17.0 | +0.080 ±0.059 | +2.05 | screen ✓ |
| envelope_reversion_index@v1 | +d1_uptrend | 5Y | 165 | +7.6 | +0.046 ±0.080 | +0.77 | screen ✓ |
| envelope_reversion_index@v1 | +d1_uptrend | 10Y | 342 | +10.8 | +0.032 ±0.053 | +0.76 | screen ✓ |
| envelope_reversion_index@v1 | -d1_uptrend | 5Y | 0 | +0.0 | - | - | n<100 |
| envelope_reversion_index@v1 | -d1_uptrend | 10Y | 0 | +0.0 | - | - | n<100 |
| envelope_reversion_index@v1 | +d1_mom12_with | 5Y | 152 | +10.5 | +0.069 ±0.083 | +1.13 | screen ✓ |
| envelope_reversion_index@v1 | +d1_mom12_with | 10Y | 315 | +10.6 | +0.034 ±0.056 | +0.77 | screen ✓ |
| envelope_reversion_index@v1 | -d1_mom12_with | 5Y | 9 | -0.1 | -0.008 ±0.273 | -0.05 | n<100 |
| envelope_reversion_index@v1 | -d1_mom12_with | 10Y | 29 | +2.9 | +0.100 ±0.176 | +0.90 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| envelope_reversion_index@v1 | base | US500 | H4 | 5Y | 55 | +0.4 | +0.008 ±0.146 | 1.028 | 4.3 | n<100 |
| envelope_reversion_index@v1 | base | US500 | H4 | 10Y | 104 | -1.7 | -0.016 ±0.103 | 0.942 | 6.7 |  |
| envelope_reversion_index@v1 | base | NAS100 | H4 | 5Y | 63 | +6.2 | +0.099 ±0.124 | 1.461 | 2.5 | n<100 |
| envelope_reversion_index@v1 | base | NAS100 | H4 | 10Y | 110 | +6.7 | +0.061 ±0.093 | 1.266 | 4.8 |  |
| envelope_reversion_index@v1 | base | GER40 | H4 | 5Y | 75 | +2.0 | +0.027 ±0.115 | 1.116 | 4.5 | n<100 |
| envelope_reversion_index@v1 | base | GER40 | H4 | 10Y | 128 | +5.8 | +0.046 ±0.083 | 1.216 | 4.5 |  |
| envelope_reversion_index@v1 | +vol_calm | US500 | H4 | 5Y | 6 | -4.0 | -0.664 ±0.396 | 0.07 | 4.0 | n<100 |
| envelope_reversion_index@v1 | +vol_calm | US500 | H4 | 10Y | 12 | -4.1 | -0.344 ±0.301 | 0.236 | 4.5 | n<100 |
| envelope_reversion_index@v1 | +vol_calm | NAS100 | H4 | 5Y | 9 | -1.4 | -0.154 ±0.381 | 0.557 | 1.6 | n<100 |
| envelope_reversion_index@v1 | +vol_calm | NAS100 | H4 | 10Y | 14 | -1.4 | -0.101 ±0.279 | 0.658 | 1.8 | n<100 |
| envelope_reversion_index@v1 | +vol_calm | GER40 | H4 | 5Y | 14 | -1.1 | -0.081 ±0.263 | 0.721 | 2.4 | n<100 |
| envelope_reversion_index@v1 | +vol_calm | GER40 | H4 | 10Y | 28 | +0.1 | +0.005 ±0.170 | 1.024 | 2.4 | n<100 |
| envelope_reversion_index@v1 | -vol_calm | US500 | H4 | 5Y | 44 | +0.6 | +0.014 ±0.161 | 1.053 | 3.0 | n<100 |
| envelope_reversion_index@v1 | -vol_calm | US500 | H4 | 10Y | 104 | -0.1 | -0.001 ±0.102 | 0.997 | 6.3 |  |
| envelope_reversion_index@v1 | -vol_calm | NAS100 | H4 | 5Y | 62 | +6.6 | +0.106 ±0.126 | 1.486 | 2.1 | n<100 |
| envelope_reversion_index@v1 | -vol_calm | NAS100 | H4 | 10Y | 109 | +7.3 | +0.067 ±0.095 | 1.292 | 4.4 |  |
| envelope_reversion_index@v1 | -vol_calm | GER40 | H4 | 5Y | 55 | +2.4 | +0.043 ±0.137 | 1.185 | 2.3 | n<100 |
| envelope_reversion_index@v1 | -vol_calm | GER40 | H4 | 10Y | 123 | +6.5 | +0.053 ±0.085 | 1.251 | 5.0 |  |
| envelope_reversion_index@v1 | +vol_expanding | US500 | H4 | 5Y | 36 | +2.3 | +0.064 ±0.194 | 1.232 | 3.1 | n<100 |
| envelope_reversion_index@v1 | +vol_expanding | US500 | H4 | 10Y | 86 | +0.9 | +0.011 ±0.123 | 1.037 | 5.8 | n<100 |
| envelope_reversion_index@v1 | +vol_expanding | NAS100 | H4 | 5Y | 54 | +8.0 | +0.148 ±0.137 | 1.703 | 2.1 | n<100 |
| envelope_reversion_index@v1 | +vol_expanding | NAS100 | H4 | 10Y | 93 | +8.4 | +0.090 ±0.107 | 1.375 | 4.9 | n<100 |
| envelope_reversion_index@v1 | +vol_expanding | GER40 | H4 | 5Y | 41 | +3.8 | +0.093 ±0.169 | 1.386 | 2.1 | n<100 |
| envelope_reversion_index@v1 | +vol_expanding | GER40 | H4 | 10Y | 95 | +7.5 | +0.079 ±0.105 | 1.34 | 4.8 | n<100 |
| envelope_reversion_index@v1 | -vol_expanding | US500 | H4 | 5Y | 27 | -1.0 | -0.038 ±0.197 | 0.862 | 2.2 | n<100 |
| envelope_reversion_index@v1 | -vol_expanding | US500 | H4 | 10Y | 52 | +2.5 | +0.048 ±0.124 | 1.242 | 2.2 | n<100 |
| envelope_reversion_index@v1 | -vol_expanding | NAS100 | H4 | 5Y | 39 | +3.4 | +0.088 ±0.146 | 1.466 | 2.4 | n<100 |
| envelope_reversion_index@v1 | -vol_expanding | NAS100 | H4 | 10Y | 65 | +9.2 | +0.142 ±0.104 | 1.928 | 2.4 | n<100 |
| envelope_reversion_index@v1 | -vol_expanding | GER40 | H4 | 5Y | 48 | +2.5 | +0.053 ±0.128 | 1.264 | 1.8 | n<100 |
| envelope_reversion_index@v1 | -vol_expanding | GER40 | H4 | 10Y | 94 | +5.2 | +0.056 ±0.088 | 1.3 | 3.2 | n<100 |
| envelope_reversion_index@v1 | +d1_uptrend | US500 | H4 | 5Y | 44 | -0.5 | -0.012 ±0.165 | 0.957 | 4.1 | n<100 |
| envelope_reversion_index@v1 | +d1_uptrend | US500 | H4 | 10Y | 104 | -1.7 | -0.016 ±0.103 | 0.942 | 6.7 |  |
| envelope_reversion_index@v1 | +d1_uptrend | NAS100 | H4 | 5Y | 63 | +6.2 | +0.099 ±0.124 | 1.461 | 2.5 | n<100 |
| envelope_reversion_index@v1 | +d1_uptrend | NAS100 | H4 | 10Y | 110 | +6.7 | +0.061 ±0.093 | 1.266 | 4.8 |  |
| envelope_reversion_index@v1 | +d1_uptrend | GER40 | H4 | 5Y | 58 | +1.9 | +0.033 ±0.135 | 1.135 | 2.3 | n<100 |
| envelope_reversion_index@v1 | +d1_uptrend | GER40 | H4 | 10Y | 128 | +5.8 | +0.046 ±0.083 | 1.216 | 4.5 |  |
| envelope_reversion_index@v1 | -d1_uptrend | US500 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | -d1_uptrend | US500 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | -d1_uptrend | NAS100 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | -d1_uptrend | NAS100 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | -d1_uptrend | GER40 | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | -d1_uptrend | GER40 | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | +d1_mom12_with | US500 | H4 | 5Y | 38 | +2.1 | +0.056 ±0.173 | 1.232 | 2.3 | n<100 |
| envelope_reversion_index@v1 | +d1_mom12_with | US500 | H4 | 10Y | 98 | -0.9 | -0.009 ±0.108 | 0.969 | 6.7 | n<100 |
| envelope_reversion_index@v1 | +d1_mom12_with | NAS100 | H4 | 5Y | 60 | +5.8 | +0.096 ±0.130 | 1.428 | 2.9 | n<100 |
| envelope_reversion_index@v1 | +d1_mom12_with | NAS100 | H4 | 10Y | 106 | +5.9 | +0.056 ±0.097 | 1.237 | 4.8 |  |
| envelope_reversion_index@v1 | +d1_mom12_with | GER40 | H4 | 5Y | 54 | +2.6 | +0.048 ±0.139 | 1.207 | 2.3 | n<100 |
| envelope_reversion_index@v1 | +d1_mom12_with | GER40 | H4 | 10Y | 111 | +5.5 | +0.050 ±0.088 | 1.243 | 4.9 |  |
| envelope_reversion_index@v1 | -d1_mom12_with | US500 | H4 | 5Y | 3 | -0.9 | -0.288 ±0.647 | 0.258 | 1.2 | n<100 |
| envelope_reversion_index@v1 | -d1_mom12_with | US500 | H4 | 10Y | 6 | +0.2 | +0.026 ±0.376 | 1.136 | 1.2 | n<100 |
| envelope_reversion_index@v1 | -d1_mom12_with | NAS100 | H4 | 5Y | 3 | +0.4 | +0.149 ±0.107 | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | -d1_mom12_with | NAS100 | H4 | 10Y | 6 | +2.4 | +0.405 ±0.209 | - | 0.0 | n<100 |
| envelope_reversion_index@v1 | -d1_mom12_with | GER40 | H4 | 5Y | 3 | +0.3 | +0.114 ±0.554 | 1.613 | 0.6 | n<100 |
| envelope_reversion_index@v1 | -d1_mom12_with | GER40 | H4 | 10Y | 17 | +0.3 | +0.018 ±0.255 | 1.069 | 2.3 | n<100 |
