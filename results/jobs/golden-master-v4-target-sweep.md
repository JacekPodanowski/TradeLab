# JOB golden-master-v4-target-sweep | sweep | golden_master@v4 | 2026-10-13 12:42 UTC | 8 runs in 30s
Q: Does golden_master@v4 earn more with a 2, 2.5, 3 or 4R target?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v4 | base (rr=3.0) | 5Y | 231 | +50.8 | +0.220 ±0.177 | screen ✓ |
| golden_master@v4 | base (rr=3.0) | 10Y | 436 | +26.7 | +0.061 ±0.124 |  |
| golden_master@v4 | rr=2.0 | 5Y | 232 | +24.5 | +0.105 ±0.144 | screen ✓ |
| golden_master@v4 | rr=2.0 | 10Y | 438 | -7.6 | -0.017 ±0.103 |  |
| golden_master@v4 | rr=2.5 | 5Y | 232 | +42.9 | +0.185 ±0.162 | screen ✓ |
| golden_master@v4 | rr=2.5 | 10Y | 437 | +9.0 | +0.021 ±0.114 |  |
| golden_master@v4 | rr=4.0 | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v4 | rr=4.0 | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v4 | base (rr=3.0) | XAUUSD | H1 | 5Y | 231 | +50.8 | +0.220 ±0.177 | 1.371 | 12.1 |  |
| golden_master@v4 | base (rr=3.0) | XAUUSD | H1 | 10Y | 436 | +26.7 | +0.061 ±0.124 | 1.095 | 48.5 |  |
| golden_master@v4 | rr=2.0 | XAUUSD | H1 | 5Y | 232 | +24.5 | +0.105 ±0.144 | 1.184 | 13.5 |  |
| golden_master@v4 | rr=2.0 | XAUUSD | H1 | 10Y | 438 | -7.6 | -0.017 ±0.103 | 0.972 | 56.4 |  |
| golden_master@v4 | rr=2.5 | XAUUSD | H1 | 5Y | 232 | +42.9 | +0.185 ±0.162 | 1.317 | 12.6 |  |
| golden_master@v4 | rr=2.5 | XAUUSD | H1 | 10Y | 437 | +9.0 | +0.021 ±0.114 | 1.032 | 51.3 |  |
| golden_master@v4 | rr=4.0 | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v4 | rr=4.0 | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
