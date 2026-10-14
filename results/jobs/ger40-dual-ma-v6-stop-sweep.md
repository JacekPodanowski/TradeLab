# JOB ger40-dual-ma-v6-stop-sweep | sweep | ger40_h1_dual_ma_long_trend@v6 | 2026-10-14 12:32 UTC | 8 runs in 30s
Q: On GER40 H1, does ger40_h1_dual_ma_long_trend@v6 earn more with a 51, 67, 83 or 99-point stop?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
tried 3 variants besides the version itself: the best of 4 flatters itself (counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside the intervals is noise.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base (sl_points=67) | 5Y | 477 | +91.7 | +0.192 ±0.108 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base (sl_points=67) | 10Y | 950 | +119.5 | +0.126 ±0.071 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=51 | 5Y | 477 | +81.5 | +0.171 ±0.129 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=51 | 10Y | 950 | +96.2 | +0.101 ±0.085 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=83 | 5Y | 477 | +77.7 | +0.163 ±0.093 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=83 | 10Y | 950 | +97.7 | +0.103 ±0.060 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=99 | 5Y | 477 | +70.3 | +0.147 ±0.081 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=99 | 10Y | 950 | +83.8 | +0.088 ±0.053 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base (sl_points=67) | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base (sl_points=67) | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=51 | GER40 | H1 | 5Y | 477 | +81.5 | +0.171 ±0.129 | 1.296 | 17.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=51 | GER40 | H1 | 10Y | 950 | +96.2 | +0.101 ±0.085 | 1.18 | 28.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=83 | GER40 | H1 | 5Y | 477 | +77.7 | +0.163 ±0.093 | 1.392 | 13.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=83 | GER40 | H1 | 10Y | 950 | +97.7 | +0.103 ±0.060 | 1.26 | 21.5 |  |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=99 | GER40 | H1 | 5Y | 477 | +70.3 | +0.147 ±0.081 | 1.406 | 11.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | sl_points=99 | GER40 | H1 | 10Y | 950 | +83.8 | +0.088 ±0.053 | 1.254 | 17.6 |  |
