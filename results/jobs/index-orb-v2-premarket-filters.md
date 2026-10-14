# JOB index-orb-v2-premarket-filters | filter | index_orb@v2 | 2026-10-14 12:34 UTC | 10 runs in 80s
Q: Does index_orb@v2 do better when the opening bar agrees with the overnight gap, or with the D1 EMA 20?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v2 | base | 5Y | 860 | +132.2 | +0.154 ±0.123 | screen ✓ |
| index_orb@v2 | base | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| index_orb@v2 | +with_gap | 5Y | 409 | +70.7 | +0.173 ±0.175 | screen ✓ |
| index_orb@v2 | +with_gap | 10Y | 801 | +137.5 | +0.172 ±0.129 | screen ✓ |
| index_orb@v2 | -with_gap | 5Y | 451 | +61.6 | +0.136 ±0.173 | screen ✓ |
| index_orb@v2 | -with_gap | 10Y | 876 | +121.4 | +0.139 ±0.128 | screen ✓ |
| index_orb@v2 | +with_d1_trend | 5Y | 460 | +51.6 | +0.112 ±0.162 | screen ✓ |
| index_orb@v2 | +with_d1_trend | 10Y | 886 | +149.3 | +0.169 ±0.123 | screen ✓ |
| index_orb@v2 | -with_d1_trend | 5Y | 400 | +80.6 | +0.201 ±0.188 | screen ✓ |
| index_orb@v2 | -with_d1_trend | 10Y | 790 | +110.6 | +0.140 ±0.134 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | +with_gap | NAS100 | M5 | 5Y | 409 | +70.7 | +0.173 ±0.175 | 1.242 | 21.1 |  |
| index_orb@v2 | +with_gap | NAS100 | M5 | 10Y | 801 | +137.5 | +0.172 ±0.129 | 1.238 | 34.3 |  |
| index_orb@v2 | -with_gap | NAS100 | M5 | 5Y | 451 | +61.6 | +0.136 ±0.173 | 1.189 | 24.6 |  |
| index_orb@v2 | -with_gap | NAS100 | M5 | 10Y | 876 | +121.4 | +0.139 ±0.128 | 1.19 | 47.6 |  |
| index_orb@v2 | +with_d1_trend | NAS100 | M5 | 5Y | 460 | +51.6 | +0.112 ±0.162 | 1.154 | 37.3 |  |
| index_orb@v2 | +with_d1_trend | NAS100 | M5 | 10Y | 886 | +149.3 | +0.169 ±0.123 | 1.233 | 40.5 |  |
| index_orb@v2 | -with_d1_trend | NAS100 | M5 | 5Y | 400 | +80.6 | +0.201 ±0.188 | 1.286 | 19.5 |  |
| index_orb@v2 | -with_d1_trend | NAS100 | M5 | 10Y | 790 | +110.6 | +0.140 ±0.134 | 1.192 | 28.6 |  |
