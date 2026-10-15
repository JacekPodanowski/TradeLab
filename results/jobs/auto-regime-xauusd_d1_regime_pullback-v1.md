# JOB auto-regime-xauusd_d1_regime_pullback-v1 | filter | xauusd_d1_regime_pullback@v1 | 2026-10-15 13:28 UTC | 14 runs in 82s
Q: Does xauusd_d1_regime_pullback@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 | base | 5Y | 242 | +9.8 | +0.041 ±0.035 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | base | 10Y | 526 | +3.7 | +0.007 ±0.017 |  |
| xauusd_d1_regime_pullback@v1 | +vol_calm | 5Y | 143 | +4.6 | +0.032 ±0.042 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | +vol_calm | 10Y | 276 | +1.2 | +0.004 ±0.023 |  |
| xauusd_d1_regime_pullback@v1 | -vol_calm | 5Y | 167 | +9.7 | +0.058 ±0.051 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | -vol_calm | 10Y | 392 | +4.5 | +0.011 ±0.023 |  |
| xauusd_d1_regime_pullback@v1 | +vol_expanding | 5Y | 40 | +6.6 | +0.165 ±0.163 | n<100 screen ✓ |
| xauusd_d1_regime_pullback@v1 | +vol_expanding | 10Y | 83 | +3.4 | +0.042 ±0.084 | n<100 |
| xauusd_d1_regime_pullback@v1 | -vol_expanding | 5Y | 222 | +3.5 | +0.016 ±0.028 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | -vol_expanding | 10Y | 482 | -1.7 | -0.004 ±0.014 |  |
| xauusd_d1_regime_pullback@v1 | +d1_uptrend | 5Y | 242 | +9.9 | +0.041 ±0.035 | screen ✓ |
| xauusd_d1_regime_pullback@v1 | +d1_uptrend | 10Y | 526 | +3.7 | +0.007 ±0.017 |  |
| xauusd_d1_regime_pullback@v1 | -d1_uptrend | 5Y | 7 | +3.8 | +0.543 ±0.720 | n<100 |
| xauusd_d1_regime_pullback@v1 | -d1_uptrend | 10Y | 18 | +3.6 | +0.199 ±0.296 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_d1_regime_pullback@v1 | base | XAUUSD | H4 | 5Y | 242 | +9.8 | +0.041 ±0.035 | 2.35 | 1.3 |  |
| xauusd_d1_regime_pullback@v1 | base | XAUUSD | H4 | 10Y | 526 | +3.7 | +0.007 ±0.017 | 1.207 | 7.1 |  |
| xauusd_d1_regime_pullback@v1 | +vol_calm | XAUUSD | H4 | 5Y | 143 | +4.6 | +0.032 ±0.042 | 2.211 | 0.8 |  |
| xauusd_d1_regime_pullback@v1 | +vol_calm | XAUUSD | H4 | 10Y | 276 | +1.2 | +0.004 ±0.023 | 1.129 | 3.6 |  |
| xauusd_d1_regime_pullback@v1 | -vol_calm | XAUUSD | H4 | 5Y | 167 | +9.7 | +0.058 ±0.051 | 2.312 | 1.4 |  |
| xauusd_d1_regime_pullback@v1 | -vol_calm | XAUUSD | H4 | 10Y | 392 | +4.5 | +0.011 ±0.023 | 1.263 | 6.3 |  |
| xauusd_d1_regime_pullback@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 40 | +6.6 | +0.165 ±0.163 | 3.894 | 1.4 | n<100 |
| xauusd_d1_regime_pullback@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 83 | +3.4 | +0.042 ±0.084 | 1.564 | 4.5 | n<100 |
| xauusd_d1_regime_pullback@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 222 | +3.5 | +0.016 ±0.028 | 1.503 | 1.4 |  |
| xauusd_d1_regime_pullback@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 482 | -1.7 | -0.004 ±0.014 | 0.895 | 6.3 |  |
| xauusd_d1_regime_pullback@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 242 | +9.9 | +0.041 ±0.035 | 2.361 | 1.2 |  |
| xauusd_d1_regime_pullback@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 526 | +3.7 | +0.007 ±0.017 | 1.202 | 7.3 |  |
| xauusd_d1_regime_pullback@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 7 | +3.8 | +0.543 ±0.720 | 97.309 | 0.0 | n<100 |
| xauusd_d1_regime_pullback@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 18 | +3.6 | +0.199 ±0.296 | 4.477 | 0.9 | n<100 |
