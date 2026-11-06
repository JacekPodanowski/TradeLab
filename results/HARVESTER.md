# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Executor to review.

**Agent:** running `explore-20261025-0214` since 2026-11-06T16:44:22Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `turnaround-tuesday-index-evidence` | result in research/inbox/free/turnaround-tuesday-index-evidence.md (2026-11-05) · 15 searches of about 10 |
| ↳ 2026-11-04T22:59 | provider_error on `opencode/crouton-alpha-free`, 0 min, exit 1, 0 searches:  / > build · crouton-alpha-free /  / Error: This model is not available in your country |
| ↳ 2026-11-04T22:59 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-11-04T23:24 | provider_error on `opencode/crouton-alpha-free`, 0 min, exit 1, 0 searches:  / > build · crouton-alpha-free /  / Error: This model is not available in your country |
| ↳ 2026-11-04T23:25 | stalled on `opencode/big-pickle`, 15 min, exit None, 0 searches:  / > build · big-pickle /  |
| ↳ 2026-11-04T23:40 | stalled on `opencode/beam-free`, 15 min, exit None, 0 searches:  / > build · beam-free /  |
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
| 2026-11-06 | `us_index_930_midpoint_reversion` |  | archived: rejected; 8,175 events; excess +0.01 R; as a trade -0.17R after costs on 14,908 |
| 2026-11-06 | `us_index_930_retest_continuation` |  | archived: rejected; 3,728 events; excess +0.02 R; as a trade -0.15R after costs on 3,973 |
| 2026-11-06 | `xauusd_asia_europe_session_long` | explore-20261026-0201#2 | archived: 3Y +0.017R/tr on 1544 (not above +0.02: no edge now), 10Y -483.6R (-0.09R/tr) on |
| 2026-11-06 | `xauusd_asia_up_europe_long` | explore-20261026-0201#1 | archived: 3Y -0.018R/tr on 854 (not above +0.02: no edge now), 10Y -359.7R (-0.13R/tr) on  |
| 2026-11-06 | `strategies/h_opex_week_long/v1.tsf.yaml` | explore-20261026-0035#1 | testing |
| 2026-11-06 | `nas100_vix_band_reversion` |  | archived: rejected (its inverse too); 1,281 events; excess -0.09 R |
| 2026-11-06 | `nas100_overnight_drift` | explore-20261025-2306#2 | duplicate: knowledge/failed.md names it: - **K-indices-001 · Trend profits come overnight,  |
| 2026-11-06 | `h_usdjpy_london_open_momentum_2` | explore-20261025-2306#1 | archived: 10Y: only 5 of 11 years positive (under 60%) |
| 2026-11-06 | `h_bhatti_vwap_regime_xauusd_m15` | explore-20261025-2225#1 | archived: 3Y -0.07R/tr ±0.06 on 2630: loses now, the interval is below 0 |
| 2026-11-06 | `williams_vix_fix_reversal` |  | archived: rejected (its inverse too); 36,913 events; excess -0.02 R |
| 2026-11-06 | `strategies/overnight_nasdaq_3down/v1.tsf.yaml` | explore-20261025-2104#2 | testing |
| 2026-11-06 | `crypto_weekend_negative_monday_decline` |  | archived: rejected; 916 events; excess +0.01 R; as a trade -0.10R after costs on 916 |
| 2026-11-06 | `overnight_gap_reversal` | explore-20261025-2022#1 | archived: 6-month check failed: -50.4R on 255 trades |
| 2026-11-06 | `kairos_bb_mr_short_m5` | explore-20261025-1941#1 | archived: 3Y -0.11R/tr ±0.03 on 805: loses now, the interval is below 0 |
| 2026-11-06 | `kairos_bb_mr_long_m5` | explore-20261025-1941#1 | archived: 3Y -0.11R/tr ±0.02 on 1118: loses now, the interval is below 0 |
| 2026-11-06 | `nas100_floor_pivot_bounce` | explore-20261024-1353#1 | archived: 6-month check failed: -83.2R on 406 trades |
| 2026-11-06 | `european_open_index_long` | explore-20261025-1819#1 | archived: 3Y -0.14R/tr ±0.03 on 678: loses now, the interval is below 0 |
| 2026-11-05 | `vortex_emergence_chop` | explore-20261025-1658#2 | archived: 3Y -0.037R/tr on 610 (not above +0.02: no edge now), 10Y -186.6R (-0.10R/tr) on  |
| 2026-11-05 | `h_td_sequential_reversal` | explore-20261025-1658#1 | archived: 3Y -0.12R/tr ±0.02 on 4247: loses now, the interval is below 0 |
| 2026-11-05 | `fx_fix_pre_ecb_short` | explore-20261025-1617#2 | archived: 6-month check failed: -83.3R on 262 trades |
