# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Executor to review.

**Agent:** running `explore-20261018-1400` since 2026-11-02T07:56:30Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `turnaround-tuesday-index-evidence` | failed (2 tries): runs again 2026-11-02 15:23 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-11-01T14:52 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-01T15:07 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-01T15:23 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-11-01T15:38 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-01T15:53 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| `usdjpy-h1-breakout-trend-evidence` | failed (3 tries): runs again 2026-11-02 19:18 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-11-01T17:08 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-01T17:23 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-11-01T18:33 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-01T18:48 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-11-01T19:03 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| `gold-day-of-week-drift-evidence` | failed (3 tries): runs again 2026-11-02 21:54 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-11-01T19:44 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-01T19:59 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-01T21:09 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
| ↳ 2026-11-01T21:24 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-01T21:39 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| `index-200dma-regime-gate-h4-evidence` | failed (3 tries): runs again 2026-11-03 00:19 UTC (a day after it failed), or `tradelab research harvester rerun` now |
| ↳ 2026-11-01T22:09 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-01T22:24 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-11-01T23:34 | stalled on `opencode/deepseek-v4.1-flash-free`, 15 min, exit None, 0 searches:  / > build · deepseek-v4.1-flash-free /  |
| ↳ 2026-11-01T23:49 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches: : / total 8 / drwxr-xr-x  2 root root 4096 Nov  1 05:21 . / drwxr-xr-x 11 root root 4096 Nov  1 23:49 .. / -rw-r--r--  1 root root    0 Oct 10 19:17 .gitkeep /  |
| ↳ 2026-11-02T00:04 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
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
| 2026-11-01 | `keltner_ema_scalper` | explore-20261019-0034#1 | archived: 3Y -0.29R/tr ±0.04 on 3588: loses now, the interval is below 0 |
| 2026-11-01 | `camarilla_h3_l3_fade` | explore-20261018-1258#2 | duplicate: knowledge/failed.md names it: - **K-liquidity-005 · Camarilla pivot levels: H3 / |
| 2026-11-01 | `xauusd_bhatti_vwap_ema_m15` | explore-20261018-1258#1 | archived: 3Y -0.08R/tr ±0.06 on 613: loses now, the interval is below 0 |
| 2026-11-01 | `vwap_zscore_mr_us_indices` | explore-20261018-2333#1 | archived: 3Y -0.05R/tr ±0.03 on 2741: loses now, the interval is below 0 |
| 2026-11-01 | `london_gold_asian_range_breakout` | explore-20261018-2232#1 | archived: 3Y -0.033R/tr on 543 (not above +0.02: no edge now), 10Y -105.6R (-0.06R/tr) on  |
| 2026-11-01 | `overnight_intraday_reversal` | explore-20261018-2131#1 | archived: 10Y: 2024 is 128% of the total and the other years earn -0.011R/tr (the profit r |
| 2026-11-01 | `silver_lead_gold_h1` | explore-20261018-2030#1 | archived: 3Y -0.07R/tr ±0.03 on 1800: loses now, the interval is below 0 |
| 2026-11-01 | `intraday_overextension` | explore-20261018-1929#1 | archived: 5Y -0.22R/tr ±0.21 on 143: loses now, the interval is below 0 |
| 2026-11-01 | `nas100_midnight_open_retrace` | explore-20261018-1827#4 | archived: 3Y -0.13R/tr ±0.09 on 1545: loses now, the interval is below 0 |
| 2026-11-01 | `nas100_ib_breakout_narrow` | explore-20261018-1827#3 | invalid: dry run: never enters: the trigger is true on 182 of 4883 NAS100 M5 bars in the  |
| 2026-11-01 | `nas100_london_breakout_ny` | explore-20261018-1827#2 | archived: 3Y -0.10R/tr ±0.07 on 1549: loses now, the interval is below 0 |
| 2026-11-01 | `strategies/ftse_event_day_auction_short/v1.tsf.yaml` | explore-20261018-1827#1 | testing |
| 2026-11-01 | `failed_breakout_prev_day_high_reversal` |  | archived: rejected; 38,876 events; excess -0.00 R; as a trade -0.29R after costs on 79,927 |
| 2026-11-01 | `sma200_pullback_xauusd_m15` | explore-20261018-1726#1 | archived: 3Y -0.05R/tr ±0.02 on 2671: loses now, the interval is below 0 |
| 2026-11-01 | `ger40_ibs_rsi2_oversold_h1` | explore-20261018-1625#2 | invalid: dry run: never fires: true on 0 of 2268 GER40 H1 bars in the last year (a condit |
| 2026-11-01 | `jpn225_quiet_drift` | explore-20261018-1625#1 | archived: 3Y -0.026R/tr on 54 (not above +0.02: no edge now), 10Y -23.3R (-0.10R/tr) on 23 |
| 2026-11-01 | `kama_er_sma_trend` | explore-20261018-0956#2 | archived: 3Y -0.15R/tr ±0.13 on 240: loses now, the interval is below 0 |
| 2026-11-01 | `opex_week_mon_fri_long` | explore-20261018-1501#1 | archived: 6-month check failed: -13.4R on 18 trades |
| 2026-11-01 | `xauusd_monday_gap_fill` |  | archived: rejected; 750 events; excess +0.01 R; as a trade -0.08R after costs on 750 |
| 2026-11-01 | `btc_monday_hour_drift` | explore-20261016-1215#2 | archived: 3Y -0.052R/tr on 312 (not above +0.02: no edge now), 10Y -268.9R (-0.29R/tr) on  |
