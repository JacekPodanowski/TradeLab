# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261012-1215` since 2026-10-12T12:16:21Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `ger40-dax-intraday-long-trend-variants` | result in research/inbox/free/ger40-dax-intraday-long-trend-variants.md (2026-10-12) · 11 searches of about 10 |
| `xagusd-silver-h4-d1-trend-rules` | result in research/inbox/free/xagusd-silver-h4-d1-trend-rules.md (2026-10-12) · 8 searches of about 10 |
| `gold-d1-turtle-and-channel-exits-numbers` | result in research/inbox/free/gold-d1-turtle-and-channel-exits-numbers.md (2026-10-12) · 9 searches of about 10 |
| `sol-eth-h4-d1-rules-with-fees` | result in research/inbox/free/sol-eth-h4-d1-rules-with-fees.md (2026-10-12) · 0 searches of about 10 |
| `index-overnight-and-trend-hold-rules` | result in research/inbox/free/index-overnight-and-trend-hold-rules.md (2026-10-12) · 21 searches of about 10 |
| `explore-20261012-0224` | result in research/inbox/free/explore-20261012-0224.md (2026-10-12) · 18 searches of about 15 |
| `explore-20261012-0242` | result in research/inbox/free/explore-20261012-0242.md (2026-10-12) · 13 searches of about 15 |
| `explore-20261012-0304` | result in research/inbox/free/explore-20261012-0304.md (2026-10-12) · 6 searches of about 15 |
| `explore-20261012-0326` | result in research/inbox/free/explore-20261012-0326.md (2026-10-12) · 14 searches of about 15 |
| `explore-20261012-1215` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-12 | `strategies/apex_180d_breakout/v1.tsf.yaml` | sol-eth-h4-d1-rules-with-fees#1 | testing |
| 2026-10-12 | `strategies/xauusd_quiet_donchian/v1.tsf.yaml` | gold-d1-turtle-and-channel-exits-numbers#1 | testing |
| 2026-10-12 | `strategies/ichimoku_silver_h1/v1.tsf.yaml` | xagusd-silver-h4-d1-trend-rules#1 | testing |
| 2026-10-12 | `strategies/ger40_ma_stack_rsi_engulf_long/v1.tsf.yaml` | ger40-dax-intraday-long-trend-variants#4 | testing |
| 2026-10-12 | `ger40_daily_sma_adx_long` | ger40-dax-intraday-long-trend-variants#3 | archived: 5Y -0.082R/tr on 145 (not above +0.02: no edge now), 10Y -45.6R (-0.15R/tr) on 3 |
| 2026-10-12 | `strategies/ger40_late_lunch_long/v1.tsf.yaml` | ger40-dax-intraday-long-trend-variants#2 | testing |
| 2026-10-12 | `strategies/ger40_four_ema_long/v1.tsf.yaml` | ger40-dax-intraday-long-trend-variants#1 | testing |
| 2026-10-12 | `gold_cross_session_momentum` |  | archived: rejected; 1,332 events; excess +0.05 R; as a trade -0.01R after costs on 1,332 |
| 2026-10-12 | `nas100_same_window_periodicity` |  | archived: rejected; 2,168 events; excess +0.01 R; as a trade -0.20R after costs on 3,423 |
| 2026-10-12 | `asian_session_fakeout` | explore-20261012-0304 | archived: 3Y -0.14R/tr ±0.03 on 3158: loses now, the interval is below 0 |
| 2026-10-12 | `opening_gap_size_reversion` |  | archived: rejected; 3,221 events; excess +0.01 R; as a trade -0.02R after costs on 3,221 |
| 2026-10-12 | `strategies/gold_day_session_trend/v1.tsf.yaml` | explore-20261012-0242#2 | testing |
| 2026-10-12 | `strategies/index_trend_hold/v1.tsf.yaml` | explore-20261012-0242#1 | testing |
| 2026-10-12 | `morning_evening_star` |  | archived: rejected; 5,431 events; excess +0.00 R; as a trade -0.12R after costs on 5,672 |
| 2026-10-12 | `three_soldiers_crows` |  | archived: rejected; 1,538 events; excess +0.03 R; as a trade -0.07R after costs on 1,583 |
| 2026-10-12 | `strategies/xtiusd_monday_short/v1.tsf.yaml` | explore-20261012-0204#3 | testing |
| 2026-10-12 | `strategies/xauusd_friday_long/v1.tsf.yaml` | explore-20261012-0204#2 | testing |
| 2026-10-12 | `btc_cme_close_reversal` | explore-20261012-0204#1 | archived: 3Y -0.28R/tr ±0.06 on 777: loses now, the interval is below 0 |
| 2026-10-12 | `xauusd_rsi_momentum` |  | archived: superseded by xauusd_rsi_momentum_wide (the same claim on more data: rejected);  |
| 2026-10-12 | `xauusd_pivot_london_pullback` |  | archived: rejected; 950 events; excess +0.01 R; as a trade -0.16R after costs on 1,569 |
