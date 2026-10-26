# JOB auto-regime-band_ibs_daily_reversion-v1 | filter | band_ibs_daily_reversion@v1 | 2026-10-26 19:38 UTC | 36 runs in 245s
Q: Does band_ibs_daily_reversion@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | 5Y | 159 | +8.8 | +0.055 ±0.041 | +1.75 | screen ✓ |
| band_ibs_daily_reversion@v1 | base | 10Y | 289 | +10.8 | +0.037 ±0.032 | +1.57 | screen ✓ |
| band_ibs_daily_reversion@v1 | +vol_calm | 5Y | 13 | +2.1 | +0.162 ±0.063 | +2.30 | n<100 |
| band_ibs_daily_reversion@v1 | +vol_calm | 10Y | 19 | +2.2 | +0.115 ±0.068 | +2.05 | n<100 |
| band_ibs_daily_reversion@v1 | -vol_calm | 5Y | 158 | +8.8 | +0.055 ±0.042 | +1.75 | screen ✓ |
| band_ibs_daily_reversion@v1 | -vol_calm | 10Y | 286 | +10.6 | +0.037 ±0.033 | +1.54 | screen ✓ |
| band_ibs_daily_reversion@v1 | +vol_expanding | 5Y | 129 | +6.7 | +0.052 ±0.048 | +1.40 | screen ✓ |
| band_ibs_daily_reversion@v1 | +vol_expanding | 10Y | 250 | +10.2 | +0.041 ±0.035 | +1.56 | screen ✓ |
| band_ibs_daily_reversion@v1 | -vol_expanding | 5Y | 62 | +5.2 | +0.085 ±0.052 | +2.36 | n<100 screen ✓ |
| band_ibs_daily_reversion@v1 | -vol_expanding | 10Y | 88 | +3.7 | +0.042 ±0.052 | +1.22 | n<100 screen ✓ |
| band_ibs_daily_reversion@v1 | +d1_uptrend | 5Y | 78 | +2.3 | +0.030 ±0.064 | +0.64 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_uptrend | 10Y | 171 | +3.1 | +0.018 ±0.045 | +0.56 |  |
| band_ibs_daily_reversion@v1 | -d1_uptrend | 5Y | 82 | +5.4 | +0.066 ±0.052 | +1.55 | n<100 screen ✓ |
| band_ibs_daily_reversion@v1 | -d1_uptrend | 10Y | 114 | +4.6 | +0.040 ±0.047 | +1.15 | screen ✓ |
| band_ibs_daily_reversion@v1 | +d1_mom12_with | 5Y | 101 | +4.6 | +0.046 ±0.055 | +1.16 | screen ✓ |
| band_ibs_daily_reversion@v1 | +d1_mom12_with | 10Y | 209 | +2.8 | +0.013 ±0.042 | +0.45 |  |
| band_ibs_daily_reversion@v1 | -d1_mom12_with | 5Y | 48 | +4.4 | +0.092 ±0.059 | +1.90 | n<100 screen ✓ |
| band_ibs_daily_reversion@v1 | -d1_mom12_with | 10Y | 69 | +4.5 | +0.065 ±0.055 | +1.68 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | base | NAS100 | H4 | 5Y | 82 | +5.0 | +0.061 ±0.051 | 1.806 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | base | NAS100 | H4 | 10Y | 152 | +9.0 | +0.059 ±0.041 | 1.716 | 2.3 |  |
| band_ibs_daily_reversion@v1 | base | US500 | H4 | 5Y | 77 | +3.8 | +0.050 ±0.066 | 1.479 | 1.9 | n<100 |
| band_ibs_daily_reversion@v1 | base | US500 | H4 | 10Y | 137 | +1.9 | +0.014 ±0.051 | 1.111 | 4.4 |  |
| band_ibs_daily_reversion@v1 | +vol_calm | NAS100 | H4 | 5Y | 8 | +1.7 | +0.208 ±0.067 | 315.075 | 0.0 | n<100 |
| band_ibs_daily_reversion@v1 | +vol_calm | NAS100 | H4 | 10Y | 12 | +1.6 | +0.135 ±0.096 | 4.801 | 0.4 | n<100 |
| band_ibs_daily_reversion@v1 | +vol_calm | US500 | H4 | 5Y | 5 | +0.4 | +0.088 ±0.112 | 4.776 | 0.1 | n<100 |
| band_ibs_daily_reversion@v1 | +vol_calm | US500 | H4 | 10Y | 7 | +0.6 | +0.081 ±0.088 | 4.322 | 0.1 | n<100 |
| band_ibs_daily_reversion@v1 | -vol_calm | NAS100 | H4 | 5Y | 81 | +4.7 | +0.058 ±0.052 | 1.754 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | -vol_calm | NAS100 | H4 | 10Y | 150 | +8.5 | +0.056 ±0.041 | 1.683 | 2.1 |  |
| band_ibs_daily_reversion@v1 | -vol_calm | US500 | H4 | 5Y | 77 | +4.1 | +0.053 ±0.066 | 1.519 | 1.8 | n<100 |
| band_ibs_daily_reversion@v1 | -vol_calm | US500 | H4 | 10Y | 136 | +2.1 | +0.016 ±0.051 | 1.127 | 4.4 |  |
| band_ibs_daily_reversion@v1 | +vol_expanding | NAS100 | H4 | 5Y | 63 | +2.5 | +0.040 ±0.066 | 1.41 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | +vol_expanding | NAS100 | H4 | 10Y | 128 | +7.1 | +0.056 ±0.046 | 1.629 | 1.5 |  |
| band_ibs_daily_reversion@v1 | +vol_expanding | US500 | H4 | 5Y | 66 | +4.2 | +0.064 ±0.070 | 1.677 | 1.9 | n<100 |
| band_ibs_daily_reversion@v1 | +vol_expanding | US500 | H4 | 10Y | 122 | +3.1 | +0.025 ±0.054 | 1.222 | 3.7 |  |
| band_ibs_daily_reversion@v1 | -vol_expanding | NAS100 | H4 | 5Y | 38 | +4.0 | +0.105 ±0.056 | 3.352 | 0.7 | n<100 |
| band_ibs_daily_reversion@v1 | -vol_expanding | NAS100 | H4 | 10Y | 53 | +3.9 | +0.073 ±0.059 | 2.056 | 1.8 | n<100 |
| band_ibs_daily_reversion@v1 | -vol_expanding | US500 | H4 | 5Y | 24 | +1.2 | +0.052 ±0.101 | 1.623 | 1.0 | n<100 |
| band_ibs_daily_reversion@v1 | -vol_expanding | US500 | H4 | 10Y | 35 | -0.2 | -0.005 ±0.093 | 0.956 | 2.6 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_uptrend | NAS100 | H4 | 5Y | 42 | +1.1 | +0.026 ±0.074 | 1.279 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_uptrend | NAS100 | H4 | 10Y | 91 | +3.2 | +0.035 ±0.055 | 1.353 | 2.2 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_uptrend | US500 | H4 | 5Y | 36 | +1.2 | +0.034 ±0.111 | 1.251 | 2.9 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_uptrend | US500 | H4 | 10Y | 80 | -0.1 | -0.001 ±0.074 | 0.995 | 5.0 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_uptrend | NAS100 | H4 | 5Y | 44 | +4.0 | +0.091 ±0.069 | 2.461 | 1.0 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_uptrend | NAS100 | H4 | 10Y | 58 | +4.5 | +0.078 ±0.063 | 2.124 | 1.0 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_uptrend | US500 | H4 | 5Y | 38 | +1.4 | +0.036 ±0.081 | 1.425 | 1.3 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_uptrend | US500 | H4 | 10Y | 56 | +0.0 | +0.001 ±0.069 | 1.007 | 1.8 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_mom12_with | NAS100 | H4 | 5Y | 56 | +1.9 | +0.034 ±0.066 | 1.371 | 1.5 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_mom12_with | NAS100 | H4 | 10Y | 111 | +2.7 | +0.024 ±0.051 | 1.23 | 3.5 |  |
| band_ibs_daily_reversion@v1 | +d1_mom12_with | US500 | H4 | 5Y | 45 | +2.7 | +0.061 ±0.093 | 1.555 | 1.8 | n<100 |
| band_ibs_daily_reversion@v1 | +d1_mom12_with | US500 | H4 | 10Y | 98 | +0.2 | +0.002 ±0.067 | 1.011 | 4.4 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_mom12_with | NAS100 | H4 | 5Y | 26 | +2.9 | +0.112 ±0.069 | 3.85 | 0.4 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_mom12_with | NAS100 | H4 | 10Y | 32 | +3.3 | +0.103 ±0.068 | 2.918 | 0.5 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_mom12_with | US500 | H4 | 5Y | 22 | +1.5 | +0.069 ±0.102 | 2.056 | 0.5 | n<100 |
| band_ibs_daily_reversion@v1 | -d1_mom12_with | US500 | H4 | 10Y | 37 | +1.2 | +0.033 ±0.083 | 1.382 | 1.2 | n<100 |
