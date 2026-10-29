# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Executor to review.

**Agent:** running `explore-20261016-0943` since 2026-10-29T20:42:30Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `turnaround-tuesday-index-evidence` | failed (2 tries): runs again 2026-10-30 11:41 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-10-29T11:10 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-10-29T11:25 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-10-29T11:41 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-10-29T11:56 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-10-29T12:11 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| `usdjpy-h1-breakout-trend-evidence` | failed (2 tries): runs again 2026-10-30 13:11 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-10-29T12:41 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-10-29T12:56 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-10-29T13:11 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-10-29T13:26 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-10-29T13:41 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| `gold-day-of-week-drift-evidence` | failed (2 tries): runs again 2026-10-30 14:41 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-10-29T14:11 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-10-29T14:26 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-10-29T14:41 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-10-29T14:56 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-10-29T15:11 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| `index-200dma-regime-gate-h4-evidence` | failed (2 tries): runs again 2026-10-30 16:11 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-10-29T15:41 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-10-29T15:56 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-10-29T16:11 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-10-29T16:26 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-10-29T16:41 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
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
| 2026-10-28 | `strategies/trend_filter_200dma_h4/v1.tsf.yaml` | buy-and-forget-simple-holding-results#3 | testing |
| 2026-10-28 | `month_end_post_fix_reversal` |  | archived: rejected; 662 events; excess +0.02 R; as a trade -0.20R after costs on 662 |
| 2026-10-28 | `bollinger_state_breakout_4h` | crypto-daily-bollinger-breakout-regime-evidence-2#4 | archived: 3Y -0.017R/tr on 593 (not above +0.02: no edge now), 10Y -63.8R (-0.04R/tr) on 1 |
| 2026-10-28 | `formations/bb_squeeze_breakout_6m_low.yaml` | crypto-daily-bollinger-breakout-regime-evidence-2#3 | testing |
| 2026-10-28 | `strategies/tokyo_fix_gotobi_fade/v1.tsf.yaml` | tokyo-fix-usdjpy-daily-flow-evidence-beyond-gotobi#1 | testing |
| 2026-10-28 | `commodity_trend_breakout` |  | archived: rejected; 422 events; excess +0.02 R; as a trade -0.31R after costs on 1,480 |
| 2026-10-28 | `eurjpy_donchian_breakout` |  | archived: superseded by eurjpy_donchian_breakout_wide (the same claim on more data: reject |
| 2026-10-28 | `btc_donchian_trend` |  | archived: rejected; 748 events; excess +0.04 R; as a trade -0.08R after costs on 2,176 |
| 2026-10-28 | `us_index_overnight_reversal` |  | archived: rejected; 5,337 events; excess -0.01 R; as a trade -0.34R after costs on 9,894 |
| 2026-10-28 | `liquidity_grab_fvg_mss` |  | archived: rejected; 32,126 events; excess -0.01 R; as a trade -0.20R after costs on 41,250 |
| 2026-10-28 | `atr_breakout_scalper` | explore-20261028-0021#1 | archived: 3Y -0.30R/tr ±0.10 on 809: loses now, the interval is below 0 |
| 2026-10-28 | `gold_overnight_to_ny_momentum` | explore-20261027-2344#3 | archived: 3Y -0.347R/tr on 122 (not above +0.02: no edge now), 10Y -339.2R (-0.91R/tr) on  |
| 2026-10-28 | `gold_safe_haven_after_us_equity_shock` | explore-20261027-2344#2 | invalid: dry run: never fires: true on 0 of 249 XAUUSD H1 bars in the last year (a condit |
| 2026-10-28 | `strategies/gold_offcalendar_shock_absorption/v1.tsf.yaml` | explore-20261027-2344#1 | testing |
| 2026-10-26 | `xrp_d1_bb_breakout_wide` | crypto-eth-sol-xrp-h4-d1-published-rules#1 | archived: 10Y: 2024 is 48% of the total (at 40% or more the profit rests on one year) |
| 2026-10-26 | `xrp_d1_adx_directional_wide` | crypto-eth-sol-xrp-h4-d1-published-rules#2 | archived: 10Y: 2024 is 57% of the total (at 40% or more the profit rests on one year) |
| 2026-10-26 | `us500_lunch_effect` | explore-20261026-0015#1 | archived: 3Y -0.04R/tr ±0.02 on 1544: loses now, the interval is below 0 |
| 2026-10-26 | `session_reopen` | explore-20261025-2347#1 | archived: 3Y +0.015R/tr on 617 (not above +0.02: no edge now), 10Y -12.3R (-0.01R/tr) on 2 |
| 2026-10-25 | `h_vol_squeeze_breakout` |  | archived: rejected; 17,324 events; excess -0.01 R; as a trade -0.17R after costs on 17,528 |
| 2026-10-25 | `vol_squeeze_breakout` | explore-20261025-0009 | archived: 3Y -0.12R/tr ±0.03 on 3851: loses now, the interval is below 0 |
