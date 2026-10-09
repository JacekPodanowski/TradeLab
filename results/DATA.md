# DATA · 2026-10-09

The research worker's weekly check of the M1 bars (tools audit A-13; src/tradelab/research/datacheck.py). Report only, nothing is changed. Spike = range over 40x the month's median M1 range (wick = body under a fifth of it: the typical bad tick); jump = consecutive minutes over 40x apart.
Last full pass: 2026-10-09T12:22:12+00:00.

| symbol | months | bars | broken | spikes | of them wick | jumps | unreadable |
|---|---|---|---|---|---|---|---|
| AUDUSD | 130 | 3,976,137 | 0 | 55 | 1 | 0 | 0 |
| BTCUSD | 113 | 3,789,041 | 0 | 109 | 6 | 28 | 0 |
| ETHUSD | 110 | 3,594,610 | 0 | 106 | 11 | 3 | 0 |
| EURUSD | 140 | 4,271,162 | 0 | 93 | 3 | 0 | 0 |
| GBPUSD | 143 | 4,367,004 | 0 | 111 | 8 | 1 | 0 |
| GER40 | 134 | 3,618,500 | 0 | 12 | 0 | 0 | 0 |
| NAS100 | 140 | 4,018,986 | 0 | 36 | 0 | 1 | 0 |
| SOLUSD | 56 | 2,315,311 | 0 | 243 | 66 | 13 | 0 |
| US500 | 140 | 3,672,943 | 0 | 49 | 0 | 0 | 0 |
| USDCAD | 130 | 3,970,346 | 0 | 91 | 3 | 0 | 0 |
| USDJPY | 140 | 4,284,288 | 0 | 224 | 20 | 2 | 0 |
| XAGUSD | 134 | 3,751,554 | 0 | 65 | 8 | 0 | 0 |
| XAUUSD | 160 | 4,641,544 | 0 | 81 | 4 | 1 | 0 |
| XMRUSD | 23 | 950,724 | 0 | 54 | 4 | 0 | 0 |
| XRPUSD | 126 | 3,009,359 | 0 | 230 | 47 | 0 | 0 |
| XTIUSD | 112 | 3,072,203 | 0 | 17 | 2 | 2 | 0 |

## Suspect months (broken bars, wick spikes or jumps; first examples)

- SOLUSD 2022-11: 55 suspect
  - 2022-11-08 18:10 spike: range 1.4632 = 50x the month's median
  - 2022-11-08 21:00 spike: range 1.2315 = 42x the month's median
  - 2022-11-08 21:15 spike: range 1.603 = 54x the month's median
  - 2022-11-08 21:28 spike: range 1.236 = 42x the month's median
  - 2022-11-08 21:31 wick spike: range 1.35 = 46x the month's median
- XRPUSD 2024-12: 29 suspect
  - 2024-12-01 20:58 wick spike: range 0.4785 = 98x the month's median
  - 2024-12-04 03:18 wick spike: range 0.3786 = 77x the month's median
  - 2024-12-04 03:19 wick spike: range 0.3754 = 77x the month's median
  - 2024-12-04 03:20 wick spike: range 0.3547 = 72x the month's median
  - 2024-12-04 03:23 wick spike: range 0.2651 = 54x the month's median
- BTCUSD 2017-06: 27 suspect
  - 2017-06-20 09:55 jump: open 2592.35 vs previous close 2739.71 (62x)
  - 2017-06-20 10:00 jump: open 2756.06 vs previous close 2591.69 (70x)
  - 2017-06-26 04:21 jump: open 2390.63 vs previous close 2543.24 (65x)
  - 2017-06-26 04:23 jump: open 2542.98 vs previous close 2400.05 (61x)
  - 2017-06-26 04:24 jump: open 2389.23 vs previous close 2542.97 (65x)
- ETHUSD 2023-08: 6 suspect
  - 2023-08-17 21:41 spike: range 53.92 = 87x the month's median
  - 2023-08-17 21:42 spike: range 50.23 = 81x the month's median
  - 2023-08-17 21:43 spike: range 64.2 = 104x the month's median
  - 2023-08-17 21:44 spike: range 69.27 = 112x the month's median
  - 2023-08-17 21:45 jump: open 1537.41 vs previous close 1511.83 (41x)
- SOLUSD 2023-08: 6 suspect
  - 2023-08-01 00:05 spike: range 0.7362 = 49x the month's median
  - 2023-08-01 00:59 wick spike: range 0.679 = 45x the month's median
  - 2023-08-01 01:01 spike: range 0.648 = 43x the month's median
  - 2023-08-01 01:14 spike: range 0.615 = 41x the month's median
  - 2023-08-01 01:15 spike: range 0.625 = 42x the month's median
- GBPUSD 2016-10: 4 suspect
  - 2016-10-06 23:07 spike: range 0.05421 = 246x the month's median
  - 2016-10-06 23:08 wick spike: range 0.01686 = 77x the month's median
  - 2016-10-06 23:09 spike: range 0.02719 = 124x the month's median
  - 2016-10-06 23:10 wick spike: range 0.02102 = 96x the month's median
  - 2016-10-06 23:11 wick spike: range 0.01924 = 87x the month's median
- SOLUSD 2023-05: 4 suspect
  - 2023-05-05 15:30 spike: range 0.6474 = 45x the month's median
  - 2023-05-08 04:44 spike: range 0.6533 = 45x the month's median
  - 2023-05-10 01:26 spike: range 0.602 = 42x the month's median
  - 2023-05-10 01:54 spike: range 0.7913 = 55x the month's median
  - 2023-05-10 20:15 spike: range 0.6613 = 46x the month's median
- XMRUSD 2025-04: 4 suspect
  - 2025-04-28 01:23 spike: range 42.62 = 251x the month's median
  - 2025-04-28 01:24 spike: range 35.72 = 210x the month's median
  - 2025-04-28 01:25 wick spike: range 11.67 = 69x the month's median
  - 2025-04-28 01:26 spike: range 8.79 = 52x the month's median
  - 2025-04-28 01:27 spike: range 11.76 = 69x the month's median
- XRPUSD 2024-06: 4 suspect
  - 2024-06-07 21:00 spike: range 0.0148 = 49x the month's median
  - 2024-06-07 21:01 wick spike: range 0.0171 = 57x the month's median
  - 2024-06-07 21:02 spike: range 0.0214 = 71x the month's median
  - 2024-06-07 21:04 spike: range 0.0347 = 116x the month's median
  - 2024-06-07 21:05 wick spike: range 0.0155 = 52x the month's median
- SOLUSD 2022-12: 3 suspect
  - 2022-12-04 00:05 spike: range 1.1645 = 123x the month's median
  - 2022-12-13 15:31 wick spike: range 0.4961 = 52x the month's median
  - 2022-12-18 00:05 spike: range 1.8199 = 192x the month's median
  - 2022-12-24 07:22 spike: range 0.6765 = 71x the month's median
  - 2022-12-25 00:05 spike: range 1.8344 = 193x the month's median
- SOLUSD 2023-06: 3 suspect
  - 2023-06-10 01:00 spike: range 0.746 = 46x the month's median
  - 2023-06-10 07:21 spike: range 1.4687 = 90x the month's median
  - 2023-06-10 07:22 wick spike: range 0.8098 = 50x the month's median
  - 2023-06-10 07:23 spike: range 0.7996 = 49x the month's median
  - 2023-06-10 07:24 spike: range 1.0828 = 67x the month's median
- SOLUSD 2023-09: 3 suspect
  - 2023-09-01 00:05 wick spike: range 0.915 = 73x the month's median
  - 2023-09-04 00:05 spike: range 0.9289 = 74x the month's median
  - 2023-09-05 00:05 spike: range 0.5562 = 44x the month's median
  - 2023-09-07 00:05 wick spike: range 0.8214 = 66x the month's median
  - 2023-09-10 07:07 spike: range 0.5097 = 41x the month's median
- USDJPY 2019-01: 3 suspect
  - 2019-01-02 22:35 spike: range 0.985 = 82x the month's median
  - 2019-01-02 22:39 wick spike: range 0.525 = 44x the month's median
  - 2019-01-02 22:44 jump: open 106.74 vs previous close 106.164 (48x)
  - 2019-01-02 22:45 jump: open 106.316 vs previous close 106.848 (44x)
  - 2019-01-02 22:51 spike: range 0.542 = 45x the month's median
- USDJPY 2026-07: 3 suspect
  - 2026-07-02 06:49 spike: range 0.483 = 44x the month's median
  - 2026-07-02 06:50 spike: range 0.565 = 51x the month's median
  - 2026-07-02 12:30 spike: range 0.581 = 53x the month's median
  - 2026-07-14 12:30 spike: range 0.528 = 48x the month's median
  - 2026-07-30 10:16 spike: range 0.581 = 53x the month's median
- XAGUSD 2026-04: 3 suspect
  - 2026-04-01 22:05 spike: range 3.698 = 62x the month's median
  - 2026-04-01 22:06 wick spike: range 4.311 = 72x the month's median
  - 2026-04-01 22:07 spike: range 3.933 = 66x the month's median
  - 2026-04-01 22:09 wick spike: range 2.727 = 45x the month's median
  - 2026-04-01 22:10 spike: range 2.751 = 46x the month's median
- XRPUSD 2023-07: 3 suspect
  - 2023-07-13 18:27 spike: range 0.048 = 96x the month's median
  - 2023-07-13 18:28 spike: range 0.0238 = 48x the month's median
  - 2023-07-13 18:44 spike: range 0.0235 = 47x the month's median
  - 2023-07-13 18:45 spike: range 0.0288 = 58x the month's median
  - 2023-07-13 18:46 spike: range 0.0251 = 50x the month's median
- XTIUSD 2017-11: 3 suspect
  - 2017-11-07 07:03 spike: range 0.9 = 45x the month's median
  - 2017-11-07 07:05 spike: range 0.91 = 45x the month's median
  - 2017-11-07 07:06 spike: range 0.89 = 44x the month's median
  - 2017-11-07 07:07 jump: open 57.39 vs previous close 56.5 (44x)
  - 2017-11-22 14:20 wick spike: range 0.89 = 44x the month's median
- BTCUSD 2019-04: 2 suspect
  - 2019-04-02 05:35 spike: range 167.75 = 61x the month's median
  - 2019-04-02 05:36 wick spike: range 211 = 76x the month's median
  - 2019-04-03 22:44 wick spike: range 267.5 = 97x the month's median
  - 2019-04-03 22:45 spike: range 160.45 = 58x the month's median
  - 2019-04-03 23:06 spike: range 146 = 53x the month's median
- ETHUSD 2020-03: 2 suspect
  - 2020-03-12 10:49 spike: range 13.78 = 46x the month's median
  - 2020-03-12 10:57 spike: range 13.19 = 44x the month's median
  - 2020-03-12 11:06 wick spike: range 13.02 = 43x the month's median
  - 2020-03-12 11:10 spike: range 12.06 = 40x the month's median
  - 2020-03-12 11:11 spike: range 12.37 = 41x the month's median
- SOLUSD 2023-04: 2 suspect
  - 2023-04-16 00:05 wick spike: range 0.9083 = 40x the month's median
  - 2023-04-19 11:22 spike: range 2.1411 = 95x the month's median
  - 2023-04-19 11:23 wick spike: range 1.074 = 48x the month's median
  - 2023-04-27 00:05 spike: range 1.15 = 51x the month's median
