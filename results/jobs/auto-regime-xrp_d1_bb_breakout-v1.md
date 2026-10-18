# JOB auto-regime-xrp_d1_bb_breakout-v1 | filter | xrp_d1_bb_breakout@v1 | 2026-10-18 22:38 UTC | 18 runs in 293s
Q: Does xrp_d1_bb_breakout@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 | base | 5Y | 36 | +26.6 | +0.738 ±1.007 | +1.20 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | base | 10Y | 60 | +39.5 | +0.659 ±0.712 | +1.51 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | +vol_calm | 5Y | 11 | -0.5 | -0.048 ±0.123 | -0.66 | n<100 |
| xrp_d1_bb_breakout@v1 | +vol_calm | 10Y | 25 | -2.1 | -0.086 ±0.334 | -0.43 | n<100 |
| xrp_d1_bb_breakout@v1 | -vol_calm | 5Y | 27 | +21.8 | +0.808 ±1.330 | +1.00 | n<100 |
| xrp_d1_bb_breakout@v1 | -vol_calm | 10Y | 39 | +44.1 | +1.132 ±1.072 | +1.69 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | +vol_expanding | 5Y | 20 | +21.2 | +1.061 ±1.790 | +0.98 | n<100 |
| xrp_d1_bb_breakout@v1 | +vol_expanding | 10Y | 29 | +36.7 | +1.266 ±1.397 | +1.46 | n<100 |
| xrp_d1_bb_breakout@v1 | -vol_expanding | 5Y | 20 | -0.2 | -0.010 ±0.191 | -0.09 | n<100 |
| xrp_d1_bb_breakout@v1 | -vol_expanding | 10Y | 40 | +3.3 | +0.082 ±0.326 | +0.42 | n<100 |
| xrp_d1_bb_breakout@v1 | +d1_uptrend | 5Y | 22 | +18.4 | +0.835 ±1.632 | +0.85 | n<100 |
| xrp_d1_bb_breakout@v1 | +d1_uptrend | 10Y | 37 | +42.6 | +1.152 ±1.131 | +1.64 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | -d1_uptrend | 5Y | 15 | +1.1 | +0.073 ±0.205 | +0.60 | n<100 |
| xrp_d1_bb_breakout@v1 | -d1_uptrend | 10Y | 28 | -2.5 | -0.089 ±0.216 | -0.69 | n<100 |
| xrp_d1_bb_breakout@v1 | +d1_mom12_with | 5Y | 23 | +9.0 | +0.389 ±0.745 | +0.86 | n<100 |
| xrp_d1_bb_breakout@v1 | +d1_mom12_with | 10Y | 38 | +28.6 | +0.754 ±0.701 | +1.72 | n<100 screen ✓ |
| xrp_d1_bb_breakout@v1 | -d1_mom12_with | 5Y | 13 | +20.7 | +1.595 ±2.738 | +0.96 | n<100 |
| xrp_d1_bb_breakout@v1 | -d1_mom12_with | 10Y | 25 | +16.4 | +0.655 ±1.439 | +0.76 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_bb_breakout@v1 | base | XRPUSD | H4 | 5Y | 36 | +26.6 | +0.738 ±1.007 | 4.971 | 3.2 | n<100 |
| xrp_d1_bb_breakout@v1 | base | XRPUSD | H4 | 10Y | 60 | +39.5 | +0.659 ±0.712 | 3.229 | 6.8 | n<100 ! |
| xrp_d1_bb_breakout@v1 | +vol_calm | XRPUSD | H4 | 5Y | 11 | -0.5 | -0.048 ±0.123 | 0.592 | 1.1 | n<100 |
| xrp_d1_bb_breakout@v1 | +vol_calm | XRPUSD | H4 | 10Y | 25 | -2.1 | -0.086 ±0.334 | 0.715 | 6.0 | n<100 ! |
| xrp_d1_bb_breakout@v1 | -vol_calm | XRPUSD | H4 | 5Y | 27 | +21.8 | +0.808 ±1.330 | 4.207 | 3.5 | n<100 |
| xrp_d1_bb_breakout@v1 | -vol_calm | XRPUSD | H4 | 10Y | 39 | +44.1 | +1.132 ±1.072 | 4.81 | 3.5 | n<100 ! |
| xrp_d1_bb_breakout@v1 | +vol_expanding | XRPUSD | H4 | 5Y | 20 | +21.2 | +1.061 ±1.790 | 5.287 | 2.0 | n<100 |
| xrp_d1_bb_breakout@v1 | +vol_expanding | XRPUSD | H4 | 10Y | 29 | +36.7 | +1.266 ±1.397 | 5.168 | 2.6 | n<100 ! |
| xrp_d1_bb_breakout@v1 | -vol_expanding | XRPUSD | H4 | 5Y | 20 | -0.2 | -0.010 ±0.191 | 0.943 | 2.7 | n<100 |
| xrp_d1_bb_breakout@v1 | -vol_expanding | XRPUSD | H4 | 10Y | 40 | +3.3 | +0.082 ±0.326 | 1.295 | 6.9 | n<100 ! |
| xrp_d1_bb_breakout@v1 | +d1_uptrend | XRPUSD | H4 | 5Y | 22 | +18.4 | +0.835 ±1.632 | 4.238 | 5.4 | n<100 |
| xrp_d1_bb_breakout@v1 | +d1_uptrend | XRPUSD | H4 | 10Y | 37 | +42.6 | +1.152 ±1.131 | 5.132 | 5.4 | n<100 ! |
| xrp_d1_bb_breakout@v1 | -d1_uptrend | XRPUSD | H4 | 5Y | 15 | +1.1 | +0.073 ±0.205 | 1.487 | 1.3 | n<100 |
| xrp_d1_bb_breakout@v1 | -d1_uptrend | XRPUSD | H4 | 10Y | 28 | -2.5 | -0.089 ±0.216 | 0.711 | 6.4 | n<100 ! |
| xrp_d1_bb_breakout@v1 | +d1_mom12_with | XRPUSD | H4 | 5Y | 23 | +9.0 | +0.389 ±0.745 | 2.628 | 2.5 | n<100 |
| xrp_d1_bb_breakout@v1 | +d1_mom12_with | XRPUSD | H4 | 10Y | 38 | +28.6 | +0.754 ±0.701 | 3.959 | 2.7 | n<100 ! |
| xrp_d1_bb_breakout@v1 | -d1_mom12_with | XRPUSD | H4 | 5Y | 13 | +20.7 | +1.595 ±2.738 | 10.574 | 1.3 | n<100 |
| xrp_d1_bb_breakout@v1 | -d1_mom12_with | XRPUSD | H4 | 10Y | 25 | +16.4 | +0.655 ±1.439 | 3.228 | 5.4 | n<100 ! |

Data warnings:
- xrp_d1_bb_breakout@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|+vol_calm|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|-vol_calm|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|+vol_expanding|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|-vol_expanding|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|+d1_uptrend|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|-d1_uptrend|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|+d1_mom12_with|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout@v1|-d1_mom12_with|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
