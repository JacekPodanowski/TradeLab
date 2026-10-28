# JOB auto-regime-gold_friday_calendar_long-v3 | filter | gold_friday_calendar_long@v3 | 2026-10-28 09:41 UTC | 18 runs in 113s
Q: Does gold_friday_calendar_long@v3 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | 5Y | 184 | +20.1 | +0.109 ±0.093 | +1.92 | screen ✓ |
| gold_friday_calendar_long@v3 | base | 10Y | 358 | +31.0 | +0.087 ±0.062 | +2.28 | screen ✓ |
| gold_friday_calendar_long@v3 | +vol_calm | 5Y | 46 | -1.2 | -0.026 ±0.222 | -0.20 | n<100 |
| gold_friday_calendar_long@v3 | +vol_calm | 10Y | 84 | +4.2 | +0.050 ±0.162 | +0.51 | n<100 |
| gold_friday_calendar_long@v3 | -vol_calm | 5Y | 153 | +21.0 | +0.137 ±0.101 | +2.21 | screen ✓ |
| gold_friday_calendar_long@v3 | -vol_calm | 10Y | 300 | +25.2 | +0.084 ±0.065 | +2.12 | screen ✓ |
| gold_friday_calendar_long@v3 | +vol_expanding | 5Y | 0 | +0.0 | - | - | n<100 |
| gold_friday_calendar_long@v3 | +vol_expanding | 10Y | 0 | +0.0 | - | - | n<100 |
| gold_friday_calendar_long@v3 | -vol_expanding | 5Y | 184 | +20.1 | +0.109 ±0.093 | +1.92 | screen ✓ |
| gold_friday_calendar_long@v3 | -vol_expanding | 10Y | 358 | +31.0 | +0.087 ±0.062 | +2.28 | screen ✓ |
| gold_friday_calendar_long@v3 | +d1_uptrend | 5Y | 145 | +13.3 | +0.092 ±0.099 | +1.52 | screen ✓ |
| gold_friday_calendar_long@v3 | +d1_uptrend | 10Y | 249 | +23.1 | +0.093 ±0.072 | +2.11 | screen ✓ |
| gold_friday_calendar_long@v3 | -d1_uptrend | 5Y | 40 | +8.1 | +0.202 ±0.238 | +1.38 | n<100 screen ✓ |
| gold_friday_calendar_long@v3 | -d1_uptrend | 10Y | 82 | +9.2 | +0.112 ±0.138 | +1.33 | n<100 screen ✓ |
| gold_friday_calendar_long@v3 | +d1_mom12_with | 5Y | 137 | +14.9 | +0.109 ±0.105 | +1.70 | screen ✓ |
| gold_friday_calendar_long@v3 | +d1_mom12_with | 10Y | 234 | +19.4 | +0.083 ±0.073 | +1.86 | screen ✓ |
| gold_friday_calendar_long@v3 | -d1_mom12_with | 5Y | 47 | +5.2 | +0.110 ±0.199 | +0.91 | n<100 screen ✓ |
| gold_friday_calendar_long@v3 | -d1_mom12_with | 10Y | 89 | +10.6 | +0.120 ±0.138 | +1.42 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 5Y | 184 | +20.1 | +0.109 ±0.093 | 1.456 | 6.2 |  |
| gold_friday_calendar_long@v3 | base | XAUUSD | H1 | 10Y | 358 | +31.0 | +0.087 ±0.062 | 1.379 | 6.5 |  |
| gold_friday_calendar_long@v3 | +vol_calm | XAUUSD | H1 | 5Y | 46 | -1.2 | -0.026 ±0.222 | 0.925 | 5.1 | n<100 |
| gold_friday_calendar_long@v3 | +vol_calm | XAUUSD | H1 | 10Y | 84 | +4.2 | +0.050 ±0.162 | 1.162 | 6.3 | n<100 |
| gold_friday_calendar_long@v3 | -vol_calm | XAUUSD | H1 | 5Y | 153 | +21.0 | +0.137 ±0.101 | 1.625 | 5.2 |  |
| gold_friday_calendar_long@v3 | -vol_calm | XAUUSD | H1 | 10Y | 300 | +25.2 | +0.084 ±0.065 | 1.391 | 6.1 |  |
| gold_friday_calendar_long@v3 | +vol_expanding | XAUUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| gold_friday_calendar_long@v3 | +vol_expanding | XAUUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| gold_friday_calendar_long@v3 | -vol_expanding | XAUUSD | H1 | 5Y | 184 | +20.1 | +0.109 ±0.093 | 1.456 | 6.2 |  |
| gold_friday_calendar_long@v3 | -vol_expanding | XAUUSD | H1 | 10Y | 358 | +31.0 | +0.087 ±0.062 | 1.379 | 6.5 |  |
| gold_friday_calendar_long@v3 | +d1_uptrend | XAUUSD | H1 | 5Y | 145 | +13.3 | +0.092 ±0.099 | 1.383 | 5.4 |  |
| gold_friday_calendar_long@v3 | +d1_uptrend | XAUUSD | H1 | 10Y | 249 | +23.1 | +0.093 ±0.072 | 1.418 | 7.2 |  |
| gold_friday_calendar_long@v3 | -d1_uptrend | XAUUSD | H1 | 5Y | 40 | +8.1 | +0.202 ±0.238 | 1.867 | 2.8 | n<100 |
| gold_friday_calendar_long@v3 | -d1_uptrend | XAUUSD | H1 | 10Y | 82 | +9.2 | +0.112 ±0.138 | 1.526 | 3.8 | n<100 |
| gold_friday_calendar_long@v3 | +d1_mom12_with | XAUUSD | H1 | 5Y | 137 | +14.9 | +0.109 ±0.105 | 1.475 | 4.8 |  |
| gold_friday_calendar_long@v3 | +d1_mom12_with | XAUUSD | H1 | 10Y | 234 | +19.4 | +0.083 ±0.073 | 1.387 | 5.1 |  |
| gold_friday_calendar_long@v3 | -d1_mom12_with | XAUUSD | H1 | 5Y | 47 | +5.2 | +0.110 ±0.199 | 1.408 | 3.8 | n<100 |
| gold_friday_calendar_long@v3 | -d1_mom12_with | XAUUSD | H1 | 10Y | 89 | +10.6 | +0.120 ±0.138 | 1.478 | 5.7 | n<100 |
