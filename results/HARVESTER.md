# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Executor to review.

**Agent:** running `explore-20261013-1506` since 2026-10-21T02:08:04Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `book-diversifiers-fx-rates-commodity-trend-after-costs` | failed (2 tries): `tradelab research harvester rerun` runs it again |
| `strong-year-trend-gate-time-series-momentum-evidence` | failed (2 tries): `tradelab research harvester rerun` runs it again |
| `repo-strategy-search-overfitting-controls` | failed (2 tries): `tradelab research harvester rerun` runs it again |
| `why-intraday-index-edges-vanish-after-costs-b` | result in research/inbox/free/why-intraday-index-edges-vanish-after-costs-b.md (2026-10-21) · 12 searches of about 10 |
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `crypto-cross-sectional-momentum-holding-period-after-costs` | result in research/inbox/free/crypto-cross-sectional-momentum-holding-period-after-costs.md (2026-10-21) · 5 searches of about 10 |
| `explore-20261018-2131` | queued |
| `explore-20261018-2232` | queued |
| `explore-20261018-2333` | queued |
| `explore-20261019-0034` | queued |
| `explore-20261019-0136` | queued (retry 1) |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Executor reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-21 | `second_candle_trend_us` | explore-20261013-1306#1 | archived: 3Y -0.039R/tr on 1393 (not above +0.02: no edge now), 10Y -497.0R (-0.11R/tr) on |
| 2026-10-21 | `strategies/crypto_xsec_momentum_2w2w/v1.tsf.yaml` | crypto-cross-sectional-momentum-holding-period-after-costs#2 | testing |
| 2026-10-21 | `strategies/crypto_xsec_momentum_top_30d_7d/v1.tsf.yaml` | crypto-cross-sectional-momentum-holding-period-after-costs#1 | testing |
| 2026-10-21 | `xauusd_m1_momentum` | explore-20261012-1954#1 | archived: 3Y -1.32R/tr ±0.00 on 77305: loses now, the interval is below 0 |
| 2026-10-21 | `open_range_break_continuation` | why-intraday-index-edges-vanish-after-costs#3 | invalid: dry run: a state, not a one-bar event: 98% of its 45965 true NAS100 M1 bars in t |
| 2026-10-21 | `nas100_torb_t1` | why-intraday-index-edges-vanish-after-costs#3 | archived: 3Y -0.082R/tr on 2922 (not above +0.02: no edge now), 10Y -2025.1R (-0.21R/tr) o |
| 2026-10-20 | `strategies/crypto_donchian_sma_trail_h4/v1.tsf.yaml` | crypto-btc-eth-h4-d1-published-trend-rules#2 | testing |
| 2026-10-20 | `strategies/crypto_multi_lookback_trend/v1.tsf.yaml` | crypto-btc-eth-h4-d1-published-trend-rules#1 | testing |
| 2026-10-20 | `strategies/gold_btc_dual_mom/v1.tsf.yaml` | quantconnect-d1-trend-and-carry-rules-after-costs-b#1 | testing |
| 2026-10-20 | `strategies/gold_treasury_regime_momentum/v1.tsf.yaml` | quantconnect-d1-trend-and-carry-rules-after-costs#1 | testing |
| 2026-10-20 | `bullion_horizon_confluence` | ctrader-cbots-gold-fx-h1-h4-scan-b#1 | archived: 3Y -0.053R/tr on 779 (not above +0.02: no edge now), 10Y -184.4R (-0.07R/tr) on  |
| 2026-10-20 | `eurusd_h1_safe_bot` | ctrader-cbots-gold-fx-h1-h4-scan#1 | archived: 3Y -0.067R/tr on 1011 (not above +0.02: no edge now), 10Y -336.8R (-0.09R/tr) on |
| 2026-10-20 | `nasdaq100_peak_hours` | tv-nas100-us500-h1-h4-published-rules-b#2 | archived: 3Y +0.019R/tr on 2783 (not above +0.02: no edge now), 10Y -257.1R (-0.03R/tr) on |
| 2026-10-20 | `strategies/ict_nas_prebos_retest/v1.tsf.yaml` | tv-nas100-us500-h1-h4-published-rules-b#1 | testing |
| 2026-10-20 | `chande_kroll_trend` | tv-nas100-us500-h1-h4-published-rules#2 | archived: 3Y -0.017R/tr on 743 (not above +0.02: no edge now), 10Y -52.9R (-0.02R/tr) on 2 |
| 2026-10-20 | `elder_ray_bull_bear` | tv-nas100-us500-h1-h4-published-rules#1 | archived: 3Y -0.03R/tr ±0.01 on 4758: loses now, the interval is below 0 |
| 2026-10-18 | `xagusd_h1_ema_cross_wide` | slow-fx-carry-trend-gold-swing-rules#2 | archived: 3Y -0.26R/tr ±0.14 on 152: loses now, the interval is below 0 |
| 2026-10-17 | `silver_r12_last_half_hour_momentum` |  | archived: rejected; 2,450 events; excess +0.00 R; as a trade -0.47R after costs on 2,434 |
| 2026-10-17 | `gold_r5_last_half_hour_momentum` |  | archived: rejected; 2,497 events; excess +0.02 R; as a trade -0.09R after costs on 2,496 |
| 2026-10-17 | `macd_v_70_77` | explore-20261017-0226#2 | archived: 10Y -0.036R/tr on 135 (not above +0.02: no edge now), 10Y -4.9R (-0.04R/tr) on 1 |
