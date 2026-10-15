# JOB auto-regime-bb_rsi_mean_reversion_h4-v2 | filter | bb_rsi_mean_reversion_h4@v2 | 2026-10-15 12:30 UTC | 28 runs in 250s
Q: Does bb_rsi_mean_reversion_h4@v2 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 | base | 5Y | 633 | +24.2 | +0.038 ±0.056 | screen ✓ |
| bb_rsi_mean_reversion_h4@v2 | base | 10Y | 1319 | +16.6 | +0.013 ±0.039 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_calm | 5Y | 117 | -2.6 | -0.022 ±0.122 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_calm | 10Y | 278 | +14.5 | +0.052 ±0.085 | screen ✓ |
| bb_rsi_mean_reversion_h4@v2 | -vol_calm | 5Y | 521 | +24.2 | +0.046 ±0.062 | screen ✓ |
| bb_rsi_mean_reversion_h4@v2 | -vol_calm | 10Y | 1053 | +8.9 | +0.008 ±0.044 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_expanding | 5Y | 158 | +7.8 | +0.049 ±0.119 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_expanding | 10Y | 323 | -2.1 | -0.006 ±0.084 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_expanding | 5Y | 483 | +12.9 | +0.027 ±0.063 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_expanding | 10Y | 1003 | +18.1 | +0.018 ±0.044 |  |
| bb_rsi_mean_reversion_h4@v2 | +d1_uptrend | 5Y | 342 | +24.7 | +0.072 ±0.075 | screen ✓ |
| bb_rsi_mean_reversion_h4@v2 | +d1_uptrend | 10Y | 629 | +24.7 | +0.039 ±0.057 | screen ✓ |
| bb_rsi_mean_reversion_h4@v2 | -d1_uptrend | 5Y | 293 | -2.5 | -0.009 ±0.084 |  |
| bb_rsi_mean_reversion_h4@v2 | -d1_uptrend | 10Y | 587 | +3.3 | +0.006 ±0.058 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| bb_rsi_mean_reversion_h4@v2 | base | EURUSD | H4 | 5Y | 311 | +17.4 | +0.056 ±0.073 | 1.206 | 9.7 |  |
| bb_rsi_mean_reversion_h4@v2 | base | EURUSD | H4 | 10Y | 650 | -11.5 | -0.018 ±0.048 | 0.941 | 31.8 |  |
| bb_rsi_mean_reversion_h4@v2 | base | GBPUSD | H4 | 5Y | 322 | +6.8 | +0.021 ±0.085 | 1.057 | 18.5 |  |
| bb_rsi_mean_reversion_h4@v2 | base | GBPUSD | H4 | 10Y | 669 | +28.1 | +0.042 ±0.062 | 1.111 | 18.5 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_calm | EURUSD | H4 | 5Y | 67 | +5.3 | +0.080 ±0.152 | 1.322 | 2.8 | n<100 |
| bb_rsi_mean_reversion_h4@v2 | +vol_calm | EURUSD | H4 | 10Y | 135 | +2.0 | +0.015 ±0.106 | 1.052 | 6.2 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_calm | GBPUSD | H4 | 5Y | 50 | -7.9 | -0.159 ±0.198 | 0.635 | 9.7 | n<100 |
| bb_rsi_mean_reversion_h4@v2 | +vol_calm | GBPUSD | H4 | 10Y | 143 | +12.5 | +0.088 ±0.131 | 1.262 | 9.7 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_calm | EURUSD | H4 | 5Y | 251 | +15.3 | +0.061 ±0.082 | 1.224 | 8.5 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_calm | EURUSD | H4 | 10Y | 522 | -10.9 | -0.021 ±0.054 | 0.931 | 27.2 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_calm | GBPUSD | H4 | 5Y | 270 | +8.9 | +0.033 ±0.093 | 1.091 | 8.9 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_calm | GBPUSD | H4 | 10Y | 531 | +19.8 | +0.037 ±0.069 | 1.097 | 12.1 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_expanding | EURUSD | H4 | 5Y | 75 | +1.7 | +0.023 ±0.156 | 1.074 | 4.1 | n<100 |
| bb_rsi_mean_reversion_h4@v2 | +vol_expanding | EURUSD | H4 | 10Y | 159 | -9.1 | -0.057 ±0.102 | 0.832 | 13.1 |  |
| bb_rsi_mean_reversion_h4@v2 | +vol_expanding | GBPUSD | H4 | 5Y | 83 | +6.1 | +0.074 ±0.178 | 1.198 | 6.7 | n<100 |
| bb_rsi_mean_reversion_h4@v2 | +vol_expanding | GBPUSD | H4 | 10Y | 164 | +7.0 | +0.043 ±0.132 | 1.104 | 10.7 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_expanding | EURUSD | H4 | 5Y | 240 | +13.7 | +0.057 ±0.082 | 1.212 | 7.3 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_expanding | EURUSD | H4 | 10Y | 499 | -4.9 | -0.010 ±0.054 | 0.966 | 22.1 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_expanding | GBPUSD | H4 | 5Y | 243 | -0.7 | -0.003 ±0.095 | 0.992 | 19.0 |  |
| bb_rsi_mean_reversion_h4@v2 | -vol_expanding | GBPUSD | H4 | 10Y | 504 | +23.0 | +0.046 ±0.070 | 1.125 | 19.0 |  |
| bb_rsi_mean_reversion_h4@v2 | +d1_uptrend | EURUSD | H4 | 5Y | 163 | +17.7 | +0.109 ±0.098 | 1.459 | 8.5 |  |
| bb_rsi_mean_reversion_h4@v2 | +d1_uptrend | EURUSD | H4 | 10Y | 291 | +5.6 | +0.019 ±0.076 | 1.064 | 14.0 |  |
| bb_rsi_mean_reversion_h4@v2 | +d1_uptrend | GBPUSD | H4 | 5Y | 179 | +7.0 | +0.039 ±0.113 | 1.108 | 12.9 |  |
| bb_rsi_mean_reversion_h4@v2 | +d1_uptrend | GBPUSD | H4 | 10Y | 338 | +19.0 | +0.056 ±0.084 | 1.158 | 12.9 |  |
| bb_rsi_mean_reversion_h4@v2 | -d1_uptrend | EURUSD | H4 | 5Y | 149 | -1.3 | -0.009 ±0.109 | 0.972 | 8.0 |  |
| bb_rsi_mean_reversion_h4@v2 | -d1_uptrend | EURUSD | H4 | 10Y | 310 | -7.8 | -0.025 ±0.068 | 0.914 | 17.1 |  |
| bb_rsi_mean_reversion_h4@v2 | -d1_uptrend | GBPUSD | H4 | 5Y | 144 | -1.2 | -0.008 ±0.128 | 0.978 | 9.9 |  |
| bb_rsi_mean_reversion_h4@v2 | -d1_uptrend | GBPUSD | H4 | 10Y | 277 | +11.1 | +0.040 ±0.097 | 1.105 | 9.9 |  |
