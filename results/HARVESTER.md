# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261009-2234` since 2026-10-09T22:34:47Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `quantconnect-strategy-library-fx-gold-indices` | result in research/inbox/free/quantconnect-strategy-library-fx-gold-indices.md (2026-10-07) |
| `slow-fx-carry-trend-gold-swing-rules` | result in research/inbox/free/slow-fx-carry-trend-gold-swing-rules.md (2026-10-07) |
| `nasdaq-open-slippage-evidence` | result in research/inbox/free/nasdaq-open-slippage-evidence.md (2026-10-07) |
| `placebo-and-edge-or-luck-tests-in-practice` | result in research/inbox/free/placebo-and-edge-or-luck-tests-in-practice.md (2026-10-07) |
| `london-tokyo-open-breakout-fx` | result in research/inbox/free/london-tokyo-open-breakout-fx.md (2026-10-09) · 10 searches of about 10 |
| `fibonacci-swing-retracement-levels` | result in research/inbox/free/fibonacci-swing-retracement-levels.md (2026-10-09) · 5 searches of about 10 |
| `volatility-regime-gate-for-breakouts` | result in research/inbox/free/volatility-regime-gate-for-breakouts.md (2026-10-09) · 10 searches of about 10 |
| `tv-index-opening-range-scripts` | result in research/inbox/free/tv-index-opening-range-scripts.md (2026-10-09) · 25 searches of about 15 |
| `tv-xauusd-h4-trend-scripts` | result in research/inbox/free/tv-xauusd-h4-trend-scripts.md (2026-10-09) · 16 searches of about 15 |
| `explore-20261009-2020` | result in research/inbox/free/explore-20261009-2020.md (2026-10-09) · 24 searches of about 15 |
| `explore-20261009-2035` | result in research/inbox/free/explore-20261009-2035.md (2026-10-09) · 10 searches of about 15 |
| `explore-20261009-2103` | result in research/inbox/free/explore-20261009-2103.md (2026-10-09) · 13 searches of about 15 |
| `explore-20261009-2120` | result in research/inbox/free/explore-20261009-2120.md (2026-10-09) · 9 searches of about 15 |
| `explore-20261009-2234` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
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
| 2026-10-09 | `xauusd_friday_anomaly` |  | archived: rejected; 438 events; excess +0.02 R; as a trade -0.01R after costs on 511 |
| 2026-10-09 | `strategies/xauusd_h4_breakout_ema/v1.tsf.yaml` | tv-xauusd-h4-trend-scripts#1 | testing |
| 2026-10-09 | `orb_range_stop` | tv-index-opening-range-scripts#1 | archived: 3Y -0.027R/tr on 1657 (not above +0.02: no edge now), 10Y -173.0R (-0.03R/tr) on |
| 2026-10-09 | `vol_gated_donchian` | volatility-regime-gate-for-breakouts#1 | archived: 3Y -0.044R/tr on 1383 (not above +0.02: no edge now), 10Y -433.2R (-0.10R/tr) on |
| 2026-10-09 | `fib_deep_retracement_continuation` |  | archived: rejected; 4,353 events; excess +0.00 R; as a trade -0.06R after costs on 6,560 |
| 2026-10-09 | `tokyo_magic_candle_break_usdjpy` |  | archived: rejected; 3,326 events; excess -0.02 R; as a trade -0.97R after costs on 7,653 |
