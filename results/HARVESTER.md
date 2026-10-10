# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261010-2149` since 2026-10-10T21:49:33Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-xagusd-xauusd-h1-strategy-scripts` | result in research/inbox/free/tv-xagusd-xauusd-h1-strategy-scripts.md (2026-10-10) · 27 searches of about 10 |
| `tv-us500-ger40-daily-swing-scripts` | result in research/inbox/free/tv-us500-ger40-daily-swing-scripts.md (2026-10-10) · 21 searches of about 10 |
| `fx-majors-h4-d1-published-rules` | result in research/inbox/free/fx-majors-h4-d1-published-rules.md (2026-10-10) · 23 searches of about 12 |
| `bitcoin-ethereum-h1-h4-published-rules` | result in research/inbox/free/bitcoin-ethereum-h1-h4-published-rules.md (2026-10-10) · 5 searches of about 10 |
| `oil-xtiusd-published-rules` | result in research/inbox/free/oil-xtiusd-published-rules.md (2026-10-10) · 3 searches of about 10 |
| `explore-20261010-2050` | result in research/inbox/free/explore-20261010-2050.md (2026-10-10) · 16 searches of about 15 |
| `explore-20261010-2109` | result in research/inbox/free/explore-20261010-2109.md (2026-10-10) · 23 searches of about 15 |
| `explore-20261010-2121` | result in research/inbox/free/explore-20261010-2121.md (2026-10-10) · 15 searches of about 15 |
| `explore-20261010-2132` | result in research/inbox/free/explore-20261010-2132.md (2026-10-10) · 16 searches of about 15 |
| `explore-20261010-2149` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-10 | `opening_gap_continuation` |  | archived: rejected; 2,709 events; excess -0.03 R; as a trade -0.17R after costs on 3,024 |
| 2026-10-10 | `strategies/btc_asian_sweep_reclaim/v1.tsf.yaml` | explore-20261010-2121#1 | testing |
| 2026-10-10 | `gold_ema_vwap_pullback` |  | archived: rejected; 5,367 events; excess +0.01 R; as a trade -0.17R after costs on 6,348 |
| 2026-10-10 | `williams_vix_fix_capitulation` | explore-20261010-2109#1 | duplicate: dropped before: the same claim as atr_spike_mean_reversion (fear spike then boun |
| 2026-10-10 | `xauusd_stoch_extreme_reversion` |  | archived: superseded by xauusd_stoch_extreme_reversion_wide (the same claim on more data:  |
| 2026-10-10 | `xagusd_london_momentum_atr` | explore-20261010-2050#1 | archived: 3Y -0.46R/tr ±0.07 on 739: loses now, the interval is below 0 |
| 2026-10-10 | `ger40_eurex_expiry_short` | explore-20261010-2029#3 | archived: 5Y -0.14R/tr ±0.09 on 116: loses now, the interval is below 0 |
| 2026-10-10 | `eurusd_hour_0200_drift` |  | archived: rejected; 2,591 events; excess +0.00 R; as a trade -0.06R after costs on 2,591 |
| 2026-10-10 | `xauusd_hour_0500_drift` |  | archived: rejected; 2,580 events; excess +0.00 R; as a trade -0.07R after costs on 2,580 |
| 2026-10-10 | `turnaround_tuesday` | explore-20261009-2234#1 | archived: 10Y -0.043R/tr on 174 (not above +0.02: no edge now), 10Y -7.4R (-0.04R/tr) on 1 |
| 2026-10-10 | `strategies/xtiusd_ma_cross_long/v1.tsf.yaml` | oil-xtiusd-published-rules#3 | testing |
| 2026-10-10 | `xtiusd_session_open_momentum` | oil-xtiusd-published-rules#2 | archived: 3Y -0.18R/tr ±0.03 on 2305: loses now, the interval is below 0 |
| 2026-10-10 | `strategies/xtiusd_seasonal_driving_long/v1.tsf.yaml` | oil-xtiusd-published-rules#1 | testing |
| 2026-10-10 | `strategies/crypto_donchian_trend/v1.tsf.yaml` | bitcoin-ethereum-h1-h4-published-rules#2 | testing |
| 2026-10-10 | `btc_ema_regime_long` | bitcoin-ethereum-h1-h4-published-rules#1 | archived: 10Y -0.073R/tr on 134 (not above +0.02: no edge now), 10Y -9.8R (-0.07R/tr) on 1 |
| 2026-10-10 | `index_lower_bb_confirmed_bounce` | tv-us500-ger40-daily-swing-scripts#3 | invalid: dry run: never fires: true on 0 of 1489 US500 H4 bars in the last year (a condit |
| 2026-10-10 | `ibs_daily_oversold_uptrend` |  | archived: rejected; 475 events; excess -0.06 R; as a trade -0.08R after costs on 616 |
| 2026-10-10 | `xagusd_three_low_macd_reversal` |  | archived: rejected; 4,170 events; excess +0.01 R; as a trade -0.40R after costs on 5,463 |
| 2026-10-10 | `xauusd_xagusd_ema_rsi` | tv-xagusd-xauusd-h1-strategy-scripts#3 | archived: 3Y +0.013R/tr on 360 (not above +0.02: no edge now), 10Y -160.8R (-0.14R/tr) on  |
| 2026-10-10 | `xauusd_propfirm_mr` | tv-xagusd-xauusd-h1-strategy-scripts#2 | archived: 10Y -0.130R/tr on 114 (not above +0.02: no edge now), 10Y -14.8R (-0.13R/tr) on  |
