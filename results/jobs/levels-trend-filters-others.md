# JOB levels-trend-filters-others | filter | us_open_orb@v1, xtiusd_pit_orb@v1, london_breakout_au@v1, xauusd_asia_drift@v1 | 2026-10-06 14:32 UTC | 49 runs in 9906s
Q: Do our other families do better when the H4 or daily market-structure trend agrees, or with room to the next H1 level?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | note |
|---|---|---|---|---|---|---|
| us_open_orb@v1 | base | 5Y | 1773 | -250.1 | -0.141 ±0.084 |  |
| us_open_orb@v1 | +trend_h4 | 5Y | 885 | -155.7 | -0.176 ±0.118 |  |
| us_open_orb@v1 | -trend_h4 | 5Y | 888 | -94.4 | -0.106 ±0.120 |  |
| us_open_orb@v1 | +trend_d1 | 5Y | 880 | -137.4 | -0.156 ±0.119 |  |
| us_open_orb@v1 | -trend_d1 | 5Y | 894 | -113.7 | -0.127 ±0.119 |  |
| us_open_orb@v1 | +room_h1 | 5Y | 660 | -71.5 | -0.108 ±0.148 |  |
| us_open_orb@v1 | -room_h1 | 5Y | 733 | -78.6 | -0.107 ±0.125 |  |
| xtiusd_pit_orb@v1 | base | 5Y | 721 | -167.2 | -0.232 ±0.119 |  |
| xtiusd_pit_orb@v1 | +trend_h4 | 5Y | 376 | -138.3 | -0.368 ±0.159 |  |
| xtiusd_pit_orb@v1 | -trend_h4 | 5Y | 345 | -28.9 | -0.084 ±0.178 |  |
| xtiusd_pit_orb@v1 | +trend_d1 | 5Y | 388 | -110.2 | -0.284 ±0.163 |  |
| xtiusd_pit_orb@v1 | -trend_d1 | 5Y | 333 | -57.0 | -0.171 ±0.175 |  |
| xtiusd_pit_orb@v1 | +room_h1 | 5Y | 227 | -30.7 | -0.135 ±0.235 |  |
| xtiusd_pit_orb@v1 | -room_h1 | 5Y | 324 | -40.1 | -0.124 ±0.177 |  |
| london_breakout_au@v1 | base | 5Y | 1057 | -99.3 | -0.094 ±0.060 |  |
| london_breakout_au@v1 | +trend_h4 | 5Y | 574 | -27.9 | -0.049 ±0.080 |  |
| london_breakout_au@v1 | -trend_h4 | 5Y | 551 | -66.9 | -0.122 ±0.083 |  |
| london_breakout_au@v1 | +trend_d1 | 5Y | 557 | -50.2 | -0.090 ±0.079 |  |
| london_breakout_au@v1 | -trend_d1 | 5Y | 561 | -46.2 | -0.082 ±0.085 |  |
| london_breakout_au@v1 | +room_h1 | 5Y | 396 | -14.5 | -0.037 ±0.102 |  |
| london_breakout_au@v1 | -room_h1 | 5Y | 504 | -47.8 | -0.095 ±0.085 |  |
| xauusd_asia_drift@v1 | base | 5Y | 1286 | -10.1 | -0.008 ±0.053 |  |
| xauusd_asia_drift@v1 | +trend_h4 | 5Y | 712 | +8.7 | +0.012 ±0.073 |  |
| xauusd_asia_drift@v1 | -trend_h4 | 5Y | 574 | -18.8 | -0.033 ±0.076 |  |
| xauusd_asia_drift@v1 | +trend_d1 | 5Y | 814 | -41.5 | -0.051 ±0.065 |  |
| xauusd_asia_drift@v1 | -trend_d1 | 5Y | 472 | +31.4 | +0.067 ±0.091 | screen ✓ |
| xauusd_asia_drift@v1 | +room_h1 | 5Y | 505 | +2.4 | +0.005 ±0.083 |  |
| xauusd_asia_drift@v1 | -room_h1 | 5Y | 464 | -10.5 | -0.023 ±0.090 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| us_open_orb@v1 | base | XAUUSD | M5 | 5Y | 641 | -47.2 | -0.074 ±0.144 | 0.909 | 99.4 |  |
| us_open_orb@v1 | base | XTIUSD | M5 | 5Y | 631 | -175.0 | -0.277 ±0.121 | 0.674 | 175.0 |  |
| us_open_orb@v1 | base | BTCUSD | M5 | 5Y | 501 | -27.9 | -0.056 ±0.178 | 0.934 | 70.9 |  |
| us_open_orb@v1 | +trend_h4 | XAUUSD | M5 | 5Y | 307 | -47.1 | -0.154 ±0.193 | 0.811 | 78.3 |  |
| us_open_orb@v1 | +trend_h4 | XTIUSD | M5 | 5Y | 336 | -117.9 | -0.351 ±0.160 | 0.599 | 117.9 |  |
| us_open_orb@v1 | +trend_h4 | BTCUSD | M5 | 5Y | 242 | +9.3 | +0.038 ±0.278 | 1.045 | 41.8 |  |
| us_open_orb@v1 | -trend_h4 | XAUUSD | M5 | 5Y | 334 | -0.0 | -0.000 ±0.213 | 1.0 | 33.5 |  |
| us_open_orb@v1 | -trend_h4 | XTIUSD | M5 | 5Y | 295 | -57.2 | -0.194 ±0.184 | 0.764 | 70.8 |  |
| us_open_orb@v1 | -trend_h4 | BTCUSD | M5 | 5Y | 259 | -37.2 | -0.144 ±0.226 | 0.826 | 59.6 |  |
| us_open_orb@v1 | +trend_d1 | XAUUSD | M5 | 5Y | 307 | -7.1 | -0.023 ±0.206 | 0.971 | 56.6 |  |
| us_open_orb@v1 | +trend_d1 | XTIUSD | M5 | 5Y | 326 | -129.6 | -0.397 ±0.156 | 0.551 | 129.6 |  |
| us_open_orb@v1 | +trend_d1 | BTCUSD | M5 | 5Y | 247 | -0.7 | -0.003 ±0.267 | 0.996 | 57.5 |  |
| us_open_orb@v1 | -trend_d1 | XAUUSD | M5 | 5Y | 335 | -41.1 | -0.123 ±0.202 | 0.852 | 75.7 |  |
| us_open_orb@v1 | -trend_d1 | XTIUSD | M5 | 5Y | 305 | -45.5 | -0.149 ±0.186 | 0.817 | 52.9 |  |
| us_open_orb@v1 | -trend_d1 | BTCUSD | M5 | 5Y | 254 | -27.1 | -0.107 ±0.237 | 0.871 | 38.8 |  |
| us_open_orb@v1 | +room_h1 | XAUUSD | M5 | 5Y | 233 | +13.1 | +0.056 ±0.275 | 1.068 | 29.7 |  |
| us_open_orb@v1 | +room_h1 | XTIUSD | M5 | 5Y | 235 | -68.5 | -0.292 ±0.206 | 0.664 | 68.5 |  |
| us_open_orb@v1 | +room_h1 | BTCUSD | M5 | 5Y | 192 | -16.1 | -0.084 ±0.289 | 0.9 | 40.4 |  |
| us_open_orb@v1 | -room_h1 | XAUUSD | M5 | 5Y | 273 | -37.2 | -0.136 ±0.191 | 0.824 | 41.5 |  |
| us_open_orb@v1 | -room_h1 | XTIUSD | M5 | 5Y | 250 | -40.3 | -0.161 ±0.198 | 0.802 | 50.3 |  |
| us_open_orb@v1 | -room_h1 | BTCUSD | M5 | 5Y | 210 | -1.1 | -0.005 ±0.270 | 0.994 | 38.6 |  |
| xtiusd_pit_orb@v1 | base | XTIUSD | M5 | 5Y | 721 | -167.2 | -0.232 ±0.119 | 0.726 | 201.2 |  |
| xtiusd_pit_orb@v1 | +trend_h4 | XTIUSD | M5 | 5Y | 376 | -138.3 | -0.368 ±0.159 | 0.587 | 152.7 |  |
| xtiusd_pit_orb@v1 | -trend_h4 | XTIUSD | M5 | 5Y | 345 | -28.9 | -0.084 ±0.178 | 0.895 | 74.7 |  |
| xtiusd_pit_orb@v1 | +trend_d1 | XTIUSD | M5 | 5Y | 388 | -110.2 | -0.284 ±0.163 | 0.675 | 129.9 |  |
| xtiusd_pit_orb@v1 | -trend_d1 | XTIUSD | M5 | 5Y | 333 | -57.0 | -0.171 ±0.175 | 0.79 | 82.2 |  |
| xtiusd_pit_orb@v1 | +room_h1 | XTIUSD | M5 | 5Y | 227 | -30.7 | -0.135 ±0.235 | 0.839 | 48.0 |  |
| xtiusd_pit_orb@v1 | -room_h1 | XTIUSD | M5 | 5Y | 324 | -40.1 | -0.124 ±0.177 | 0.845 | 74.3 |  |
| london_breakout_au@v1 | base | XAUUSD | M5 | 5Y | 416 | -52.6 | -0.126 ±0.097 | 0.787 | 61.4 |  |
| london_breakout_au@v1 | base | XAUUSD | M15 | 5Y | 641 | -46.7 | -0.073 ±0.076 | 0.867 | 59.5 |  |
| london_breakout_au@v1 | +trend_h4 | XAUUSD | M5 | 5Y | 223 | -15.7 | -0.070 ±0.130 | 0.869 | 29.4 |  |
| london_breakout_au@v1 | +trend_h4 | XAUUSD | M15 | 5Y | 351 | -12.1 | -0.035 ±0.102 | 0.934 | 40.7 |  |
| london_breakout_au@v1 | -trend_h4 | XAUUSD | M5 | 5Y | 227 | -29.8 | -0.131 ±0.134 | 0.787 | 34.3 |  |
| london_breakout_au@v1 | -trend_h4 | XAUUSD | M15 | 5Y | 324 | -37.1 | -0.115 ±0.107 | 0.799 | 43.2 |  |
| london_breakout_au@v1 | +trend_d1 | XAUUSD | M5 | 5Y | 220 | -20.3 | -0.092 ±0.129 | 0.83 | 31.4 |  |
| london_breakout_au@v1 | +trend_d1 | XAUUSD | M15 | 5Y | 337 | -29.9 | -0.089 ±0.101 | 0.833 | 36.7 |  |
| london_breakout_au@v1 | -trend_d1 | XAUUSD | M5 | 5Y | 230 | -28.2 | -0.123 ±0.134 | 0.801 | 32.6 |  |
| london_breakout_au@v1 | -trend_d1 | XAUUSD | M15 | 5Y | 331 | -18.0 | -0.054 ±0.109 | 0.903 | 31.1 |  |
| london_breakout_au@v1 | +room_h1 | XAUUSD | M5 | 5Y | 169 | -10.2 | -0.060 ±0.157 | 0.895 | 22.0 |  |
| london_breakout_au@v1 | +room_h1 | XAUUSD | M15 | 5Y | 227 | -4.4 | -0.019 ±0.135 | 0.966 | 28.5 |  |
| london_breakout_au@v1 | -room_h1 | XAUUSD | M5 | 5Y | 203 | -33.1 | -0.163 ±0.135 | 0.727 | 36.7 |  |
| london_breakout_au@v1 | -room_h1 | XAUUSD | M15 | 5Y | 301 | -14.7 | -0.049 ±0.110 | 0.907 | 18.7 |  |
| xauusd_asia_drift@v1 | base | XAUUSD | M15 | 5Y | 1286 | -10.1 | -0.008 ±0.053 | 0.984 | 72.4 |  |
| xauusd_asia_drift@v1 | +trend_h4 | XAUUSD | M15 | 5Y | 712 | +8.7 | +0.012 ±0.073 | 1.025 | 44.6 |  |
| xauusd_asia_drift@v1 | -trend_h4 | XAUUSD | M15 | 5Y | 574 | -18.8 | -0.033 ±0.076 | 0.934 | 51.5 |  |
| xauusd_asia_drift@v1 | +trend_d1 | XAUUSD | M15 | 5Y | 814 | -41.5 | -0.051 ±0.065 | 0.898 | 73.0 |  |
| xauusd_asia_drift@v1 | -trend_d1 | XAUUSD | M15 | 5Y | 472 | +31.4 | +0.067 ±0.091 | 1.139 | 52.8 |  |
| xauusd_asia_drift@v1 | +room_h1 | XAUUSD | M15 | 5Y | 505 | +2.4 | +0.005 ±0.083 | 1.01 | 43.5 |  |
| xauusd_asia_drift@v1 | -room_h1 | XAUUSD | M15 | 5Y | 464 | -10.5 | -0.023 ±0.090 | 0.955 | 25.5 |  |
