# JOB golden-master-v4-target-high | sweep | golden_master@v7 | 2026-10-14 00:27 UTC | 8 runs in 34s
Q: Does golden_master@v7 earn more with a 3, 4, 5 or 6R target?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v7 | base (rr=4.0) | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base (rr=4.0) | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | rr=3.0 | 5Y | 231 | +50.8 | +0.220 ±0.177 | screen ✓ |
| golden_master@v7 | rr=3.0 | 10Y | 436 | +26.7 | +0.061 ±0.124 |  |
| golden_master@v7 | rr=5.0 | 5Y | 226 | +72.0 | +0.319 ±0.222 | screen ✓ |
| golden_master@v7 | rr=5.0 | 10Y | 430 | +47.5 | +0.110 ±0.151 | screen ✓ |
| golden_master@v7 | rr=6.0 | 5Y | 226 | +77.4 | +0.342 ±0.236 | screen ✓ |
| golden_master@v7 | rr=6.0 | 10Y | 430 | +58.7 | +0.137 ±0.161 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v7 | base (rr=4.0) | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base (rr=4.0) | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | rr=3.0 | XAUUSD | H1 | 5Y | 231 | +50.8 | +0.220 ±0.177 | 1.371 | 12.1 |  |
| golden_master@v7 | rr=3.0 | XAUUSD | H1 | 10Y | 436 | +26.7 | +0.061 ±0.124 | 1.095 | 48.5 |  |
| golden_master@v7 | rr=5.0 | XAUUSD | H1 | 5Y | 226 | +72.0 | +0.319 ±0.222 | 1.53 | 11.5 |  |
| golden_master@v7 | rr=5.0 | XAUUSD | H1 | 10Y | 430 | +47.5 | +0.110 ±0.151 | 1.167 | 46.9 |  |
| golden_master@v7 | rr=6.0 | XAUUSD | H1 | 5Y | 226 | +77.4 | +0.342 ±0.236 | 1.567 | 11.5 |  |
| golden_master@v7 | rr=6.0 | XAUUSD | H1 | 10Y | 430 | +58.7 | +0.137 ±0.161 | 1.206 | 42.7 |  |
