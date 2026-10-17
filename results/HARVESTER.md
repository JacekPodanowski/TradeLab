# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261017-0203` since 2026-10-17T02:04:37Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-nas100-us500-h1-h4-published-rules-b` | failed (2 tries): give it a new id to run it again |
| `ctrader-cbots-gold-fx-h1-h4-scan-b` | failed (2 tries): give it a new id to run it again |
| `quantconnect-d1-trend-and-carry-rules-after-costs-b` | failed (2 tries): give it a new id to run it again |
| `crypto-btc-eth-h4-d1-published-trend-rules-b` | failed (2 tries): give it a new id to run it again |
| `why-intraday-index-edges-vanish-after-costs-b` | failed (2 tries): give it a new id to run it again |
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `explore-20261016-2314` | result in research/inbox/free/explore-20261016-2314.md (2026-10-17) · 0 searches of about 15 |
| `explore-20261017-0111` | result in research/inbox/free/explore-20261017-0111.md (2026-10-17) · 30 searches of about 15 |
| `explore-20261017-0128` | result in research/inbox/free/explore-20261017-0128.md (2026-10-17) · 46 searches of about 15 |
| `explore-20261017-0139` | result in research/inbox/free/explore-20261017-0139.md (2026-10-17) · 43 searches of about 15 |
| `explore-20261017-0203` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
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
| 2026-10-16 | `btc_altcoin_leadlag_m5` | explore-20261016-0126#2 | archived: 3Y -0.32R/tr ±0.03 on 1125: loses now, the interval is below 0 |
| 2026-10-16 | `pairs_ratio_zscore_index` |  | archived: rejected; 1,049 events; excess -0.04 R; as a trade -0.14R after costs on 1,374 |
| 2026-10-16 | `thestrat_momo_stack` |  | archived: rejected (its inverse too); 95,740 events; excess -0.01 R |
| 2026-10-16 | `thestrat_312_continuation` |  | archived: rejected; 13,278 events; excess -0.02 R; as a trade -0.22R after costs on 13,449 |
| 2026-10-16 | `thestrat_ftfc` | explore-20261016-0111#1 | archived: 3Y -0.11R/tr ±0.01 on 61058: loses now, the interval is below 0 |
| 2026-10-16 | `td_sequential_setup9_reversal` |  | archived: rejected; 51,827 events; excess +0.02 R; as a trade -0.20R after costs on 53,556 |
