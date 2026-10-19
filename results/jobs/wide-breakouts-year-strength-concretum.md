# JOB wide-breakouts-year-strength-concretum | filter | concretum_donchian_trend_wide@v1 | 2026-10-19 08:49 UTC | 180 runs in 1980s
Q: Does the year's strength (a 12-month move of > 0.5 of the yearly vol, or > 10%) rescue the two wide breakouts?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| concretum_donchian_trend_wide@v1 | base | 3Y | 112 | +134.0 | +1.196 ±0.874 | +1.77 | screen ✓ |
| concretum_donchian_trend_wide@v1 | base | 5Y | 172 | +80.9 | +0.470 ±0.587 | +1.06 | screen ✓ |
| concretum_donchian_trend_wide@v1 | base | 10Y | 317 | +93.8 | +0.296 ±0.517 | +0.86 | screen ✓ |
| concretum_donchian_trend_wide@v1 | +strong05 | 3Y | 96 | +113.0 | +1.177 ±0.959 | +1.58 | n<100 screen ✓ |
| concretum_donchian_trend_wide@v1 | +strong05 | 5Y | 112 | +100.1 | +0.894 ±0.830 | +1.40 | screen ✓ |
| concretum_donchian_trend_wide@v1 | +strong05 | 10Y | 205 | +144.2 | +0.704 ±0.755 | +1.39 | screen ✓ |
| concretum_donchian_trend_wide@v1 | -strong05 | 3Y | 40 | +88.4 | +2.210 | +1.76 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | 5Y | 72 | +57.4 | +0.797 ±1.151 | +1.13 | n<100 screen ✓ |
| concretum_donchian_trend_wide@v1 | -strong05 | 10Y | 131 | +25.4 | +0.194 ±0.689 | +0.46 |  |
| concretum_donchian_trend_wide@v1 | +pct10 | 3Y | 97 | +142.4 | +1.468 ±1.000 | +1.89 | n<100 screen ✓ |
| concretum_donchian_trend_wide@v1 | +pct10 | 5Y | 114 | +127.2 | +1.116 ±0.861 | +1.68 | screen ✓ |
| concretum_donchian_trend_wide@v1 | +pct10 | 10Y | 212 | +164.8 | +0.778 ±0.747 | +1.54 | screen ✓ |
| concretum_donchian_trend_wide@v1 | -pct10 | 3Y | 29 | -14.1 | -0.485 | -1.91 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | 5Y | 59 | -43.0 | -0.730 ±0.242 | -4.24 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | 10Y | 113 | -73.4 | -0.650 ±0.314 | -3.36 |  |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| concretum_donchian_trend_wide@v1 | base | BTCUSD | H4 | 3Y | 8 | +10.2 | +1.273 ±1.828 | 3.283 | 3.2 | n<100 |
| concretum_donchian_trend_wide@v1 | base | BTCUSD | H4 | 5Y | 13 | +5.0 | +0.383 ±1.236 | 1.515 | 6.4 | n<100 |
| concretum_donchian_trend_wide@v1 | base | BTCUSD | H4 | 10Y | 20 | +70.0 | +3.499 ±4.370 | 4.813 | 8.2 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | ETHUSD | H4 | 3Y | 8 | +8.1 | +1.016 ±1.561 | 2.924 | 2.6 | n<100 |
| concretum_donchian_trend_wide@v1 | base | ETHUSD | H4 | 5Y | 16 | +0.9 | +0.055 ±0.857 | 1.076 | 9.8 | n<100 |
| concretum_donchian_trend_wide@v1 | base | ETHUSD | H4 | 10Y | 21 | +45.2 | +2.150 ±4.309 | 3.155 | 12.7 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | XRPUSD | H4 | 3Y | 7 | +13.0 | +1.854 ±4.280 | 3.716 | 4.8 | n<100 |
| concretum_donchian_trend_wide@v1 | base | XRPUSD | H4 | 5Y | 14 | +6.0 | +0.426 ±2.188 | 1.444 | 13.5 | n<100 |
| concretum_donchian_trend_wide@v1 | base | XRPUSD | H4 | 10Y | 22 | +3.9 | +0.177 ±1.426 | 1.197 | 16.8 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | SOLUSD | H4 | 3Y | 9 | +15.7 | +1.745 ±4.083 | 3.261 | 4.5 | n<100 |
| concretum_donchian_trend_wide@v1 | base | SOLUSD | H4 | 5Y | 10 | +14.5 | +1.445 ±3.685 | 2.763 | 4.5 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | SOLUSD | H4 | 10Y | 10 | +14.5 | +1.445 ±3.685 | 2.763 | 4.5 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | XMRUSD | H4 | 3Y | 4 | -2.0 | -0.499 ±0.773 | 0.309 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | XMRUSD | H4 | 5Y | 4 | -2.0 | -0.499 ±0.773 | 0.309 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | XMRUSD | H4 | 10Y | 4 | -2.0 | -0.499 ±0.773 | 0.309 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | base | XAUUSD | H4 | 3Y | 10 | +36.9 | +3.691 ±4.563 | 6.187 | 6.1 | n<100 |
| concretum_donchian_trend_wide@v1 | base | XAUUSD | H4 | 5Y | 19 | +30.1 | +1.583 ±2.507 | 2.907 | 12.9 | n<100 |
| concretum_donchian_trend_wide@v1 | base | XAUUSD | H4 | 10Y | 33 | +28.1 | +0.851 ±1.508 | 1.968 | 14.9 | n<100 |
| concretum_donchian_trend_wide@v1 | base | XAGUSD | H4 | 3Y | 9 | +31.9 | +3.542 ±7.082 | 5.079 | 6.0 | n<100 |
| concretum_donchian_trend_wide@v1 | base | XAGUSD | H4 | 5Y | 14 | +27.7 | +1.976 ±4.558 | 3.294 | 10.2 | n<100 |
| concretum_donchian_trend_wide@v1 | base | XAGUSD | H4 | 10Y | 27 | +22.2 | +0.821 ±2.380 | 1.967 | 15.7 | n<100 |
| concretum_donchian_trend_wide@v1 | base | NAS100 | H4 | 3Y | 14 | +1.6 | +0.116 ±1.057 | 1.136 | 8.9 | n<100 |
| concretum_donchian_trend_wide@v1 | base | NAS100 | H4 | 5Y | 20 | -2.7 | -0.135 ±0.787 | 0.852 | 8.9 | n<100 |
| concretum_donchian_trend_wide@v1 | base | NAS100 | H4 | 10Y | 47 | -29.7 | -0.631 ±0.400 | 0.404 | 32.3 | n<100 |
| concretum_donchian_trend_wide@v1 | base | US500 | H4 | 3Y | 12 | +2.5 | +0.205 ±1.245 | 1.267 | 4.1 | n<100 |
| concretum_donchian_trend_wide@v1 | base | US500 | H4 | 5Y | 17 | +0.3 | +0.018 ±0.956 | 1.022 | 7.2 | n<100 |
| concretum_donchian_trend_wide@v1 | base | US500 | H4 | 10Y | 39 | -28.6 | -0.734 ±0.497 | 0.367 | 33.2 | n<100 |
| concretum_donchian_trend_wide@v1 | base | GER40 | H4 | 3Y | 13 | +1.8 | +0.138 ±1.317 | 1.163 | 4.3 | n<100 |
| concretum_donchian_trend_wide@v1 | base | GER40 | H4 | 5Y | 17 | -0.7 | -0.042 ±1.050 | 0.955 | 6.0 | n<100 |
| concretum_donchian_trend_wide@v1 | base | GER40 | H4 | 10Y | 37 | -11.0 | -0.297 ±0.559 | 0.672 | 19.4 | n<100 |
| concretum_donchian_trend_wide@v1 | base | UK100 | H4 | 3Y | 7 | +1.9 | +0.271 ±1.206 | 1.465 | 4.1 | n<100 |
| concretum_donchian_trend_wide@v1 | base | UK100 | H4 | 5Y | 14 | -6.8 | -0.489 ±0.689 | 0.465 | 12.8 | n<100 |
| concretum_donchian_trend_wide@v1 | base | UK100 | H4 | 10Y | 31 | -25.3 | -0.816 ±0.343 | 0.209 | 31.3 | n<100 |
| concretum_donchian_trend_wide@v1 | base | JP225 | H4 | 3Y | 11 | +12.4 | +1.132 ±2.126 | 2.415 | 7.7 | n<100 |
| concretum_donchian_trend_wide@v1 | base | JP225 | H4 | 5Y | 14 | +8.8 | +0.629 ±1.711 | 1.708 | 7.7 | n<100 |
| concretum_donchian_trend_wide@v1 | base | JP225 | H4 | 10Y | 26 | +6.6 | +0.254 ±1.077 | 1.259 | 8.0 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | BTCUSD | H4 | 3Y | 7 | +11.2 | +1.603 ±2.016 | 4.278 | 2.2 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | BTCUSD | H4 | 5Y | 11 | +8.0 | +0.731 ±1.388 | 2.219 | 4.4 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | BTCUSD | H4 | 10Y | 14 | +52.6 | +3.759 ±5.994 | 5.321 | 6.6 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | ETHUSD | H4 | 3Y | 5 | +0.5 | +0.092 ±1.452 | 1.124 | 2.6 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | ETHUSD | H4 | 5Y | 5 | +0.5 | +0.092 ±1.452 | 1.124 | 2.6 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | ETHUSD | H4 | 10Y | 12 | +49.2 | +4.099 ±7.457 | 6.019 | 5.6 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | XRPUSD | H4 | 3Y | 6 | +7.8 | +1.298 ±3.129 | 3.357 | 3.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | XRPUSD | H4 | 5Y | 8 | +5.1 | +0.634 ±2.399 | 1.843 | 6.0 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | XRPUSD | H4 | 10Y | 14 | +8.4 | +0.598 ±1.422 | 1.967 | 8.6 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | SOLUSD | H4 | 3Y | 5 | +23.7 | +4.738 ±8.271 | 11.513 | 2.2 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | SOLUSD | H4 | 5Y | 5 | +23.7 | +4.738 ±8.271 | 11.513 | 2.2 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | SOLUSD | H4 | 10Y | 5 | +23.7 | +4.738 ±8.271 | 11.513 | 2.2 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | XMRUSD | H4 | 3Y | 3 | -2.9 | -0.962 ±0.181 | 0.0 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | XMRUSD | H4 | 5Y | 3 | -2.9 | -0.962 ±0.181 | 0.0 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | XMRUSD | H4 | 10Y | 3 | -2.9 | -0.962 ±0.181 | 0.0 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +strong05 | XAUUSD | H4 | 3Y | 9 | +38.2 | +4.245 ±4.999 | 7.57 | 4.8 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | XAUUSD | H4 | 5Y | 10 | +38.5 | +3.848 ±4.519 | 7.617 | 4.8 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | XAUUSD | H4 | 10Y | 16 | +42.9 | +2.684 ±2.898 | 5.319 | 4.8 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | XAGUSD | H4 | 3Y | 6 | +29.4 | +4.905 ±9.812 | 6.552 | 5.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | XAGUSD | H4 | 5Y | 6 | +29.4 | +4.905 ±9.812 | 6.552 | 5.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | XAGUSD | H4 | 10Y | 14 | +25.8 | +1.841 ±4.191 | 3.145 | 9.0 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | NAS100 | H4 | 3Y | 15 | -7.4 | -0.491 ±0.706 | 0.443 | 11.6 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | NAS100 | H4 | 5Y | 19 | -8.9 | -0.469 ±0.605 | 0.468 | 11.6 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | NAS100 | H4 | 10Y | 41 | -29.3 | -0.714 ±0.356 | 0.297 | 29.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | US500 | H4 | 3Y | 14 | -5.2 | -0.374 ±0.990 | 0.602 | 12.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | US500 | H4 | 5Y | 14 | -5.2 | -0.374 ±0.990 | 0.602 | 12.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | US500 | H4 | 10Y | 31 | -23.7 | -0.764 ±0.564 | 0.352 | 23.7 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | GER40 | H4 | 3Y | 13 | +1.8 | +0.138 ±1.317 | 1.163 | 4.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | GER40 | H4 | 5Y | 17 | -2.9 | -0.170 ±1.024 | 0.816 | 8.1 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | GER40 | H4 | 10Y | 24 | -5.2 | -0.216 ±0.739 | 0.742 | 10.4 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | UK100 | H4 | 3Y | 4 | +3.4 | +0.852 ±1.576 | 3.228 | 1.5 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | UK100 | H4 | 5Y | 4 | +3.4 | +0.852 ±1.576 | 3.228 | 1.5 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | UK100 | H4 | 10Y | 13 | -7.2 | -0.552 ±0.636 | 0.408 | 12.1 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | JP225 | H4 | 3Y | 9 | +12.5 | +1.387 ±2.108 | 2.936 | 5.4 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | JP225 | H4 | 5Y | 10 | +11.5 | +1.147 ±1.926 | 2.538 | 5.4 | n<100 |
| concretum_donchian_trend_wide@v1 | +strong05 | JP225 | H4 | 10Y | 18 | +9.8 | +0.547 ±1.228 | 1.626 | 6.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | BTCUSD | H4 | 3Y | 1 | -1.0 | -1.037 | 0.0 | 1.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | BTCUSD | H4 | 5Y | 4 | -5.3 | -1.337 ±0.534 | 0.0 | 5.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | BTCUSD | H4 | 10Y | 7 | +7.1 | +1.008 ±3.918 | 1.86 | 8.2 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | ETHUSD | H4 | 3Y | 3 | +7.7 | +2.556 ±3.254 | 15.525 | 0.5 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | ETHUSD | H4 | 5Y | 6 | +5.0 | +0.840 ±1.930 | 2.598 | 2.6 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | ETHUSD | H4 | 10Y | 11 | -5.3 | -0.482 ±1.301 | 0.607 | 13.0 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | XRPUSD | H4 | 3Y | 2 | +15.9 | +7.963 ±15.526 | 11.786 | 1.5 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | XRPUSD | H4 | 5Y | 4 | +12.5 | +3.134 ±7.829 | 3.575 | 4.9 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | XRPUSD | H4 | 10Y | 7 | +7.6 | +1.079 ±4.485 | 1.767 | 9.8 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | SOLUSD | H4 | 3Y | 5 | +16.8 | +3.359 ±7.454 | 4.58 | 3.4 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | SOLUSD | H4 | 5Y | 6 | +15.5 | +2.591 ±6.216 | 3.616 | 3.4 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | SOLUSD | H4 | 10Y | 6 | +15.5 | +2.591 ±6.216 | 3.616 | 3.4 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | XMRUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -strong05 | XAUUSD | H4 | 3Y | 3 | -3.5 | -1.150 ±0.191 | 0.0 | 3.5 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | XAUUSD | H4 | 5Y | 12 | -10.3 | -0.857 ±0.408 | 0.15 | 10.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | XAUUSD | H4 | 10Y | 17 | -8.8 | -0.517 ±0.754 | 0.477 | 10.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | XAGUSD | H4 | 3Y | 5 | +36.1 | +7.228 ±12.644 | 11.167 | 3.6 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | XAGUSD | H4 | 5Y | 10 | +31.9 | +3.192 ±6.360 | 5.095 | 7.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | XAGUSD | H4 | 10Y | 16 | +32.9 | +2.056 ±3.986 | 3.695 | 7.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | NAS100 | H4 | 3Y | 4 | +6.3 | +1.575 ±2.479 | 4.05 | 1.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | NAS100 | H4 | 5Y | 6 | +3.5 | +0.587 ±1.874 | 1.726 | 3.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | NAS100 | H4 | 10Y | 9 | -0.3 | -0.029 ±1.313 | 0.97 | 7.6 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | US500 | H4 | 3Y | 5 | +0.6 | +0.120 ±1.489 | 1.191 | 3.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | US500 | H4 | 5Y | 7 | -1.6 | -0.231 ±1.093 | 0.697 | 5.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | US500 | H4 | 10Y | 15 | -7.4 | -0.491 ±0.647 | 0.458 | 11.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | GER40 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | GER40 | H4 | 5Y | 2 | +0.8 | +0.405 ±2.823 | 1.617 | 1.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | GER40 | H4 | 10Y | 15 | -11.8 | -0.789 ±0.429 | 0.215 | 14.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | UK100 | H4 | 3Y | 5 | -0.3 | -0.066 ±1.513 | 0.914 | 3.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | UK100 | H4 | 5Y | 7 | -3.3 | -0.478 ±1.139 | 0.511 | 6.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | UK100 | H4 | 10Y | 16 | -13.6 | -0.849 ±0.533 | 0.22 | 17.1 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | JP225 | H4 | 3Y | 7 | +9.8 | +1.397 ±3.090 | 2.786 | 4.4 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | JP225 | H4 | 5Y | 8 | +8.6 | +1.073 ±2.729 | 2.286 | 4.4 | n<100 |
| concretum_donchian_trend_wide@v1 | -strong05 | JP225 | H4 | 10Y | 12 | +9.5 | +0.795 ±2.010 | 1.828 | 4.8 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | BTCUSD | H4 | 3Y | 7 | +11.2 | +1.603 ±2.016 | 4.278 | 2.2 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | BTCUSD | H4 | 5Y | 11 | +8.0 | +0.730 ±1.389 | 2.215 | 4.4 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | BTCUSD | H4 | 10Y | 15 | +51.5 | +3.432 ±5.606 | 4.863 | 7.7 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | ETHUSD | H4 | 3Y | 9 | +3.6 | +0.405 ±1.454 | 1.54 | 4.2 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | ETHUSD | H4 | 5Y | 10 | +2.6 | +0.263 ±1.321 | 1.339 | 4.2 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | ETHUSD | H4 | 10Y | 18 | +49.2 | +2.731 ±5.003 | 4.056 | 6.6 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | XRPUSD | H4 | 3Y | 6 | +14.5 | +2.409 ±4.948 | 5.377 | 3.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | XRPUSD | H4 | 5Y | 8 | +11.7 | +1.468 ±3.761 | 2.952 | 6.0 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | XRPUSD | H4 | 10Y | 15 | +13.9 | +0.929 ±2.021 | 2.428 | 8.6 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | SOLUSD | H4 | 3Y | 7 | +18.1 | +2.579 ±5.212 | 4.93 | 3.4 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | SOLUSD | H4 | 5Y | 7 | +18.1 | +2.579 ±5.212 | 4.93 | 3.4 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | SOLUSD | H4 | 10Y | 7 | +18.1 | +2.579 ±5.212 | 4.93 | 3.4 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | XMRUSD | H4 | 3Y | 3 | -2.9 | -0.962 ±0.181 | 0.0 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | XMRUSD | H4 | 5Y | 3 | -2.9 | -0.962 ±0.181 | 0.0 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | XMRUSD | H4 | 10Y | 3 | -2.9 | -0.962 ±0.181 | 0.0 | 2.9 | n<100 ! |
| concretum_donchian_trend_wide@v1 | +pct10 | XAUUSD | H4 | 3Y | 9 | +38.2 | +4.245 ±4.999 | 7.57 | 4.8 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | XAUUSD | H4 | 5Y | 10 | +37.1 | +3.714 ±4.556 | 6.402 | 5.8 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | XAUUSD | H4 | 10Y | 16 | +39.7 | +2.484 ±2.913 | 4.611 | 5.8 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | XAGUSD | H4 | 3Y | 8 | +30.4 | +3.795 ±8.011 | 5.036 | 7.5 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | XAGUSD | H4 | 5Y | 8 | +30.4 | +3.795 ±8.011 | 5.036 | 7.5 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | XAGUSD | H4 | 10Y | 16 | +28.5 | +1.784 ±4.008 | 2.999 | 10.7 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | NAS100 | H4 | 3Y | 13 | +2.7 | +0.206 ±1.131 | 1.245 | 8.9 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | NAS100 | H4 | 5Y | 17 | +1.1 | +0.066 ±0.906 | 1.078 | 8.9 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | NAS100 | H4 | 10Y | 38 | -18.5 | -0.487 ±0.482 | 0.52 | 21.7 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | US500 | H4 | 3Y | 9 | +5.3 | +0.592 ±1.619 | 1.856 | 3.1 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | US500 | H4 | 5Y | 9 | +5.3 | +0.592 ±1.619 | 1.856 | 3.1 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | US500 | H4 | 10Y | 27 | -14.0 | -0.518 ±0.697 | 0.541 | 19.5 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | GER40 | H4 | 3Y | 13 | +1.8 | +0.138 ±1.317 | 1.163 | 4.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | GER40 | H4 | 5Y | 17 | -2.9 | -0.170 ±1.024 | 0.816 | 8.1 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | GER40 | H4 | 10Y | 26 | -7.3 | -0.282 ±0.685 | 0.671 | 12.5 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | UK100 | H4 | 3Y | 4 | +3.7 | +0.929 ±1.505 | 3.942 | 1.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | UK100 | H4 | 5Y | 4 | +3.7 | +0.929 ±1.505 | 3.942 | 1.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | UK100 | H4 | 10Y | 12 | -5.6 | -0.463 ±0.679 | 0.473 | 10.5 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | JP225 | H4 | 3Y | 9 | +15.9 | +1.763 ±2.571 | 3.503 | 5.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | JP225 | H4 | 5Y | 10 | +14.9 | +1.486 ±2.344 | 3.021 | 5.3 | n<100 |
| concretum_donchian_trend_wide@v1 | +pct10 | JP225 | H4 | 10Y | 19 | +12.2 | +0.642 ±1.370 | 1.733 | 7.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | BTCUSD | H4 | 3Y | 1 | -1.0 | -1.037 | 0.0 | 1.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | BTCUSD | H4 | 5Y | 3 | -4.3 | -1.432 ±0.722 | 0.0 | 4.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | BTCUSD | H4 | 10Y | 6 | +8.1 | +1.351 ±4.588 | 2.134 | 7.1 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | ETHUSD | H4 | 3Y | 2 | +1.4 | +0.712 ±2.040 | 3.699 | 0.5 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | ETHUSD | H4 | 5Y | 4 | -0.2 | -0.046 ±1.114 | 0.914 | 1.6 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | ETHUSD | H4 | 10Y | 8 | -7.3 | -0.912 ±0.829 | 0.211 | 8.7 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | XRPUSD | H4 | 3Y | 1 | -1.5 | -1.476 | 0.0 | 1.5 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | XRPUSD | H4 | 5Y | 3 | -4.9 | -1.623 ±0.431 | 0.0 | 4.9 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | XRPUSD | H4 | 10Y | 6 | -9.8 | -1.641 ±0.367 | 0.0 | 9.8 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | SOLUSD | H4 | 3Y | 2 | -2.4 | -1.175 ±0.236 | 0.0 | 2.4 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | SOLUSD | H4 | 5Y | 3 | -3.6 | -1.201 ±0.142 | 0.0 | 3.6 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | SOLUSD | H4 | 10Y | 3 | -3.6 | -1.201 ±0.142 | 0.0 | 3.6 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | XMRUSD | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | XMRUSD | H4 | 5Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | XMRUSD | H4 | 10Y | 0 | +0.0 | - | - | 0.0 | n<100 ! |
| concretum_donchian_trend_wide@v1 | -pct10 | XAUUSD | H4 | 3Y | 4 | -1.8 | -0.445 ±1.169 | 0.485 | 3.5 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | XAUUSD | H4 | 5Y | 13 | -8.6 | -0.663 ±0.493 | 0.288 | 10.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | XAUUSD | H4 | 10Y | 18 | -7.1 | -0.395 ±0.739 | 0.577 | 10.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | XAGUSD | H4 | 3Y | 5 | -2.7 | -0.550 ±0.974 | 0.397 | 4.6 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | XAGUSD | H4 | 5Y | 10 | -7.0 | -0.697 ±0.495 | 0.208 | 8.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | XAGUSD | H4 | 10Y | 14 | -9.9 | -0.704 ±0.386 | 0.188 | 11.7 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | NAS100 | H4 | 3Y | 2 | +0.7 | +0.363 ±2.316 | 1.695 | 1.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | NAS100 | H4 | 5Y | 4 | -2.1 | -0.514 ±1.255 | 0.463 | 3.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | NAS100 | H4 | 10Y | 7 | -5.8 | -0.834 ±0.722 | 0.233 | 7.6 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | US500 | H4 | 3Y | 4 | -3.0 | -0.759 ±0.466 | 0.029 | 3.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | US500 | H4 | 5Y | 6 | -5.3 | -0.875 ±0.319 | 0.017 | 5.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | US500 | H4 | 10Y | 14 | -11.0 | -0.786 ±0.460 | 0.19 | 11.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | GER40 | H4 | 3Y | 0 | +0.0 | - | - | 0.0 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | GER40 | H4 | 5Y | 2 | +0.8 | +0.405 ±2.823 | 1.617 | 1.3 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | GER40 | H4 | 10Y | 13 | -9.7 | -0.746 ±0.494 | 0.251 | 11.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | UK100 | H4 | 3Y | 5 | -0.3 | -0.066 ±1.513 | 0.914 | 3.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | UK100 | H4 | 5Y | 7 | -3.3 | -0.478 ±1.139 | 0.511 | 6.8 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | UK100 | H4 | 10Y | 16 | -13.6 | -0.849 ±0.533 | 0.22 | 17.1 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | JP225 | H4 | 3Y | 3 | -3.5 | -1.155 ±0.122 | 0.0 | 3.5 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | JP225 | H4 | 5Y | 4 | -4.7 | -1.166 ±0.088 | 0.0 | 4.7 | n<100 |
| concretum_donchian_trend_wide@v1 | -pct10 | JP225 | H4 | 10Y | 8 | -3.7 | -0.464 ±1.478 | 0.61 | 4.8 | n<100 |

Data warnings:
- concretum_donchian_trend_wide@v1|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend_wide@v1|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend_wide@v1|base|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- concretum_donchian_trend_wide@v1|base|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|base|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|base|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|base|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|base|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|+strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend_wide@v1|+strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend_wide@v1|+strong05|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- concretum_donchian_trend_wide@v1|+strong05|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|+strong05|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|+strong05|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|+strong05|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|+strong05|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|-strong05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend_wide@v1|-strong05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend_wide@v1|-strong05|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- concretum_donchian_trend_wide@v1|-strong05|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|-strong05|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|-strong05|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|-strong05|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|-strong05|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|+pct10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend_wide@v1|+pct10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend_wide@v1|+pct10|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- concretum_donchian_trend_wide@v1|+pct10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|+pct10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|+pct10|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|+pct10|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|+pct10|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|-pct10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend_wide@v1|-pct10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend_wide@v1|-pct10|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- concretum_donchian_trend_wide@v1|-pct10|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|-pct10|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|-pct10|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|-pct10|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|-pct10|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
