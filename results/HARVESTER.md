# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** idle

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-nas100-us500-h1-h4-published-rules` | failed (2 tries): give it a new id to run it again |
| `ctrader-cbots-gold-fx-h1-h4-scan` | failed (2 tries): give it a new id to run it again |
| `quantconnect-d1-trend-and-carry-rules-after-costs` | failed (2 tries): give it a new id to run it again |
| `crypto-btc-eth-h4-d1-published-trend-rules` | failed (2 tries): give it a new id to run it again |
| `why-intraday-index-edges-vanish-after-costs` | failed (2 tries): give it a new id to run it again |
| `method-shuffled-paths-robustness-test` | result in research/inbox/free/method-shuffled-paths-robustness-test.md (2026-10-15) · 10 searches of about 10 |
| `method-many-rules-false-discovery-control` | result in research/inbox/free/method-many-rules-false-discovery-control.md (2026-10-15) · 8 searches of about 10 |
| `method-correlated-drift-bets-risk-budget` | result in research/inbox/free/method-correlated-drift-bets-risk-budget.md (2026-10-15) · 6 searches of about 10 |
| `slow-trend-monthly-rebalance-after-costs` | result in research/inbox/free/slow-trend-monthly-rebalance-after-costs.md (2026-10-15) · 11 searches of about 10 |
| `levels-close-confirmed-break-and-flip-evidence` | result in research/inbox/free/levels-close-confirmed-break-and-flip-evidence.md (2026-10-15) · 21 searches of about 10 |
| `explore-20261015-0230` | result in research/inbox/free/explore-20261015-0230.md (2026-10-15) · 14 searches of about 15 |
| `explore-20261015-0250` | result in research/inbox/free/explore-20261015-0250.md (2026-10-15) · 63 searches of about 15 |
| `explore-20261015-0314` | result in research/inbox/free/explore-20261015-0314.md (2026-10-15) · 38 searches of about 15 |
| `explore-20261015-0325` | result in research/inbox/free/explore-20261015-0325.md (2026-10-15) · 18 searches of about 15 |
| `explore-20261015-0344` | result in research/inbox/free/explore-20261015-0344.md (2026-10-15) · 21 searches of about 15 |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-15 | `formations/flip_retest_close_break.yaml` | levels-close-confirmed-break-and-flip-evidence#2 | testing |
| 2026-10-15 | `strategies/tsmom_sign_12m_monthly/v1.tsf.yaml` | slow-trend-monthly-rebalance-after-costs#2 | testing |
| 2026-10-15 | `ewmac_slow_250_20` | slow-trend-monthly-rebalance-after-costs#1 | archived: 10Y -0.049R/tr on 144 (not above +0.02: no edge now), 10Y -7.1R (-0.05R/tr) on 1 |
| 2026-10-15 | `strategies/usdjpy_spx_selloff_rebound/v1.tsf.yaml` | explore-20261015-0344#1 | testing |
| 2026-10-15 | `strategies/golden_cross_h1_gold/v1.tsf.yaml` | explore-20261015-0325#2 | testing |
| 2026-10-15 | `strategies/xauusd_h1_trend_follow_or/v1.tsf.yaml` | explore-20261015-0314#2 | testing |
| 2026-10-15 | `overnight_first_half_reversal` |  | archived: rejected; 5,337 events; excess -0.01 R; as a trade -0.34R after costs on 9,894 |
| 2026-10-15 | `strategies/index_event_day_ftse_uk100/v1.tsf.yaml` | explore-20261015-0230#1 | testing |
| 2026-10-15 | `gold_rsi_extreme_ema_reversion` |  | archived: rejected; 880 events; excess +0.02 R; as a trade -0.06R after costs on 956 |
| 2026-10-15 | `session_vwap_stretch_fade` |  | archived: rejected; 5,041 events; excess -0.01 R; as a trade -0.18R after costs on 9,310 |
| 2026-10-15 | `strategies/liquidity_sweep_mtf_xauusd/v1.tsf.yaml` | explore-20261015-0201#1 | testing |
| 2026-10-15 | `four_bar_run_breakout` |  | archived: rejected (its inverse too); 22,988 events; excess -0.04 R |
| 2026-10-15 | `usdjpy_london_open_momentum` | explore-20261015-0123#1 | archived: 3Y +0.018R/tr on 776 (not above +0.02: no edge now), 10Y -107.5R (-0.04R/tr) on  |
| 2026-10-15 | `strategies/vortex_approx_15m/v1.tsf.yaml` | explore-20261015-0106#1 | testing |
| 2026-10-15 | `rsi_divergence_reversal_h4` | explore-20261015-0047#2 | archived: 3Y +0.004R/tr on 647 (not above +0.02: no edge now), 10Y -208.2R (-0.12R/tr) on  |
| 2026-10-15 | `hidden_rsi_divergence_cont` | explore-20261015-0047#1 | archived: 3Y -0.032R/tr on 2239 (not above +0.02: no edge now), 10Y -466.3R (-0.06R/tr) on |
| 2026-10-15 | `crt_sweep_entry` | explore-20261015-0017#4 | archived: 3Y -0.16R/tr ±0.01 on 28913: loses now, the interval is below 0 |
| 2026-10-15 | `momentum12_exhaustion` |  | archived: rejected; 38,249 events; excess +0.01 R; as a trade -0.17R after costs on 42,586 |
| 2026-10-15 | `range20_failed_breakout` |  | archived: rejected; 101,106 events; excess -0.00 R; as a trade -0.18R after costs on 124,0 |
| 2026-10-15 | `crt_sweep_reversal` |  | archived: rejected; 131,071 events; excess +0.00 R; as a trade -0.17R after costs on 136,9 |
