# JOB auto-regime-xauusd_h4_breakout_ema-v3 | filter | xauusd_h4_breakout_ema@v3 | 2026-10-18 00:51 UTC | 18 runs in 152s
Q: Does xauusd_h4_breakout_ema@v3 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base | 5Y | 111 | +46.2 | +0.417 ±0.224 | +2.94 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | base | 10Y | 178 | +47.5 | +0.267 ±0.173 | +2.51 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | +vol_calm | 5Y | 34 | +10.3 | +0.302 ±0.405 | +1.22 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | +vol_calm | 10Y | 60 | +17.1 | +0.285 ±0.298 | +1.55 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | -vol_calm | 5Y | 94 | +45.1 | +0.480 ±0.242 | +3.08 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | -vol_calm | 10Y | 139 | +44.4 | +0.319 ±0.196 | +2.65 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | +vol_expanding | 5Y | 43 | +35.5 | +0.827 ±0.357 | +3.23 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | +vol_expanding | 10Y | 67 | +28.9 | +0.431 ±0.294 | +2.31 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | -vol_expanding | 5Y | 75 | +24.4 | +0.325 ±0.269 | +1.98 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v3 | -vol_expanding | 10Y | 124 | +28.8 | +0.232 ±0.205 | +1.87 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | +d1_uptrend | 5Y | 111 | +43.2 | +0.389 ±0.223 | +2.76 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | +d1_uptrend | 10Y | 178 | +44.4 | +0.249 ±0.173 | +2.36 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | -d1_uptrend | 5Y | 1 | +2.1 | +2.060 | +1.00 | n<100 |
| xauusd_h4_breakout_ema@v3 | -d1_uptrend | 10Y | 1 | +2.1 | +2.060 | +1.00 | n<100 |
| xauusd_h4_breakout_ema@v3 | +d1_mom12_with | 5Y | 111 | +46.2 | +0.417 ±0.224 | +2.94 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | +d1_mom12_with | 10Y | 178 | +47.5 | +0.267 ±0.173 | +2.51 | screen ✓ |
| xauusd_h4_breakout_ema@v3 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| xauusd_h4_breakout_ema@v3 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | base | XAUUSD | H4 | 5Y | 111 | +46.2 | +0.417 ±0.224 | 1.846 | 6.3 |  |
| xauusd_h4_breakout_ema@v3 | base | XAUUSD | H4 | 10Y | 178 | +47.5 | +0.267 ±0.173 | 1.496 | 13.6 |  |
| xauusd_h4_breakout_ema@v3 | +vol_calm | XAUUSD | H4 | 5Y | 34 | +10.3 | +0.302 ±0.405 | 1.575 | 4.3 | n<100 |
| xauusd_h4_breakout_ema@v3 | +vol_calm | XAUUSD | H4 | 10Y | 60 | +17.1 | +0.285 ±0.298 | 1.548 | 5.4 | n<100 |
| xauusd_h4_breakout_ema@v3 | -vol_calm | XAUUSD | H4 | 5Y | 94 | +45.1 | +0.480 ±0.242 | 2.021 | 4.8 | n<100 |
| xauusd_h4_breakout_ema@v3 | -vol_calm | XAUUSD | H4 | 10Y | 139 | +44.4 | +0.319 ±0.196 | 1.618 | 9.9 |  |
| xauusd_h4_breakout_ema@v3 | +vol_expanding | XAUUSD | H4 | 5Y | 43 | +35.5 | +0.827 ±0.357 | 3.27 | 4.2 | n<100 |
| xauusd_h4_breakout_ema@v3 | +vol_expanding | XAUUSD | H4 | 10Y | 67 | +28.9 | +0.431 ±0.294 | 1.861 | 8.5 | n<100 |
| xauusd_h4_breakout_ema@v3 | -vol_expanding | XAUUSD | H4 | 5Y | 75 | +24.4 | +0.325 ±0.269 | 1.627 | 6.9 | n<100 |
| xauusd_h4_breakout_ema@v3 | -vol_expanding | XAUUSD | H4 | 10Y | 124 | +28.8 | +0.232 ±0.205 | 1.429 | 14.3 |  |
| xauusd_h4_breakout_ema@v3 | +d1_uptrend | XAUUSD | H4 | 5Y | 111 | +43.2 | +0.389 ±0.223 | 1.775 | 8.2 |  |
| xauusd_h4_breakout_ema@v3 | +d1_uptrend | XAUUSD | H4 | 10Y | 178 | +44.4 | +0.249 ±0.173 | 1.46 | 15.9 |  |
| xauusd_h4_breakout_ema@v3 | -d1_uptrend | XAUUSD | H4 | 5Y | 1 | +2.1 | +2.060 | - | 0.0 | n<100 |
| xauusd_h4_breakout_ema@v3 | -d1_uptrend | XAUUSD | H4 | 10Y | 1 | +2.1 | +2.060 | - | 0.0 | n<100 |
| xauusd_h4_breakout_ema@v3 | +d1_mom12_with | XAUUSD | H4 | 5Y | 111 | +46.2 | +0.417 ±0.224 | 1.846 | 6.3 |  |
| xauusd_h4_breakout_ema@v3 | +d1_mom12_with | XAUUSD | H4 | 10Y | 178 | +47.5 | +0.267 ±0.173 | 1.496 | 13.6 |  |
| xauusd_h4_breakout_ema@v3 | -d1_mom12_with | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| xauusd_h4_breakout_ema@v3 | -d1_mom12_with | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
