# JOB auto-regime-index_orb-v5 | filter | index_orb@v5 | 2026-10-19 01:38 UTC | 18 runs in 212s
Q: Does index_orb@v5 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| index_orb@v5 | base | 5Y | 628 | +120.3 | +0.192 ±0.143 | +2.19 | screen ✓ |
| index_orb@v5 | base | 10Y | 1116 | +247.6 | +0.222 ±0.114 | +3.21 | screen ✓ |
| index_orb@v5 | +vol_calm | 5Y | 2 | -2.0 | -1.022 ±0.009 | -1.41 | n<100 |
| index_orb@v5 | +vol_calm | 10Y | 6 | +0.4 | +0.068 ±1.791 | +0.07 | n<100 |
| index_orb@v5 | -vol_calm | 5Y | 626 | +122.4 | +0.195 ±0.144 | +2.23 | screen ✓ |
| index_orb@v5 | -vol_calm | 10Y | 1110 | +247.1 | +0.223 ±0.114 | +3.21 | screen ✓ |
| index_orb@v5 | +vol_expanding | 5Y | 592 | +110.0 | +0.186 ±0.148 | +2.07 | screen ✓ |
| index_orb@v5 | +vol_expanding | 10Y | 992 | +185.6 | +0.187 ±0.118 | +2.61 | screen ✓ |
| index_orb@v5 | -vol_expanding | 5Y | 36 | +10.3 | +0.286 ±0.605 | +0.78 | n<100 |
| index_orb@v5 | -vol_expanding | 10Y | 124 | +61.9 | +0.499 ±0.393 | +2.06 | screen ✓ |
| index_orb@v5 | +d1_uptrend | 5Y | 568 | +106.8 | +0.188 ±0.151 | +2.05 | screen ✓ |
| index_orb@v5 | +d1_uptrend | 10Y | 1055 | +235.1 | +0.223 ±0.117 | +3.12 | screen ✓ |
| index_orb@v5 | -d1_uptrend | 5Y | 60 | +13.5 | +0.225 ±0.462 | +0.80 | n<100 |
| index_orb@v5 | -d1_uptrend | 10Y | 61 | +12.5 | +0.205 ±0.455 | +0.74 | n<100 |
| index_orb@v5 | +d1_mom12_with | 5Y | 322 | +49.0 | +0.152 ±0.191 | +1.31 | screen ✓ |
| index_orb@v5 | +d1_mom12_with | 10Y | 593 | +103.5 | +0.175 ±0.145 | +1.97 | screen ✓ |
| index_orb@v5 | -d1_mom12_with | 5Y | 306 | +71.3 | +0.233 ±0.215 | +1.78 | screen ✓ |
| index_orb@v5 | -d1_mom12_with | 10Y | 523 | +144.1 | +0.275 ±0.178 | +2.54 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v5 | base | NAS100 | M5 | 5Y | 628 | +120.3 | +0.192 ±0.143 | 1.273 | 23.5 |  |
| index_orb@v5 | base | NAS100 | M5 | 10Y | 1116 | +247.6 | +0.222 ±0.114 | 1.313 | 29.3 |  |
| index_orb@v5 | +vol_calm | NAS100 | M5 | 5Y | 2 | -2.0 | -1.022 ±0.009 | 0.0 | 2.0 | n<100 |
| index_orb@v5 | +vol_calm | NAS100 | M5 | 10Y | 6 | +0.4 | +0.068 ±1.791 | 1.08 | 3.1 | n<100 |
| index_orb@v5 | -vol_calm | NAS100 | M5 | 5Y | 626 | +122.4 | +0.195 ±0.144 | 1.279 | 23.5 |  |
| index_orb@v5 | -vol_calm | NAS100 | M5 | 10Y | 1110 | +247.1 | +0.223 ±0.114 | 1.314 | 29.3 |  |
| index_orb@v5 | +vol_expanding | NAS100 | M5 | 5Y | 592 | +110.0 | +0.186 ±0.148 | 1.266 | 23.5 |  |
| index_orb@v5 | +vol_expanding | NAS100 | M5 | 10Y | 992 | +185.6 | +0.187 ±0.118 | 1.264 | 23.5 |  |
| index_orb@v5 | -vol_expanding | NAS100 | M5 | 5Y | 36 | +10.3 | +0.286 ±0.605 | 1.39 | 9.3 | n<100 |
| index_orb@v5 | -vol_expanding | NAS100 | M5 | 10Y | 124 | +61.9 | +0.499 ±0.393 | 1.708 | 10.1 |  |
| index_orb@v5 | +d1_uptrend | NAS100 | M5 | 5Y | 568 | +106.8 | +0.188 ±0.151 | 1.268 | 23.5 |  |
| index_orb@v5 | +d1_uptrend | NAS100 | M5 | 10Y | 1055 | +235.1 | +0.223 ±0.117 | 1.314 | 29.3 |  |
| index_orb@v5 | -d1_uptrend | NAS100 | M5 | 5Y | 60 | +13.5 | +0.225 ±0.462 | 1.318 | 12.2 | n<100 |
| index_orb@v5 | -d1_uptrend | NAS100 | M5 | 10Y | 61 | +12.5 | +0.205 ±0.455 | 1.287 | 12.2 | n<100 |
| index_orb@v5 | +d1_mom12_with | NAS100 | M5 | 5Y | 322 | +49.0 | +0.152 ±0.191 | 1.215 | 17.2 |  |
| index_orb@v5 | +d1_mom12_with | NAS100 | M5 | 10Y | 593 | +103.5 | +0.175 ±0.145 | 1.248 | 19.3 |  |
| index_orb@v5 | -d1_mom12_with | NAS100 | M5 | 5Y | 306 | +71.3 | +0.233 ±0.215 | 1.334 | 19.6 |  |
| index_orb@v5 | -d1_mom12_with | NAS100 | M5 | 10Y | 523 | +144.1 | +0.275 ±0.178 | 1.385 | 19.6 |  |
