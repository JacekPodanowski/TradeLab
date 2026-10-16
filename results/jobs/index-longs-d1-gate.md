# JOB index-longs-d1-gate | filter | ger40_h1_dual_ma_long_trend@v6 | 2026-10-16 00:38 UTC | 20 runs in 110s
Q: Does a daily trend gate keep ger40_h1_dual_ma_long_trend out of the 2022 fall, and at what cost?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | 3Y | 283 | +88.4 | +0.312 ±0.147 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 5Y | 477 | +91.7 | +0.192 ±0.108 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 10Y | 950 | +119.5 | +0.126 ±0.071 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | base | 2022-01-03..2022-10-31 | 67 | +2.2 | +0.033 ±0.312 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | 3Y | 270 | +76.3 | +0.283 ±0.149 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | 5Y | 314 | +68.2 | +0.217 ±0.135 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | 10Y | 705 | +70.4 | +0.100 ±0.079 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | 2022-01-03..2022-10-31 | 0 | +0.0 | - | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | 3Y | 13 | +12.1 | +0.931 ±0.827 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | 5Y | 79 | +14.2 | +0.180 ±0.300 | n<100 screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | 10Y | 173 | +40.1 | +0.232 ±0.192 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | 2022-01-03..2022-10-31 | 9 | +5.3 | +0.588 ±1.135 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | 3Y | 283 | +88.4 | +0.312 ±0.147 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | 5Y | 300 | +85.2 | +0.284 ±0.142 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | 10Y | 642 | +92.1 | +0.144 ±0.085 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | 2022-01-03..2022-10-31 | 0 | +0.0 | - | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | 3Y | 0 | +0.0 | - | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | 5Y | 76 | +5.8 | +0.076 ±0.274 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | 10Y | 215 | +15.8 | +0.073 ±0.157 |  |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | 2022-01-03..2022-10-31 | 0 | +0.0 | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 5Y | 477 | +91.7 | +0.192 ±0.108 | 1.404 | 16.2 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 10Y | 950 | +119.5 | +0.126 ±0.071 | 1.275 | 19.7 |  |
| ger40_h1_dual_ma_long_trend@v6 | base | GER40 | H1 | 2022-01-03..2022-10-31 | 67 | +2.2 | +0.033 ±0.312 | 1.051 | 10.6 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | GER40 | H1 | 3Y | 270 | +76.3 | +0.283 ±0.149 | 1.622 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | GER40 | H1 | 5Y | 314 | +68.2 | +0.217 ±0.135 | 1.461 | 13.3 |  |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | GER40 | H1 | 10Y | 705 | +70.4 | +0.100 ±0.079 | 1.222 | 22.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | +d1_above_sma200 | GER40 | H1 | 2022-01-03..2022-10-31 | 0 | +0.0 | - | - | 0.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | GER40 | H1 | 3Y | 13 | +12.1 | +0.931 ±0.827 | 3.564 | 2.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | GER40 | H1 | 5Y | 79 | +14.2 | +0.180 ±0.300 | 1.309 | 10.4 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | GER40 | H1 | 10Y | 173 | +40.1 | +0.232 ±0.192 | 1.461 | 10.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | -d1_above_sma200 | GER40 | H1 | 2022-01-03..2022-10-31 | 9 | +5.3 | +0.588 ±1.135 | 2.031 | 2.1 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | GER40 | H1 | 3Y | 283 | +88.4 | +0.312 ±0.147 | 1.694 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | GER40 | H1 | 5Y | 300 | +85.2 | +0.284 ±0.142 | 1.622 | 9.9 |  |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | GER40 | H1 | 10Y | 642 | +92.1 | +0.144 ±0.085 | 1.325 | 14.6 |  |
| ger40_h1_dual_ma_long_trend@v6 | +d1_mom12_up | GER40 | H1 | 2022-01-03..2022-10-31 | 0 | +0.0 | - | - | 0.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | GER40 | H1 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | GER40 | H1 | 5Y | 76 | +5.8 | +0.076 ±0.274 | 1.133 | 11.4 | n<100 |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | GER40 | H1 | 10Y | 215 | +15.8 | +0.073 ±0.157 | 1.138 | 15.1 |  |
| ger40_h1_dual_ma_long_trend@v6 | -d1_mom12_up | GER40 | H1 | 2022-01-03..2022-10-31 | 0 | +0.0 | - | - | 0.0 | n<100 |
