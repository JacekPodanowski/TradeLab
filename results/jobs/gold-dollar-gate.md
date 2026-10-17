# JOB gold-dollar-gate | filter | keltner_breakout@v9, xauusd_h4_donchian@v6, golden_master@v10 | 2026-10-17 07:31 UTC | 24 runs in 219s
Q: Do the gold trend longs earn more while the dollar is falling over 3 months?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | 5Y | 338 | +15.2 | +0.045 ±0.129 | +0.52 |  |
| keltner_breakout@v9 | base | 10Y | 519 | +60.4 | +0.116 ±0.118 | +1.43 | screen ✓ |
| keltner_breakout@v9 | +dollar_falling | 5Y | 195 | +6.6 | +0.034 ±0.153 | +0.35 |  |
| keltner_breakout@v9 | +dollar_falling | 10Y | 314 | +44.3 | +0.141 ±0.149 | +1.39 | screen ✓ |
| keltner_breakout@v9 | -dollar_falling | 5Y | 155 | +6.2 | +0.040 ±0.210 | +0.27 |  |
| keltner_breakout@v9 | -dollar_falling | 10Y | 221 | +12.9 | +0.058 ±0.181 | +0.46 |  |
| xauusd_h4_donchian@v6 | base | 5Y | 131 | +52.2 | +0.398 ±0.210 | +3.07 | screen ✓ |
| xauusd_h4_donchian@v6 | base | 10Y | 215 | +41.8 | +0.194 ±0.162 | +2.00 | screen ✓ |
| xauusd_h4_donchian@v6 | +dollar_falling | 5Y | 78 | +32.4 | +0.415 ±0.274 | +2.44 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | +dollar_falling | 10Y | 140 | +23.5 | +0.168 ±0.200 | +1.39 | screen ✓ |
| xauusd_h4_donchian@v6 | -dollar_falling | 5Y | 62 | +28.1 | +0.454 ±0.306 | +2.35 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | -dollar_falling | 10Y | 88 | +25.5 | +0.290 ±0.256 | +1.83 | n<100 screen ✓ |
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | +2.50 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | +1.68 | screen ✓ |
| golden_master@v10 | +dollar_falling | 5Y | 109 | +28.6 | +0.262 ±0.300 | +1.40 | screen ✓ |
| golden_master@v10 | +dollar_falling | 10Y | 190 | +22.6 | +0.119 ±0.217 | +0.89 | screen ✓ |
| golden_master@v10 | -dollar_falling | 5Y | 74 | +37.6 | +0.509 ±0.363 | +2.23 | n<100 screen ✓ |
| golden_master@v10 | -dollar_falling | 10Y | 121 | +32.8 | +0.271 ±0.277 | +1.58 | screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| keltner_breakout@v9 | base | XAUUSD | H1 | 5Y | 245 | +6.5 | +0.027 ±0.158 | 1.051 | 40.3 |  |
| keltner_breakout@v9 | base | XAUUSD | H1 | 10Y | 382 | +35.4 | +0.093 ±0.141 | 1.175 | 42.3 |  |
| keltner_breakout@v9 | base | XAUUSD | H4 | 5Y | 93 | +8.7 | +0.093 ±0.222 | 1.23 | 12.0 | n<100 |
| keltner_breakout@v9 | base | XAUUSD | H4 | 10Y | 137 | +25.0 | +0.182 ±0.212 | 1.426 | 13.3 |  |
| keltner_breakout@v9 | +dollar_falling | XAUUSD | H1 | 5Y | 136 | +8.6 | +0.063 ±0.195 | 1.129 | 34.6 |  |
| keltner_breakout@v9 | +dollar_falling | XAUUSD | H1 | 10Y | 222 | +36.6 | +0.165 ±0.186 | 1.33 | 34.9 |  |
| keltner_breakout@v9 | +dollar_falling | XAUUSD | H4 | 5Y | 59 | -2.0 | -0.033 ±0.232 | 0.916 | 10.8 | n<100 |
| keltner_breakout@v9 | +dollar_falling | XAUUSD | H4 | 10Y | 92 | +7.7 | +0.084 ±0.242 | 1.196 | 13.5 | n<100 |
| keltner_breakout@v9 | -dollar_falling | XAUUSD | H1 | 5Y | 116 | -2.1 | -0.018 ±0.247 | 0.967 | 14.5 |  |
| keltner_breakout@v9 | -dollar_falling | XAUUSD | H1 | 10Y | 168 | -2.3 | -0.014 ±0.209 | 0.976 | 17.3 |  |
| keltner_breakout@v9 | -dollar_falling | XAUUSD | H4 | 5Y | 39 | +8.3 | +0.213 ±0.404 | 1.498 | 4.2 | n<100 |
| keltner_breakout@v9 | -dollar_falling | XAUUSD | H4 | 10Y | 53 | +15.2 | +0.288 ±0.361 | 1.665 | 4.3 | n<100 |
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 5Y | 131 | +52.2 | +0.398 ±0.210 | 1.764 | 10.0 |  |
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 10Y | 215 | +41.8 | +0.194 ±0.162 | 1.324 | 14.4 |  |
| xauusd_h4_donchian@v6 | +dollar_falling | XAUUSD | H4 | 5Y | 78 | +32.4 | +0.415 ±0.274 | 1.801 | 11.1 | n<100 |
| xauusd_h4_donchian@v6 | +dollar_falling | XAUUSD | H4 | 10Y | 140 | +23.5 | +0.168 ±0.200 | 1.275 | 13.4 |  |
| xauusd_h4_donchian@v6 | -dollar_falling | XAUUSD | H4 | 5Y | 62 | +28.1 | +0.454 ±0.306 | 1.911 | 4.3 | n<100 |
| xauusd_h4_donchian@v6 | -dollar_falling | XAUUSD | H4 | 10Y | 88 | +25.5 | +0.290 ±0.256 | 1.513 | 10.3 | n<100 |
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | +dollar_falling | XAUUSD | H1 | 5Y | 109 | +28.6 | +0.262 ±0.300 | 1.421 | 12.2 |  |
| golden_master@v10 | +dollar_falling | XAUUSD | H1 | 10Y | 190 | +22.6 | +0.119 ±0.217 | 1.181 | 33.7 |  |
| golden_master@v10 | -dollar_falling | XAUUSD | H1 | 5Y | 74 | +37.6 | +0.509 ±0.363 | 2.024 | 8.2 | n<100 |
| golden_master@v10 | -dollar_falling | XAUUSD | H1 | 10Y | 121 | +32.8 | +0.271 ±0.277 | 1.462 | 11.6 |  |
