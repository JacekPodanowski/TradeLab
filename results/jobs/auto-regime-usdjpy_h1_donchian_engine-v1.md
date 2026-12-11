# JOB auto-regime-usdjpy_h1_donchian_engine-v1 | filter | usdjpy_h1_donchian_engine@v1 | 2026-11-04 00:32 UTC | 18 runs in 163s
Q: Does usdjpy_h1_donchian_engine@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | 5Y | 332 | +143.7 | +0.433 ±0.195 | +3.64 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | base | 10Y | 638 | +187.9 | +0.294 ±0.139 | +3.49 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +vol_calm | 5Y | 170 | +57.6 | +0.339 ±0.294 | +1.89 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +vol_calm | 10Y | 312 | +67.6 | +0.217 ±0.213 | +1.67 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -vol_calm | 5Y | 274 | +78.7 | +0.287 ±0.197 | +2.39 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -vol_calm | 10Y | 526 | +89.3 | +0.170 ±0.141 | +2.00 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +vol_expanding | 5Y | 130 | +20.7 | +0.159 ±0.251 | +1.04 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +vol_expanding | 10Y | 240 | +30.2 | +0.126 ±0.182 | +1.14 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -vol_expanding | 5Y | 295 | +131.8 | +0.447 ±0.215 | +3.40 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -vol_expanding | 10Y | 554 | +161.7 | +0.292 ±0.155 | +3.09 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +d1_uptrend | 5Y | 257 | +110.9 | +0.431 ±0.223 | +3.16 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +d1_uptrend | 10Y | 378 | +152.5 | +0.403 ±0.187 | +3.54 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -d1_uptrend | 5Y | 86 | +28.8 | +0.335 ±0.355 | +1.56 | n<100 screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -d1_uptrend | 10Y | 240 | +38.3 | +0.159 ±0.211 | +1.25 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +d1_mom12_with | 5Y | 289 | +123.1 | +0.426 ±0.209 | +3.34 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | +d1_mom12_with | 10Y | 386 | +131.3 | +0.340 ±0.177 | +3.17 | screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -d1_mom12_with | 5Y | 50 | +25.1 | +0.502 ±0.509 | +1.60 | n<100 screen ✓ |
| usdjpy_h1_donchian_engine@v1 | -d1_mom12_with | 10Y | 213 | +58.7 | +0.276 ±0.252 | +1.80 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 5Y | 332 | +143.7 | +0.433 ±0.195 | 1.713 | 14.6 |  |
| usdjpy_h1_donchian_engine@v1 | base | USDJPY | H1 | 10Y | 638 | +187.9 | +0.294 ±0.139 | 1.454 | 23.2 |  |
| usdjpy_h1_donchian_engine@v1 | +vol_calm | USDJPY | H1 | 5Y | 170 | +57.6 | +0.339 ±0.294 | 1.492 | 14.4 |  |
| usdjpy_h1_donchian_engine@v1 | +vol_calm | USDJPY | H1 | 10Y | 312 | +67.6 | +0.217 ±0.213 | 1.299 | 21.0 |  |
| usdjpy_h1_donchian_engine@v1 | -vol_calm | USDJPY | H1 | 5Y | 274 | +78.7 | +0.287 ±0.197 | 1.462 | 25.2 |  |
| usdjpy_h1_donchian_engine@v1 | -vol_calm | USDJPY | H1 | 10Y | 526 | +89.3 | +0.170 ±0.141 | 1.256 | 25.2 |  |
| usdjpy_h1_donchian_engine@v1 | +vol_expanding | USDJPY | H1 | 5Y | 130 | +20.7 | +0.159 ±0.251 | 1.263 | 13.3 |  |
| usdjpy_h1_donchian_engine@v1 | +vol_expanding | USDJPY | H1 | 10Y | 240 | +30.2 | +0.126 ±0.182 | 1.2 | 13.3 |  |
| usdjpy_h1_donchian_engine@v1 | -vol_expanding | USDJPY | H1 | 5Y | 295 | +131.8 | +0.447 ±0.215 | 1.707 | 12.5 |  |
| usdjpy_h1_donchian_engine@v1 | -vol_expanding | USDJPY | H1 | 10Y | 554 | +161.7 | +0.292 ±0.155 | 1.432 | 27.0 |  |
| usdjpy_h1_donchian_engine@v1 | +d1_uptrend | USDJPY | H1 | 5Y | 257 | +110.9 | +0.431 ±0.223 | 1.712 | 10.0 |  |
| usdjpy_h1_donchian_engine@v1 | +d1_uptrend | USDJPY | H1 | 10Y | 378 | +152.5 | +0.403 ±0.187 | 1.656 | 17.6 |  |
| usdjpy_h1_donchian_engine@v1 | -d1_uptrend | USDJPY | H1 | 5Y | 86 | +28.8 | +0.335 ±0.355 | 1.543 | 8.4 | n<100 |
| usdjpy_h1_donchian_engine@v1 | -d1_uptrend | USDJPY | H1 | 10Y | 240 | +38.3 | +0.159 ±0.211 | 1.232 | 25.5 |  |
| usdjpy_h1_donchian_engine@v1 | +d1_mom12_with | USDJPY | H1 | 5Y | 289 | +123.1 | +0.426 ±0.209 | 1.697 | 11.2 |  |
| usdjpy_h1_donchian_engine@v1 | +d1_mom12_with | USDJPY | H1 | 10Y | 386 | +131.3 | +0.340 ±0.177 | 1.537 | 21.8 |  |
| usdjpy_h1_donchian_engine@v1 | -d1_mom12_with | USDJPY | H1 | 5Y | 50 | +25.1 | +0.502 ±0.509 | 1.856 | 7.6 | n<100 |
| usdjpy_h1_donchian_engine@v1 | -d1_mom12_with | USDJPY | H1 | 10Y | 213 | +58.7 | +0.276 ±0.252 | 1.414 | 20.0 |  |
