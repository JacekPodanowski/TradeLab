# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261012-1511` since 2026-10-12T15:11:57Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `ger40-dax-intraday-long-trend-variants` | result in research/inbox/free/ger40-dax-intraday-long-trend-variants.md (2026-10-12) · 11 searches of about 10 |
| `xagusd-silver-h4-d1-trend-rules` | result in research/inbox/free/xagusd-silver-h4-d1-trend-rules.md (2026-10-12) · 8 searches of about 10 |
| `gold-d1-turtle-and-channel-exits-numbers` | result in research/inbox/free/gold-d1-turtle-and-channel-exits-numbers.md (2026-10-12) · 9 searches of about 10 |
| `sol-eth-h4-d1-rules-with-fees` | result in research/inbox/free/sol-eth-h4-d1-rules-with-fees.md (2026-10-12) · 0 searches of about 10 |
| `index-overnight-and-trend-hold-rules` | result in research/inbox/free/index-overnight-and-trend-hold-rules.md (2026-10-12) · 21 searches of about 10 |
| `explore-20261012-1403` | result in research/inbox/free/explore-20261012-1403.md (2026-10-12) · 13 searches of about 15 |
| `explore-20261012-1423` | result in research/inbox/free/explore-20261012-1423.md (2026-10-12) · 17 searches of about 15 |
| `explore-20261012-1441` | result in research/inbox/free/explore-20261012-1441.md (2026-10-12) · 24 searches of about 15 |
| `explore-20261012-1458` | result in research/inbox/free/explore-20261012-1458.md (2026-10-12) · 26 searches of about 15 |
| `explore-20261012-1511` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-12 | `overnight_extreme_fade` | explore-20261012-1458#1 | archived: 3Y -0.09R/tr ±0.06 on 1129: loses now, the interval is below 0 |
| 2026-10-12 | `dax_oversold_intraday` | explore-20261012-1441#1 | invalid: dry run: never fires: true on 0 of 5736 GER40 H1 bars in the last year (a condit |
| 2026-10-12 | `atr_daily_range_reversion` | explore-20261012-1423#2 | archived: 3Y -0.09R/tr ±0.02 on 5952: loses now, the interval is below 0 |
| 2026-10-12 | `ibs_reversion` | explore-20261012-1423#1 | archived: 3Y -0.04R/tr ±0.00 on 5897: loses now, the interval is below 0 |
| 2026-10-12 | `ib_midpoint_reversal` |  | archived: rejected; 1,016 events; excess -0.03 R; as a trade -0.12R after costs on 1,241 |
| 2026-10-12 | `gold_ny_open_drift` |  | archived: rejected; 2,580 events; excess +0.02 R; as a trade -0.27R after costs on 2,579 |
| 2026-10-12 | `lw_vol_breakout` |  | archived: superseded by lw_vol_breakout_wide (the same claim on more data: rejected); 1,67 |
| 2026-10-12 | `pre_holiday_friday_up` |  | archived: superseded by pre_holiday_friday_up_wide (the same claim on more data: rejected) |
| 2026-10-12 | `payday_midmonth_up` |  | archived: rejected; 336 events; excess -0.05 R; as a trade -0.22R after costs on 336 |
| 2026-10-12 | `stc_cycle_reversal` | explore-20261012-1233#3 | archived: 3Y -0.007R/tr on 2643 (not above +0.02: no edge now), 10Y -470.0R (-0.06R/tr) on |
| 2026-10-12 | `dual_thrust` | explore-20261012-1233#2 | archived: 3Y -0.05R/tr ±0.03 on 6618: loses now, the interval is below 0 |
| 2026-10-12 | `strategies/keltner_breakout/v1.tsf.yaml` | explore-20261012-1233#1 | testing |
| 2026-10-12 | `strategies/xtiusd_below_ma20_reversion/v1.tsf.yaml` | explore-20261012-1215#3 | testing |
| 2026-10-12 | `strategies/h_turnaround_tuesday/v1.tsf.yaml` | explore-20261012-1215#1 | testing |
| 2026-10-12 | `strategies/apex_180d_breakout/v1.tsf.yaml` | sol-eth-h4-d1-rules-with-fees#1 | testing |
| 2026-10-12 | `strategies/xauusd_quiet_donchian/v1.tsf.yaml` | gold-d1-turtle-and-channel-exits-numbers#1 | testing |
| 2026-10-12 | `strategies/ichimoku_silver_h1/v1.tsf.yaml` | xagusd-silver-h4-d1-trend-rules#1 | testing |
| 2026-10-12 | `strategies/ger40_ma_stack_rsi_engulf_long/v1.tsf.yaml` | ger40-dax-intraday-long-trend-variants#4 | testing |
| 2026-10-12 | `ger40_daily_sma_adx_long` | ger40-dax-intraday-long-trend-variants#3 | archived: 5Y -0.082R/tr on 145 (not above +0.02: no edge now), 10Y -45.6R (-0.15R/tr) on 3 |
| 2026-10-12 | `strategies/ger40_late_lunch_long/v1.tsf.yaml` | ger40-dax-intraday-long-trend-variants#2 | testing |
