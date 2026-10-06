# JOB levels-trend-filters-orb | filter | index_orb@v1, nas100_orb_retrace@v1 | 2026-10-06 06:46 UTC | 28 runs in 3821s
Q: Do index_orb and nas100_orb_retrace do better when the H4 or daily market-structure trend agrees, or with room to the next H1 level?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| index_orb@v1 | base | 5Y | 868 | +125.2 | +0.144 ±0.122 | screen ✓ |
| index_orb@v1 | base | 10Y | 1687 | +252.5 | +0.150 ±0.090 | screen ✓ |
| index_orb@v1 | +trend_h4 | 5Y | 436 | +53.5 | +0.123 ±0.170 | screen ✓ |
| index_orb@v1 | +trend_h4 | 10Y | 824 | +120.7 | +0.146 ±0.127 | screen ✓ |
| index_orb@v1 | -trend_h4 | 5Y | 432 | +71.7 | +0.166 ±0.175 | screen ✓ |
| index_orb@v1 | -trend_h4 | 10Y | 863 | +131.9 | +0.153 ±0.128 | screen ✓ |
| index_orb@v1 | +trend_d1 | 5Y | 448 | +59.3 | +0.132 ±0.170 | screen ✓ |
| index_orb@v1 | +trend_d1 | 10Y | 856 | +134.7 | +0.157 ±0.127 | screen ✓ |
| index_orb@v1 | -trend_d1 | 5Y | 420 | +65.9 | +0.157 ±0.175 | screen ✓ |
| index_orb@v1 | -trend_d1 | 10Y | 831 | +117.8 | +0.142 ±0.128 | screen ✓ |
| index_orb@v1 | +room_h1 | 5Y | 315 | +38.5 | +0.122 ±0.212 | screen ✓ |
| index_orb@v1 | +room_h1 | 10Y | 600 | +24.1 | +0.040 ±0.148 |  |
| index_orb@v1 | -room_h1 | 5Y | 368 | +38.8 | +0.105 ±0.180 | screen ✓ |
| index_orb@v1 | -room_h1 | 10Y | 731 | +148.2 | +0.203 ±0.138 | screen ✓ |
| nas100_orb_retrace@v1 | base | 5Y | 354 | +3.2 | +0.009 ±0.177 |  |
| nas100_orb_retrace@v1 | base | 10Y | 701 | -74.7 | -0.107 ±0.124 |  |
| nas100_orb_retrace@v1 | +trend_h4 | 5Y | 191 | +21.0 | +0.110 ±0.250 |  |
| nas100_orb_retrace@v1 | +trend_h4 | 10Y | 380 | -44.3 | -0.117 ±0.170 |  |
| nas100_orb_retrace@v1 | -trend_h4 | 5Y | 194 | +3.8 | +0.020 ±0.249 |  |
| nas100_orb_retrace@v1 | -trend_h4 | 10Y | 384 | -15.4 | -0.040 ±0.177 |  |
| nas100_orb_retrace@v1 | +trend_d1 | 5Y | 186 | +19.6 | +0.105 ±0.267 |  |
| nas100_orb_retrace@v1 | +trend_d1 | 10Y | 375 | -12.2 | -0.033 ±0.187 |  |
| nas100_orb_retrace@v1 | -trend_d1 | 5Y | 199 | +5.2 | +0.026 ±0.233 |  |
| nas100_orb_retrace@v1 | -trend_d1 | 10Y | 389 | -47.5 | -0.122 ±0.159 |  |
| nas100_orb_retrace@v1 | +room_h1 | 5Y | 124 | -3.9 | -0.032 ±0.264 |  |
| nas100_orb_retrace@v1 | +room_h1 | 10Y | 257 | -33.1 | -0.129 ±0.194 |  |
| nas100_orb_retrace@v1 | -room_h1 | 5Y | 171 | -4.2 | -0.024 ±0.273 |  |
| nas100_orb_retrace@v1 | -room_h1 | 10Y | 328 | -42.1 | -0.128 ±0.188 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| index_orb@v1 | base | NAS100 | M5 | 5Y | 868 | +125.2 | +0.144 ±0.122 | 1.201 | 26.1 |  |
| index_orb@v1 | base | NAS100 | M5 | 10Y | 1687 | +252.5 | +0.150 ±0.090 | 1.206 | 47.2 |  |
| index_orb@v1 | +trend_h4 | NAS100 | M5 | 5Y | 436 | +53.5 | +0.123 ±0.170 | 1.168 | 30.0 |  |
| index_orb@v1 | +trend_h4 | NAS100 | M5 | 10Y | 824 | +120.7 | +0.146 ±0.127 | 1.201 | 30.0 |  |
| index_orb@v1 | -trend_h4 | NAS100 | M5 | 5Y | 432 | +71.7 | +0.166 ±0.175 | 1.235 | 32.7 |  |
| index_orb@v1 | -trend_h4 | NAS100 | M5 | 10Y | 863 | +131.9 | +0.153 ±0.128 | 1.211 | 34.7 |  |
| index_orb@v1 | +trend_d1 | NAS100 | M5 | 5Y | 448 | +59.3 | +0.132 ±0.170 | 1.181 | 25.1 |  |
| index_orb@v1 | +trend_d1 | NAS100 | M5 | 10Y | 856 | +134.7 | +0.157 ±0.127 | 1.217 | 37.3 |  |
| index_orb@v1 | -trend_d1 | NAS100 | M5 | 5Y | 420 | +65.9 | +0.157 ±0.175 | 1.222 | 23.0 |  |
| index_orb@v1 | -trend_d1 | NAS100 | M5 | 10Y | 831 | +117.8 | +0.142 ±0.128 | 1.195 | 30.4 |  |
| index_orb@v1 | +room_h1 | NAS100 | M5 | 5Y | 315 | +38.5 | +0.122 ±0.212 | 1.166 | 30.1 |  |
| index_orb@v1 | +room_h1 | NAS100 | M5 | 10Y | 600 | +24.1 | +0.040 ±0.148 | 1.053 | 45.9 |  |
| index_orb@v1 | -room_h1 | NAS100 | M5 | 5Y | 368 | +38.8 | +0.105 ±0.180 | 1.147 | 34.5 |  |
| index_orb@v1 | -room_h1 | NAS100 | M5 | 10Y | 731 | +148.2 | +0.203 ±0.138 | 1.287 | 34.5 |  |
| nas100_orb_retrace@v1 | base | NAS100 | M5 | 5Y | 354 | +3.2 | +0.009 ±0.177 | 1.012 | 29.0 |  |
| nas100_orb_retrace@v1 | base | NAS100 | M5 | 10Y | 701 | -74.7 | -0.107 ±0.124 | 0.865 | 112.8 |  |
| nas100_orb_retrace@v1 | +trend_h4 | NAS100 | M5 | 5Y | 191 | +21.0 | +0.110 ±0.250 | 1.15 | 20.5 |  |
| nas100_orb_retrace@v1 | +trend_h4 | NAS100 | M5 | 10Y | 380 | -44.3 | -0.117 ±0.170 | 0.855 | 85.1 |  |
| nas100_orb_retrace@v1 | -trend_h4 | NAS100 | M5 | 5Y | 194 | +3.8 | +0.020 ±0.249 | 1.027 | 28.0 |  |
| nas100_orb_retrace@v1 | -trend_h4 | NAS100 | M5 | 10Y | 384 | -15.4 | -0.040 ±0.177 | 0.948 | 50.8 |  |
| nas100_orb_retrace@v1 | +trend_d1 | NAS100 | M5 | 5Y | 186 | +19.6 | +0.105 ±0.267 | 1.138 | 17.3 |  |
| nas100_orb_retrace@v1 | +trend_d1 | NAS100 | M5 | 10Y | 375 | -12.2 | -0.033 ±0.187 | 0.96 | 54.1 |  |
| nas100_orb_retrace@v1 | -trend_d1 | NAS100 | M5 | 5Y | 199 | +5.2 | +0.026 ±0.233 | 1.037 | 26.4 |  |
| nas100_orb_retrace@v1 | -trend_d1 | NAS100 | M5 | 10Y | 389 | -47.5 | -0.122 ±0.159 | 0.841 | 75.5 |  |
| nas100_orb_retrace@v1 | +room_h1 | NAS100 | M5 | 5Y | 124 | -3.9 | -0.032 ±0.264 | 0.957 | 20.8 |  |
| nas100_orb_retrace@v1 | +room_h1 | NAS100 | M5 | 10Y | 257 | -33.1 | -0.129 ±0.194 | 0.836 | 51.5 |  |
| nas100_orb_retrace@v1 | -room_h1 | NAS100 | M5 | 5Y | 171 | -4.2 | -0.024 ±0.273 | 0.968 | 31.4 |  |
| nas100_orb_retrace@v1 | -room_h1 | NAS100 | M5 | 10Y | 328 | -42.1 | -0.128 ±0.188 | 0.839 | 78.6 |  |
