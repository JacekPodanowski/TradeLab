# JOB auto-news-tokyo_fix_gotobi_fade-v1 | filter | tokyo_fix_gotobi_fade@v1 | 2026-10-28 14:21 UTC | 40 runs in 375s
Q: Does tokyo_fix_gotobi_fade@v1 earn more standing aside around the scheduled events (docs/EVENTS.md)?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | 5Y | 1164 | +195.8 | +0.168 ±0.031 | +4.51 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | base | 10Y | 2340 | +213.8 | +0.091 ±0.019 | +4.04 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | 5Y | 1104 | +182.1 | +0.165 ±0.031 | +4.33 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | 10Y | 2240 | +191.3 | +0.085 ±0.019 | +3.73 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | 5Y | 60 | +13.7 | +0.229 ±0.150 | +1.24 | n<100 screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | 10Y | 100 | +22.5 | +0.225 ±0.111 | +1.66 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | 5Y | 1160 | +200.1 | +0.173 ±0.031 | +4.63 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | 10Y | 2336 | +218.1 | +0.093 ±0.019 | +4.13 | screen ✓ |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | 5Y | 4 | -4.3 | -1.074 | -1.00 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | 10Y | 4 | -4.3 | -1.074 | -1.00 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 5Y | 291 | +52.9 | +0.182 ±0.065 | 2.07 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M1 | 10Y | 585 | +63.0 | +0.108 ±0.039 | 1.683 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 5Y | 291 | +52.9 | +0.182 ±0.065 | 2.07 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | base | USDJPY | M5 | 10Y | 585 | +63.0 | +0.108 ±0.039 | 1.683 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 5Y | 291 | +45.0 | +0.155 ±0.058 | 2.028 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M1 | 10Y | 585 | +44.0 | +0.075 ±0.037 | 1.452 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 5Y | 291 | +45.0 | +0.155 ±0.058 | 2.028 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | base | EURJPY | M5 | 10Y | 585 | +44.0 | +0.075 ±0.037 | 1.452 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | USDJPY | M1 | 5Y | 276 | +48.6 | +0.176 ±0.067 | 2.014 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | USDJPY | M1 | 10Y | 560 | +57.3 | +0.102 ±0.040 | 1.643 | 5.8 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | USDJPY | M5 | 5Y | 276 | +48.6 | +0.176 ±0.067 | 2.014 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | USDJPY | M5 | 10Y | 560 | +57.3 | +0.102 ±0.040 | 1.643 | 5.8 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | EURJPY | M1 | 5Y | 276 | +42.5 | +0.154 ±0.059 | 2.005 | 3.3 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | EURJPY | M1 | 10Y | 560 | +38.4 | +0.069 ±0.038 | 1.407 | 7.3 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | EURJPY | M5 | 5Y | 276 | +42.5 | +0.154 ±0.059 | 2.005 | 3.3 |  |
| tokyo_fix_gotobi_fade@v1 | +no_holiday_day | EURJPY | M5 | 10Y | 560 | +38.4 | +0.069 ±0.038 | 1.407 | 7.3 |  |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | USDJPY | M1 | 5Y | 15 | +4.4 | +0.292 ±0.338 | 3.784 | 1.0 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | USDJPY | M1 | 10Y | 25 | +5.7 | +0.229 ±0.232 | 2.858 | 1.0 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | USDJPY | M5 | 5Y | 15 | +4.4 | +0.292 ±0.338 | 3.784 | 1.0 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | USDJPY | M5 | 10Y | 25 | +5.7 | +0.229 ±0.232 | 2.858 | 1.0 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | EURJPY | M1 | 5Y | 15 | +2.5 | +0.166 ±0.271 | 2.706 | 1.3 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | EURJPY | M1 | 10Y | 25 | +5.5 | +0.222 ±0.217 | 3.029 | 1.3 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | EURJPY | M5 | 5Y | 15 | +2.5 | +0.166 ±0.271 | 2.706 | 1.3 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_holiday_day | EURJPY | M5 | 10Y | 25 | +5.5 | +0.222 ±0.217 | 3.029 | 1.3 | n<100 |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | USDJPY | M1 | 5Y | 290 | +54.0 | +0.186 ±0.065 | 2.116 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | USDJPY | M1 | 10Y | 584 | +64.0 | +0.110 ±0.039 | 1.703 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | USDJPY | M5 | 5Y | 290 | +54.0 | +0.186 ±0.065 | 2.116 | 3.5 |  |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | USDJPY | M5 | 10Y | 584 | +64.0 | +0.110 ±0.039 | 1.703 | 5.3 |  |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | EURJPY | M1 | 5Y | 290 | +46.0 | +0.159 ±0.058 | 2.079 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | EURJPY | M1 | 10Y | 584 | +45.0 | +0.077 ±0.037 | 1.468 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | EURJPY | M5 | 5Y | 290 | +46.0 | +0.159 ±0.058 | 2.079 | 4.1 |  |
| tokyo_fix_gotobi_fade@v1 | +no_opex_day | EURJPY | M5 | 10Y | 584 | +45.0 | +0.077 ±0.037 | 1.468 | 7.2 |  |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | USDJPY | M1 | 5Y | 1 | -1.1 | -1.072 | 0.0 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | USDJPY | M1 | 10Y | 1 | -1.1 | -1.072 | 0.0 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | USDJPY | M5 | 5Y | 1 | -1.1 | -1.072 | 0.0 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | USDJPY | M5 | 10Y | 1 | -1.1 | -1.072 | 0.0 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | EURJPY | M1 | 5Y | 1 | -1.1 | -1.075 | 0.0 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | EURJPY | M1 | 10Y | 1 | -1.1 | -1.075 | 0.0 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | EURJPY | M5 | 5Y | 1 | -1.1 | -1.075 | 0.0 | 1.1 | n<100 |
| tokyo_fix_gotobi_fade@v1 | -no_opex_day | EURJPY | M5 | 10Y | 1 | -1.1 | -1.075 | 0.0 | 1.1 | n<100 |
