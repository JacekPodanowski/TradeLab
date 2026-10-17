# JOB auto-regime-golden_master-v10 | filter | golden_master@v10 | 2026-10-17 06:51 UTC | 18 runs in 91s
Q: Does golden_master@v10 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | +2.50 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | +1.68 | screen ✓ |
| golden_master@v10 | +vol_calm | 5Y | 47 | +29.1 | +0.619 ±0.528 | +1.87 | n<100 screen ✓ |
| golden_master@v10 | +vol_calm | 10Y | 90 | +26.9 | +0.299 ±0.355 | +1.36 | n<100 screen ✓ |
| golden_master@v10 | -vol_calm | 5Y | 145 | +40.9 | +0.282 ±0.247 | +1.85 | screen ✓ |
| golden_master@v10 | -vol_calm | 10Y | 234 | +34.5 | +0.147 ±0.189 | +1.27 | screen ✓ |
| golden_master@v10 | +vol_expanding | 5Y | 52 | +12.7 | +0.244 ±0.378 | +1.04 | n<100 screen ✓ |
| golden_master@v10 | +vol_expanding | 10Y | 83 | +1.6 | +0.019 ±0.272 | +0.11 | n<100 |
| golden_master@v10 | -vol_expanding | 5Y | 133 | +56.3 | +0.423 ±0.286 | +2.38 | screen ✓ |
| golden_master@v10 | -vol_expanding | 10Y | 232 | +56.8 | +0.245 ±0.209 | +1.90 | screen ✓ |
| golden_master@v10 | +d1_uptrend | 5Y | 183 | +66.2 | +0.362 ±0.231 | +2.50 | screen ✓ |
| golden_master@v10 | +d1_uptrend | 10Y | 311 | +55.4 | +0.178 ±0.171 | +1.68 | screen ✓ |
| golden_master@v10 | -d1_uptrend | 5Y | 0 | +0.0 | - | - | n<100 |
| golden_master@v10 | -d1_uptrend | 10Y | 0 | +0.0 | - | - | n<100 |
| golden_master@v10 | +d1_mom12_with | 5Y | 172 | +62.0 | +0.360 ±0.239 | +2.41 | screen ✓ |
| golden_master@v10 | +d1_mom12_with | 10Y | 275 | +44.3 | +0.161 ±0.182 | +1.43 | screen ✓ |
| golden_master@v10 | -d1_mom12_with | 5Y | 11 | +4.3 | +0.390 ±0.959 | +0.69 | n<100 |
| golden_master@v10 | -d1_mom12_with | 10Y | 36 | +11.1 | +0.309 ±0.505 | +0.99 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | +vol_calm | XAUUSD | H1 | 5Y | 47 | +29.1 | +0.619 ±0.528 | 2.015 | 6.9 | n<100 |
| golden_master@v10 | +vol_calm | XAUUSD | H1 | 10Y | 90 | +26.9 | +0.299 ±0.355 | 1.447 | 14.5 | n<100 |
| golden_master@v10 | -vol_calm | XAUUSD | H1 | 5Y | 145 | +40.9 | +0.282 ±0.247 | 1.496 | 9.3 |  |
| golden_master@v10 | -vol_calm | XAUUSD | H1 | 10Y | 234 | +34.5 | +0.147 ±0.189 | 1.241 | 21.3 |  |
| golden_master@v10 | +vol_expanding | XAUUSD | H1 | 5Y | 52 | +12.7 | +0.244 ±0.378 | 1.447 | 5.1 | n<100 |
| golden_master@v10 | +vol_expanding | XAUUSD | H1 | 10Y | 83 | +1.6 | +0.019 ±0.272 | 1.032 | 13.1 | n<100 |
| golden_master@v10 | -vol_expanding | XAUUSD | H1 | 5Y | 133 | +56.3 | +0.423 ±0.286 | 1.728 | 8.8 |  |
| golden_master@v10 | -vol_expanding | XAUUSD | H1 | 10Y | 232 | +56.8 | +0.245 ±0.209 | 1.382 | 23.5 |  |
| golden_master@v10 | +d1_uptrend | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | +d1_uptrend | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | -d1_uptrend | XAUUSD | H1 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| golden_master@v10 | -d1_uptrend | XAUUSD | H1 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| golden_master@v10 | +d1_mom12_with | XAUUSD | H1 | 5Y | 172 | +62.0 | +0.360 ±0.239 | 1.629 | 7.7 |  |
| golden_master@v10 | +d1_mom12_with | XAUUSD | H1 | 10Y | 275 | +44.3 | +0.161 ±0.182 | 1.254 | 28.4 |  |
| golden_master@v10 | -d1_mom12_with | XAUUSD | H1 | 5Y | 11 | +4.3 | +0.390 ±0.959 | 1.684 | 4.1 | n<100 |
| golden_master@v10 | -d1_mom12_with | XAUUSD | H1 | 10Y | 36 | +11.1 | +0.309 ±0.505 | 1.519 | 8.0 | n<100 |
