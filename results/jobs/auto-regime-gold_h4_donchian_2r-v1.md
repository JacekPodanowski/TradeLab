# JOB auto-regime-gold_h4_donchian_2r-v1 | filter | gold_h4_donchian_2r@v1 | 2026-10-15 12:48 UTC | 14 runs in 81s
Q: Does gold_h4_donchian_2r@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | base | 5Y | 226 | +25.5 | +0.113 ±0.107 | screen ✓ |
| gold_h4_donchian_2r@v1 | base | 10Y | 405 | +26.5 | +0.066 ±0.081 | screen ✓ |
| gold_h4_donchian_2r@v1 | +vol_calm | 5Y | 43 | -0.8 | -0.018 ±0.254 | n<100 |
| gold_h4_donchian_2r@v1 | +vol_calm | 10Y | 86 | +4.9 | +0.057 ±0.177 | n<100 |
| gold_h4_donchian_2r@v1 | -vol_calm | 5Y | 192 | +30.9 | +0.161 ±0.115 | screen ✓ |
| gold_h4_donchian_2r@v1 | -vol_calm | 10Y | 327 | +23.5 | +0.072 ±0.090 | screen ✓ |
| gold_h4_donchian_2r@v1 | +vol_expanding | 5Y | 74 | +26.5 | +0.358 ±0.174 | n<100 screen ✓ |
| gold_h4_donchian_2r@v1 | +vol_expanding | 10Y | 119 | +25.4 | +0.214 ±0.144 | screen ✓ |
| gold_h4_donchian_2r@v1 | -vol_expanding | 5Y | 157 | -2.2 | -0.014 ±0.131 |  |
| gold_h4_donchian_2r@v1 | -vol_expanding | 10Y | 289 | -1.8 | -0.006 ±0.096 |  |
| gold_h4_donchian_2r@v1 | +d1_uptrend | 5Y | 202 | +27.0 | +0.134 ±0.113 | screen ✓ |
| gold_h4_donchian_2r@v1 | +d1_uptrend | 10Y | 335 | +27.9 | +0.083 ±0.088 | screen ✓ |
| gold_h4_donchian_2r@v1 | -d1_uptrend | 5Y | 26 | -3.5 | -0.136 ±0.330 | n<100 |
| gold_h4_donchian_2r@v1 | -d1_uptrend | 10Y | 51 | -10.5 | -0.205 ±0.236 | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | base | XAUUSD | H4 | 5Y | 226 | +25.5 | +0.113 ±0.107 | 1.26 | 16.7 |  |
| gold_h4_donchian_2r@v1 | base | XAUUSD | H4 | 10Y | 405 | +26.5 | +0.066 ±0.081 | 1.143 | 27.4 |  |
| gold_h4_donchian_2r@v1 | +vol_calm | XAUUSD | H4 | 5Y | 43 | -0.8 | -0.018 ±0.254 | 0.964 | 10.8 | n<100 |
| gold_h4_donchian_2r@v1 | +vol_calm | XAUUSD | H4 | 10Y | 86 | +4.9 | +0.057 ±0.177 | 1.123 | 13.8 | n<100 |
| gold_h4_donchian_2r@v1 | -vol_calm | XAUUSD | H4 | 5Y | 192 | +30.9 | +0.161 ±0.115 | 1.394 | 8.3 |  |
| gold_h4_donchian_2r@v1 | -vol_calm | XAUUSD | H4 | 10Y | 327 | +23.5 | +0.072 ±0.090 | 1.158 | 25.5 |  |
| gold_h4_donchian_2r@v1 | +vol_expanding | XAUUSD | H4 | 5Y | 74 | +26.5 | +0.358 ±0.174 | 2.172 | 3.1 | n<100 |
| gold_h4_donchian_2r@v1 | +vol_expanding | XAUUSD | H4 | 10Y | 119 | +25.4 | +0.214 ±0.144 | 1.564 | 4.7 |  |
| gold_h4_donchian_2r@v1 | -vol_expanding | XAUUSD | H4 | 5Y | 157 | -2.2 | -0.014 ±0.131 | 0.973 | 23.4 |  |
| gold_h4_donchian_2r@v1 | -vol_expanding | XAUUSD | H4 | 10Y | 289 | -1.8 | -0.006 ±0.096 | 0.988 | 35.5 |  |
| gold_h4_donchian_2r@v1 | +d1_uptrend | XAUUSD | H4 | 5Y | 202 | +27.0 | +0.134 ±0.113 | 1.317 | 15.1 |  |
| gold_h4_donchian_2r@v1 | +d1_uptrend | XAUUSD | H4 | 10Y | 335 | +27.9 | +0.083 ±0.088 | 1.187 | 23.8 |  |
| gold_h4_donchian_2r@v1 | -d1_uptrend | XAUUSD | H4 | 5Y | 26 | -3.5 | -0.136 ±0.330 | 0.762 | 9.1 | n<100 |
| gold_h4_donchian_2r@v1 | -d1_uptrend | XAUUSD | H4 | 10Y | 51 | -10.5 | -0.205 ±0.236 | 0.666 | 19.4 | n<100 |
