# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Executor to review.

**Agent:** running `explore-20261025-0214` since 2026-11-04T09:17:18Z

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
| 2026-11-04 | `xauusd_h4_donchian_ema200` | explore-20261025-0047#2 | archived: 10Y: only 5 of 11 years positive (under 60%) |
| 2026-11-04 | `xauusd_stoch_bb_daily_breakout` | explore-20261025-0047#1 | archived: 5Y -0.073R/tr on 66 (not above +0.02: no edge now), 10Y -10.8R (-0.09R/tr) on 12 |
| 2026-11-04 | `ema9_21_rsi_session_scalp` | explore-20261024-2328#4 | archived: 3Y -0.11R/tr ±0.04 on 1276: loses now, the interval is below 0 |
| 2026-11-04 | `opening_closing_time_v2_gold` | explore-20261024-2328#3 | archived: 6-month check failed: -23.7R on 131 trades |
| 2026-11-04 | `night_channel_quadrant_mr` | explore-20261024-2328#2 | invalid: dry run: never fires: true on 0 of 1285 XAUUSD M15 bars in the last year (a cond |
| 2026-11-04 | `opentime_gold_nightly_short` | explore-20261024-2328#1 | archived: 3Y -0.011R/tr on 763 (not above +0.02: no edge now), 10Y -32.6R (-0.01R/tr) on 2 |
| 2026-11-04 | `btc_h1_macd_d1_trend` | explore-20261024-2246#1 | archived: 3Y +0.012R/tr on 450 (not above +0.02: no edge now), 10Y -40.3R (-0.04R/tr) on 1 |
| 2026-11-04 | `fibo_correction` | explore-20261024-2205#1 | archived: 3Y +0.005R/tr on 1284 (not above +0.02: no edge now), 10Y -253.1R (-0.07R/tr) on |
| 2026-11-04 | `vwap_band_reversion_adx` | explore-20261024-2125#3 | archived: 3Y -0.11R/tr ±0.06 on 1290: loses now, the interval is below 0 |
| 2026-11-04 | `pullback_reversion_ma` | explore-20261024-2125#2 | archived: 3Y -0.001R/tr on 1160 (not above +0.02: no edge now), 10Y -93.2R (-0.03R/tr) on  |
| 2026-11-04 | `pattern_rotation_vol_filter` | explore-20261024-2125#1 | archived: 3Y -0.041R/tr on 1600 (not above +0.02: no edge now), 10Y -239.0R (-0.05R/tr) on |
| 2026-11-04 | `option_expiry_week_long` | explore-20261024-2044#1 | archived: 6-month check failed: -12.2R on 12 trades |
| 2026-11-04 | `range_expansion_reversal` |  | archived: rejected; 32,450 events; excess +0.01 R; as a trade -0.24R after costs on 48,604 |
| 2026-11-04 | `jpn225_quiet_drift_long` | explore-20261024-2003#1 | archived: 3Y -0.013R/tr on 55 (not above +0.02: no edge now), 10Y -21.6R (-0.09R/tr) on 23 |
| 2026-11-04 | `gold_h1_bb_newhigh_breakout` | explore-20261024-1921#1 | archived: 10Y: only 5 of 11 years positive (under 60%) |
| 2026-11-04 | `gold_morning_short_sma` | explore-20261024-1840#3 | archived: 6-month check failed: -10.1R on 78 trades |
| 2026-11-04 | `kama_cross_trend` | explore-20261024-1840#2 | archived: 3Y -0.04R/tr ±0.02 on 2978: loses now, the interval is below 0 |
| 2026-11-04 | `chop_filtered_trend` | explore-20261024-1840#1 | invalid: dry run: never enters: the trigger is true on 92 of 1566 BTCUSD H4 bars in the l |
| 2026-11-04 | `nr7_range_contraction_breakout` | explore-20261024-1759#2 | archived: 3Y -0.015R/tr on 2394 (not above +0.02: no edge now), 10Y -421.6R (-0.05R/tr) on |
| 2026-11-04 | `large_candle_body_continuation` | explore-20261024-1759#1 | archived: 3Y -0.52R/tr ±0.01 on 81928: loses now, the interval is below 0 |
