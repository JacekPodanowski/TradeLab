# DATA · 2026-10-02

The research worker's weekly check of the M1 bars (tools audit A-13; src/tradelab/research/datacheck.py). Report only, nothing is changed. Spike = range over 40x the month's median M1 range (wick = body under a fifth of it: the typical bad tick); jump = consecutive minutes over 40x apart.
Last full pass: 2026-10-02T11:03:43+00:00.

| symbol | months | bars | broken | spikes | of them wick | jumps | unreadable |
|---|---|---|---|---|---|---|---|
| BTCUSD | 113 | 3,778,947 | 0 | 109 | 6 | 28 | 0 |
| EURUSD | 130 | 3,973,639 | 0 | 80 | 3 | 0 | 0 |
| GBPUSD | 130 | 3,976,599 | 0 | 100 | 8 | 1 | 0 |
| NAS100 | 135 | 3,874,633 | 0 | 35 | 0 | 1 | 0 |
| USDJPY | 130 | 3,980,751 | 0 | 205 | 18 | 2 | 0 |
| XAUUSD | 135 | 3,922,355 | 0 | 50 | 2 | 0 | 0 |
| XTIUSD | 112 | 3,065,182 | 0 | 17 | 2 | 2 | 0 |

## Suspect months (broken bars, wick spikes or jumps; first examples)

- BTCUSD 2017-06: 27 suspect
  - 2017-06-20 09:55 jump: open 2592.35 vs previous close 2739.71 (62x)
  - 2017-06-20 10:00 jump: open 2756.06 vs previous close 2591.69 (70x)
  - 2017-06-26 04:21 jump: open 2390.63 vs previous close 2543.24 (65x)
  - 2017-06-26 04:23 jump: open 2542.98 vs previous close 2400.05 (61x)
  - 2017-06-26 04:24 jump: open 2389.23 vs previous close 2542.97 (65x)
- GBPUSD 2016-10: 4 suspect
  - 2016-10-06 23:07 spike: range 0.05421 = 246x the month's median
  - 2016-10-06 23:08 wick spike: range 0.01686 = 77x the month's median
  - 2016-10-06 23:09 spike: range 0.02719 = 124x the month's median
  - 2016-10-06 23:10 wick spike: range 0.02102 = 96x the month's median
  - 2016-10-06 23:11 wick spike: range 0.01924 = 87x the month's median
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
- USDJPY 2024-04: 2 suspect
  - 2024-04-10 12:30 spike: range 0.508 = 42x the month's median
  - 2024-04-16 13:39 spike: range 0.71 = 59x the month's median
  - 2024-04-26 08:00 spike: range 0.823 = 69x the month's median
  - 2024-04-26 08:01 spike: range 1.204 = 100x the month's median
  - 2024-04-26 08:02 wick spike: range 0.765 = 64x the month's median
- BTCUSD 2019-06: 1 suspect
  - 2019-06-23 21:41 spike: range 428 = 45x the month's median
  - 2019-06-26 05:32 spike: range 397.72 = 42x the month's median
  - 2019-06-26 20:35 spike: range 749.24 = 79x the month's median
  - 2019-06-26 20:36 spike: range 447.93 = 47x the month's median
  - 2019-06-26 20:37 wick spike: range 425.97 = 45x the month's median
- BTCUSD 2019-09: 1 suspect
  - 2019-09-24 19:44 wick spike: range 568.03 = 84x the month's median
  - 2019-09-24 19:45 spike: range 401.91 = 60x the month's median
- BTCUSD 2020-03: 1 suspect
  - 2020-03-12 10:49 spike: range 487.16 = 49x the month's median
  - 2020-03-12 10:51 spike: range 488.1 = 49x the month's median
  - 2020-03-13 02:31 spike: range 591 = 59x the month's median
  - 2020-03-13 03:43 spike: range 526.48 = 53x the month's median
  - 2020-03-13 03:44 spike: range 454.68 = 45x the month's median
- BTCUSD 2020-06: 1 suspect
  - 2020-06-02 14:46 spike: range 417.16 = 79x the month's median
  - 2020-06-02 14:48 spike: range 335.86 = 64x the month's median
  - 2020-06-02 14:49 wick spike: range 225.16 = 43x the month's median
  - 2020-06-09 00:22 spike: range 250 = 48x the month's median
  - 2020-06-10 18:53 spike: range 238.8 = 45x the month's median
- BTCUSD 2023-08: 1 suspect
  - 2023-08-17 21:42 spike: range 1486.77 = 145x the month's median
  - 2023-08-17 21:43 spike: range 1490.44 = 146x the month's median
  - 2023-08-17 21:44 spike: range 1608.45 = 157x the month's median
  - 2023-08-17 21:45 spike: range 1280.09 = 125x the month's median
  - 2023-08-29 14:20 spike: range 511.02 = 50x the month's median
- EURUSD 2016-09: 1 suspect
  - 2016-09-02 12:29 spike: range 0.00575 = 52x the month's median
  - 2016-09-02 12:30 spike: range 0.0083 = 75x the month's median
  - 2016-09-21 18:00 wick spike: range 0.00524 = 48x the month's median
- EURUSD 2024-07: 1 suspect
  - 2024-07-05 12:30 wick spike: range 0.00403 = 58x the month's median
  - 2024-07-11 12:30 spike: range 0.00471 = 67x the month's median
- EURUSD 2024-10: 1 suspect
  - 2024-10-04 12:30 spike: range 0.00624 = 78x the month's median
  - 2024-10-10 12:30 wick spike: range 0.00457 = 57x the month's median
- GBPUSD 2016-08: 1 suspect
  - 2016-08-04 11:00 wick spike: range 0.01419 = 79x the month's median
  - 2016-08-05 12:30 spike: range 0.00785 = 44x the month's median
- GBPUSD 2017-12: 1 suspect
  - 2017-12-04 15:52 spike: range 0.00886 = 63x the month's median
  - 2017-12-07 18:33 wick spike: range 0.00587 = 42x the month's median
- GBPUSD 2019-04: 1 suspect
  - 2019-04-01 21:05 wick spike: range 0.00532 = 41x the month's median
- GBPUSD 2024-07: 1 suspect
  - 2024-07-05 12:30 wick spike: range 0.00433 = 43x the month's median
  - 2024-07-11 12:30 spike: range 0.00623 = 62x the month's median
- GBPUSD 2024-10: 1 suspect
  - 2024-10-04 12:30 spike: range 0.00781 = 60x the month's median
  - 2024-10-10 12:30 wick spike: range 0.0066 = 51x the month's median
  - 2024-10-16 06:00 spike: range 0.00553 = 43x the month's median
