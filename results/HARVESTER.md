# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261013-2110` since 2026-10-13T22:13:14Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `gold-session-and-calendar-rules-after-costs` | result in research/inbox/free/gold-session-and-calendar-rules-after-costs.md (2026-10-13) · 12 searches of about 10 |
| `index-calendar-effects-nas100-us500-ger40` | result in research/inbox/free/index-calendar-effects-nas100-us500-ger40.md (2026-10-13) · 13 searches of about 10 |
| `crypto-btc-eth-d1-trend-rules-with-fees` | result in research/inbox/free/crypto-btc-eth-d1-trend-rules-with-fees.md (2026-10-13) · 3 searches of about 10 |
| `fx-carry-and-volatility-regime-rules-d1` | result in research/inbox/free/fx-carry-and-volatility-regime-rules-d1.md (2026-10-13) · 6 searches of about 10 |
| `tradingview-xauusd-m15-h1-strategy-scan` | result in research/inbox/free/tradingview-xauusd-m15-h1-strategy-scan.md (2026-10-13) · 4 searches of about 10 |
| `method-price-path-clustering-before-moves` | queued |
| `method-evolutionary-search-step-rules` | queued |
| `levels-touch-count-and-age-effect` | queued |
| `fibonacci-retracement-reaction-vs-random` | queued |
| `low-turnover-index-trend-rules-after-costs` | queued |
| `explore-20261013-1306` | failed (2 tries): give it a new id to run it again |
| `explore-20261013-1506` | failed (2 tries): give it a new id to run it again |
| `explore-20261013-1708` | failed (2 tries): give it a new id to run it again |
| `explore-20261013-1909` | failed (2 tries): give it a new id to run it again |
| `explore-20261013-2110` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-13 | `xngusd_weekday_seasonality` | explore-20261013-1247#1 | archived: 3Y -0.41R/tr ±0.05 on 620: loses now, the interval is below 0 |
| 2026-10-13 | `wvf_capitulation` |  | archived: rejected; 2,791 events; excess -0.00 R; as a trade -0.16R after costs on 3,276 |
| 2026-10-13 | `d1_breakout_reading_fade` |  | archived: rejected; 1,549 events; excess -0.04 R; as a trade -0.10R after costs on 3,942 |
| 2026-10-13 | `rangerevert_london` | explore-20261013-1210#2 | archived: 3Y -0.097R/tr on 280 (not above +0.02: no edge now), 10Y -68.1R (-0.07R/tr) on 1 |
| 2026-10-13 | `strategies/tokyo_fix_gotobi/v1.tsf.yaml` | explore-20261013-1210#1 | testing |
| 2026-10-13 | `vol_regime_momentum_d1` | fx-carry-and-volatility-regime-rules-d1#1 | archived: 3Y +0.006R/tr on 1099 (not above +0.02: no edge now), 10Y -7.9R (-0.00R/tr) on 2 |
| 2026-10-13 | `strategies/crypto_ma_momentum_d1/v1.tsf.yaml` | crypto-btc-eth-d1-trend-rules-with-fees#2 | testing |
| 2026-10-13 | `strategies/concretum_donchian_trend/v1.tsf.yaml` | crypto-btc-eth-d1-trend-rules-with-fees#1 | testing |
| 2026-10-13 | `strategies/index_tom_quarter_end/v1.tsf.yaml` | index-calendar-effects-nas100-us500-ger40#2 | testing |
| 2026-10-13 | `third_friday_intraday_reversal` |  | archived: rejected; 234 events; excess +0.07 R; as a trade -0.14R after costs on 234 |
| 2026-10-13 | `strategies/gold_friday_reversal/v1.tsf.yaml` | gold-session-and-calendar-rules-after-costs#3 | testing |
| 2026-10-13 | `strategies/gold_turn_of_month/v1.tsf.yaml` | gold-session-and-calendar-rules-after-costs#2 | testing |
| 2026-10-13 | `strategies/gold_friday_calendar_long/v1.tsf.yaml` | gold-session-and-calendar-rules-after-costs#1 | testing |
| 2026-10-13 | `raschke_ema_pullback_bounce` |  | archived: rejected; 457 events; excess -0.02 R; as a trade -0.07R after costs on 616 |
| 2026-10-13 | `raschke_holy_grail` | explore-20261013-0503#2 | archived: 3Y -0.070R/tr on 124 (not above +0.02: no edge now), 10Y -3.8R (-0.01R/tr) on 37 |
| 2026-10-13 | `prior_day_extreme_continuation` |  | archived: rejected; 19,518 events; excess +0.01 R; as a trade -0.18R after costs on 32,627 |
| 2026-10-13 | `prior_bar_breach_commitment` |  | archived: rejected; 27,239 events; excess -0.00 R; as a trade -0.16R after costs on 37,085 |
| 2026-10-13 | `zscore_extreme_reversion` |  | archived: rejected (its inverse too); 107,210 events; excess -0.03 R |
| 2026-10-13 | `london_orb_xauusd` | explore-20261013-0347#2 | archived: 3Y -0.039R/tr on 196 (not above +0.02: no edge now), 10Y -14.9R (-0.06R/tr) on 2 |
| 2026-10-13 | `gold_zscore_reversion` | explore-20261013-0347#1 | archived: 3Y -0.004R/tr on 7743 (not above +0.02: no edge now), 10Y -99.4R (-0.00R/tr) on  |
