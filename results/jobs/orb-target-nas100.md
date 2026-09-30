# JOB orb-target-nas100 | sweep | index_orb@v1 | 2026-09-30 17:15 UTC | 4 runs in 81s
Q: Is index_orb's 10R target still best on NAS100 M5 after costs, against 2R, 3R and 5R?
read: mean R per trade ±95% interval (per trade); an edge shows only when the interval stays above 0; `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±95% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base (rr=10) | 1Y | 169 | +10.8 | +0.064 ±0.290 |  |
| index_orb@v1 | rr=2 | 1Y | 169 | +17.9 | +0.106 ±0.209 |  |
| index_orb@v1 | rr=3 | 1Y | 169 | +18.7 | +0.111 ±0.246 |  |
| index_orb@v1 | rr=5 | 1Y | 169 | +38.1 | +0.225 ±0.301 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±95% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base (rr=10) | NAS100 | M5 | 1Y | 169 | +10.8 | +0.064 ±0.290 | 1.094 | 16.4 |  |
| index_orb@v1 | rr=2 | NAS100 | M5 | 1Y | 169 | +17.9 | +0.106 ±0.209 | 1.176 | 9.7 |  |
| index_orb@v1 | rr=3 | NAS100 | M5 | 1Y | 169 | +18.7 | +0.111 ±0.246 | 1.171 | 13.2 |  |
| index_orb@v1 | rr=5 | NAS100 | M5 | 1Y | 169 | +38.1 | +0.225 ±0.301 | 1.341 | 16.4 |  |
