# JOB auto-regime-xauusd_h4_breakout_ema-v2 | filter | xauusd_h4_breakout_ema@v2 | 2026-10-16 01:05 UTC | 14 runs in 97s
Q: Does xauusd_h4_breakout_ema@v2 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 | base | 5Y | 142 | +46.6 | +0.328 ±0.195 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | base | 10Y | 241 | +40.9 | +0.170 ±0.147 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +vol_calm | 5Y | 37 | +9.9 | +0.268 ±0.388 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | +vol_calm | 10Y | 69 | +15.8 | +0.229 ±0.277 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | -vol_calm | 5Y | 123 | +44.6 | +0.363 ±0.209 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | -vol_calm | 10Y | 196 | +41.1 | +0.210 ±0.163 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +vol_expanding | 5Y | 52 | +38.5 | +0.741 ±0.321 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | +vol_expanding | 10Y | 85 | +34.0 | +0.400 ±0.257 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | -vol_expanding | 5Y | 98 | +23.9 | +0.243 ±0.233 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | -vol_expanding | 10Y | 173 | +16.2 | +0.094 ±0.172 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +d1_uptrend | 5Y | 137 | +42.2 | +0.308 ±0.199 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +d1_uptrend | 10Y | 234 | +38.8 | +0.166 ±0.150 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | -d1_uptrend | 5Y | 6 | +3.4 | +0.569 ±0.919 | n<100 |
| xauusd_h4_breakout_ema@v2 | -d1_uptrend | 10Y | 8 | +1.1 | +0.137 ±0.818 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 5Y | 142 | +46.6 | +0.328 ±0.195 | 1.636 | 9.2 |  |
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 10Y | 241 | +40.9 | +0.170 ±0.147 | 1.296 | 11.5 |  |
| xauusd_h4_breakout_ema@v2 | +vol_calm | XAUUSD | H4 | 5Y | 37 | +9.9 | +0.268 ±0.388 | 1.495 | 4.3 | n<100 |
| xauusd_h4_breakout_ema@v2 | +vol_calm | XAUUSD | H4 | 10Y | 69 | +15.8 | +0.229 ±0.277 | 1.419 | 5.8 | n<100 |
| xauusd_h4_breakout_ema@v2 | -vol_calm | XAUUSD | H4 | 5Y | 123 | +44.6 | +0.363 ±0.209 | 1.722 | 9.2 |  |
| xauusd_h4_breakout_ema@v2 | -vol_calm | XAUUSD | H4 | 10Y | 196 | +41.1 | +0.210 ±0.163 | 1.377 | 11.0 |  |
| xauusd_h4_breakout_ema@v2 | +vol_expanding | XAUUSD | H4 | 5Y | 52 | +38.5 | +0.741 ±0.321 | 2.955 | 4.2 | n<100 |
| xauusd_h4_breakout_ema@v2 | +vol_expanding | XAUUSD | H4 | 10Y | 85 | +34.0 | +0.400 ±0.257 | 1.795 | 8.1 | n<100 |
| xauusd_h4_breakout_ema@v2 | -vol_expanding | XAUUSD | H4 | 5Y | 98 | +23.9 | +0.243 ±0.233 | 1.444 | 8.3 | n<100 |
| xauusd_h4_breakout_ema@v2 | -vol_expanding | XAUUSD | H4 | 10Y | 173 | +16.2 | +0.094 ±0.172 | 1.156 | 13.5 |  |
| xauusd_h4_breakout_ema@v2 | +d1_uptrend | XAUUSD | H4 | 5Y | 137 | +42.2 | +0.308 ±0.199 | 1.584 | 11.5 |  |
| xauusd_h4_breakout_ema@v2 | +d1_uptrend | XAUUSD | H4 | 10Y | 234 | +38.8 | +0.166 ±0.150 | 1.288 | 13.3 |  |
| xauusd_h4_breakout_ema@v2 | -d1_uptrend | XAUUSD | H4 | 5Y | 6 | +3.4 | +0.569 ±0.919 | 2.645 | 1.7 | n<100 |
| xauusd_h4_breakout_ema@v2 | -d1_uptrend | XAUUSD | H4 | 10Y | 8 | +1.1 | +0.137 ±0.818 | 1.25 | 4.0 | n<100 |
