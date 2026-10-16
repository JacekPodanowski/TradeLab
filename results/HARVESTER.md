# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261016-0211` since 2026-10-16T02:12:25Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-nas100-us500-h1-h4-published-rules-b` | failed (2 tries): give it a new id to run it again |
| `ctrader-cbots-gold-fx-h1-h4-scan-b` | failed (2 tries): give it a new id to run it again |
| `quantconnect-d1-trend-and-carry-rules-after-costs-b` | failed (2 tries): give it a new id to run it again |
| `crypto-btc-eth-h4-d1-published-trend-rules-b` | failed (2 tries): give it a new id to run it again |
| `why-intraday-index-edges-vanish-after-costs-b` | failed (2 tries): give it a new id to run it again |
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `vix-free-daily-history-source` | result in research/inbox/free/vix-free-daily-history-source.md (2026-10-16) · 28 searches of about 6 |
| `vix-risk-off-filter-rules-after-costs` | result in research/inbox/free/vix-risk-off-filter-rules-after-costs.md (2026-10-16) · 20 searches of about 10 |
| `indicator-sources-formulas-and-licences` | result in research/inbox/free/indicator-sources-formulas-and-licences.md (2026-10-16) · 28 searches of about 15 |
| `indicator-libraries-open-source-catalogue` | result in research/inbox/free/indicator-libraries-open-source-catalogue.md (2026-10-16) · 3 searches of about 10 |
| `market-data-apis-for-indicators-and-vix` | result in research/inbox/free/market-data-apis-for-indicators-and-vix.md (2026-10-16) · 39 searches of about 15 |
| `explore-20261016-0047` | result in research/inbox/free/explore-20261016-0047.md (2026-10-16) · 36 searches of about 15 |
| `explore-20261016-0111` | result in research/inbox/free/explore-20261016-0111.md (2026-10-16) · 25 searches of about 15 |
| `explore-20261016-0126` | result in research/inbox/free/explore-20261016-0126.md (2026-10-16) · 34 searches of about 15 |
| `explore-20261016-0147` | result in research/inbox/free/explore-20261016-0147.md (2026-10-16) · 10 searches of about 15 |
| `explore-20261016-0211` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-16 | `xauusd_swing_level_hold` |  | archived: rejected; 49,203 events; excess -0.01 R; as a trade -0.59R after costs on 59,235 |
| 2026-10-16 | `strategies/xauusd_cme_reopen_drift/v1.tsf.yaml` | explore-20261016-0147#1 | testing |
| 2026-10-16 | `btc_altcoin_leadlag_m5` | explore-20261016-0126#2 | archived: 3Y -0.32R/tr ±0.03 on 1125: loses now, the interval is below 0 |
| 2026-10-16 | `pairs_ratio_zscore_index` |  | archived: rejected; 1,049 events; excess -0.04 R; as a trade -0.14R after costs on 1,374 |
| 2026-10-16 | `thestrat_momo_stack` |  | archived: rejected (its inverse too); 95,740 events; excess -0.01 R |
| 2026-10-16 | `thestrat_312_continuation` |  | archived: rejected; 13,278 events; excess -0.02 R; as a trade -0.22R after costs on 13,449 |
| 2026-10-16 | `thestrat_ftfc` | explore-20261016-0111#1 | archived: 3Y -0.11R/tr ±0.01 on 61058: loses now, the interval is below 0 |
| 2026-10-16 | `td_sequential_setup9_reversal` |  | archived: rejected; 51,827 events; excess +0.02 R; as a trade -0.20R after costs on 53,556 |
| 2026-10-16 | `formations/pgo_breakout.yaml` | indicator-libraries-open-source-catalogue#5 | testing |
| 2026-10-16 | `strategies/williams_r_trend_pullback/v1.tsf.yaml` | indicator-sources-formulas-and-licences#2 | testing |
| 2026-10-16 | `aroon_cross` | indicator-sources-formulas-and-licences#1 | archived: 3Y -0.017R/tr on 3485 (not above +0.02: no edge now), 10Y -560.7R (-0.05R/tr) on |
| 2026-10-15 | `flip_retest_close_break` |  | archived: rejected; 88,553 events; excess -0.00 R; as a trade -0.24R after costs on 148,68 |
| 2026-10-15 | `strategies/tsmom_sign_12m_monthly/v1.tsf.yaml` | slow-trend-monthly-rebalance-after-costs#2 | testing |
| 2026-10-15 | `ewmac_slow_250_20` | slow-trend-monthly-rebalance-after-costs#1 | archived: 10Y -0.049R/tr on 144 (not above +0.02: no edge now), 10Y -7.1R (-0.05R/tr) on 1 |
| 2026-10-15 | `strategies/usdjpy_spx_selloff_rebound/v1.tsf.yaml` | explore-20261015-0344#1 | testing |
| 2026-10-15 | `strategies/golden_cross_h1_gold/v1.tsf.yaml` | explore-20261015-0325#2 | testing |
| 2026-10-15 | `strategies/xauusd_h1_trend_follow_or/v1.tsf.yaml` | explore-20261015-0314#2 | testing |
| 2026-10-15 | `overnight_first_half_reversal` |  | archived: rejected; 5,337 events; excess -0.01 R; as a trade -0.34R after costs on 9,894 |
| 2026-10-15 | `strategies/index_event_day_ftse_uk100/v1.tsf.yaml` | explore-20261015-0230#1 | testing |
| 2026-10-15 | `gold_rsi_extreme_ema_reversion` |  | archived: rejected; 880 events; excess +0.02 R; as a trade -0.06R after costs on 956 |
