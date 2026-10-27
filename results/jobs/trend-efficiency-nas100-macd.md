# JOB trend-efficiency-nas100-macd | filter | nas100_macd_session@v4 | 2026-10-27 09:05 UTC | 9 runs in 60s
Q: Does kama's efficiency ratio > 0.3 remove losing entries from nas100_macd_session v4?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| nas100_macd_session@v4 | base | 3Y | 185 | +12.9 | +0.070 ±0.123 | +0.93 | screen ✓ |
| nas100_macd_session@v4 | base | 5Y | 269 | +29.7 | +0.110 ±0.101 | +1.81 | screen ✓ |
| nas100_macd_session@v4 | base | 10Y | 485 | +39.6 | +0.082 ±0.074 | +1.83 | screen ✓ |
| nas100_macd_session@v4 | +er03 | 3Y | 81 | +21.8 | +0.270 ±0.178 | +2.39 | n<100 screen ✓ |
| nas100_macd_session@v4 | +er03 | 5Y | 118 | +30.2 | +0.256 ±0.149 | +2.73 | screen ✓ |
| nas100_macd_session@v4 | +er03 | 10Y | 198 | +28.0 | +0.141 ±0.116 | +1.96 | screen ✓ |
| nas100_macd_session@v4 | -er03 | 3Y | 112 | -4.7 | -0.042 ±0.159 | -0.43 |  |
| nas100_macd_session@v4 | -er03 | 5Y | 162 | +3.9 | +0.024 ±0.131 | +0.30 |  |
| nas100_macd_session@v4 | -er03 | 10Y | 308 | +17.6 | +0.057 ±0.092 | +1.02 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| nas100_macd_session@v4 | base | NAS100 | H1 | 3Y | 185 | +12.9 | +0.070 ±0.123 | 1.157 | 10.0 |  |
| nas100_macd_session@v4 | base | NAS100 | H1 | 5Y | 269 | +29.7 | +0.110 ±0.101 | 1.262 | 10.0 |  |
| nas100_macd_session@v4 | base | NAS100 | H1 | 10Y | 485 | +39.6 | +0.082 ±0.074 | 1.191 | 13.6 |  |
| nas100_macd_session@v4 | +er03 | NAS100 | H1 | 3Y | 81 | +21.8 | +0.270 ±0.178 | 1.795 | 4.2 | n<100 |
| nas100_macd_session@v4 | +er03 | NAS100 | H1 | 5Y | 118 | +30.2 | +0.256 ±0.149 | 1.732 | 4.2 |  |
| nas100_macd_session@v4 | +er03 | NAS100 | H1 | 10Y | 198 | +28.0 | +0.141 ±0.116 | 1.351 | 13.1 |  |
| nas100_macd_session@v4 | -er03 | NAS100 | H1 | 3Y | 112 | -4.7 | -0.042 ±0.159 | 0.917 | 9.7 |  |
| nas100_macd_session@v4 | -er03 | NAS100 | H1 | 5Y | 162 | +3.9 | +0.024 ±0.131 | 1.051 | 9.7 |  |
| nas100_macd_session@v4 | -er03 | NAS100 | H1 | 10Y | 308 | +17.6 | +0.057 ±0.092 | 1.13 | 9.7 |  |
