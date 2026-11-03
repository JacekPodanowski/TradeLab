# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Executor to review.

**Agent:** running `explore-20261024-1434` since 2026-11-03T22:16:56Z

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
| `usdjpy-h1-breakout-trend-evidence` | failed (3 tries): runs again 2026-11-03 22:59 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-11-02T20:48 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-02T21:04 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-02T22:14 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-02T22:29 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-02T22:44 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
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
| 2026-11-03 | `volatility_spike_reversal` |  | archived: rejected; 1,094 events; excess -0.04 R; as a trade -0.11R after costs on 1,542 |
| 2026-11-03 | `gold_zone_rejection` | explore-20261024-1312#1 | archived: 3Y -0.040R/tr on 1997 (not above +0.02: no edge now), 10Y -842.7R (-0.12R/tr) on |
| 2026-11-03 | `eth_ema_pullback_reclaim` | explore-20261024-1231#2 | archived: 3Y -0.15R/tr ±0.04 on 2797: loses now, the interval is below 0 |
| 2026-11-03 | `gold_propfirm_session_mr` | explore-20261024-1231#1 | archived: 3Y -0.050R/tr on 210 (not above +0.02: no edge now), 10Y -118.7R (-0.17R/tr) on  |
| 2026-11-03 | `td_sequential_exhaustion_reversal` |  | archived: rejected; 4,726 events; excess -0.02 R; as a trade -0.14R after costs on 4,863 |
| 2026-11-03 | `macd_4h_rhythm` | explore-20261024-1150#3 | archived: 10Y: 2025 is 60% of the total and the other years earn +0.007R/tr (the profit re |
| 2026-11-03 | `rsi14_ema_pullback_reversion` | explore-20261024-1150#2 | invalid: dry run: never fires: true on 0 of 1554 EURUSD H4 bars in the last year (a condi |
| 2026-11-03 | `td_sequential_reversal` | explore-20261024-1150#1 | archived: 3Y -0.06R/tr ±0.04 on 1566: loses now, the interval is below 0 |
| 2026-11-03 | `aroon_levels_mr` | explore-20261024-1109#5 | archived: 3Y -0.08R/tr ±0.02 on 5093: loses now, the interval is below 0 |
| 2026-11-03 | `vortex_trend_h1` | explore-20261024-1109#4 | archived: 6-month check failed: -28.3R on 165 trades |
| 2026-11-03 | `aroon_trend_h1` | explore-20261024-1109#3 | archived: 6-month check failed: -11.5R on 43 trades |
| 2026-11-03 | `initial_balance_break_continuation` |  | archived: rejected; 5,433 events; excess +0.00 R; as a trade -0.17R after costs on 8,353 |
| 2026-11-03 | `magic_hours_premarket_reversion` |  | archived: rejected; 3,213 events; excess +0.00 R; as a trade -0.20R after costs on 4,262 |
| 2026-11-03 | `williams_r_zone_scalper` | explore-20261024-1028#4 | archived: 3Y -0.095R/tr on 93 (not above +0.02: no edge now), 10Y -230.8R (-0.53R/tr) on 4 |
| 2026-11-03 | `daily_gap_fade_us500` | explore-20261024-1028#3 | archived: 10Y: only 5 of 10 years positive (under 60%) |
| 2026-11-03 | `asia_range_sweep_reclaim` |  | archived: rejected; 4,394 events; excess -0.06 R; as a trade -0.31R after costs on 7,442 |
| 2026-11-03 | `mtf_confluence_trend` | explore-20261024-1028#1 | archived: 10Y: only 5 of 11 years positive (under 60%) |
| 2026-11-03 | `nas100_tiny_gap_fade` | explore-20261024-0947#2 | archived: 3Y -0.001R/tr on 249 (not above +0.02: no edge now), 10Y -8.6R (-0.01R/tr) on 81 |
| 2026-11-03 | `eight_am_hour_reversion` | explore-20261024-0947#1 | archived: 10Y: only 5 of 9 years positive (under 60%) |
| 2026-11-03 | `h_zscore_extreme_reversion` |  | archived: rejected; 51,277 events; excess -0.00 R; as a trade -0.20R after costs on 71,170 |
