# JOB auto-regime-stoch_daily_breakout_xauusd_h1-v1 | filter | stoch_daily_breakout_xauusd_h1@v1 | 2026-10-15 13:11 UTC | 14 runs in 91s
Q: Does stoch_daily_breakout_xauusd_h1@v1 earn more in a calm or an expanding volatility regime, or with the daily trend up?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 | base | 5Y | 344 | +18.4 | +0.054 ±0.068 | screen ✓ |
| stoch_daily_breakout_xauusd_h1@v1 | base | 10Y | 659 | +10.1 | +0.015 ±0.047 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_calm | 5Y | 122 | +0.2 | +0.002 ±0.113 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_calm | 10Y | 244 | -5.1 | -0.021 ±0.076 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_calm | 5Y | 307 | +8.7 | +0.028 ±0.072 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_calm | 10Y | 588 | +4.4 | +0.007 ±0.049 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_expanding | 5Y | 178 | +3.4 | +0.019 ±0.095 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_expanding | 10Y | 332 | +1.4 | +0.004 ±0.066 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_expanding | 5Y | 251 | +12.5 | +0.050 ±0.078 | screen ✓ |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_expanding | 10Y | 493 | -8.9 | -0.018 ±0.054 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +d1_uptrend | 5Y | 284 | +22.4 | +0.079 ±0.076 | screen ✓ |
| stoch_daily_breakout_xauusd_h1@v1 | +d1_uptrend | 10Y | 484 | +15.5 | +0.032 ±0.056 | screen ✓ |
| stoch_daily_breakout_xauusd_h1@v1 | -d1_uptrend | 5Y | 70 | -4.2 | -0.059 ±0.134 | n<100 |
| stoch_daily_breakout_xauusd_h1@v1 | -d1_uptrend | 10Y | 143 | -9.5 | -0.067 ±0.091 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| stoch_daily_breakout_xauusd_h1@v1 | base | XAUUSD | H1 | 5Y | 344 | +18.4 | +0.054 ±0.068 | 1.17 | 12.8 |  |
| stoch_daily_breakout_xauusd_h1@v1 | base | XAUUSD | H1 | 10Y | 659 | +10.1 | +0.015 ±0.047 | 1.048 | 22.9 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_calm | XAUUSD | H1 | 5Y | 122 | +0.2 | +0.002 ±0.113 | 1.005 | 12.4 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_calm | XAUUSD | H1 | 10Y | 244 | -5.1 | -0.021 ±0.076 | 0.936 | 21.6 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_calm | XAUUSD | H1 | 5Y | 307 | +8.7 | +0.028 ±0.072 | 1.088 | 9.2 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_calm | XAUUSD | H1 | 10Y | 588 | +4.4 | +0.007 ±0.049 | 1.024 | 17.4 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_expanding | XAUUSD | H1 | 5Y | 178 | +3.4 | +0.019 ±0.095 | 1.057 | 7.9 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +vol_expanding | XAUUSD | H1 | 10Y | 332 | +1.4 | +0.004 ±0.066 | 1.014 | 12.4 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_expanding | XAUUSD | H1 | 5Y | 251 | +12.5 | +0.050 ±0.078 | 1.164 | 15.1 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -vol_expanding | XAUUSD | H1 | 10Y | 493 | -8.9 | -0.018 ±0.054 | 0.944 | 35.2 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +d1_uptrend | XAUUSD | H1 | 5Y | 284 | +22.4 | +0.079 ±0.076 | 1.256 | 7.0 |  |
| stoch_daily_breakout_xauusd_h1@v1 | +d1_uptrend | XAUUSD | H1 | 10Y | 484 | +15.5 | +0.032 ±0.056 | 1.101 | 16.0 |  |
| stoch_daily_breakout_xauusd_h1@v1 | -d1_uptrend | XAUUSD | H1 | 5Y | 70 | -4.2 | -0.059 ±0.134 | 0.815 | 8.9 | n<100 |
| stoch_daily_breakout_xauusd_h1@v1 | -d1_uptrend | XAUUSD | H1 | 10Y | 143 | -9.5 | -0.067 ±0.091 | 0.79 | 12.3 |  |
