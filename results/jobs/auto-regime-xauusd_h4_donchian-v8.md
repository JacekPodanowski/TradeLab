# JOB auto-regime-xauusd_h4_donchian-v8 | filter | xauusd_h4_donchian@v8 | 2026-10-19 07:55 UTC | 18 runs in 223s
Q: Does xauusd_h4_donchian@v8 earn more in a calm or an expanding volatility regime, with the daily trend up, or with the 12-month return?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 | base | 5Y | 117 | +59.1 | +0.506 ±0.182 | +4.26 | screen ✓ |
| xauusd_h4_donchian@v8 | base | 10Y | 189 | +64.7 | +0.342 ±0.146 | +3.74 | screen ✓ |
| xauusd_h4_donchian@v8 | +vol_calm | 5Y | 30 | +10.5 | +0.349 ±0.373 | +1.51 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | +vol_calm | 10Y | 58 | +18.6 | +0.321 ±0.263 | +2.00 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | -vol_calm | 5Y | 101 | +53.2 | +0.527 ±0.195 | +4.12 | screen ✓ |
| xauusd_h4_donchian@v8 | -vol_calm | 10Y | 148 | +54.4 | +0.367 ±0.165 | +3.52 | screen ✓ |
| xauusd_h4_donchian@v8 | +vol_expanding | 5Y | 45 | +37.2 | +0.827 ±0.266 | +4.10 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | +vol_expanding | 10Y | 69 | +33.7 | +0.489 ±0.241 | +3.11 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | -vol_expanding | 5Y | 76 | +25.5 | +0.335 ±0.231 | +2.34 | n<100 screen ✓ |
| xauusd_h4_donchian@v8 | -vol_expanding | 10Y | 126 | +32.2 | +0.255 ±0.178 | +2.33 | screen ✓ |
| xauusd_h4_donchian@v8 | +d1_uptrend | 5Y | 116 | +57.6 | +0.497 ±0.183 | +4.17 | screen ✓ |
| xauusd_h4_donchian@v8 | +d1_uptrend | 10Y | 188 | +63.1 | +0.336 ±0.146 | +3.66 | screen ✓ |
| xauusd_h4_donchian@v8 | -d1_uptrend | 5Y | 1 | +1.5 | +1.538 | +1.00 | n<100 |
| xauusd_h4_donchian@v8 | -d1_uptrend | 10Y | 1 | +1.5 | +1.538 | +1.00 | n<100 |
| xauusd_h4_donchian@v8 | +d1_mom12_with | 5Y | 117 | +59.1 | +0.506 ±0.182 | +4.26 | screen ✓ |
| xauusd_h4_donchian@v8 | +d1_mom12_with | 10Y | 189 | +64.7 | +0.342 ±0.146 | +3.74 | screen ✓ |
| xauusd_h4_donchian@v8 | -d1_mom12_with | 5Y | 0 | +0.0 | - | - | n<100 |
| xauusd_h4_donchian@v8 | -d1_mom12_with | 10Y | 0 | +0.0 | - | - | n<100 |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 5Y | 117 | +59.1 | +0.506 ±0.182 | 2.303 | 4.4 |  |
| xauusd_h4_donchian@v8 | base | XAUUSD | H4 | 10Y | 189 | +64.7 | +0.342 ±0.146 | 1.756 | 9.3 |  |
| xauusd_h4_donchian@v8 | +vol_calm | XAUUSD | H4 | 5Y | 30 | +10.5 | +0.349 ±0.373 | 1.772 | 3.8 | n<100 |
| xauusd_h4_donchian@v8 | +vol_calm | XAUUSD | H4 | 10Y | 58 | +18.6 | +0.321 ±0.263 | 1.703 | 5.8 | n<100 |
| xauusd_h4_donchian@v8 | -vol_calm | XAUUSD | H4 | 5Y | 101 | +53.2 | +0.527 ±0.195 | 2.393 | 3.4 |  |
| xauusd_h4_donchian@v8 | -vol_calm | XAUUSD | H4 | 10Y | 148 | +54.4 | +0.367 ±0.165 | 1.83 | 6.6 |  |
| xauusd_h4_donchian@v8 | +vol_expanding | XAUUSD | H4 | 5Y | 45 | +37.2 | +0.827 ±0.266 | 4.227 | 2.3 | n<100 |
| xauusd_h4_donchian@v8 | +vol_expanding | XAUUSD | H4 | 10Y | 69 | +33.7 | +0.489 ±0.241 | 2.227 | 7.7 | n<100 |
| xauusd_h4_donchian@v8 | -vol_expanding | XAUUSD | H4 | 5Y | 76 | +25.5 | +0.335 ±0.231 | 1.736 | 4.9 | n<100 |
| xauusd_h4_donchian@v8 | -vol_expanding | XAUUSD | H4 | 10Y | 126 | +32.2 | +0.255 ±0.178 | 1.528 | 12.5 |  |
| xauusd_h4_donchian@v8 | +d1_uptrend | XAUUSD | H4 | 5Y | 116 | +57.6 | +0.497 ±0.183 | 2.269 | 5.8 |  |
| xauusd_h4_donchian@v8 | +d1_uptrend | XAUUSD | H4 | 10Y | 188 | +63.1 | +0.336 ±0.146 | 1.738 | 10.7 |  |
| xauusd_h4_donchian@v8 | -d1_uptrend | XAUUSD | H4 | 5Y | 1 | +1.5 | +1.538 | - | 0.0 | n<100 |
| xauusd_h4_donchian@v8 | -d1_uptrend | XAUUSD | H4 | 10Y | 1 | +1.5 | +1.538 | - | 0.0 | n<100 |
| xauusd_h4_donchian@v8 | +d1_mom12_with | XAUUSD | H4 | 5Y | 117 | +59.1 | +0.506 ±0.182 | 2.303 | 4.4 |  |
| xauusd_h4_donchian@v8 | +d1_mom12_with | XAUUSD | H4 | 10Y | 189 | +64.7 | +0.342 ±0.146 | 1.756 | 9.3 |  |
| xauusd_h4_donchian@v8 | -d1_mom12_with | XAUUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| xauusd_h4_donchian@v8 | -d1_mom12_with | XAUUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 |
