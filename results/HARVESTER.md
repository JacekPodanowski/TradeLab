# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261017-0325` since 2026-10-17T03:26:56Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-nas100-us500-h1-h4-published-rules-b` | failed (2 tries): give it a new id to run it again |
| `ctrader-cbots-gold-fx-h1-h4-scan-b` | failed (2 tries): give it a new id to run it again |
| `quantconnect-d1-trend-and-carry-rules-after-costs-b` | failed (2 tries): give it a new id to run it again |
| `crypto-btc-eth-h4-d1-published-trend-rules-b` | failed (2 tries): give it a new id to run it again |
| `why-intraday-index-edges-vanish-after-costs-b` | failed (2 tries): give it a new id to run it again |
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `explore-20261017-0139` | result in research/inbox/free/explore-20261017-0139.md (2026-10-17) · 43 searches of about 15 |
| `explore-20261017-0203` | result in research/inbox/free/explore-20261017-0203.md (2026-10-17) · 20 searches of about 15 |
| `explore-20261017-0226` | result in research/inbox/free/explore-20261017-0226.md (2026-10-17) · 11 searches of about 15 |
| `explore-20261017-0315` | result in research/inbox/free/explore-20261017-0315.md (2026-10-17) · 46 searches of about 15 |
| `explore-20261017-0325` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-17 | `silver_r12_last_half_hour_momentum` |  | archived: rejected; 2,450 events; excess +0.00 R; as a trade -0.47R after costs on 2,434 |
| 2026-10-17 | `gold_r5_last_half_hour_momentum` |  | archived: rejected; 2,497 events; excess +0.02 R; as a trade -0.09R after costs on 2,496 |
| 2026-10-17 | `macd_v_70_77` | explore-20261017-0226#2 | archived: 10Y -0.036R/tr on 135 (not above +0.02: no edge now), 10Y -4.9R (-0.04R/tr) on 1 |
| 2026-10-17 | `macd_v_regime_extreme` |  | archived: rejected; 7,627 events; excess +0.02 R; as a trade -0.17R after costs on 8,110 |
| 2026-10-17 | `ichimoku_kumo_break` |  | archived: rejected; 9,805 events; excess +0.02 R; as a trade -0.11R after costs on 15,099 |
| 2026-10-17 | `strategies/h_ichimoku_tk_cloud/v1.tsf.yaml` | explore-20261017-0203#1 | testing |
| 2026-10-17 | `xtiusd_pre_eia_drift` | explore-20261017-0128#4 | archived: 3Y -0.12R/tr ±0.07 on 154: loses now, the interval is below 0 |
| 2026-10-17 | `xtiusd_intraday_momentum` | explore-20261017-0128#3 | archived: 3Y -0.09R/tr ±0.07 on 773: loses now, the interval is below 0 |
| 2026-10-17 | `xngusd_intraday_dual_tod` | explore-20261017-0128#2 | archived: 3Y -0.17R/tr ±0.02 on 688: loses now, the interval is below 0 |
| 2026-10-17 | `eia_ng_storage_short` | explore-20261017-0128#1 | archived: 3Y -0.26R/tr ±0.09 on 154: loses now, the interval is below 0 |
| 2026-10-17 | `strategies/xtiusd_tue_thu_range_dip/v1.tsf.yaml` | explore-20261017-0111#1 | testing |
| 2026-10-17 | `gold_reversion_m1_costgate` | explore-20261016-2314#1 | archived: 3Y -0.14R/tr ±0.10 on 144: loses now, the interval is below 0 |
| 2026-10-16 | `session_extreme_depth_fade` |  | archived: rejected; 421 events; excess +0.00 R; as a trade -0.12R after costs on 459 |
| 2026-10-16 | `strategies/index_tiny_gap_fade/v1.tsf.yaml` | explore-20261016-0321#1 | testing |
| 2026-10-16 | `expiry_overnight_long` | explore-20261016-0234#2 | archived: 5Y -0.15R/tr ±0.12 on 118: loses now, the interval is below 0 |
| 2026-10-16 | `index_expiry_morning_reversion` |  | archived: superseded by index_expiry_morning_reversion_wide (the same claim on more data:  |
| 2026-10-16 | `fvg_midpoint_reaction` |  | archived: rejected; 102,382 events; excess +0.01 R; as a trade -0.34R after costs on 174,9 |
| 2026-10-16 | `strategies/ftse_rebalance_auction_short/v1.tsf.yaml` | explore-20261016-0211#1 | testing |
| 2026-10-16 | `xauusd_swing_level_hold` |  | archived: rejected; 49,203 events; excess -0.01 R; as a trade -0.59R after costs on 59,235 |
| 2026-10-16 | `strategies/xauusd_cme_reopen_drift/v1.tsf.yaml` | explore-20261016-0147#1 | testing |
