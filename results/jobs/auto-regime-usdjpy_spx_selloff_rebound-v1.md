# JOB auto-regime-usdjpy_spx_selloff_rebound-v1 | filter | usdjpy_spx_selloff_rebound@v1 | 2026-10-15 13:16 UTC | 14 runs in 92s
Q: Does usdjpy_spx_selloff_rebound@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | 5Y | 311 | +19.5 | +0.063 ±0.118 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | base | 10Y | 593 | +42.8 | +0.072 ±0.087 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +vol_calm | 5Y | 122 | +23.5 | +0.193 ±0.197 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +vol_calm | 10Y | 204 | +44.8 | +0.220 ±0.174 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | -vol_calm | 5Y | 189 | -4.1 | -0.022 ±0.146 |  |
| usdjpy_spx_selloff_rebound@v1 | -vol_calm | 10Y | 386 | +0.6 | +0.001 ±0.096 |  |
| usdjpy_spx_selloff_rebound@v1 | +vol_expanding | 5Y | 50 | -13.4 | -0.269 ±0.222 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | +vol_expanding | 10Y | 133 | -16.6 | -0.125 ±0.145 |  |
| usdjpy_spx_selloff_rebound@v1 | -vol_expanding | 5Y | 261 | +32.9 | +0.126 ±0.133 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | -vol_expanding | 10Y | 457 | +61.9 | +0.135 ±0.104 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +d1_uptrend | 5Y | 229 | +19.8 | +0.086 ±0.135 | screen ✓ |
| usdjpy_spx_selloff_rebound@v1 | +d1_uptrend | 10Y | 331 | +19.3 | +0.058 ±0.118 |  |
| usdjpy_spx_selloff_rebound@v1 | -d1_uptrend | 5Y | 82 | -0.3 | -0.004 ±0.240 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -d1_uptrend | 10Y | 219 | +13.1 | +0.060 ±0.139 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 5Y | 311 | +19.5 | +0.063 ±0.118 | 1.124 | 20.3 |  |
| usdjpy_spx_selloff_rebound@v1 | base | USDJPY | H1 | 10Y | 593 | +42.8 | +0.072 ±0.087 | 1.147 | 26.1 |  |
| usdjpy_spx_selloff_rebound@v1 | +vol_calm | USDJPY | H1 | 5Y | 122 | +23.5 | +0.193 ±0.197 | 1.41 | 8.4 |  |
| usdjpy_spx_selloff_rebound@v1 | +vol_calm | USDJPY | H1 | 10Y | 204 | +44.8 | +0.220 ±0.174 | 1.457 | 11.4 |  |
| usdjpy_spx_selloff_rebound@v1 | -vol_calm | USDJPY | H1 | 5Y | 189 | -4.1 | -0.022 ±0.146 | 0.959 | 21.0 |  |
| usdjpy_spx_selloff_rebound@v1 | -vol_calm | USDJPY | H1 | 10Y | 386 | +0.6 | +0.001 ±0.096 | 1.003 | 27.0 |  |
| usdjpy_spx_selloff_rebound@v1 | +vol_expanding | USDJPY | H1 | 5Y | 50 | -13.4 | -0.269 ±0.222 | 0.54 | 16.0 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | +vol_expanding | USDJPY | H1 | 10Y | 133 | -16.6 | -0.125 ±0.145 | 0.758 | 23.2 |  |
| usdjpy_spx_selloff_rebound@v1 | -vol_expanding | USDJPY | H1 | 5Y | 261 | +32.9 | +0.126 ±0.133 | 1.257 | 16.4 |  |
| usdjpy_spx_selloff_rebound@v1 | -vol_expanding | USDJPY | H1 | 10Y | 457 | +61.9 | +0.135 ±0.104 | 1.282 | 18.5 |  |
| usdjpy_spx_selloff_rebound@v1 | +d1_uptrend | USDJPY | H1 | 5Y | 229 | +19.8 | +0.086 ±0.135 | 1.177 | 15.9 |  |
| usdjpy_spx_selloff_rebound@v1 | +d1_uptrend | USDJPY | H1 | 10Y | 331 | +19.3 | +0.058 ±0.118 | 1.116 | 15.9 |  |
| usdjpy_spx_selloff_rebound@v1 | -d1_uptrend | USDJPY | H1 | 5Y | 82 | -0.3 | -0.004 ±0.240 | 0.993 | 14.4 | n<100 |
| usdjpy_spx_selloff_rebound@v1 | -d1_uptrend | USDJPY | H1 | 10Y | 219 | +13.1 | +0.060 ±0.139 | 1.12 | 32.3 |  |
