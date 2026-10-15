# JOB golden-master-v7-be-sweep | sweep | golden_master@v7 | 2026-10-15 00:42 UTC | 6 runs in 23s
Q: Does golden_master@v7 earn more with break-even at 1.0, 1.5 or 2.0R?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 2 variants besides the version itself: the best of 3 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| golden_master@v7 | base (be_at_r=1.5) | 5Y | 230 | +73.2 | +0.318 ±0.207 | screen ✓ |
| golden_master@v7 | base (be_at_r=1.5) | 10Y | 435 | +44.4 | +0.102 ±0.141 | screen ✓ |
| golden_master@v7 | be_at_r=1.0 | 5Y | 233 | +63.2 | +0.271 ±0.194 | screen ✓ |
| golden_master@v7 | be_at_r=1.0 | 10Y | 440 | +38.3 | +0.087 ±0.134 | screen ✓ |
| golden_master@v7 | be_at_r=2.0 | 5Y | 228 | +69.8 | +0.306 ±0.211 | screen ✓ |
| golden_master@v7 | be_at_r=2.0 | 10Y | 429 | +37.9 | +0.088 ±0.144 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v7 | base (be_at_r=1.5) | XAUUSD | H1 | 5Y | 230 | +73.2 | +0.318 ±0.207 | 1.533 | 12.2 |  |
| golden_master@v7 | base (be_at_r=1.5) | XAUUSD | H1 | 10Y | 435 | +44.4 | +0.102 ±0.141 | 1.156 | 52.0 |  |
| golden_master@v7 | be_at_r=1.0 | XAUUSD | H1 | 5Y | 233 | +63.2 | +0.271 ±0.194 | 1.496 | 11.4 |  |
| golden_master@v7 | be_at_r=1.0 | XAUUSD | H1 | 10Y | 440 | +38.3 | +0.087 ±0.134 | 1.145 | 44.7 |  |
| golden_master@v7 | be_at_r=2.0 | XAUUSD | H1 | 5Y | 228 | +69.8 | +0.306 ±0.211 | 1.484 | 12.2 |  |
| golden_master@v7 | be_at_r=2.0 | XAUUSD | H1 | 10Y | 429 | +37.9 | +0.088 ±0.144 | 1.128 | 52.6 |  |
