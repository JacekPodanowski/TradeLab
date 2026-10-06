# JOB index-orb-range-stress | sweep | index_orb@v1 | 2026-10-06 07:36 UTC | 6 runs in 636s
Q: Under 3 points of NAS100 slippage a fill, does index_orb with a 15- or 30-minute opening range survive where the 5-minute one doesn't?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
costs stressed (over config/costs.yaml): NAS100 slippage 3
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base (range_minutes=5) | 5Y | 868 | +22.7 | +0.026 ±0.115 |  |
| index_orb@v1 | base (range_minutes=5) | 10Y | 1687 | -93.3 | -0.055 ±0.082 |  |
| index_orb@v1 | range_minutes=15 | 5Y | 942 | +103.3 | +0.110 ±0.097 | screen ✓ |
| index_orb@v1 | range_minutes=15 | 10Y | 1864 | -151.1 | -0.081 ±0.063 |  |
| index_orb@v1 | range_minutes=30 | 5Y | 979 | +20.5 | +0.021 ±0.075 |  |
| index_orb@v1 | range_minutes=30 | 10Y | 1945 | -205.6 | -0.106 ±0.051 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base (range_minutes=5) | NAS100 | M5 | 5Y | 868 | +22.7 | +0.026 ±0.115 | 1.034 | 52.6 |  |
| index_orb@v1 | base (range_minutes=5) | NAS100 | M5 | 10Y | 1687 | -93.3 | -0.055 ±0.082 | 0.931 | 163.7 |  |
| index_orb@v1 | range_minutes=15 | NAS100 | M5 | 5Y | 942 | +103.3 | +0.110 ±0.097 | 1.173 | 52.6 |  |
| index_orb@v1 | range_minutes=15 | NAS100 | M5 | 10Y | 1864 | -151.1 | -0.081 ±0.063 | 0.883 | 262.8 |  |
| index_orb@v1 | range_minutes=30 | NAS100 | M5 | 5Y | 979 | +20.5 | +0.021 ±0.075 | 1.038 | 35.7 |  |
| index_orb@v1 | range_minutes=30 | NAS100 | M5 | 10Y | 1945 | -205.6 | -0.106 ±0.051 | 0.826 | 260.8 |  |
