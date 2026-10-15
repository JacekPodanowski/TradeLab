# JOB auto-regime-ichimoku_gold_breakout-v1 | filter | ichimoku_gold_breakout@v1 | 2026-10-15 12:49 UTC | 14 runs in 101s
Q: Does ichimoku_gold_breakout@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 | base | 5Y | 547 | +31.0 | +0.057 ±0.096 | screen ✓ |
| ichimoku_gold_breakout@v1 | base | 10Y | 1050 | +40.6 | +0.039 ±0.068 | screen ✓ |
| ichimoku_gold_breakout@v1 | +vol_calm | 5Y | 168 | -8.6 | -0.051 ±0.173 |  |
| ichimoku_gold_breakout@v1 | +vol_calm | 10Y | 322 | -12.2 | -0.038 ±0.124 |  |
| ichimoku_gold_breakout@v1 | -vol_calm | 5Y | 420 | +35.0 | +0.083 ±0.109 | screen ✓ |
| ichimoku_gold_breakout@v1 | -vol_calm | 10Y | 808 | +41.2 | +0.051 ±0.078 | screen ✓ |
| ichimoku_gold_breakout@v1 | +vol_expanding | 5Y | 165 | +30.0 | +0.182 ±0.172 | screen ✓ |
| ichimoku_gold_breakout@v1 | +vol_expanding | 10Y | 320 | +41.0 | +0.128 ±0.121 | screen ✓ |
| ichimoku_gold_breakout@v1 | -vol_expanding | 5Y | 420 | +10.0 | +0.024 ±0.110 |  |
| ichimoku_gold_breakout@v1 | -vol_expanding | 10Y | 805 | -7.1 | -0.009 ±0.079 |  |
| ichimoku_gold_breakout@v1 | +d1_uptrend | 5Y | 451 | +27.7 | +0.061 ±0.106 | screen ✓ |
| ichimoku_gold_breakout@v1 | +d1_uptrend | 10Y | 791 | +29.3 | +0.037 ±0.079 |  |
| ichimoku_gold_breakout@v1 | -d1_uptrend | 5Y | 100 | -0.9 | -0.009 ±0.217 |  |
| ichimoku_gold_breakout@v1 | -d1_uptrend | 10Y | 202 | -0.2 | -0.001 ±0.155 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ichimoku_gold_breakout@v1 | base | XAUUSD | H1 | 5Y | 547 | +31.0 | +0.057 ±0.096 | 1.093 | 56.3 |  |
| ichimoku_gold_breakout@v1 | base | XAUUSD | H1 | 10Y | 1050 | +40.6 | +0.039 ±0.068 | 1.063 | 56.3 |  |
| ichimoku_gold_breakout@v1 | +vol_calm | XAUUSD | H1 | 5Y | 168 | -8.6 | -0.051 ±0.173 | 0.924 | 26.3 |  |
| ichimoku_gold_breakout@v1 | +vol_calm | XAUUSD | H1 | 10Y | 322 | -12.2 | -0.038 ±0.124 | 0.942 | 29.9 |  |
| ichimoku_gold_breakout@v1 | -vol_calm | XAUUSD | H1 | 5Y | 420 | +35.0 | +0.083 ±0.109 | 1.14 | 45.5 |  |
| ichimoku_gold_breakout@v1 | -vol_calm | XAUUSD | H1 | 10Y | 808 | +41.2 | +0.051 ±0.078 | 1.084 | 46.5 |  |
| ichimoku_gold_breakout@v1 | +vol_expanding | XAUUSD | H1 | 5Y | 165 | +30.0 | +0.182 ±0.172 | 1.34 | 18.0 |  |
| ichimoku_gold_breakout@v1 | +vol_expanding | XAUUSD | H1 | 10Y | 320 | +41.0 | +0.128 ±0.121 | 1.237 | 24.6 |  |
| ichimoku_gold_breakout@v1 | -vol_expanding | XAUUSD | H1 | 5Y | 420 | +10.0 | +0.024 ±0.110 | 1.037 | 44.1 |  |
| ichimoku_gold_breakout@v1 | -vol_expanding | XAUUSD | H1 | 10Y | 805 | -7.1 | -0.009 ±0.079 | 0.986 | 53.7 |  |
| ichimoku_gold_breakout@v1 | +d1_uptrend | XAUUSD | H1 | 5Y | 451 | +27.7 | +0.061 ±0.106 | 1.1 | 44.9 |  |
| ichimoku_gold_breakout@v1 | +d1_uptrend | XAUUSD | H1 | 10Y | 791 | +29.3 | +0.037 ±0.079 | 1.06 | 50.4 |  |
| ichimoku_gold_breakout@v1 | -d1_uptrend | XAUUSD | H1 | 5Y | 100 | -0.9 | -0.009 ±0.217 | 0.985 | 18.9 |  |
| ichimoku_gold_breakout@v1 | -d1_uptrend | XAUUSD | H1 | 10Y | 202 | -0.2 | -0.001 ±0.155 | 0.998 | 21.9 |  |
