# JOB orb-strong-year-other-opens | filter | index_orb@v2 | 2026-10-18 08:46 UTC | 27 runs in 297s
Q: Does index_orb v2's NY opening-range break earn on US500, GER40 or gold in the years that moved?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | 3Y | 1132 | -49.9 | -0.044 ±0.105 | -0.65 |  |
| index_orb@v2 | base | 5Y | 1888 | -46.5 | -0.025 ±0.082 | -0.44 |  |
| index_orb@v2 | base | 10Y | 3499 | -213.1 | -0.061 ±0.060 | -1.46 |  |
| index_orb@v2 | +strong | 3Y | 986 | -47.5 | -0.048 ±0.112 | -0.68 |  |
| index_orb@v2 | +strong | 5Y | 1125 | -65.0 | -0.058 ±0.104 | -0.87 |  |
| index_orb@v2 | +strong | 10Y | 1973 | -102.4 | -0.052 ±0.079 | -1.00 |  |
| index_orb@v2 | -strong | 3Y | 146 | -2.4 | -0.016 ±0.296 | -0.09 |  |
| index_orb@v2 | -strong | 5Y | 616 | -4.7 | -0.008 ±0.148 | -0.08 |  |
| index_orb@v2 | -strong | 10Y | 1220 | -67.4 | -0.055 ±0.103 | -0.77 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v2 | base | US500 | M5 | 3Y | 460 | -45.2 | -0.098 ±0.156 | 0.878 | 90.6 |  |
| index_orb@v2 | base | US500 | M5 | 5Y | 770 | -14.8 | -0.019 ±0.127 | 0.976 | 95.6 |  |
| index_orb@v2 | base | US500 | M5 | 10Y | 1475 | -110.9 | -0.075 ±0.090 | 0.907 | 128.6 |  |
| index_orb@v2 | base | GER40 | M5 | 3Y | 306 | +16.8 | +0.055 ±0.200 | 1.073 | 33.6 |  |
| index_orb@v2 | base | GER40 | M5 | 5Y | 501 | +3.8 | +0.008 ±0.158 | 1.01 | 33.6 |  |
| index_orb@v2 | base | GER40 | M5 | 10Y | 888 | +2.0 | +0.002 ±0.120 | 1.003 | 42.2 |  |
| index_orb@v2 | base | XAUUSD | M5 | 3Y | 366 | -21.5 | -0.059 ±0.197 | 0.927 | 69.8 |  |
| index_orb@v2 | base | XAUUSD | M5 | 5Y | 617 | -35.5 | -0.058 ±0.148 | 0.928 | 83.3 |  |
| index_orb@v2 | base | XAUUSD | M5 | 10Y | 1136 | -104.1 | -0.092 ±0.107 | 0.888 | 159.1 |  |
| index_orb@v2 | +strong | US500 | M5 | 3Y | 384 | -42.7 | -0.111 ±0.169 | 0.862 | 74.6 |  |
| index_orb@v2 | +strong | US500 | M5 | 5Y | 403 | -38.8 | -0.096 ±0.167 | 0.88 | 74.6 |  |
| index_orb@v2 | +strong | US500 | M5 | 10Y | 887 | -43.2 | -0.049 ±0.115 | 0.939 | 80.5 |  |
| index_orb@v2 | +strong | GER40 | M5 | 3Y | 280 | +23.2 | +0.083 ±0.209 | 1.111 | 28.7 |  |
| index_orb@v2 | +strong | GER40 | M5 | 5Y | 381 | -2.9 | -0.008 ±0.174 | 0.99 | 36.2 |  |
| index_orb@v2 | +strong | GER40 | M5 | 10Y | 517 | +1.0 | +0.002 ±0.154 | 1.003 | 36.2 |  |
| index_orb@v2 | +strong | XAUUSD | M5 | 3Y | 322 | -28.0 | -0.087 ±0.211 | 0.893 | 70.2 |  |
| index_orb@v2 | +strong | XAUUSD | M5 | 5Y | 341 | -23.3 | -0.068 ±0.205 | 0.916 | 73.5 |  |
| index_orb@v2 | +strong | XAUUSD | M5 | 10Y | 569 | -60.3 | -0.106 ±0.153 | 0.87 | 103.1 |  |
| index_orb@v2 | -strong | US500 | M5 | 3Y | 76 | -2.5 | -0.033 ±0.414 | 0.959 | 17.2 | n<100 |
| index_orb@v2 | -strong | US500 | M5 | 5Y | 220 | +0.9 | +0.004 ±0.248 | 1.005 | 31.7 |  |
| index_orb@v2 | -strong | US500 | M5 | 10Y | 444 | -24.8 | -0.056 ±0.171 | 0.931 | 40.1 |  |
| index_orb@v2 | -strong | GER40 | M5 | 3Y | 26 | -6.4 | -0.248 ±0.695 | 0.713 | 15.3 | n<100 |
| index_orb@v2 | -strong | GER40 | M5 | 5Y | 120 | +6.7 | +0.056 ±0.363 | 1.07 | 23.5 |  |
| index_orb@v2 | -strong | GER40 | M5 | 10Y | 303 | -0.7 | -0.002 ±0.214 | 0.997 | 38.8 |  |
| index_orb@v2 | -strong | XAUUSD | M5 | 3Y | 44 | +6.6 | +0.149 ±0.544 | 1.205 | 7.7 | n<100 |
| index_orb@v2 | -strong | XAUUSD | M5 | 5Y | 276 | -12.2 | -0.044 ±0.212 | 0.944 | 41.9 |  |
| index_orb@v2 | -strong | XAUUSD | M5 | 10Y | 473 | -41.9 | -0.089 ±0.163 | 0.892 | 79.6 |  |
