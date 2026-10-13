# JOB ger40-dual-ma-target-sweep | sweep | ger40_h1_dual_ma_long_trend@v1 | 2026-10-13 00:23 UTC | 8 runs in 28s
Q: On GER40 H1, does ger40_h1_dual_ma_long_trend@v1 earn more with a 120, 185, 260 or 400-point target?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base (tp_points=185) | 5Y | 477 | +71.7 | +0.150 ±0.098 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | base (tp_points=185) | 10Y | 950 | +102.2 | +0.108 ±0.066 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=120 | 5Y | 477 | +80.5 | +0.169 ±0.087 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=120 | 10Y | 950 | +103.1 | +0.109 ±0.059 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=260 | 5Y | 477 | +91.7 | +0.192 ±0.108 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=260 | 10Y | 950 | +119.5 | +0.126 ±0.071 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=400 | 5Y | 477 | +90.3 | +0.189 ±0.111 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=400 | 10Y | 950 | +115.1 | +0.121 ±0.073 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base (tp_points=185) | GER40 | H1 | 5Y | 477 | +71.7 | +0.150 ±0.098 | 1.316 | 17.7 |  |
| ger40_h1_dual_ma_long_trend@v1 | base (tp_points=185) | GER40 | H1 | 10Y | 950 | +102.2 | +0.108 ±0.066 | 1.237 | 20.0 |  |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=120 | GER40 | H1 | 5Y | 477 | +80.5 | +0.169 ±0.087 | 1.384 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=120 | GER40 | H1 | 10Y | 950 | +103.1 | +0.109 ±0.059 | 1.251 | 13.6 |  |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=260 | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=260 | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=400 | GER40 | H1 | 5Y | 477 | +90.3 | +0.189 ±0.111 | 1.396 | 18.3 |  |
| ger40_h1_dual_ma_long_trend@v1 | tp_points=400 | GER40 | H1 | 10Y | 950 | +115.1 | +0.121 ±0.073 | 1.263 | 19.4 |  |
