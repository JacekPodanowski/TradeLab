# JOB donchian-v7-target | sweep | xauusd_h4_donchian@v7 | 2026-10-19 01:56 UTC | 6 runs in 31s
Q: Does the gated gold Donchian break (v7) earn more, and reach 100 trades on 3Y, with a 1.5R target?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 1 variants besides the version itself: the best of 2 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 | base (target_r=2.0) | 3Y | 95 | +54.8 | +0.577 ±0.247 | +3.61 | n<100 screen ✓ |
| xauusd_h4_donchian@v7 | base (target_r=2.0) | 5Y | 100 | +52.6 | +0.526 ±0.242 | +3.40 | screen ✓ |
| xauusd_h4_donchian@v7 | base (target_r=2.0) | 10Y | 160 | +49.9 | +0.312 ±0.190 | +2.69 | screen ✓ |
| xauusd_h4_donchian@v7 | target_r=1.5 | 3Y | 112 | +56.8 | +0.507 ±0.186 | +4.25 | screen ✓ |
| xauusd_h4_donchian@v7 | target_r=1.5 | 5Y | 117 | +59.1 | +0.506 ±0.182 | +4.26 | screen ✓ |
| xauusd_h4_donchian@v7 | target_r=1.5 | 10Y | 189 | +64.7 | +0.342 ±0.146 | +3.74 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v7 | base (target_r=2.0) | XAUUSD | H4 | 3Y | 95 | +54.8 | +0.577 ±0.247 | 2.248 | 5.4 | n<100 |
| xauusd_h4_donchian@v7 | base (target_r=2.0) | XAUUSD | H4 | 5Y | 100 | +52.6 | +0.526 ±0.242 | 2.095 | 5.7 |  |
| xauusd_h4_donchian@v7 | base (target_r=2.0) | XAUUSD | H4 | 10Y | 160 | +49.9 | +0.312 ±0.190 | 1.56 | 12.5 |  |
| xauusd_h4_donchian@v7 | target_r=1.5 | XAUUSD | H4 | 3Y | 112 | +56.8 | +0.507 ±0.186 | 2.312 | 4.4 |  |
| xauusd_h4_donchian@v7 | target_r=1.5 | XAUUSD | H4 | 5Y | 117 | +59.1 | +0.506 ±0.182 | 2.303 | 4.4 |  |
| xauusd_h4_donchian@v7 | target_r=1.5 | XAUUSD | H4 | 10Y | 189 | +64.7 | +0.342 ±0.146 | 1.756 | 9.3 |  |
