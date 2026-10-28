# JOB auto-regime-gold_friday_calendar_long-v2 | filter | gold_friday_calendar_long@v2 | 2026-10-27 23:54 UTC | 18 runs in 113s
Q: Does gold_friday_calendar_long@v2 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | 5Y | 138 | +11.9 | +0.086 ±0.105 | +1.35 | screen ✓ |
| gold_friday_calendar_long@v2 | base | 10Y | 234 | +13.6 | +0.058 ±0.074 | +1.29 | screen ✓ |
| gold_friday_calendar_long@v2 | +vol_calm | 5Y | 26 | +4.0 | +0.153 ±0.329 | +0.77 | n<100 |
| gold_friday_calendar_long@v2 | +vol_calm | 10Y | 44 | +7.6 | +0.174 ±0.229 | +1.24 | n<100 screen ✓ |
| gold_friday_calendar_long@v2 | -vol_calm | 5Y | 121 | +9.0 | +0.074 ±0.112 | +1.08 | screen ✓ |
| gold_friday_calendar_long@v2 | -vol_calm | 10Y | 202 | +7.8 | +0.039 ±0.078 | +0.82 |  |
| gold_friday_calendar_long@v2 | +vol_expanding | 5Y | 44 | -1.9 | -0.042 ±0.172 | -0.41 | n<100 |
| gold_friday_calendar_long@v2 | +vol_expanding | 10Y | 86 | -4.0 | -0.047 ±0.112 | -0.69 | n<100 |
| gold_friday_calendar_long@v2 | -vol_expanding | 5Y | 98 | +16.4 | +0.167 ±0.133 | +2.03 | n<100 screen ✓ |
| gold_friday_calendar_long@v2 | -vol_expanding | 10Y | 163 | +18.0 | +0.110 ±0.094 | +1.92 | screen ✓ |
| gold_friday_calendar_long@v2 | +d1_uptrend | 5Y | 133 | +7.9 | +0.059 ±0.100 | +0.98 | screen ✓ |
| gold_friday_calendar_long@v2 | +d1_uptrend | 10Y | 222 | +8.5 | +0.038 ±0.073 | +0.86 | screen ✓ |
| gold_friday_calendar_long@v2 | -d1_uptrend | 5Y | 5 | +4.0 | +0.809 ±1.167 | +1.11 | n<100 |
| gold_friday_calendar_long@v2 | -d1_uptrend | 10Y | 12 | +5.0 | +0.420 ±0.498 | +1.34 | n<100 |
| gold_friday_calendar_long@v2 | +d1_mom12_with | 5Y | 138 | +11.9 | +0.086 ±0.105 | +1.35 | screen ✓ |
| gold_friday_calendar_long@v2 | +d1_mom12_with | 10Y | 234 | +13.6 | +0.058 ±0.074 | +1.29 | screen ✓ |
| gold_friday_calendar_long@v2 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| gold_friday_calendar_long@v2 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 5Y | 138 | +11.9 | +0.086 ±0.105 | 1.348 | 5.2 |  |
| gold_friday_calendar_long@v2 | base | XAUUSD | H1 | 10Y | 234 | +13.6 | +0.058 ±0.074 | 1.249 | 5.2 |  |
| gold_friday_calendar_long@v2 | +vol_calm | XAUUSD | H1 | 5Y | 26 | +4.0 | +0.153 ±0.329 | 1.554 | 4.2 | n<100 |
| gold_friday_calendar_long@v2 | +vol_calm | XAUUSD | H1 | 10Y | 44 | +7.6 | +0.174 ±0.229 | 1.701 | 4.2 | n<100 |
| gold_friday_calendar_long@v2 | -vol_calm | XAUUSD | H1 | 5Y | 121 | +9.0 | +0.074 ±0.112 | 1.292 | 4.2 |  |
| gold_friday_calendar_long@v2 | -vol_calm | XAUUSD | H1 | 10Y | 202 | +7.8 | +0.039 ±0.078 | 1.164 | 6.5 |  |
| gold_friday_calendar_long@v2 | +vol_expanding | XAUUSD | H1 | 5Y | 44 | -1.9 | -0.042 ±0.172 | 0.859 | 3.8 | n<100 |
| gold_friday_calendar_long@v2 | +vol_expanding | XAUUSD | H1 | 10Y | 86 | -4.0 | -0.047 ±0.112 | 0.826 | 7.2 | n<100 |
| gold_friday_calendar_long@v2 | -vol_expanding | XAUUSD | H1 | 5Y | 98 | +16.4 | +0.167 ±0.133 | 1.74 | 4.0 | n<100 |
| gold_friday_calendar_long@v2 | -vol_expanding | XAUUSD | H1 | 10Y | 163 | +18.0 | +0.110 ±0.094 | 1.504 | 4.3 |  |
| gold_friday_calendar_long@v2 | +d1_uptrend | XAUUSD | H1 | 5Y | 133 | +7.9 | +0.059 ±0.100 | 1.236 | 5.2 |  |
| gold_friday_calendar_long@v2 | +d1_uptrend | XAUUSD | H1 | 10Y | 222 | +8.5 | +0.038 ±0.073 | 1.16 | 5.6 |  |
| gold_friday_calendar_long@v2 | -d1_uptrend | XAUUSD | H1 | 5Y | 5 | +4.0 | +0.809 ±1.167 | 5.715 | 0.9 | n<100 |
| gold_friday_calendar_long@v2 | -d1_uptrend | XAUUSD | H1 | 10Y | 12 | +5.0 | +0.420 ±0.498 | 5.073 | 0.9 | n<100 |
| gold_friday_calendar_long@v2 | +d1_mom12_with | XAUUSD | H1 | 5Y | 138 | +11.9 | +0.086 ±0.105 | 1.348 | 5.2 |  |
| gold_friday_calendar_long@v2 | +d1_mom12_with | XAUUSD | H1 | 10Y | 234 | +13.6 | +0.058 ±0.074 | 1.249 | 5.2 |  |
| gold_friday_calendar_long@v2 | -d1_mom12_with | XAUUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| gold_friday_calendar_long@v2 | -d1_mom12_with | XAUUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
