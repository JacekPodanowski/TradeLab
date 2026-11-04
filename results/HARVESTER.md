# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Executor to review.

**Agent:** running `explore-20261024-1921` since 2026-11-04T03:44:28Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `turnaround-tuesday-index-evidence` | failed (3 tries): runs again 2026-11-04 22:16 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-11-03T20:51 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-03T21:06 | provider_error on `opencode/crouton-alpha-free`, 0 min, exit 1, 0 searches:  / > build · crouton-alpha-free /  / Error: This model is not available in your country |
| ↳ 2026-11-03T21:46 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-03T22:01 | provider_error on `opencode/crouton-alpha-free`, 0 min, exit 1, 0 searches:  / > build · crouton-alpha-free /  / Error: This model is not available in your country |
| ↳ 2026-11-03T22:01 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| `usdjpy-h1-breakout-trend-evidence` | result in research/inbox/free/usdjpy-h1-breakout-trend-evidence.md (2026-11-04) · 10 searches of about 10 |
| ↳ 2026-11-03T23:27 | provider_error on `opencode/crouton-alpha-free`, 0 min, exit 1, 0 searches:  / > build · crouton-alpha-free /  / Error: This model is not available in your country |
| ↳ 2026-11-03T23:27 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-11-03T23:42 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| `gold-day-of-week-drift-evidence` | result in research/inbox/free/gold-day-of-week-drift-evidence.md (2026-11-03) · 19 searches of about 10 |
| ↳ 2026-11-02T22:59 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-02T23:14 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-02T23:29 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| `index-200dma-regime-gate-h4-evidence` | result in research/inbox/free/index-200dma-regime-gate-h4-evidence.md (2026-11-03) · 7 searches of about 10 |
| ↳ 2026-11-03T01:47 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| `explore-20261028-0728` | queued |
| `explore-20261028-0808` | queued |
| `explore-20261028-0849` | queued |
| `explore-20261028-0943` | queued |
| `explore-20261028-1025` | result in research/inbox/free/explore-20261028-1025.md (2026-10-28) · 8 searches of about 15 |
| ↳ 2026-10-28T10:25 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-10-28T10:40 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Executor reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-11-04 | `nr7_range_contraction_breakout` | explore-20261024-1759#2 | archived: 3Y -0.015R/tr on 2394 (not above +0.02: no edge now), 10Y -421.6R (-0.05R/tr) on |
| 2026-11-04 | `large_candle_body_continuation` | explore-20261024-1759#1 | archived: 3Y -0.52R/tr ±0.01 on 81928: loses now, the interval is below 0 |
| 2026-11-04 | `intraday_overextension_fade` | explore-20261024-1718#1 | archived: 5Y -0.16R/tr ±0.14 on 175: loses now, the interval is below 0 |
| 2026-11-04 | `strategies/first_hour_range_continuation/v1.tsf.yaml` | explore-20261024-1637#4 | testing |
| 2026-11-04 | `overnight_gap_first30_fade` | explore-20261024-1637#3 | archived: 6-month check failed: -58.5R on 262 trades |
| 2026-11-04 | `nextday_intraday_asymmetry` | explore-20261024-1637#2 | archived: 6-month check failed: -13.6R on 262 trades |
| 2026-11-04 | `eod_reversal_last_half_hour` | explore-20261024-1637#1 | archived: 3Y -0.05R/tr ±0.04 on 1489: loses now, the interval is below 0 |
| 2026-11-04 | `nas100_vxn_band_reversion` | explore-20261017-1937#2 | archived: 5Y -0.101R/tr on 96 (not above +0.02: no edge now), 10Y -19.9R (-0.09R/tr) on 22 |
| 2026-11-04 | `h_usdjpy_london_open_momentum` | explore-20261017-1937#1 | archived: 3Y +0.011R/tr on 2334 (not above +0.02: no edge now), 10Y -126.8R (-0.02R/tr) on |
| 2026-11-04 | `btc_large_move_reversal` | explore-20261024-1515#2 | archived: 3Y -0.06R/tr ±0.02 on 2148: loses now, the interval is below 0 |
| 2026-11-04 | `oil_first30_last30` | explore-20261024-1515#1 | archived: 3Y -0.15R/tr ±0.06 on 772: loses now, the interval is below 0 |
| 2026-11-04 | `session_close_location_continuation` |  | archived: rejected; 9,898 events; excess +0.00 R; as a trade -0.36R after costs on 9,850 |
| 2026-11-04 | `structure_break_continuation` | explore-20261024-1556#1 | archived: 3Y -0.07R/tr ±0.03 on 1961: loses now, the interval is below 0 |
| 2026-11-04 | `tdi_cross_momentum` |  | archived: rejected; 4,510 events; excess +0.01 R; as a trade -0.06R after costs on 6,546 |
| 2026-11-04 | `strategies/usdjpy_h1_donchian_engine/v1.tsf.yaml` | usdjpy-h1-breakout-trend-evidence#1 | testing |
| 2026-11-03 | `volatility_spike_reversal` |  | archived: rejected; 1,094 events; excess -0.04 R; as a trade -0.11R after costs on 1,542 |
| 2026-11-03 | `gold_zone_rejection` | explore-20261024-1312#1 | archived: 3Y -0.040R/tr on 1997 (not above +0.02: no edge now), 10Y -842.7R (-0.12R/tr) on |
| 2026-11-03 | `eth_ema_pullback_reclaim` | explore-20261024-1231#2 | archived: 3Y -0.15R/tr ±0.04 on 2797: loses now, the interval is below 0 |
| 2026-11-03 | `gold_propfirm_session_mr` | explore-20261024-1231#1 | archived: 3Y -0.050R/tr on 210 (not above +0.02: no edge now), 10Y -118.7R (-0.17R/tr) on  |
| 2026-11-03 | `td_sequential_exhaustion_reversal` |  | archived: rejected; 4,726 events; excess -0.02 R; as a trade -0.14R after costs on 4,863 |
