# JOB auto-news-usdjpy_spx_selloff_rebound-v1 | filter | usdjpy_spx_selloff_rebound@v1 | 2026-10-27 23:49 UTC | 10 runs in 30s
Q: Does usdjpy_spx_selloff_rebound@v1 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | 5Y | 311 | +19.5 | +0.063 ±0.118 | +0.87 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | base | 10Y | 593 | +42.8 | +0.072 ±0.087 | +1.36 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +no_holiday_day | 5Y | 303 | +16.2 | +0.054 ±0.119 | +0.74 |  |
| usdjpy_spx_selloff_rebound@v1 | +no_holiday_day | 10Y | 578 | +41.7 | +0.072 ±0.088 | +1.35 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | -no_holiday_day | 5Y | 8 | +3.2 | +0.404 ±0.780 | +0.87 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -no_holiday_day | 10Y | 15 | +1.1 | +0.071 ±0.585 | +0.21 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | +no_opex_day | 5Y | 310 | +18.4 | +0.059 ±0.118 | +0.83 |  |
| usdjpy_spx_selloff_rebound@v1 | +no_opex_day | 10Y | 592 | +41.7 | +0.070 ±0.087 | +1.33 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | -no_opex_day | 5Y | 1 | +1.1 | +1.068 | +1.00 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -no_opex_day | 10Y | 1 | +1.1 | +1.068 | +1.00 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 5Y | 311 | +19.5 | +0.063 ±0.118 | 1.124 | 20.3 |  |
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 10Y | 593 | +42.8 | +0.072 ±0.087 | 1.147 | 26.1 |  |
| usdjpy_spx_selloff_rebound@v1 | +no_holiday_day | USDJPY | H1 | 5Y | 303 | +16.2 | +0.054 ±0.119 | 1.105 | 21.2 |  |
| usdjpy_spx_selloff_rebound@v1 | +no_holiday_day | USDJPY | H1 | 10Y | 578 | +41.7 | +0.072 ±0.088 | 1.148 | 27.5 |  |
| usdjpy_spx_selloff_rebound@v1 | -no_holiday_day | USDJPY | H1 | 5Y | 8 | +3.2 | +0.404 ±0.780 | 2.138 | 1.0 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -no_holiday_day | USDJPY | H1 | 10Y | 15 | +1.1 | +0.071 ±0.585 | 1.131 | 3.6 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | +no_opex_day | USDJPY | H1 | 5Y | 310 | +18.4 | +0.059 ±0.118 | 1.117 | 20.3 |  |
| usdjpy_spx_selloff_rebound@v1 | +no_opex_day | USDJPY | H1 | 10Y | 592 | +41.7 | +0.070 ±0.087 | 1.143 | 26.6 |  |
| usdjpy_spx_selloff_rebound@v1 | -no_opex_day | USDJPY | H1 | 5Y | 1 | +1.1 | +1.068 | - | 0.0 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -no_opex_day | USDJPY | H1 | 10Y | 1 | +1.1 | +1.068 | - | 0.0 | n<100 |
