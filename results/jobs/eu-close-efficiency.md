# JOB eu-close-efficiency | filter | eu_close_selloff_continuation_f@v1 | 2026-10-26 07:38 UTC | 30 runs in 71s
Q: Does an efficient (orderly) morning fall carry the eu_close sell-off continuation?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 | base | 3Y | 85 | +14.4 | +0.170 ±0.213 | +1.11 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v1 | base | 5Y | 183 | +23.4 | +0.128 ±0.145 | +1.21 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | base | 10Y | 313 | +64.5 | +0.206 ±0.114 | +2.49 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | +er03 | 3Y | 83 | +11.2 | +0.135 ±0.214 | +0.88 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v1 | +er03 | 5Y | 177 | +23.8 | +0.134 ±0.148 | +1.25 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | +er03 | 10Y | 300 | +59.2 | +0.197 ±0.116 | +2.34 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | -er03 | 3Y | 4 | +1.2 | +0.312 | +0.45 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | 5Y | 8 | -2.4 | -0.301 ±0.705 | -0.69 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | 10Y | 22 | +7.1 | +0.321 ±0.462 | +0.93 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er05 | 3Y | 62 | +15.4 | +0.248 ±0.249 | +1.36 | n<100 screen ✓ |
| eu_close_selloff_continuation_f@v1 | +er05 | 5Y | 140 | +31.0 | +0.221 ±0.166 | +1.82 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | +er05 | 10Y | 237 | +59.3 | +0.250 ±0.131 | +2.66 | screen ✓ |
| eu_close_selloff_continuation_f@v1 | -er05 | 3Y | 26 | +0.8 | +0.032 ±0.391 | +0.12 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | 5Y | 57 | -2.1 | -0.036 ±0.260 | -0.22 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | 10Y | 102 | +2.2 | +0.022 ±0.194 | +0.17 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| eu_close_selloff_continuation_f@v1 | base | NAS100 | M15 | 3Y | 63 | +10.8 | +0.172 ±0.239 | 1.404 | 3.9 | n<100 |
| eu_close_selloff_continuation_f@v1 | base | NAS100 | M15 | 5Y | 128 | +15.5 | +0.121 ±0.170 | 1.263 | 7.2 |  |
| eu_close_selloff_continuation_f@v1 | base | NAS100 | M15 | 10Y | 211 | +41.2 | +0.195 ±0.137 | 1.442 | 7.5 |  |
| eu_close_selloff_continuation_f@v1 | base | US500 | M15 | 3Y | 22 | +3.6 | +0.165 ±0.467 | 1.315 | 4.9 | n<100 |
| eu_close_selloff_continuation_f@v1 | base | US500 | M15 | 5Y | 55 | +8.0 | +0.145 ±0.279 | 1.298 | 7.2 | n<100 |
| eu_close_selloff_continuation_f@v1 | base | US500 | M15 | 10Y | 102 | +23.3 | +0.228 ±0.207 | 1.499 | 7.2 |  |
| eu_close_selloff_continuation_f@v1 | +er03 | NAS100 | M15 | 3Y | 62 | +9.5 | +0.154 ±0.241 | 1.357 | 3.9 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er03 | NAS100 | M15 | 5Y | 124 | +16.8 | +0.136 ±0.174 | 1.301 | 6.1 |  |
| eu_close_selloff_continuation_f@v1 | +er03 | NAS100 | M15 | 10Y | 204 | +40.8 | +0.200 ±0.140 | 1.456 | 6.5 |  |
| eu_close_selloff_continuation_f@v1 | +er03 | US500 | M15 | 3Y | 21 | +1.7 | +0.079 ±0.466 | 1.143 | 4.9 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er03 | US500 | M15 | 5Y | 53 | +7.0 | +0.132 ±0.282 | 1.272 | 7.2 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er03 | US500 | M15 | 10Y | 96 | +18.3 | +0.191 ±0.211 | 1.41 | 7.2 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | NAS100 | M15 | 3Y | 3 | -0.7 | -0.246 ±1.247 | 0.633 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | NAS100 | M15 | 5Y | 6 | -3.4 | -0.564 ±0.611 | 0.273 | 4.7 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | NAS100 | M15 | 10Y | 14 | +4.1 | +0.294 ±0.553 | 1.699 | 4.7 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | US500 | M15 | 3Y | 1 | +2.0 | +1.987 | - | 0.0 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | US500 | M15 | 5Y | 2 | +1.0 | +0.489 ±2.464 | 1.969 | 1.0 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er03 | US500 | M15 | 10Y | 8 | +2.9 | +0.368 ±0.874 | 1.729 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er05 | NAS100 | M15 | 3Y | 47 | +10.0 | +0.213 ±0.277 | 1.512 | 2.5 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er05 | NAS100 | M15 | 5Y | 95 | +20.1 | +0.211 ±0.196 | 1.505 | 4.6 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er05 | NAS100 | M15 | 10Y | 159 | +38.0 | +0.239 ±0.157 | 1.563 | 5.2 |  |
| eu_close_selloff_continuation_f@v1 | +er05 | US500 | M15 | 3Y | 15 | +5.4 | +0.358 ±0.568 | 1.825 | 2.0 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er05 | US500 | M15 | 5Y | 45 | +10.9 | +0.242 ±0.310 | 1.545 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v1 | +er05 | US500 | M15 | 10Y | 78 | +21.4 | +0.274 ±0.236 | 1.622 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | NAS100 | M15 | 3Y | 19 | +2.6 | +0.135 ±0.450 | 1.314 | 4.1 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | NAS100 | M15 | 5Y | 43 | +1.4 | +0.032 ±0.304 | 1.064 | 6.2 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | NAS100 | M15 | 10Y | 71 | +3.8 | +0.054 ±0.232 | 1.11 | 9.5 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | US500 | M15 | 3Y | 7 | -1.7 | -0.247 ±0.819 | 0.658 | 4.0 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | US500 | M15 | 5Y | 14 | -3.4 | -0.246 ±0.506 | 0.607 | 5.8 | n<100 |
| eu_close_selloff_continuation_f@v1 | -er05 | US500 | M15 | 10Y | 31 | -1.6 | -0.052 ±0.361 | 0.907 | 7.6 | n<100 |
