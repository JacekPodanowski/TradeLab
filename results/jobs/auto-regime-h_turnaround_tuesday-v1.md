# JOB auto-regime-h_turnaround_tuesday-v1 | filter | h_turnaround_tuesday@v1 | 2026-10-26 20:02 UTC | 36 runs in 325s
Q: Does h_turnaround_tuesday@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | 5Y | 171 | +17.6 | +0.103 ±0.068 | +1.92 | screen ✓ |
| h_turnaround_tuesday@v1 | base | 10Y | 350 | +23.1 | +0.066 ±0.048 | +1.81 | screen ✓ |
| h_turnaround_tuesday@v1 | +vol_calm | 5Y | 50 | +7.4 | +0.148 ±0.138 | +1.45 | n<100 screen ✓ |
| h_turnaround_tuesday@v1 | +vol_calm | 10Y | 100 | +9.9 | +0.099 ±0.090 | +1.56 | screen ✓ |
| h_turnaround_tuesday@v1 | -vol_calm | 5Y | 120 | +10.0 | +0.083 ±0.078 | +1.39 | screen ✓ |
| h_turnaround_tuesday@v1 | -vol_calm | 10Y | 246 | +12.2 | +0.050 ±0.058 | +1.16 | screen ✓ |
| h_turnaround_tuesday@v1 | +vol_expanding | 5Y | 56 | +3.0 | +0.053 ±0.110 | +0.64 | n<100 |
| h_turnaround_tuesday@v1 | +vol_expanding | 10Y | 127 | +8.2 | +0.065 ±0.082 | +1.08 | screen ✓ |
| h_turnaround_tuesday@v1 | -vol_expanding | 5Y | 114 | +14.5 | +0.127 ±0.087 | +1.84 | screen ✓ |
| h_turnaround_tuesday@v1 | -vol_expanding | 10Y | 219 | +14.0 | +0.064 ±0.061 | +1.41 | screen ✓ |
| h_turnaround_tuesday@v1 | +d1_uptrend | 5Y | 97 | +4.8 | +0.050 ±0.093 | +0.71 | n<100 screen ✓ |
| h_turnaround_tuesday@v1 | +d1_uptrend | 10Y | 231 | +3.1 | +0.013 ±0.061 | +0.30 |  |
| h_turnaround_tuesday@v1 | -d1_uptrend | 5Y | 59 | +12.1 | +0.206 ±0.105 | +2.24 | n<100 screen ✓ |
| h_turnaround_tuesday@v1 | -d1_uptrend | 10Y | 89 | +15.8 | +0.178 ±0.090 | +2.35 | n<100 screen ✓ |
| h_turnaround_tuesday@v1 | +d1_mom12_with | 5Y | 103 | +7.6 | +0.073 ±0.087 | +1.13 | screen ✓ |
| h_turnaround_tuesday@v1 | +d1_mom12_with | 10Y | 252 | +6.9 | +0.027 ±0.057 | +0.65 |  |
| h_turnaround_tuesday@v1 | -d1_mom12_with | 5Y | 47 | +7.6 | +0.163 ±0.137 | +1.39 | n<100 screen ✓ |
| h_turnaround_tuesday@v1 | -d1_mom12_with | 10Y | 61 | +12.7 | +0.207 ±0.117 | +2.07 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| h_turnaround_tuesday@v1 | base | NAS100 | H4 | 5Y | 85 | +11.0 | +0.129 ±0.096 | 1.836 | 2.6 | n<100 |
| h_turnaround_tuesday@v1 | base | NAS100 | H4 | 10Y | 172 | +16.0 | +0.093 ±0.069 | 1.525 | 3.2 |  |
| h_turnaround_tuesday@v1 | base | US500 | H4 | 5Y | 86 | +6.6 | +0.077 ±0.097 | 1.433 | 2.8 | n<100 |
| h_turnaround_tuesday@v1 | base | US500 | H4 | 10Y | 178 | +7.1 | +0.040 ±0.067 | 1.209 | 5.9 |  |
| h_turnaround_tuesday@v1 | +vol_calm | NAS100 | H4 | 5Y | 25 | +4.0 | +0.161 ±0.188 | 2.16 | 1.0 | n<100 |
| h_turnaround_tuesday@v1 | +vol_calm | NAS100 | H4 | 10Y | 43 | +5.8 | +0.134 ±0.144 | 1.861 | 3.0 | n<100 |
| h_turnaround_tuesday@v1 | +vol_calm | US500 | H4 | 5Y | 25 | +3.4 | +0.136 ±0.204 | 1.831 | 1.6 | n<100 |
| h_turnaround_tuesday@v1 | +vol_calm | US500 | H4 | 10Y | 57 | +4.2 | +0.073 ±0.114 | 1.472 | 1.7 | n<100 |
| h_turnaround_tuesday@v1 | -vol_calm | NAS100 | H4 | 5Y | 60 | +7.0 | +0.116 ±0.112 | 1.72 | 2.6 | n<100 |
| h_turnaround_tuesday@v1 | -vol_calm | NAS100 | H4 | 10Y | 127 | +9.8 | +0.077 ±0.080 | 1.413 | 2.9 |  |
| h_turnaround_tuesday@v1 | -vol_calm | US500 | H4 | 5Y | 60 | +3.1 | +0.051 ±0.111 | 1.273 | 2.3 | n<100 |
| h_turnaround_tuesday@v1 | -vol_calm | US500 | H4 | 10Y | 119 | +2.4 | +0.021 ±0.084 | 1.098 | 5.0 |  |
| h_turnaround_tuesday@v1 | +vol_expanding | NAS100 | H4 | 5Y | 25 | +2.1 | +0.085 ±0.155 | 1.555 | 1.0 | n<100 |
| h_turnaround_tuesday@v1 | +vol_expanding | NAS100 | H4 | 10Y | 64 | +5.9 | +0.091 ±0.111 | 1.503 | 1.4 | n<100 |
| h_turnaround_tuesday@v1 | +vol_expanding | US500 | H4 | 5Y | 31 | +0.8 | +0.027 ±0.156 | 1.139 | 2.0 | n<100 |
| h_turnaround_tuesday@v1 | +vol_expanding | US500 | H4 | 10Y | 63 | +2.4 | +0.038 ±0.120 | 1.178 | 3.0 | n<100 |
| h_turnaround_tuesday@v1 | -vol_expanding | NAS100 | H4 | 5Y | 60 | +8.9 | +0.148 ±0.120 | 1.953 | 1.8 | n<100 |
| h_turnaround_tuesday@v1 | -vol_expanding | NAS100 | H4 | 10Y | 106 | +9.7 | +0.092 ±0.091 | 1.517 | 4.2 |  |
| h_turnaround_tuesday@v1 | -vol_expanding | US500 | H4 | 5Y | 54 | +5.6 | +0.104 ±0.126 | 1.602 | 2.5 | n<100 |
| h_turnaround_tuesday@v1 | -vol_expanding | US500 | H4 | 10Y | 113 | +4.3 | +0.038 ±0.081 | 1.207 | 3.9 |  |
| h_turnaround_tuesday@v1 | +d1_uptrend | NAS100 | H4 | 5Y | 57 | +3.6 | +0.063 ±0.120 | 1.338 | 2.6 | n<100 |
| h_turnaround_tuesday@v1 | +d1_uptrend | NAS100 | H4 | 10Y | 118 | +2.1 | +0.018 ±0.086 | 1.083 | 4.0 |  |
| h_turnaround_tuesday@v1 | +d1_uptrend | US500 | H4 | 5Y | 40 | +1.3 | +0.031 ±0.150 | 1.148 | 2.8 | n<100 |
| h_turnaround_tuesday@v1 | +d1_uptrend | US500 | H4 | 10Y | 113 | +1.0 | +0.009 ±0.087 | 1.041 | 6.2 |  |
| h_turnaround_tuesday@v1 | -d1_uptrend | NAS100 | H4 | 5Y | 28 | +7.4 | +0.265 ±0.150 | 3.874 | 1.2 | n<100 |
| h_turnaround_tuesday@v1 | -d1_uptrend | NAS100 | H4 | 10Y | 41 | +10.6 | +0.258 ±0.124 | 3.605 | 1.5 | n<100 |
| h_turnaround_tuesday@v1 | -d1_uptrend | US500 | H4 | 5Y | 31 | +4.7 | +0.152 ±0.148 | 2.234 | 2.5 | n<100 |
| h_turnaround_tuesday@v1 | -d1_uptrend | US500 | H4 | 10Y | 48 | +5.3 | +0.110 ±0.129 | 1.69 | 2.5 | n<100 |
| h_turnaround_tuesday@v1 | +d1_mom12_with | NAS100 | H4 | 5Y | 60 | +6.2 | +0.104 ±0.113 | 1.61 | 2.6 | n<100 |
| h_turnaround_tuesday@v1 | +d1_mom12_with | NAS100 | H4 | 10Y | 127 | +4.5 | +0.036 ±0.082 | 1.172 | 3.8 |  |
| h_turnaround_tuesday@v1 | +d1_mom12_with | US500 | H4 | 5Y | 43 | +1.3 | +0.031 ±0.136 | 1.158 | 2.8 | n<100 |
| h_turnaround_tuesday@v1 | +d1_mom12_with | US500 | H4 | 10Y | 125 | +2.3 | +0.019 ±0.081 | 1.089 | 5.2 |  |
| h_turnaround_tuesday@v1 | -d1_mom12_with | NAS100 | H4 | 5Y | 25 | +4.8 | +0.190 ±0.181 | 2.629 | 1.2 | n<100 |
| h_turnaround_tuesday@v1 | -d1_mom12_with | NAS100 | H4 | 10Y | 30 | +8.0 | +0.266 ±0.159 | 3.736 | 1.2 | n<100 |
| h_turnaround_tuesday@v1 | -d1_mom12_with | US500 | H4 | 5Y | 22 | +2.9 | +0.131 ±0.214 | 1.757 | 2.5 | n<100 |
| h_turnaround_tuesday@v1 | -d1_mom12_with | US500 | H4 | 10Y | 31 | +4.7 | +0.150 ±0.173 | 1.962 | 2.5 | n<100 |
