# JOB gold-breakout-v3-target | sweep | xauusd_h4_breakout_ema@v3 | 2026-10-18 08:40 UTC | 12 runs in 80s
Q: Does xauusd_h4_breakout_ema v3 (strong years only) earn more with a 1.5, 2, 2.5 or 3R target (the tune range ends at 3R)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base (tp_r=2.0) | 3Y | 106 | +48.4 | +0.457 ±0.228 | +3.14 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | base (tp_r=2.0) | 5Y | 111 | +46.2 | +0.417 ±0.224 | +2.94 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | base (tp_r=2.0) | 10Y | 178 | +47.5 | +0.267 ±0.173 | +2.51 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=1.5 | 3Y | 129 | +55.2 | +0.428 ±0.173 | +3.97 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=1.5 | 5Y | 134 | +57.6 | +0.430 ±0.170 | +4.00 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=1.5 | 10Y | 212 | +60.1 | +0.283 ±0.136 | +3.37 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=2.5 | 3Y | 94 | +54.0 | +0.574 ±0.276 | +3.34 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=2.5 | 5Y | 99 | +52.3 | +0.529 ±0.269 | +3.17 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=2.5 | 10Y | 164 | +53.2 | +0.325 ±0.202 | +2.66 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=3.0 | 3Y | 91 | +43.7 | +0.480 ±0.305 | +2.63 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=3.0 | 5Y | 96 | +42.5 | +0.443 ±0.296 | +2.50 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | tp_r=3.0 | 10Y | 158 | +38.1 | +0.241 ±0.223 | +1.83 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base (tp_r=2.0) | XAUUSD | H4 | 3Y | 106 | +48.4 | +0.457 ±0.228 | 1.959 | 6.3 |  |
| xauusd_h4_breakout_ema@v3 | base (tp_r=2.0) | XAUUSD | H4 | 5Y | 111 | +46.2 | +0.417 ±0.224 | 1.846 | 6.3 |  |
| xauusd_h4_breakout_ema@v3 | base (tp_r=2.0) | XAUUSD | H4 | 10Y | 178 | +47.5 | +0.267 ±0.173 | 1.496 | 13.6 |  |
| xauusd_h4_breakout_ema@v3 | tp_r=1.5 | XAUUSD | H4 | 3Y | 129 | +55.2 | +0.428 ±0.173 | 2.056 | 3.6 |  |
| xauusd_h4_breakout_ema@v3 | tp_r=1.5 | XAUUSD | H4 | 5Y | 134 | +57.6 | +0.430 ±0.170 | 2.059 | 4.1 |  |
| xauusd_h4_breakout_ema@v3 | tp_r=1.5 | XAUUSD | H4 | 10Y | 212 | +60.1 | +0.283 ±0.136 | 1.614 | 10.3 |  |
| xauusd_h4_breakout_ema@v3 | tp_r=2.5 | XAUUSD | H4 | 3Y | 94 | +54.0 | +0.574 ±0.276 | 2.168 | 6.2 | n<100 |
| xauusd_h4_breakout_ema@v3 | tp_r=2.5 | XAUUSD | H4 | 5Y | 99 | +52.3 | +0.529 ±0.269 | 2.04 | 6.2 | n<100 |
| xauusd_h4_breakout_ema@v3 | tp_r=2.5 | XAUUSD | H4 | 10Y | 164 | +53.2 | +0.325 ±0.202 | 1.58 | 14.7 |  |
| xauusd_h4_breakout_ema@v3 | tp_r=3.0 | XAUUSD | H4 | 3Y | 91 | +43.7 | +0.480 ±0.305 | 1.866 | 7.4 | n<100 |
| xauusd_h4_breakout_ema@v3 | tp_r=3.0 | XAUUSD | H4 | 5Y | 96 | +42.5 | +0.443 ±0.296 | 1.779 | 7.4 | n<100 |
| xauusd_h4_breakout_ema@v3 | tp_r=3.0 | XAUUSD | H4 | 10Y | 158 | +38.1 | +0.241 ±0.223 | 1.386 | 17.1 |  |
