# JOB index-orb-v2-range-sweep | sweep | index_orb@v2 | 2026-10-14 00:29 UTC | 6 runs in 69s
Q: Does index_orb@v2 earn more with a 5, 15 or 30-minute opening range?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v2 | base (range_minutes=5) | 5Y | 860 | +132.2 | +0.154 ±0.123 | screen ✓ |
| index_orb@v2 | base (range_minutes=5) | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| index_orb@v2 | range_minutes=15 | 5Y | 939 | +194.4 | +0.207 ±0.102 | screen ✓ |
| index_orb@v2 | range_minutes=15 | 10Y | 1861 | +138.9 | +0.075 ±0.068 | screen ✓ |
| index_orb@v2 | range_minutes=30 | 5Y | 978 | +92.5 | +0.095 ±0.078 | screen ✓ |
| index_orb@v2 | range_minutes=30 | 10Y | 1943 | +51.5 | +0.027 ±0.055 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base (range_minutes=5) | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base (range_minutes=5) | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | range_minutes=15 | NAS100 | M5 | 5Y | 939 | +194.4 | +0.207 ±0.102 | 1.343 | 28.2 |  |
| index_orb@v2 | range_minutes=15 | NAS100 | M5 | 10Y | 1861 | +138.9 | +0.075 ±0.068 | 1.117 | 66.5 |  |
| index_orb@v2 | range_minutes=30 | NAS100 | M5 | 5Y | 978 | +92.5 | +0.095 ±0.078 | 1.18 | 20.7 |  |
| index_orb@v2 | range_minutes=30 | NAS100 | M5 | 10Y | 1943 | +51.5 | +0.027 ±0.055 | 1.048 | 60.5 |  |
