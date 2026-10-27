# JOB er-strength-index-orb | filter | index_orb@v6 | 2026-10-27 07:28 UTC | 15 runs in 184s
Q: Does a stricter or slower efficiency gate lift index_orb v6?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| index_orb@v6 | base | 3Y | 257 | +89.7 | +0.349 ±0.234 | +2.44 | screen ✓ |
| index_orb@v6 | base | 5Y | 400 | +127.8 | +0.319 ±0.184 | +2.84 | screen ✓ |
| index_orb@v6 | base | 10Y | 706 | +229.2 | +0.325 ±0.146 | +3.63 | screen ✓ |
| index_orb@v6 | +er04 | 3Y | 195 | +75.6 | +0.388 ±0.271 | +2.33 | screen ✓ |
| index_orb@v6 | +er04 | 5Y | 297 | +106.0 | +0.357 ±0.213 | +2.73 | screen ✓ |
| index_orb@v6 | +er04 | 10Y | 526 | +168.0 | +0.319 ±0.166 | +3.14 | screen ✓ |
| index_orb@v6 | -er04 | 3Y | 62 | +14.1 | +0.228 ±0.462 | +0.81 | n<100 |
| index_orb@v6 | -er04 | 5Y | 103 | +21.8 | +0.212 ±0.365 | +0.96 | screen ✓ |
| index_orb@v6 | -er04 | 10Y | 180 | +61.2 | +0.340 ±0.303 | +1.83 | screen ✓ |
| index_orb@v6 | +erl03 | 3Y | 138 | +104.1 | +0.754 ±0.355 | +3.38 | screen ✓ |
| index_orb@v6 | +erl03 | 5Y | 223 | +143.5 | +0.643 ±0.267 | +3.85 | screen ✓ |
| index_orb@v6 | +erl03 | 10Y | 396 | +195.5 | +0.494 ±0.204 | +3.91 | screen ✓ |
| index_orb@v6 | -erl03 | 3Y | 119 | -14.4 | -0.121 ±0.277 | -0.72 |  |
| index_orb@v6 | -erl03 | 5Y | 177 | -15.7 | -0.089 ±0.234 | -0.62 |  |
| index_orb@v6 | -erl03 | 10Y | 310 | +33.7 | +0.109 ±0.205 | +0.87 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v6 | base | NAS100 | M5 | 3Y | 257 | +89.7 | +0.349 ±0.234 | 1.531 | 21.5 |  |
| index_orb@v6 | base | NAS100 | M5 | 5Y | 400 | +127.8 | +0.319 ±0.184 | 1.476 | 23.1 |  |
| index_orb@v6 | base | NAS100 | M5 | 10Y | 706 | +229.2 | +0.325 ±0.146 | 1.475 | 23.1 |  |
| index_orb@v6 | +er04 | NAS100 | M5 | 3Y | 195 | +75.6 | +0.388 ±0.271 | 1.594 | 17.4 |  |
| index_orb@v6 | +er04 | NAS100 | M5 | 5Y | 297 | +106.0 | +0.357 ±0.213 | 1.54 | 22.5 |  |
| index_orb@v6 | +er04 | NAS100 | M5 | 10Y | 526 | +168.0 | +0.319 ±0.166 | 1.468 | 22.5 |  |
| index_orb@v6 | -er04 | NAS100 | M5 | 3Y | 62 | +14.1 | +0.228 ±0.462 | 1.339 | 10.5 | n<100 |
| index_orb@v6 | -er04 | NAS100 | M5 | 5Y | 103 | +21.8 | +0.212 ±0.365 | 1.302 | 10.7 |  |
| index_orb@v6 | -er04 | NAS100 | M5 | 10Y | 180 | +61.2 | +0.340 ±0.303 | 1.493 | 10.7 |  |
| index_orb@v6 | +erl03 | NAS100 | M5 | 3Y | 138 | +104.1 | +0.754 ±0.355 | 2.29 | 6.0 |  |
| index_orb@v6 | +erl03 | NAS100 | M5 | 5Y | 223 | +143.5 | +0.643 ±0.267 | 2.052 | 18.8 |  |
| index_orb@v6 | +erl03 | NAS100 | M5 | 10Y | 396 | +195.5 | +0.494 ±0.204 | 1.759 | 18.8 |  |
| index_orb@v6 | -erl03 | NAS100 | M5 | 3Y | 119 | -14.4 | -0.121 ±0.277 | 0.837 | 34.3 |  |
| index_orb@v6 | -erl03 | NAS100 | M5 | 5Y | 177 | -15.7 | -0.089 ±0.234 | 0.881 | 35.3 |  |
| index_orb@v6 | -erl03 | NAS100 | M5 | 10Y | 310 | +33.7 | +0.109 ±0.205 | 1.15 | 35.3 |  |
