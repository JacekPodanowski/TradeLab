# JOB auto-news-usdjpy_h1_donchian_engine-v1 | filter | usdjpy_h1_donchian_engine@v1 | 2026-11-04 00:24 UTC | 10 runs in 33s
Q: Does usdjpy_h1_donchian_engine@v1 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | 5Y | 332 | +143.7 | +0.433 ±0.195 | +3.64 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | base | 10Y | 638 | +187.9 | +0.294 ±0.139 | +3.49 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +no_holiday_day | 5Y | 328 | +135.9 | +0.414 ±0.193 | +3.52 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +no_holiday_day | 10Y | 631 | +180.7 | +0.286 ±0.139 | +3.40 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -no_holiday_day | 5Y | 13 | +21.7 | +1.665 ±1.371 | +1.80 | n<100 |
| usdjpy_h1_donchian_engine@v1 | -no_holiday_day | 10Y | 24 | +16.9 | +0.703 ±0.874 | +1.30 | n<100 |
| usdjpy_h1_donchian_engine@v1 | +no_opex_day | 5Y | 327 | +140.0 | +0.428 ±0.196 | +3.57 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +no_opex_day | 10Y | 632 | +182.7 | +0.289 ±0.140 | +3.41 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -no_opex_day | 5Y | 23 | +6.8 | +0.295 ±0.825 | +0.60 | n<100 |
| usdjpy_h1_donchian_engine@v1 | -no_opex_day | 10Y | 33 | +1.4 | +0.041 ±0.604 | +0.11 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 5Y | 332 | +143.7 | +0.433 ±0.195 | 1.713 | 14.6 |  |
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 10Y | 638 | +187.9 | +0.294 ±0.139 | 1.454 | 23.2 |  |
| usdjpy_h1_donchian_engine@v1 | +no_holiday_day | USDJPY | H1 | 5Y | 328 | +135.9 | +0.414 ±0.193 | 1.685 | 14.6 |  |
| usdjpy_h1_donchian_engine@v1 | +no_holiday_day | USDJPY | H1 | 10Y | 631 | +180.7 | +0.286 ±0.139 | 1.442 | 22.3 |  |
| usdjpy_h1_donchian_engine@v1 | -no_holiday_day | USDJPY | H1 | 5Y | 13 | +21.7 | +1.665 ±1.371 | 4.49 | 2.1 | n<100 |
| usdjpy_h1_donchian_engine@v1 | -no_holiday_day | USDJPY | H1 | 10Y | 24 | +16.9 | +0.703 ±0.874 | 2.066 | 8.1 | n<100 |
| usdjpy_h1_donchian_engine@v1 | +no_opex_day | USDJPY | H1 | 5Y | 327 | +140.0 | +0.428 ±0.196 | 1.7 | 13.6 |  |
| usdjpy_h1_donchian_engine@v1 | +no_opex_day | USDJPY | H1 | 10Y | 632 | +182.7 | +0.289 ±0.140 | 1.443 | 23.2 |  |
| usdjpy_h1_donchian_engine@v1 | -no_opex_day | USDJPY | H1 | 5Y | 23 | +6.8 | +0.295 ±0.825 | 1.449 | 6.4 | n<100 |
| usdjpy_h1_donchian_engine@v1 | -no_opex_day | USDJPY | H1 | 10Y | 33 | +1.4 | +0.041 ±0.604 | 1.058 | 7.6 | n<100 |
