# JOB usdjpy-spx-rebound-regime | filter | usdjpy_spx_selloff_rebound@v1 | 2026-10-28 01:23 UTC | 15 runs in 110s
Q: Does the dollar-yen year or calm daily ranges sort usdjpy_spx_selloff_rebound v1?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | 3Y | 179 | +22.3 | +0.125 ±0.161 | +1.27 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | base | 5Y | 311 | +19.5 | +0.063 ±0.118 | +0.87 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | base | 10Y | 593 | +42.8 | +0.072 ±0.087 | +1.36 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +y0 | 3Y | 138 | +19.9 | +0.144 ±0.190 | +1.25 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +y0 | 5Y | 270 | +17.1 | +0.063 ±0.128 | +0.81 |  |
| usdjpy_spx_selloff_rebound@v1 | +y0 | 10Y | 346 | +17.4 | +0.050 ±0.112 | +0.74 |  |
| usdjpy_spx_selloff_rebound@v1 | -y0 | 3Y | 41 | +2.4 | +0.057 ±0.296 | +0.32 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -y0 | 5Y | 41 | +2.4 | +0.057 ±0.296 | +0.32 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -y0 | 10Y | 189 | +18.4 | +0.098 ±0.157 | +1.02 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +calm | 3Y | 111 | +12.0 | +0.108 ±0.205 | +0.87 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +calm | 5Y | 146 | +4.7 | +0.032 ±0.176 | +0.30 |  |
| usdjpy_spx_selloff_rebound@v1 | +calm | 10Y | 349 | +15.5 | +0.044 ±0.114 | +0.64 |  |
| usdjpy_spx_selloff_rebound@v1 | -calm | 3Y | 68 | +10.3 | +0.152 ±0.262 | +0.95 | n<100 screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | -calm | 5Y | 165 | +14.8 | +0.090 ±0.159 | +0.93 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | -calm | 10Y | 219 | +22.4 | +0.102 ±0.139 | +1.21 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 3Y | 179 | +22.3 | +0.125 ±0.161 | 1.254 | 9.0 |  |
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 5Y | 311 | +19.5 | +0.063 ±0.118 | 1.124 | 20.3 |  |
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 10Y | 593 | +42.8 | +0.072 ±0.087 | 1.147 | 26.1 |  |
| usdjpy_spx_selloff_rebound@v1 | +y0 | USDJPY | H1 | 3Y | 138 | +19.9 | +0.144 ±0.190 | 1.288 | 9.0 |  |
| usdjpy_spx_selloff_rebound@v1 | +y0 | USDJPY | H1 | 5Y | 270 | +17.1 | +0.063 ±0.128 | 1.123 | 20.3 |  |
| usdjpy_spx_selloff_rebound@v1 | +y0 | USDJPY | H1 | 10Y | 346 | +17.4 | +0.050 ±0.112 | 1.098 | 20.3 |  |
| usdjpy_spx_selloff_rebound@v1 | -y0 | USDJPY | H1 | 3Y | 41 | +2.4 | +0.057 ±0.296 | 1.127 | 5.9 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -y0 | USDJPY | H1 | 5Y | 41 | +2.4 | +0.057 ±0.296 | 1.127 | 5.9 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -y0 | USDJPY | H1 | 10Y | 189 | +18.4 | +0.098 ±0.157 | 1.21 | 21.7 |  |
| usdjpy_spx_selloff_rebound@v1 | +calm | USDJPY | H1 | 3Y | 111 | +12.0 | +0.108 ±0.205 | 1.211 | 9.2 |  |
| usdjpy_spx_selloff_rebound@v1 | +calm | USDJPY | H1 | 5Y | 146 | +4.7 | +0.032 ±0.176 | 1.059 | 13.6 |  |
| usdjpy_spx_selloff_rebound@v1 | +calm | USDJPY | H1 | 10Y | 349 | +15.5 | +0.044 ±0.114 | 1.087 | 29.7 |  |
| usdjpy_spx_selloff_rebound@v1 | -calm | USDJPY | H1 | 3Y | 68 | +10.3 | +0.152 ±0.262 | 1.332 | 7.8 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -calm | USDJPY | H1 | 5Y | 165 | +14.8 | +0.090 ±0.159 | 1.188 | 14.5 |  |
| usdjpy_spx_selloff_rebound@v1 | -calm | USDJPY | H1 | 10Y | 219 | +22.4 | +0.102 ±0.139 | 1.215 | 14.5 |  |
