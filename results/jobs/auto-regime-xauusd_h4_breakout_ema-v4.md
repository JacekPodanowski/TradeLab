# JOB auto-regime-xauusd_h4_breakout_ema-v4 | filter | xauusd_h4_breakout_ema@v4 | 2026-10-19 01:53 UTC | 18 runs in 142s
Q: Does xauusd_h4_breakout_ema@v4 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | 5Y | 134 | +57.6 | +0.430 ±0.170 | +4.00 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | base | 10Y | 212 | +60.1 | +0.283 ±0.136 | +3.37 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +vol_calm | 5Y | 36 | +12.9 | +0.358 ±0.334 | +1.76 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | +vol_calm | 10Y | 66 | +19.6 | +0.297 ±0.243 | +2.03 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | -vol_calm | 5Y | 114 | +55.7 | +0.489 ±0.182 | +4.16 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | -vol_calm | 10Y | 167 | +51.0 | +0.306 ±0.153 | +3.20 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +vol_expanding | 5Y | 54 | +34.2 | +0.633 ±0.259 | +3.51 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | +vol_expanding | 10Y | 81 | +31.6 | +0.390 ±0.222 | +2.74 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | -vol_expanding | 5Y | 88 | +24.2 | +0.275 ±0.214 | +2.18 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v4 | -vol_expanding | 10Y | 142 | +30.8 | +0.217 ±0.166 | +2.19 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +d1_uptrend | 5Y | 134 | +55.0 | +0.410 ±0.170 | +3.83 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +d1_uptrend | 10Y | 212 | +57.5 | +0.271 ±0.136 | +3.24 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | -d1_uptrend | 5Y | 1 | +1.5 | +1.536 | +1.00 | n<100 |
| xauusd_h4_breakout_ema@v4 | -d1_uptrend | 10Y | 1 | +1.5 | +1.536 | +1.00 | n<100 |
| xauusd_h4_breakout_ema@v4 | +d1_mom12_with | 5Y | 134 | +57.6 | +0.430 ±0.170 | +4.00 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | +d1_mom12_with | 10Y | 212 | +60.1 | +0.283 ±0.136 | +3.37 | screen ✓ |
| xauusd_h4_breakout_ema@v4 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| xauusd_h4_breakout_ema@v4 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 5Y | 134 | +57.6 | +0.430 ±0.170 | 2.059 | 4.1 |  |
| xauusd_h4_breakout_ema@v4 | base | XAUUSD | H4 | 10Y | 212 | +60.1 | +0.283 ±0.136 | 1.614 | 10.3 |  |
| xauusd_h4_breakout_ema@v4 | +vol_calm | XAUUSD | H4 | 5Y | 36 | +12.9 | +0.358 ±0.334 | 1.828 | 3.8 | n<100 |
| xauusd_h4_breakout_ema@v4 | +vol_calm | XAUUSD | H4 | 10Y | 66 | +19.6 | +0.297 ±0.243 | 1.663 | 7.5 | n<100 |
| xauusd_h4_breakout_ema@v4 | -vol_calm | XAUUSD | H4 | 5Y | 114 | +55.7 | +0.489 ±0.182 | 2.292 | 3.2 |  |
| xauusd_h4_breakout_ema@v4 | -vol_calm | XAUUSD | H4 | 10Y | 167 | +51.0 | +0.306 ±0.153 | 1.674 | 8.5 |  |
| xauusd_h4_breakout_ema@v4 | +vol_expanding | XAUUSD | H4 | 5Y | 54 | +34.2 | +0.633 ±0.259 | 2.946 | 2.2 | n<100 |
| xauusd_h4_breakout_ema@v4 | +vol_expanding | XAUUSD | H4 | 10Y | 81 | +31.6 | +0.390 ±0.222 | 1.916 | 7.8 | n<100 |
| xauusd_h4_breakout_ema@v4 | -vol_expanding | XAUUSD | H4 | 5Y | 88 | +24.2 | +0.275 ±0.214 | 1.582 | 5.9 | n<100 |
| xauusd_h4_breakout_ema@v4 | -vol_expanding | XAUUSD | H4 | 10Y | 142 | +30.8 | +0.217 ±0.166 | 1.446 | 13.8 |  |
| xauusd_h4_breakout_ema@v4 | +d1_uptrend | XAUUSD | H4 | 5Y | 134 | +55.0 | +0.410 ±0.170 | 1.994 | 6.6 |  |
| xauusd_h4_breakout_ema@v4 | +d1_uptrend | XAUUSD | H4 | 10Y | 212 | +57.5 | +0.271 ±0.136 | 1.582 | 11.5 |  |
| xauusd_h4_breakout_ema@v4 | -d1_uptrend | XAUUSD | H4 | 5Y | 1 | +1.5 | +1.536 | - | 0.0 | n<100 |
| xauusd_h4_breakout_ema@v4 | -d1_uptrend | XAUUSD | H4 | 10Y | 1 | +1.5 | +1.536 | - | 0.0 | n<100 |
| xauusd_h4_breakout_ema@v4 | +d1_mom12_with | XAUUSD | H4 | 5Y | 134 | +57.6 | +0.430 ±0.170 | 2.059 | 4.1 |  |
| xauusd_h4_breakout_ema@v4 | +d1_mom12_with | XAUUSD | H4 | 10Y | 212 | +60.1 | +0.283 ±0.136 | 1.614 | 10.3 |  |
| xauusd_h4_breakout_ema@v4 | -d1_mom12_with | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| xauusd_h4_breakout_ema@v4 | -d1_mom12_with | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
