# JOB auto-news-ger40_h1_dual_ma_long_trend-v6 | filter | ger40_h1_dual_ma_long_trend@v6 | 2026-10-27 14:39 UTC | 10 runs in 53s
Q: Does ger40_h1_dual_ma_long_trend@v6 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | +3.03 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | +3.01 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +no_holiday_day | 5Y | 461 | +97.2 | +0.211 ±0.109 | +3.27 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +no_holiday_day | 10Y | 924 | +125.2 | +0.135 ±0.071 | +3.20 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -no_holiday_day | 5Y | 16 | -5.5 | -0.342 ±0.573 | -0.98 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -no_holiday_day | 10Y | 26 | -5.7 | -0.219 ±0.439 | -0.83 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +no_opex_day | 5Y | 457 | +87.2 | +0.191 ±0.111 | +2.91 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +no_opex_day | 10Y | 912 | +117.0 | +0.128 ±0.073 | +2.98 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -no_opex_day | 5Y | 20 | +4.5 | +0.227 ±0.364 | +1.03 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -no_opex_day | 10Y | 38 | +2.4 | +0.064 ±0.219 | +0.49 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | +no_holiday_day | GER40 | H1 | 5Y | 461 | +97.2 | +0.211 ±0.109 | 1.451 | 13.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +no_holiday_day | GER40 | H1 | 10Y | 924 | +125.2 | +0.135 ±0.071 | 1.3 | 18.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | -no_holiday_day | GER40 | H1 | 5Y | 16 | -5.5 | -0.342 ±0.573 | 0.536 | 8.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -no_holiday_day | GER40 | H1 | 10Y | 26 | -5.7 | -0.219 ±0.439 | 0.669 | 9.2 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +no_opex_day | GER40 | H1 | 5Y | 457 | +87.2 | +0.191 ±0.111 | 1.39 | 21.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +no_opex_day | GER40 | H1 | 10Y | 912 | +117.0 | +0.128 ±0.073 | 1.275 | 21.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | -no_opex_day | GER40 | H1 | 5Y | 20 | +4.5 | +0.227 ±0.364 | 2.226 | 2.5 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -no_opex_day | GER40 | H1 | 10Y | 38 | +2.4 | +0.064 ±0.219 | 1.277 | 3.1 | n<100 |
