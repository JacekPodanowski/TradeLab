# JOB auto-regime-xauusd_h4_breakout_ema-v1 | filter | xauusd_h4_breakout_ema@v1 | 2026-10-15 13:29 UTC | 14 runs in 99s
Q: Does xauusd_h4_breakout_ema@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | 5Y | 168 | +45.7 | +0.272 ±0.178 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | base | 10Y | 325 | +32.6 | +0.100 ±0.127 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +vol_calm | 5Y | 45 | +1.5 | +0.033 ±0.342 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_calm | 10Y | 84 | +2.4 | +0.028 ±0.247 | n<100 |
| xauusd_h4_breakout_ema@v1 | -vol_calm | 5Y | 144 | +49.0 | +0.340 ±0.193 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | -vol_calm | 10Y | 267 | +43.9 | +0.164 ±0.140 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | 5Y | 60 | +42.1 | +0.702 ±0.301 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | 10Y | 103 | +37.4 | +0.363 ±0.233 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | 5Y | 121 | +18.0 | +0.149 ±0.209 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | 10Y | 244 | +5.5 | +0.022 ±0.145 |  |
| xauusd_h4_breakout_ema@v1 | +d1_uptrend | 5Y | 156 | +40.2 | +0.258 ±0.185 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | +d1_uptrend | 10Y | 273 | +38.2 | +0.140 ±0.138 | screen ✓ |
| xauusd_h4_breakout_ema@v1 | -d1_uptrend | 5Y | 17 | +0.4 | +0.022 ±0.552 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_uptrend | 10Y | 39 | -5.8 | -0.148 ±0.346 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 5Y | 168 | +45.7 | +0.272 ±0.178 | 1.508 | 7.8 |  |
| xauusd_h4_breakout_ema@v1 | base | XAUUSD | H4 | 10Y | 325 | +32.6 | +0.100 ±0.127 | 1.166 | 20.1 |  |
| xauusd_h4_breakout_ema@v1 | +vol_calm | XAUUSD | H4 | 5Y | 45 | +1.5 | +0.033 ±0.342 | 1.052 | 12.3 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_calm | XAUUSD | H4 | 10Y | 84 | +2.4 | +0.028 ±0.247 | 1.044 | 14.2 | n<100 |
| xauusd_h4_breakout_ema@v1 | -vol_calm | XAUUSD | H4 | 5Y | 144 | +49.0 | +0.340 ±0.193 | 1.668 | 6.6 |  |
| xauusd_h4_breakout_ema@v1 | -vol_calm | XAUUSD | H4 | 10Y | 267 | +43.9 | +0.164 ±0.140 | 1.285 | 19.3 |  |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 60 | +42.1 | +0.702 ±0.301 | 2.777 | 4.2 | n<100 |
| xauusd_h4_breakout_ema@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 103 | +37.4 | +0.363 ±0.233 | 1.701 | 9.4 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 121 | +18.0 | +0.149 ±0.209 | 1.255 | 11.8 |  |
| xauusd_h4_breakout_ema@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 244 | +5.5 | +0.022 ±0.145 | 1.035 | 27.4 |  |
| xauusd_h4_breakout_ema@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 156 | +40.2 | +0.258 ±0.185 | 1.476 | 11.7 |  |
| xauusd_h4_breakout_ema@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 273 | +38.2 | +0.140 ±0.138 | 1.239 | 15.3 |  |
| xauusd_h4_breakout_ema@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 17 | +0.4 | +0.022 ±0.552 | 1.035 | 7.0 | n<100 |
| xauusd_h4_breakout_ema@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 39 | -5.8 | -0.148 ±0.346 | 0.785 | 15.3 | n<100 |
