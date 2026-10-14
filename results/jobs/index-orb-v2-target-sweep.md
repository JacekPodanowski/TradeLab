# JOB index-orb-v2-target-sweep | sweep | index_orb@v2 | 2026-10-14 00:30 UTC | 8 runs in 81s
Q: Does index_orb@v2 earn more with a 2, 3, 5 or 10R target?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v2 | base (rr=10) | 5Y | 860 | +132.2 | +0.154 ±0.123 | screen ✓ |
| index_orb@v2 | base (rr=10) | 10Y | 1676 | +259.9 | +0.155 ±0.091 | screen ✓ |
| index_orb@v2 | rr=2 | 5Y | 860 | +43.2 | +0.050 ±0.078 | screen ✓ |
| index_orb@v2 | rr=2 | 10Y | 1677 | +36.7 | +0.022 ±0.054 |  |
| index_orb@v2 | rr=3 | 5Y | 860 | +66.0 | +0.077 ±0.093 | screen ✓ |
| index_orb@v2 | rr=3 | 10Y | 1677 | +61.0 | +0.036 ±0.065 | screen ✓ |
| index_orb@v2 | rr=5 | 5Y | 860 | +142.6 | +0.166 ±0.113 | screen ✓ |
| index_orb@v2 | rr=5 | 10Y | 1676 | +213.1 | +0.127 ±0.080 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base (rr=10) | NAS100 | M5 | 5Y | 860 | +132.2 | +0.154 ±0.123 | 1.214 | 26.1 |  |
| index_orb@v2 | base (rr=10) | NAS100 | M5 | 10Y | 1676 | +259.9 | +0.155 ±0.091 | 1.213 | 47.2 |  |
| index_orb@v2 | rr=2 | NAS100 | M5 | 5Y | 860 | +43.2 | +0.050 ±0.078 | 1.08 | 34.2 |  |
| index_orb@v2 | rr=2 | NAS100 | M5 | 10Y | 1677 | +36.7 | +0.022 ±0.054 | 1.035 | 49.4 |  |
| index_orb@v2 | rr=3 | NAS100 | M5 | 5Y | 860 | +66.0 | +0.077 ±0.093 | 1.112 | 41.7 |  |
| index_orb@v2 | rr=3 | NAS100 | M5 | 10Y | 1677 | +61.0 | +0.036 ±0.065 | 1.053 | 55.6 |  |
| index_orb@v2 | rr=5 | NAS100 | M5 | 5Y | 860 | +142.6 | +0.166 ±0.113 | 1.234 | 29.0 |  |
| index_orb@v2 | rr=5 | NAS100 | M5 | 10Y | 1676 | +213.1 | +0.127 ±0.080 | 1.177 | 41.4 |  |
