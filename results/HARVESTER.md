# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `bitcoin-ethereum-h1-h4-published-rules` since 2026-10-10T19:49:56Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-xagusd-xauusd-h1-strategy-scripts` | result in research/inbox/free/tv-xagusd-xauusd-h1-strategy-scripts.md (2026-10-10) · 27 searches of about 10 |
| `tv-us500-ger40-daily-swing-scripts` | result in research/inbox/free/tv-us500-ger40-daily-swing-scripts.md (2026-10-10) · 21 searches of about 10 |
| `fx-majors-h4-d1-published-rules` | result in research/inbox/free/fx-majors-h4-d1-published-rules.md (2026-10-10) · 23 searches of about 12 |
| `bitcoin-ethereum-h1-h4-published-rules` | running |
| `oil-xtiusd-published-rules` | queued |
| `explore-20261009-2020` | result in research/inbox/free/explore-20261009-2020.md (2026-10-09) · 24 searches of about 15 |
| `explore-20261009-2035` | result in research/inbox/free/explore-20261009-2035.md (2026-10-09) · 10 searches of about 15 |
| `explore-20261009-2103` | result in research/inbox/free/explore-20261009-2103.md (2026-10-09) · 13 searches of about 15 |
| `explore-20261009-2120` | result in research/inbox/free/explore-20261009-2120.md (2026-10-09) · 9 searches of about 15 |
| `explore-20261009-2234` | queued |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-10 | `index_lower_bb_confirmed_bounce` | tv-us500-ger40-daily-swing-scripts#3 | invalid: dry run: never fires: true on 0 of 1489 US500 H4 bars in the last year (a condit |
| 2026-10-10 | `formations/ibs_daily_oversold_uptrend.yaml` | tv-us500-ger40-daily-swing-scripts#2 | testing |
| 2026-10-10 | `xagusd_three_low_macd_reversal` |  | archived: rejected; 4,170 events; excess +0.01 R; as a trade -0.40R after costs on 5,463 |
| 2026-10-10 | `xauusd_xagusd_ema_rsi` | tv-xagusd-xauusd-h1-strategy-scripts#3 | archived: 3Y +0.013R/tr on 360 (not above +0.02: no edge now), 10Y -160.8R (-0.14R/tr) on  |
| 2026-10-10 | `xauusd_propfirm_mr` | tv-xagusd-xauusd-h1-strategy-scripts#2 | archived: 10Y -0.130R/tr on 114 (not above +0.02: no edge now), 10Y -14.8R (-0.13R/tr) on  |
| 2026-10-10 | `strategies/golden_master/v1.tsf.yaml` | tv-xagusd-xauusd-h1-strategy-scripts#1 | testing |
| 2026-10-09 | `strategies/nas100_monday_ny_long/v1.tsf.yaml` | explore-20261009-2120#3 | testing |
| 2026-10-09 | `eurusd_london_morning_short` | explore-20261009-2120#2 | archived: 3Y -0.26R/tr ±0.14 on 1546: loses now, the interval is below 0 |
| 2026-10-09 | `gbpusd_friday_london_short` | explore-20261009-2120#1 | archived: 3Y -0.278R/tr on 309 (not above +0.02: no edge now), 10Y -203.6R (-0.20R/tr) on  |
| 2026-10-09 | `session_extreme_shallow_fade` |  | archived: rejected; 7,097 events; excess +0.02 R; as a trade -0.20R after costs on 8,852 |
| 2026-10-09 | `formations/quarter_hour_boundary_reversal.yaml` | explore-20261009-2035#2 | testing |
| 2026-10-09 | `turn_of_candle` |  | archived: rejected; 407,933 events; excess -0.04 R; as a trade -0.67R after costs on 355,0 |
| 2026-10-09 | `keltner_channel_breakout` |  | archived: rejected; 9,700 events; excess +0.04 R; as a trade -0.06R after costs on 15,991 |
| 2026-10-09 | `strategies/rsi_trend_pullback/v1.tsf.yaml` | explore-20261009-1928#1 | testing |
| 2026-10-09 | `overnight_gap_last_half_hour_continuation` |  | archived: rejected; 5,140 events; excess -0.04 R; as a trade -0.20R after costs on 5,136 |
| 2026-10-09 | `last_half_hour_overnight_reversal` |  | archived: rejected; 4,876 events; excess -0.01 R; as a trade -0.21R after costs on 4,878 |
| 2026-10-09 | `intraday_dip_recovery` |  | archived: rejected; 3,609 events; excess -0.00 R; as a trade -0.14R after costs on 6,243 |
| 2026-10-09 | `strategies/opex_week_long/v1.tsf.yaml` | explore-20261009-1754#2 | testing |
| 2026-10-09 | `session_open_fade` |  | archived: rejected; 7,271 events; excess -0.01 R; as a trade -0.13R after costs on 12,616 |
| 2026-10-09 | `xauusd_fvg_h1_trend` |  | archived: rejected; 2,788 events; excess +0.01 R; as a trade -0.17R after costs on 7,040 |
