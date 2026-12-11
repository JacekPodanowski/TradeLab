# JOB auto-regime-xauusd_friday_drift_long-v1 | filter | xauusd_friday_drift_long@v1 | 2026-11-08 04:06 UTC | 18 runs in 172s
Q: Does xauusd_friday_drift_long@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | 5Y | 253 | +53.9 | +0.213 ±0.259 | +1.35 | screen ✓ |
| xauusd_friday_drift_long@v1 | base | 10Y | 507 | +60.1 | +0.119 ±0.175 | +1.12 | screen ✓ |
| xauusd_friday_drift_long@v1 | +vol_calm | 5Y | 74 | +29.7 | +0.401 ±0.582 | +1.13 | n<100 screen ✓ |
| xauusd_friday_drift_long@v1 | +vol_calm | 10Y | 137 | +32.2 | +0.235 ±0.401 | +0.96 | screen ✓ |
| xauusd_friday_drift_long@v1 | -vol_calm | 5Y | 179 | +24.3 | +0.136 ±0.276 | +0.81 |  |
| xauusd_friday_drift_long@v1 | -vol_calm | 10Y | 369 | +25.1 | +0.068 ±0.188 | +0.60 |  |
| xauusd_friday_drift_long@v1 | +vol_expanding | 5Y | 46 | -24.2 | -0.526 ±0.305 | -2.64 | n<100 |
| xauusd_friday_drift_long@v1 | +vol_expanding | 10Y | 108 | -16.5 | -0.153 ±0.312 | -0.81 |  |
| xauusd_friday_drift_long@v1 | -vol_expanding | 5Y | 207 | +78.1 | +0.377 ±0.306 | +2.01 | screen ✓ |
| xauusd_friday_drift_long@v1 | -vol_expanding | 10Y | 398 | +73.8 | +0.185 ±0.205 | +1.48 | screen ✓ |
| xauusd_friday_drift_long@v1 | +d1_uptrend | 5Y | 198 | +22.1 | +0.112 ±0.260 | +0.71 |  |
| xauusd_friday_drift_long@v1 | +d1_uptrend | 10Y | 351 | +39.1 | +0.111 ±0.195 | +0.94 | screen ✓ |
| xauusd_friday_drift_long@v1 | -d1_uptrend | 5Y | 55 | +31.8 | +0.579 ±0.736 | +1.29 | n<100 screen ✓ |
| xauusd_friday_drift_long@v1 | -d1_uptrend | 10Y | 116 | +14.9 | +0.129 ±0.401 | +0.53 |  |
| xauusd_friday_drift_long@v1 | +d1_mom12_with | 5Y | 190 | +21.4 | +0.113 ±0.285 | +0.65 |  |
| xauusd_friday_drift_long@v1 | +d1_mom12_with | 10Y | 332 | +6.4 | +0.019 ±0.199 | +0.16 |  |
| xauusd_friday_drift_long@v1 | -d1_mom12_with | 5Y | 63 | +32.5 | +0.516 ±0.587 | +1.43 | n<100 screen ✓ |
| xauusd_friday_drift_long@v1 | -d1_mom12_with | 10Y | 125 | +48.1 | +0.385 ±0.392 | +1.60 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 5Y | 253 | +53.9 | +0.213 ±0.259 | 1.29 | 28.3 |  |
| xauusd_friday_drift_long@v1 | base | XAUUSD | H1 | 10Y | 507 | +60.1 | +0.119 ±0.175 | 1.157 | 44.1 |  |
| xauusd_friday_drift_long@v1 | +vol_calm | XAUUSD | H1 | 5Y | 74 | +29.7 | +0.401 ±0.582 | 1.547 | 17.4 | n<100 |
| xauusd_friday_drift_long@v1 | +vol_calm | XAUUSD | H1 | 10Y | 137 | +32.2 | +0.235 ±0.401 | 1.304 | 26.0 |  |
| xauusd_friday_drift_long@v1 | -vol_calm | XAUUSD | H1 | 5Y | 179 | +24.3 | +0.136 ±0.276 | 1.184 | 25.9 |  |
| xauusd_friday_drift_long@v1 | -vol_calm | XAUUSD | H1 | 10Y | 369 | +25.1 | +0.068 ±0.188 | 1.091 | 33.7 |  |
| xauusd_friday_drift_long@v1 | +vol_expanding | XAUUSD | H1 | 5Y | 46 | -24.2 | -0.526 ±0.305 | 0.395 | 24.2 | n<100 |
| xauusd_friday_drift_long@v1 | +vol_expanding | XAUUSD | H1 | 10Y | 108 | -16.5 | -0.153 ±0.312 | 0.807 | 28.5 |  |
| xauusd_friday_drift_long@v1 | -vol_expanding | XAUUSD | H1 | 5Y | 207 | +78.1 | +0.377 ±0.306 | 1.535 | 20.2 |  |
| xauusd_friday_drift_long@v1 | -vol_expanding | XAUUSD | H1 | 10Y | 398 | +73.8 | +0.185 ±0.205 | 1.248 | 29.1 |  |
| xauusd_friday_drift_long@v1 | +d1_uptrend | XAUUSD | H1 | 5Y | 198 | +22.1 | +0.112 ±0.260 | 1.149 | 30.5 |  |
| xauusd_friday_drift_long@v1 | +d1_uptrend | XAUUSD | H1 | 10Y | 351 | +39.1 | +0.111 ±0.195 | 1.148 | 30.5 |  |
| xauusd_friday_drift_long@v1 | -d1_uptrend | XAUUSD | H1 | 5Y | 55 | +31.8 | +0.579 ±0.736 | 1.851 | 16.7 | n<100 |
| xauusd_friday_drift_long@v1 | -d1_uptrend | XAUUSD | H1 | 10Y | 116 | +14.9 | +0.129 ±0.401 | 1.176 | 21.5 |  |
| xauusd_friday_drift_long@v1 | +d1_mom12_with | XAUUSD | H1 | 5Y | 190 | +21.4 | +0.113 ±0.285 | 1.151 | 26.8 |  |
| xauusd_friday_drift_long@v1 | +d1_mom12_with | XAUUSD | H1 | 10Y | 332 | +6.4 | +0.019 ±0.199 | 1.025 | 50.7 |  |
| xauusd_friday_drift_long@v1 | -d1_mom12_with | XAUUSD | H1 | 5Y | 63 | +32.5 | +0.516 ±0.587 | 1.747 | 17.7 | n<100 |
| xauusd_friday_drift_long@v1 | -d1_mom12_with | XAUUSD | H1 | 10Y | 125 | +48.1 | +0.385 ±0.392 | 1.547 | 17.7 |  |
