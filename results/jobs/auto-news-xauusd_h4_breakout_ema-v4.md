# JOB auto-news-xauusd_h4_breakout_ema-v4 | filter | xauusd_h4_breakout_ema@v4 | 2026-10-27 15:33 UTC | 10 runs in 105s
Q: Does xauusd_h4_breakout_ema@v4 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | 5Y | 134 | +57.6 | +0.430 ±0.170 | +4.00 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | base | 10Y | 212 | +60.1 | +0.283 ±0.136 | +3.37 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +no_holiday_day | 5Y | 134 | +55.1 | +0.411 ±0.171 | +3.84 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +no_holiday_day | 10Y | 211 | +58.5 | +0.277 ±0.136 | +3.30 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | -no_holiday_day | 5Y | 3 | +2.9 | +0.974 ±0.708 | +1.47 | n<100 |
| xauusd_h4_breakout_ema@v4 | -no_holiday_day | 10Y | 8 | +5.0 | +0.623 ±0.655 | +1.44 | n<100 |
| xauusd_h4_breakout_ema@v4 | +no_opex_day | 5Y | 132 | +50.0 | +0.379 ±0.173 | +3.48 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +no_opex_day | 10Y | 209 | +49.9 | +0.239 ±0.138 | +2.83 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | -no_opex_day | 5Y | 8 | +6.0 | +0.747 ±0.652 | +1.64 | n<100 |
| xauusd_h4_breakout_ema@v4 | -no_opex_day | 10Y | 13 | +5.6 | +0.430 ±0.567 | +1.22 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 5Y | 134 | +57.6 | +0.430 ±0.170 | 2.059 | 4.1 |  |
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 10Y | 212 | +60.1 | +0.283 ±0.136 | 1.614 | 10.3 |  |
| xauusd_h4_breakout_ema@v4 | +no_holiday_day | XAUUSD | H4 | 5Y | 134 | +55.1 | +0.411 ±0.171 | 1.996 | 4.1 |  |
| xauusd_h4_breakout_ema@v4 | +no_holiday_day | XAUUSD | H4 | 10Y | 211 | +58.5 | +0.277 ±0.136 | 1.598 | 10.3 |  |
| xauusd_h4_breakout_ema@v4 | -no_holiday_day | XAUUSD | H4 | 5Y | 3 | +2.9 | +0.974 ±0.708 | - | 0.0 | n<100 |
| xauusd_h4_breakout_ema@v4 | -no_holiday_day | XAUUSD | H4 | 10Y | 8 | +5.0 | +0.623 ±0.655 | 3.361 | 1.1 | n<100 |
| xauusd_h4_breakout_ema@v4 | +no_opex_day | XAUUSD | H4 | 5Y | 132 | +50.0 | +0.379 ±0.173 | 1.883 | 5.5 |  |
| xauusd_h4_breakout_ema@v4 | +no_opex_day | XAUUSD | H4 | 10Y | 209 | +49.9 | +0.239 ±0.138 | 1.493 | 10.5 |  |
| xauusd_h4_breakout_ema@v4 | -no_opex_day | XAUUSD | H4 | 5Y | 8 | +6.0 | +0.747 ±0.652 | 3.856 | 2.1 | n<100 |
| xauusd_h4_breakout_ema@v4 | -no_opex_day | XAUUSD | H4 | 10Y | 13 | +5.6 | +0.430 ±0.567 | 2.044 | 2.1 | n<100 |
