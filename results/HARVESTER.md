# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** idle

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-xagusd-xauusd-h1-strategy-scripts` | result in research/inbox/free/tv-xagusd-xauusd-h1-strategy-scripts.md (2026-10-10) · 27 searches of about 10 |
| `tv-us500-ger40-daily-swing-scripts` | result in research/inbox/free/tv-us500-ger40-daily-swing-scripts.md (2026-10-10) · 21 searches of about 10 |
| `fx-majors-h4-d1-published-rules` | result in research/inbox/free/fx-majors-h4-d1-published-rules.md (2026-10-10) · 23 searches of about 12 |
| `bitcoin-ethereum-h1-h4-published-rules` | result in research/inbox/free/bitcoin-ethereum-h1-h4-published-rules.md (2026-10-10) · 5 searches of about 10 |
| `oil-xtiusd-published-rules` | result in research/inbox/free/oil-xtiusd-published-rules.md (2026-10-10) · 3 searches of about 10 |
| `explore-20261010-2132` | result in research/inbox/free/explore-20261010-2132.md (2026-10-10) · 16 searches of about 15 |
| `explore-20261010-2149` | result in research/inbox/free/explore-20261010-2149.md (2026-10-10) · 20 searches of about 15 |
| `explore-20261010-2159` | result in research/inbox/free/explore-20261010-2159.md (2026-10-10) · 13 searches of about 15 |
| `explore-20261010-2215` | result in research/inbox/free/explore-20261010-2215.md (2026-10-10) · 12 searches of about 15 |
| `explore-20261010-2236` | result in research/inbox/free/explore-20261010-2236.md (2026-10-10) · 8 searches of about 15 |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-11 | `eighty_twenty_bar` | explore-20261010-2236#2 | archived: 3Y -0.13R/tr ±0.06 on 352: loses now, the interval is below 0 |
| 2026-10-10 | `one_way_open` |  | archived: rejected; 11,863 events; excess +0.01 R; as a trade -0.17R after costs on 11,662 |
| 2026-10-10 | `gold_midday_vwap_fade` | explore-20261010-2215#2 | invalid: dry run: a state, not a one-bar event: 90% of its 2419 true XAUUSD M5 bars in th |
| 2026-10-10 | `magic_hour_reversion` |  | archived: rejected; 27,457 events; excess +0.01 R; as a trade -0.31R after costs on 45,349 |
| 2026-10-10 | `hour_range_break_fade` |  | archived: rejected; 20,761 events; excess -0.01 R; as a trade -0.13R after costs on 22,973 |
| 2026-10-10 | `midday_mean_reversion` |  | archived: rejected; 25,714 events; excess +0.01 R; as a trade -0.17R after costs on 25,685 |
| 2026-10-10 | `macd_sma200_cross` | explore-20261010-2149#3 | archived: 3Y +0.001R/tr on 463 (not above +0.02: no edge now), 10Y -28.4R (-0.02R/tr) on 1 |
| 2026-10-10 | `pitter_pattern` | explore-20261010-2149#2 | archived: 3Y -0.10R/tr ±0.01 on 19736: loses now, the interval is below 0 |
| 2026-10-10 | `three_amigos` | explore-20261010-2149#1 | archived: 3Y -0.06R/tr ±0.03 on 3181: loses now, the interval is below 0 |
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
