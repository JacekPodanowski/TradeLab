# JOB auto-regime-nas100_macd_session-v3 | filter | nas100_macd_session@v3 | 2026-10-18 00:37 UTC | 18 runs in 121s
Q: Does nas100_macd_session@v3 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| nas100_macd_session@v3 | base | 5Y | 187 | +26.1 | +0.140 ±0.120 | +1.93 | screen ✓ |
| nas100_macd_session@v3 | base | 10Y | 337 | +31.3 | +0.093 ±0.088 | +1.75 | screen ✓ |
| nas100_macd_session@v3 | +vol_calm | 5Y | 43 | +9.2 | +0.215 ±0.261 | +1.41 | n<100 screen ✓ |
| nas100_macd_session@v3 | +vol_calm | 10Y | 84 | +9.3 | +0.110 ±0.188 | +0.99 | n<100 screen ✓ |
| nas100_macd_session@v3 | -vol_calm | 5Y | 146 | +19.1 | +0.131 ±0.135 | +1.61 | screen ✓ |
| nas100_macd_session@v3 | -vol_calm | 10Y | 260 | +24.5 | +0.094 ±0.098 | +1.60 | screen ✓ |
| nas100_macd_session@v3 | +vol_expanding | 5Y | 70 | +1.4 | +0.020 ±0.192 | +0.17 | n<100 |
| nas100_macd_session@v3 | +vol_expanding | 10Y | 132 | +11.4 | +0.087 ±0.135 | +1.07 | screen ✓ |
| nas100_macd_session@v3 | -vol_expanding | 5Y | 125 | +29.4 | +0.235 ±0.148 | +2.56 | screen ✓ |
| nas100_macd_session@v3 | -vol_expanding | 10Y | 216 | +27.2 | +0.126 ±0.113 | +1.82 | screen ✓ |
| nas100_macd_session@v3 | +d1_uptrend | 5Y | 169 | +20.3 | +0.120 ±0.126 | +1.59 | screen ✓ |
| nas100_macd_session@v3 | +d1_uptrend | 10Y | 319 | +25.6 | +0.080 ±0.090 | +1.48 | screen ✓ |
| nas100_macd_session@v3 | -d1_uptrend | 5Y | 18 | +5.8 | +0.320 ±0.399 | +1.29 | n<100 |
| nas100_macd_session@v3 | -d1_uptrend | 10Y | 18 | +5.8 | +0.320 ±0.399 | +1.29 | n<100 |
| nas100_macd_session@v3 | +d1_mom12_with | 5Y | 187 | +26.1 | +0.140 ±0.120 | +1.93 | screen ✓ |
| nas100_macd_session@v3 | +d1_mom12_with | 10Y | 337 | +31.3 | +0.093 ±0.088 | +1.75 | screen ✓ |
| nas100_macd_session@v3 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| nas100_macd_session@v3 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| nas100_macd_session@v3 | base | NAS100 | H1 | 5Y | 187 | +26.1 | +0.140 ±0.120 | 1.344 | 7.1 |  |
| nas100_macd_session@v3 | base | NAS100 | H1 | 10Y | 337 | +31.3 | +0.093 ±0.088 | 1.222 | 13.6 |  |
| nas100_macd_session@v3 | +vol_calm | NAS100 | H1 | 5Y | 43 | +9.2 | +0.215 ±0.261 | 1.557 | 3.0 | n<100 |
| nas100_macd_session@v3 | +vol_calm | NAS100 | H1 | 10Y | 84 | +9.3 | +0.110 ±0.188 | 1.248 | 8.3 | n<100 |
| nas100_macd_session@v3 | -vol_calm | NAS100 | H1 | 5Y | 146 | +19.1 | +0.131 ±0.135 | 1.321 | 6.3 |  |
| nas100_macd_session@v3 | -vol_calm | NAS100 | H1 | 10Y | 260 | +24.5 | +0.094 ±0.098 | 1.23 | 8.5 |  |
| nas100_macd_session@v3 | +vol_expanding | NAS100 | H1 | 5Y | 70 | +1.4 | +0.020 ±0.192 | 1.045 | 7.3 | n<100 |
| nas100_macd_session@v3 | +vol_expanding | NAS100 | H1 | 10Y | 132 | +11.4 | +0.087 ±0.135 | 1.221 | 10.3 |  |
| nas100_macd_session@v3 | -vol_expanding | NAS100 | H1 | 5Y | 125 | +29.4 | +0.235 ±0.148 | 1.63 | 6.8 |  |
| nas100_macd_session@v3 | -vol_expanding | NAS100 | H1 | 10Y | 216 | +27.2 | +0.126 ±0.113 | 1.299 | 10.6 |  |
| nas100_macd_session@v3 | +d1_uptrend | NAS100 | H1 | 5Y | 169 | +20.3 | +0.120 ±0.126 | 1.292 | 9.6 |  |
| nas100_macd_session@v3 | +d1_uptrend | NAS100 | H1 | 10Y | 319 | +25.6 | +0.080 ±0.090 | 1.189 | 13.6 |  |
| nas100_macd_session@v3 | -d1_uptrend | NAS100 | H1 | 5Y | 18 | +5.8 | +0.320 ±0.399 | 1.912 | 3.1 | n<100 |
| nas100_macd_session@v3 | -d1_uptrend | NAS100 | H1 | 10Y | 18 | +5.8 | +0.320 ±0.399 | 1.912 | 3.1 | n<100 |
| nas100_macd_session@v3 | +d1_mom12_with | NAS100 | H1 | 5Y | 187 | +26.1 | +0.140 ±0.120 | 1.344 | 7.1 |  |
| nas100_macd_session@v3 | +d1_mom12_with | NAS100 | H1 | 10Y | 337 | +31.3 | +0.093 ±0.088 | 1.222 | 13.6 |  |
| nas100_macd_session@v3 | -d1_mom12_with | NAS100 | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| nas100_macd_session@v3 | -d1_mom12_with | NAS100 | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
