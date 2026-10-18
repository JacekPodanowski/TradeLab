# JOB auto-regime-xrp_d1_adx_directional-v1 | filter | xrp_d1_adx_directional@v1 | 2026-10-18 22:35 UTC | 18 runs in 446s
Q: Does xrp_d1_adx_directional@v1 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 | base | 5Y | 30 | +18.7 | +0.625 ±1.020 | +1.01 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | base | 10Y | 59 | +31.6 | +0.535 ±0.608 | +1.45 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | +vol_calm | 5Y | 16 | -0.4 | -0.024 ±0.229 | -0.18 | n<100 |
| xrp_d1_adx_directional@v1 | +vol_calm | 10Y | 31 | -4.9 | -0.157 ±0.150 | -1.67 | n<100 |
| xrp_d1_adx_directional@v1 | -vol_calm | 5Y | 27 | +17.7 | +0.657 ±1.133 | +0.96 | n<100 |
| xrp_d1_adx_directional@v1 | -vol_calm | 10Y | 46 | +33.6 | +0.731 ±0.773 | +1.55 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | +vol_expanding | 5Y | 21 | +17.6 | +0.840 ±1.434 | +0.97 | n<100 |
| xrp_d1_adx_directional@v1 | +vol_expanding | 10Y | 36 | +36.4 | +1.010 ±0.958 | +1.71 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | -vol_expanding | 5Y | 25 | +18.1 | +0.726 ±1.220 | +0.98 | n<100 |
| xrp_d1_adx_directional@v1 | -vol_expanding | 10Y | 45 | +17.0 | +0.378 ±0.708 | +0.88 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | +d1_uptrend | 5Y | 17 | +17.5 | +1.031 ±1.789 | +0.95 | n<100 |
| xrp_d1_adx_directional@v1 | +d1_uptrend | 10Y | 38 | +36.4 | +0.959 ±0.923 | +1.68 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | -d1_uptrend | 5Y | 13 | -2.2 | -0.168 ±0.146 | -1.73 | n<100 |
| xrp_d1_adx_directional@v1 | -d1_uptrend | 10Y | 26 | -4.8 | -0.184 ±0.182 | -1.61 | n<100 |
| xrp_d1_adx_directional@v1 | +d1_mom12_with | 5Y | 19 | +7.9 | +0.416 ±0.947 | +0.73 | n<100 |
| xrp_d1_adx_directional@v1 | +d1_mom12_with | 10Y | 38 | +27.7 | +0.729 ±0.717 | +1.63 | n<100 screen ✓ |
| xrp_d1_adx_directional@v1 | -d1_mom12_with | 5Y | 13 | +17.8 | +1.370 ±2.337 | +0.97 | n<100 |
| xrp_d1_adx_directional@v1 | -d1_mom12_with | 10Y | 26 | +14.5 | +0.557 ±1.179 | +0.78 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xrp_d1_adx_directional@v1 | base | XRPUSD | H4 | 5Y | 30 | +18.7 | +0.625 ±1.020 | 4.814 | 2.5 | n<100 |
| xrp_d1_adx_directional@v1 | base | XRPUSD | H4 | 10Y | 59 | +31.6 | +0.535 ±0.608 | 3.378 | 5.3 | n<100 ! |
| xrp_d1_adx_directional@v1 | +vol_calm | XRPUSD | H4 | 5Y | 16 | -0.4 | -0.024 ±0.229 | 0.865 | 2.8 | n<100 |
| xrp_d1_adx_directional@v1 | +vol_calm | XRPUSD | H4 | 10Y | 31 | -4.9 | -0.157 ±0.150 | 0.353 | 4.9 | n<100 ! |
| xrp_d1_adx_directional@v1 | -vol_calm | XRPUSD | H4 | 5Y | 27 | +17.7 | +0.657 ±1.133 | 4.964 | 1.8 | n<100 |
| xrp_d1_adx_directional@v1 | -vol_calm | XRPUSD | H4 | 10Y | 46 | +33.6 | +0.731 ±0.773 | 4.187 | 3.7 | n<100 ! |
| xrp_d1_adx_directional@v1 | +vol_expanding | XRPUSD | H4 | 5Y | 21 | +17.6 | +0.840 ±1.434 | 5.525 | 1.5 | n<100 |
| xrp_d1_adx_directional@v1 | +vol_expanding | XRPUSD | H4 | 10Y | 36 | +36.4 | +1.010 ±0.958 | 6.398 | 1.5 | n<100 ! |
| xrp_d1_adx_directional@v1 | -vol_expanding | XRPUSD | H4 | 5Y | 25 | +18.1 | +0.726 ±1.220 | 6.19 | 2.3 | n<100 |
| xrp_d1_adx_directional@v1 | -vol_expanding | XRPUSD | H4 | 10Y | 45 | +17.0 | +0.378 ±0.708 | 2.731 | 6.1 | n<100 ! |
| xrp_d1_adx_directional@v1 | +d1_uptrend | XRPUSD | H4 | 5Y | 17 | +17.5 | +1.031 ±1.789 | 8.509 | 1.3 | n<100 |
| xrp_d1_adx_directional@v1 | +d1_uptrend | XRPUSD | H4 | 10Y | 38 | +36.4 | +0.959 ±0.923 | 6.182 | 1.7 | n<100 ! |
| xrp_d1_adx_directional@v1 | -d1_uptrend | XRPUSD | H4 | 5Y | 13 | -2.2 | -0.168 ±0.146 | 0.287 | 2.9 | n<100 |
| xrp_d1_adx_directional@v1 | -d1_uptrend | XRPUSD | H4 | 10Y | 26 | -4.8 | -0.184 ±0.182 | 0.373 | 4.8 | n<100 ! |
| xrp_d1_adx_directional@v1 | +d1_mom12_with | XRPUSD | H4 | 5Y | 19 | +7.9 | +0.416 ±0.947 | 2.89 | 1.9 | n<100 |
| xrp_d1_adx_directional@v1 | +d1_mom12_with | XRPUSD | H4 | 10Y | 38 | +27.7 | +0.729 ±0.717 | 4.02 | 2.9 | n<100 ! |
| xrp_d1_adx_directional@v1 | -d1_mom12_with | XRPUSD | H4 | 5Y | 13 | +17.8 | +1.370 ±2.337 | 12.881 | 1.1 | n<100 |
| xrp_d1_adx_directional@v1 | -d1_mom12_with | XRPUSD | H4 | 10Y | 26 | +14.5 | +0.557 ±1.179 | 3.735 | 3.7 | n<100 ! |

Data warnings:
- xrp_d1_adx_directional@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|+vol_calm|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|-vol_calm|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|+vol_expanding|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|-vol_expanding|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|+d1_uptrend|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|-d1_uptrend|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|+d1_mom12_with|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional@v1|-d1_mom12_with|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
