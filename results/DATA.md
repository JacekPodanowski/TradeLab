# DATA · 2026-12-04

The research worker's weekly check of the M1 bars (tools audit A-13; src/tradelab/research/datacheck.py). Report only, nothing is changed. Spike = range over 40x the month's median M1 range (wick = body under a fifth of it: the typical bad tick); jump = consecutive minutes over 40x apart.
Last full pass: 2026-12-04T12:46:58+00:00.

| symbol | months | bars | broken | spikes | of them wick | jumps | unreadable |
|---|---|---|---|---|---|---|---|
| AUDUSD | 185 | 5,666,001 | 0 | 106 | 5 | 0 | 0 |
| BTCUSD | 115 | 3,868,873 | 0 | 109 | 6 | 28 | 0 |
| ETHUSD | 112 | 3,674,447 | 0 | 106 | 11 | 3 | 0 |
| EURJPY | 185 | 5,703,860 | 0 | 102 | 3 | 0 | 0 |
| EURUSD | 185 | 5,673,033 | 0 | 136 | 6 | 0 | 0 |
| GBPJPY | 185 | 5,701,680 | 0 | 121 | 9 | 4 | 0 |
| GBPUSD | 177 | 5,390,435 | 0 | 146 | 8 | 1 | 0 |
| GER40 | 150 | 4,051,307 | 0 | 15 | 0 | 0 | 0 |
| JP225 | 152 | 3,802,599 | 0 | 33 | 5 | 1 | 0 |
| NAS100 | 150 | 4,283,516 | 0 | 36 | 0 | 1 | 0 |
| NZDUSD | 177 | 5,361,768 | 0 | 110 | 7 | 3 | 0 |
| SOLUSD | 58 | 2,394,967 | 0 | 243 | 66 | 13 | 0 |
| UK100 | 150 | 3,990,083 | 0 | 18 | 3 | 1 | 0 |
| US30 | 7 | 185,839 | 0 | 1 | 0 | 0 | 0 |
| US500 | 151 | 3,911,323 | 0 | 49 | 0 | 0 | 0 |
| USDCAD | 153 | 4,639,235 | 0 | 116 | 3 | 1 | 0 |
| USDCHF | 185 | 5,624,427 | 0 | 139 | 12 | 9 | 0 |
| USDJPY | 185 | 5,680,075 | 0 | 289 | 26 | 2 | 0 |
| XAGUSD | 175 | 4,824,536 | 0 | 89 | 10 | 2 | 0 |
| XAUUSD | 175 | 5,064,686 | 0 | 91 | 4 | 1 | 0 |
| XMRUSD | 25 | 1,030,178 | 0 | 54 | 4 | 0 | 0 |
| XNGUSD | 114 | 2,585,972 | 0 | 102 | 6 | 53 | 0 |
| XRPUSD | 128 | 3,089,073 | 0 | 230 | 47 | 0 | 0 |
| XTIUSD | 114 | 3,126,880 | 0 | 17 | 2 | 2 | 0 |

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
- XNGUSD 2018-03: 11 suspect
  - 2018-03-06 00:37 spike: range 0.045 = 45x the month's median
  - 2018-03-06 00:46 spike: range 0.044 = 44x the month's median
  - 2018-03-06 01:12 jump: open 2.685 vs previous close 2.726 (41x)
  - 2018-03-06 07:17 jump: open 2.727 vs previous close 2.683 (44x)
  - 2018-03-14 23:34 spike: range 0.048 = 48x the month's median
- XNGUSD 2017-08: 10 suspect
  - 2017-08-08 01:20 wick spike: range 0.041 = 41x the month's median
  - 2017-08-08 01:21 jump: open 2.83 vs previous close 2.789 (41x)
  - 2017-08-08 01:23 wick spike: range 0.041 = 41x the month's median
  - 2017-08-08 01:24 jump: open 2.83 vs previous close 2.789 (41x)
  - 2017-08-08 01:25 spike: range 0.041 = 41x the month's median
- XNGUSD 2017-09: 10 suspect
  - 2017-09-14 00:39 spike: range 0.042 = 42x the month's median
  - 2017-09-14 00:49 spike: range 0.042 = 42x the month's median
  - 2017-09-18 00:08 spike: range 0.048 = 48x the month's median
  - 2017-09-18 00:35 spike: range 0.055 = 55x the month's median
  - 2017-09-18 02:07 spike: range 0.044 = 44x the month's median
- XNGUSD 2018-04: 7 suspect
  - 2018-04-02 01:20 spike: range 0.042 = 42x the month's median
  - 2018-04-02 23:15 jump: open 2.693 vs previous close 2.644 (49x)
  - 2018-04-02 23:50 spike: range 0.047 = 47x the month's median
  - 2018-04-03 00:00 spike: range 0.051 = 51x the month's median
  - 2018-04-04 05:34 spike: range 0.045 = 45x the month's median
- ETHUSD 2023-08: 6 suspect
  - 2023-08-17 21:41 spike: range 53.92 = 87x the month's median
  - 2023-08-17 21:42 spike: range 50.23 = 81x the month's median
  - 2023-08-17 21:43 spike: range 64.2 = 104x the month's median
  - 2023-08-17 21:44 spike: range 69.27 = 112x the month's median
  - 2023-08-17 21:45 jump: open 1537.41 vs previous close 1511.83 (41x)
- GBPJPY 2022-03: 6 suspect
  - 2022-03-31 21:01 wick spike: range 1.225 = 42x the month's median
  - 2022-03-31 21:02 wick spike: range 1.282 = 44x the month's median
  - 2022-03-31 21:03 wick spike: range 1.272 = 44x the month's median
  - 2022-03-31 21:04 spike: range 1.258 = 43x the month's median
  - 2022-03-31 21:05 wick spike: range 1.272 = 44x the month's median
- SOLUSD 2023-08: 6 suspect
  - 2023-08-01 00:05 spike: range 0.7362 = 49x the month's median
  - 2023-08-01 00:59 wick spike: range 0.679 = 45x the month's median
  - 2023-08-01 01:01 spike: range 0.648 = 43x the month's median
  - 2023-08-01 01:14 spike: range 0.615 = 41x the month's median
  - 2023-08-01 01:15 spike: range 0.625 = 42x the month's median
- USDCHF 2015-01: 6 suspect
  - 2015-01-04 22:09 wick spike: range 0.02176 = 109x the month's median
  - 2015-01-15 09:30 spike: range 0.04034 = 202x the month's median
  - 2015-01-15 09:31 spike: range 0.01037 = 52x the month's median
  - 2015-01-15 09:32 jump: open 0.98463 vs previous close 0.97387 (54x)
  - 2015-01-15 09:55 spike: range 0.03901 = 195x the month's median
- USDCHF 2015-12: 6 suspect
  - 2015-12-03 12:45 wick spike: range 0.00941 = 72x the month's median
  - 2015-12-03 13:33 spike: range 0.00685 = 53x the month's median
  - 2015-12-04 13:30 spike: range 0.00662 = 51x the month's median
  - 2015-12-25 03:17 jump: open 0.97464 vs previous close 0.98575 (85x)
  - 2015-12-25 03:18 jump: open 0.98575 vs previous close 0.97464 (85x)
- XNGUSD 2018-02: 6 suspect
  - 2018-02-02 07:31 wick spike: range 0.042 = 42x the month's median
  - 2018-02-15 00:15 spike: range 0.042 = 42x the month's median
  - 2018-02-15 01:15 spike: range 0.044 = 44x the month's median
  - 2018-02-15 03:22 jump: open 2.634 vs previous close 2.593 (41x)
  - 2018-02-23 21:11 jump: open 2.671 vs previous close 2.63 (41x)
- XNGUSD 2018-05: 6 suspect
  - 2018-05-01 00:15 jump: open 2.778 vs previous close 2.736 (42x)
  - 2018-05-01 01:06 spike: range 0.043 = 43x the month's median
  - 2018-05-01 04:02 spike: range 0.045 = 45x the month's median
  - 2018-05-03 04:00 spike: range 0.043 = 43x the month's median
  - 2018-05-03 04:29 spike: range 0.044 = 44x the month's median
- GBPUSD 2016-10: 4 suspect
  - 2016-10-06 23:07 spike: range 0.05421 = 246x the month's median
  - 2016-10-06 23:08 wick spike: range 0.01686 = 77x the month's median
  - 2016-10-06 23:09 spike: range 0.02719 = 124x the month's median
  - 2016-10-06 23:10 wick spike: range 0.02102 = 96x the month's median
  - 2016-10-06 23:11 wick spike: range 0.01924 = 87x the month's median
- JP225 2025-04: 4 suspect
  - 2025-04-06 22:01 wick spike: range 903.1 = 45x the month's median
  - 2025-04-06 22:02 spike: range 998.96 = 50x the month's median
  - 2025-04-06 22:04 wick spike: range 883.96 = 44x the month's median
  - 2025-04-06 22:05 wick spike: range 875.46 = 44x the month's median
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
- XNGUSD 2017-07: 4 suspect
  - 2017-07-27 01:03 spike: range 0.095 = 48x the month's median
  - 2017-07-27 01:33 spike: range 0.096 = 48x the month's median
  - 2017-07-27 01:39 wick spike: range 0.097 = 49x the month's median
  - 2017-07-27 01:40 spike: range 0.097 = 49x the month's median
  - 2017-07-27 01:50 spike: range 0.094 = 47x the month's median
- XRPUSD 2024-06: 4 suspect
  - 2024-06-07 21:00 spike: range 0.0148 = 49x the month's median
  - 2024-06-07 21:01 wick spike: range 0.0171 = 57x the month's median
  - 2024-06-07 21:02 spike: range 0.0214 = 71x the month's median
  - 2024-06-07 21:04 spike: range 0.0347 = 116x the month's median
  - 2024-06-07 21:05 wick spike: range 0.0155 = 52x the month's median

## The Friday close and the weekend flatten (tools audit A-07)

`flatten.before_weekend` without `flatten.at` closes on the last bar that closes by the symbol's cutoff: 16:45 New York, or 15 minutes before its measured close in `WEEK_CLOSE_NY` (src/tradelab/symbols.py). Each symbol's last M1 close on its last 52 Fridays (New York time; a holiday's early close counts) and the share of them on which a track of that timeframe never fires and holds over the weekend.

| symbol | Fridays | close: median | earliest | latest | cutoff | misses M1 | misses M5 | misses M15 | misses M30 | misses H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| AUDUSD | 52 | 16:57 | 07:09 | 16:57 | 16:45 | 4% | 2% | 2% | 2% | 2% |
| BTCUSD | 52 | 24:00 | 07:09 | 24:00 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| ETHUSD | 52 | 24:00 | 07:09 | 24:00 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| EURJPY | 52 | 16:57 | 07:09 | 16:57 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| EURUSD | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| GBPJPY | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| GBPUSD | 52 | 16:57 | 07:09 | 16:57 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| GER40 | 52 | 15:59 | 07:09 | 17:00 | 16:45 | 92% | 92% | 92% | 92% | 2% |
| JP225 | 52 | 16:59 | 07:09 | 17:00 | 16:45 | 40% | 40% | 40% | 40% | 10% |
| NAS100 | 52 | 16:59 | 07:09 | 17:00 | 16:45 | 10% | 10% | 10% | 10% | 10% |
| NZDUSD | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| SOLUSD | 52 | 24:00 | 07:09 | 24:00 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| UK100 | 52 | 16:00 | 07:09 | 17:00 | 16:45 | 92% | 92% | 92% | 60% | 2% |
| US30 | 25 | 16:58 | 13:15 | 16:58 | 16:45 | 28% | 28% | 28% | 24% | 4% |
| US500 | 52 | 16:55 | 07:09 | 16:55 | 16:45 | 10% | 10% | 10% | 10% | 10% |
| USDCAD | 52 | 16:57 | 07:09 | 16:57 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| USDCHF | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| USDJPY | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| XAGUSD | 52 | 16:57 | 07:09 | 16:57 | 16:45 | 8% | 8% | 8% | 8% | 8% |
| XAUUSD | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 8% | 8% | 8% | 8% | 8% |
| XMRUSD | 52 | 24:00 | 07:09 | 24:00 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| XNGUSD | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 8% | 8% | 8% | 8% | 8% |
| XRPUSD | 52 | 24:00 | 07:09 | 24:00 | 16:45 | 2% | 2% | 2% | 2% | 2% |
| XTIUSD | 52 | 16:57 | 07:09 | 16:58 | 16:45 | 8% | 8% | 8% | 8% | 8% |

**Held over the weekend on most Fridays:** GER40 (M1, M5, M15, M30); UK100 (M1, M5, M15, M30). A strategy there needs `flatten.at` before the close, or the symbol's measured close in `WEEK_CLOSE_NY` (A-07, T-200).

The lines for `WEEK_CLOSE_NY` in src/tradelab/symbols.py (then a backfill of every family using `before_weekend` on them):

```python
"GER40": 15 * 60 + 59,   # 15:59 New York: median of 52 Fridays, results/DATA.md
"UK100": 16 * 60,   # 16:00 New York: median of 52 Fridays, results/DATA.md
```
