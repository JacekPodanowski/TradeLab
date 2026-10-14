# JOB golden-master-v8-target-top | sweep | golden_master@v8 | 2026-10-14 12:33 UTC | 8 runs in 27s
Q: Does golden_master@v8 earn more with a 6, 8, 10 or 12R target?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v8 | base (rr=6.0) | 5Y | 226 | +77.4 | +0.342 ±0.236 | screen ✓ |
| golden_master@v8 | base (rr=6.0) | 10Y | 430 | +58.7 | +0.137 ±0.161 | screen ✓ |
| golden_master@v8 | rr=8.0 | 5Y | 226 | +96.0 | +0.425 ±0.262 | screen ✓ |
| golden_master@v8 | rr=8.0 | 10Y | 429 | +72.8 | +0.170 ±0.174 | screen ✓ |
| golden_master@v8 | rr=10.0 | 5Y | 226 | +63.7 | +0.282 ±0.244 | screen ✓ |
| golden_master@v8 | rr=10.0 | 10Y | 429 | +38.8 | +0.090 ±0.167 | screen ✓ |
| golden_master@v8 | rr=12.0 | 5Y | 226 | +60.4 | +0.267 ±0.240 | screen ✓ |
| golden_master@v8 | rr=12.0 | 10Y | 429 | +41.6 | +0.097 ±0.170 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v8 | base (rr=6.0) | XAUUSD | H1 | 5Y | 226 | +77.4 | +0.342 ±0.236 | 1.567 | 11.5 |  |
| golden_master@v8 | base (rr=6.0) | XAUUSD | H1 | 10Y | 430 | +58.7 | +0.137 ±0.161 | 1.206 | 42.7 |  |
| golden_master@v8 | rr=8.0 | XAUUSD | H1 | 5Y | 226 | +96.0 | +0.425 ±0.262 | 1.704 | 11.5 |  |
| golden_master@v8 | rr=8.0 | XAUUSD | H1 | 10Y | 429 | +72.8 | +0.170 ±0.174 | 1.256 | 53.0 |  |
| golden_master@v8 | rr=10.0 | XAUUSD | H1 | 5Y | 226 | +63.7 | +0.282 ±0.244 | 1.463 | 14.5 |  |
| golden_master@v8 | rr=10.0 | XAUUSD | H1 | 10Y | 429 | +38.8 | +0.090 ±0.167 | 1.136 | 55.9 |  |
| golden_master@v8 | rr=12.0 | XAUUSD | H1 | 5Y | 226 | +60.4 | +0.267 ±0.240 | 1.439 | 14.5 |  |
| golden_master@v8 | rr=12.0 | XAUUSD | H1 | 10Y | 429 | +41.6 | +0.097 ±0.170 | 1.145 | 54.3 |  |
