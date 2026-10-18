# JOB index-orb-year-strength | filter | index_orb@v2 | 2026-10-18 00:19 UTC | 21 runs in 169s
Q: Do index_orb v2's opening-range breaks earn more in quiet years, or against a strong year?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | 3Y | 508 | +65.9 | +0.130 ±0.157 | +1.36 | screen ✓ |
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | +2.06 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | +2.81 | screen ✓ |
| index_orb@v2 | +with05 | 3Y | 215 | +5.7 | +0.026 ±0.222 | +0.20 |  |
| index_orb@v2 | +with05 | 5Y | 322 | +49.0 | +0.152 ±0.191 | +1.31 | screen ✓ |
| index_orb@v2 | +with05 | 10Y | 593 | +103.5 | +0.175 ±0.145 | +1.97 | screen ✓ |
| index_orb@v2 | -with05 | 3Y | 293 | +60.2 | +0.205 ±0.219 | +1.54 | screen ✓ |
| index_orb@v2 | -with05 | 5Y | 538 | +83.2 | +0.155 ±0.160 | +1.59 | screen ✓ |
| index_orb@v2 | -with05 | 10Y | 923 | +159.3 | +0.173 ±0.128 | +2.22 | screen ✓ |
| index_orb@v2 | +quiet | 3Y | 80 | -0.5 | -0.006 ±0.408 | -0.03 | n<100 |
| index_orb@v2 | +quiet | 5Y | 232 | +11.9 | +0.051 ±0.239 | +0.35 |  |
| index_orb@v2 | +quiet | 10Y | 400 | +15.2 | +0.038 ±0.180 | +0.35 |  |
| index_orb@v2 | -quiet | 3Y | 428 | +66.4 | +0.155 ±0.171 | +1.50 | screen ✓ |
| index_orb@v2 | -quiet | 5Y | 628 | +120.3 | +0.192 ±0.143 | +2.19 | screen ✓ |
| index_orb@v2 | -quiet | 10Y | 1116 | +247.6 | +0.222 ±0.114 | +3.21 | screen ✓ |
| index_orb@v2 | +against05 | 3Y | 213 | +60.7 | +0.285 ±0.259 | +1.80 | screen ✓ |
| index_orb@v2 | +against05 | 5Y | 306 | +71.3 | +0.233 ±0.215 | +1.78 | screen ✓ |
| index_orb@v2 | +against05 | 10Y | 523 | +144.1 | +0.275 ±0.178 | +2.54 | screen ✓ |
| index_orb@v2 | -against05 | 3Y | 295 | +5.2 | +0.018 ±0.195 | +0.15 |  |
| index_orb@v2 | -against05 | 5Y | 554 | +60.9 | +0.110 ±0.149 | +1.21 | screen ✓ |
| index_orb@v2 | -against05 | 10Y | 993 | +118.7 | +0.120 ±0.113 | +1.74 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | NAS100 | M5 | 3Y | 508 | +65.9 | +0.130 ±0.157 | 1.183 | 23.5 |  |
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | +with05 | NAS100 | M5 | 3Y | 215 | +5.7 | +0.026 ±0.222 | 1.036 | 17.2 |  |
| index_orb@v2 | +with05 | NAS100 | M5 | 5Y | 322 | +49.0 | +0.152 ±0.191 | 1.215 | 17.2 |  |
| index_orb@v2 | +with05 | NAS100 | M5 | 10Y | 593 | +103.5 | +0.175 ±0.145 | 1.248 | 19.3 |  |
| index_orb@v2 | -with05 | NAS100 | M5 | 3Y | 293 | +60.2 | +0.205 ±0.219 | 1.294 | 12.4 |  |
| index_orb@v2 | -with05 | NAS100 | M5 | 5Y | 538 | +83.2 | +0.155 ±0.160 | 1.214 | 25.0 |  |
| index_orb@v2 | -with05 | NAS100 | M5 | 10Y | 923 | +159.3 | +0.173 ±0.128 | 1.235 | 35.9 |  |
| index_orb@v2 | +quiet | NAS100 | M5 | 3Y | 80 | -0.5 | -0.006 ±0.408 | 0.992 | 15.3 | n<100 |
| index_orb@v2 | +quiet | NAS100 | M5 | 5Y | 232 | +11.9 | +0.051 ±0.239 | 1.068 | 27.9 |  |
| index_orb@v2 | +quiet | NAS100 | M5 | 10Y | 400 | +15.2 | +0.038 ±0.180 | 1.05 | 33.5 |  |
| index_orb@v2 | -quiet | NAS100 | M5 | 3Y | 428 | +66.4 | +0.155 ±0.171 | 1.222 | 23.5 |  |
| index_orb@v2 | -quiet | NAS100 | M5 | 5Y | 628 | +120.3 | +0.192 ±0.143 | 1.273 | 23.5 |  |
| index_orb@v2 | -quiet | NAS100 | M5 | 10Y | 1116 | +247.6 | +0.222 ±0.114 | 1.313 | 29.3 |  |
| index_orb@v2 | +against05 | NAS100 | M5 | 3Y | 213 | +60.7 | +0.285 ±0.259 | 1.425 | 12.4 |  |
| index_orb@v2 | +against05 | NAS100 | M5 | 5Y | 306 | +71.3 | +0.233 ±0.215 | 1.334 | 19.6 |  |
| index_orb@v2 | +against05 | NAS100 | M5 | 10Y | 523 | +144.1 | +0.275 ±0.178 | 1.385 | 19.6 |  |
| index_orb@v2 | -against05 | NAS100 | M5 | 3Y | 295 | +5.2 | +0.018 ±0.195 | 1.024 | 19.8 |  |
| index_orb@v2 | -against05 | NAS100 | M5 | 5Y | 554 | +60.9 | +0.110 ±0.149 | 1.151 | 22.4 |  |
| index_orb@v2 | -against05 | NAS100 | M5 | 10Y | 993 | +118.7 | +0.120 ±0.113 | 1.165 | 33.6 |  |
