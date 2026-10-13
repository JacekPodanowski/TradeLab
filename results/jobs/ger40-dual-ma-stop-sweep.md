# JOB ger40-dual-ma-stop-sweep | sweep | ger40_h1_dual_ma_long_trend@v1 | 2026-10-13 12:38 UTC | 8 runs in 26s
Q: On GER40 H1, does ger40_h1_dual_ma_long_trend@v1 earn more with a 45, 67, 100 or 135-point stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base (sl_points=67) | 5Y | 477 | +71.7 | +0.150 ±0.098 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | base (sl_points=67) | 10Y | 950 | +102.2 | +0.108 ±0.066 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=45 | 5Y | 477 | +72.1 | +0.151 ±0.126 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=45 | 10Y | 950 | +98.3 | +0.103 ±0.085 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=100 | 5Y | 477 | +60.6 | +0.127 ±0.074 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=100 | 10Y | 950 | +77.1 | +0.081 ±0.049 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=135 | 5Y | 477 | +31.9 | +0.067 ±0.060 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=135 | 10Y | 950 | +48.5 | +0.051 ±0.039 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v1 | base (sl_points=67) | GER40 | H1 | 5Y | 477 | +71.7 | +0.150 ±0.098 | 1.316 | 17.7 |  |
| ger40_h1_dual_ma_long_trend@v1 | base (sl_points=67) | GER40 | H1 | 10Y | 950 | +102.2 | +0.108 ±0.066 | 1.237 | 20.0 |  |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=45 | GER40 | H1 | 5Y | 477 | +72.1 | +0.151 ±0.126 | 1.252 | 17.3 |  |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=45 | GER40 | H1 | 10Y | 950 | +98.3 | +0.103 ±0.085 | 1.175 | 28.0 |  |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=100 | GER40 | H1 | 5Y | 477 | +60.6 | +0.127 ±0.074 | 1.357 | 13.2 |  |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=100 | GER40 | H1 | 10Y | 950 | +77.1 | +0.081 ±0.049 | 1.239 | 18.3 |  |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=135 | GER40 | H1 | 5Y | 477 | +31.9 | +0.067 ±0.060 | 1.221 | 14.3 |  |
| ger40_h1_dual_ma_long_trend@v1 | sl_points=135 | GER40 | H1 | 10Y | 950 | +48.5 | +0.051 ±0.039 | 1.187 | 15.4 |  |
