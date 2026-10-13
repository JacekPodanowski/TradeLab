# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261013-0056` since 2026-10-13T00:56:48Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `ichimoku-and-cloud-rules-gold-indices-with-costs` | result in research/inbox/free/ichimoku-and-cloud-rules-gold-indices-with-costs.md (2026-10-13) · 15 searches of about 10 |
| `index-daily-dip-buy-rules-after-costs` | result in research/inbox/free/index-daily-dip-buy-rules-after-costs.md (2026-10-13) · 9 searches of about 10 |
| `gold-fx-d1-short-term-patterns-exact-rules` | result in research/inbox/free/gold-fx-d1-short-term-patterns-exact-rules.md (2026-10-13) · 2 searches of about 10 |
| `fx-majors-d1-h4-trend-rules-after-costs` | result in research/inbox/free/fx-majors-d1-h4-trend-rules-after-costs.md (2026-10-13) · 16 searches of about 10 |
| `oil-xtiusd-trend-and-inventory-day-rules` | result in research/inbox/free/oil-xtiusd-trend-and-inventory-day-rules.md (2026-10-13) · 17 searches of about 10 |
| `explore-20261012-1552` | failed (2 tries): give it a new id to run it again |
| `explore-20261012-1752` | failed (2 tries): give it a new id to run it again |
| `explore-20261012-1954` | failed (2 tries): give it a new id to run it again |
| `explore-20261012-2155` | failed (2 tries): give it a new id to run it again |
| `explore-20261013-0056` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-13 | `xtiusd_eia_third_halfhour_momentum` |  | archived: rejected; 536 events; excess +0.07 R; as a trade -0.16R after costs on 703 |
| 2026-10-13 | `formations/fx_d1_momentum_signflip.yaml` | fx-majors-d1-h4-trend-rules-after-costs#2 | testing |
| 2026-10-13 | `fx_tsmom_d1` | fx-majors-d1-h4-trend-rules-after-costs#1 | archived: 3Y -0.21R/tr ±0.18 on 116: loses now, the interval is below 0 |
| 2026-10-13 | `three_day_pullback` | gold-fx-d1-short-term-patterns-exact-rules#4 | archived: 3Y -0.040R/tr on 781 (not above +0.02: no edge now), 10Y -116.7R (-0.04R/tr) on  |
| 2026-10-13 | `outside_day` | gold-fx-d1-short-term-patterns-exact-rules#3 | archived: 3Y -0.05R/tr ±0.02 on 3899: loses now, the interval is below 0 |
| 2026-10-13 | `nr4_breakout` | gold-fx-d1-short-term-patterns-exact-rules#2 | archived: 3Y -0.03R/tr ±0.02 on 5634: loses now, the interval is below 0 |
| 2026-10-13 | `nr7_breakout` | gold-fx-d1-short-term-patterns-exact-rules#1 | duplicate: knowledge/failed.md names it: - **K-volatility-003 · Compression comes before ex |
| 2026-10-13 | `strategies/three_down_close_50sma/v1.tsf.yaml` | index-daily-dip-buy-rules-after-costs#2 | testing |
| 2026-10-13 | `strategies/rsi2_index_cfd_dip/v1.tsf.yaml` | index-daily-dip-buy-rules-after-costs#1 | testing |
| 2026-10-13 | `strategies/ichimoku_chikou_kijun_di/v1.tsf.yaml` | ichimoku-and-cloud-rules-gold-indices-with-costs#4 | testing |
| 2026-10-13 | `strategies/ichimoku_dax_kumo/v1.tsf.yaml` | ichimoku-and-cloud-rules-gold-indices-with-costs#3 | testing |
| 2026-10-13 | `strategies/ichimoku_gold_breakout/v1.tsf.yaml` | ichimoku-and-cloud-rules-gold-indices-with-costs#2 | testing |
| 2026-10-13 | `ichimoku_cloud_confluence` | ichimoku-and-cloud-rules-gold-indices-with-costs#1 | archived: 3Y -0.23R/tr ±0.15 on 1121: loses now, the interval is below 0 |
| 2026-10-12 | `xauusd_liquidity_sweep` | explore-20261012-1511#2 | archived: 3Y -0.51R/tr ±0.05 on 1555: loses now, the interval is below 0 |
| 2026-10-12 | `xauusd_ema_scalping` | explore-20261012-1511#1 | archived: 3Y -0.29R/tr ±0.14 on 1552: loses now, the interval is below 0 |
| 2026-10-12 | `overnight_extreme_fade` | explore-20261012-1458#1 | archived: 3Y -0.09R/tr ±0.06 on 1129: loses now, the interval is below 0 |
| 2026-10-12 | `dax_oversold_intraday` | explore-20261012-1441#1 | invalid: dry run: never fires: true on 0 of 5736 GER40 H1 bars in the last year (a condit |
| 2026-10-12 | `atr_daily_range_reversion` | explore-20261012-1423#2 | archived: 3Y -0.09R/tr ±0.02 on 5952: loses now, the interval is below 0 |
| 2026-10-12 | `ibs_reversion` | explore-20261012-1423#1 | archived: 3Y -0.04R/tr ±0.00 on 5897: loses now, the interval is below 0 |
| 2026-10-12 | `ib_midpoint_reversal` |  | archived: rejected; 1,016 events; excess -0.03 R; as a trade -0.12R after costs on 1,241 |
