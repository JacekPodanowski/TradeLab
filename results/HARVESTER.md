# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `convert-general-economic-laws` since 2026-10-09T15:57:51Z

**One-time converter:** 3 older report(s) waiting to become draft files (research/convert.py): general-economic-laws, quantconnect-strategy-library-fx-gold-indices, slow-fx-carry-trend-gold-swing-rules

| topic | state |
|---|---|
| `pepperstone-vs-ic-markets` | result in research/inbox/free/pepperstone-vs-ic-markets.md (2026-10-07) |
| `broker-costs-comparison` | result in research/inbox/free/broker-costs-comparison.md (2026-10-07) |
| `best-broker-for-automated-trading` | result in research/inbox/free/best-broker-for-automated-trading.md (2026-10-07) |
| `trend-detection-market-structure` | result in research/inbox/free/trend-detection-market-structure.md (2026-10-06) |
| `quantconnect-strategy-library-fx-gold-indices` | result in research/inbox/free/quantconnect-strategy-library-fx-gold-indices.md (2026-10-07) |
| `slow-fx-carry-trend-gold-swing-rules` | result in research/inbox/free/slow-fx-carry-trend-gold-swing-rules.md (2026-10-07) |
| `nasdaq-open-slippage-evidence` | result in research/inbox/free/nasdaq-open-slippage-evidence.md (2026-10-07) |
| `placebo-and-edge-or-luck-tests-in-practice` | result in research/inbox/free/placebo-and-edge-or-luck-tests-in-practice.md (2026-10-07) |
| `explore-20261007-1813` | result in research/inbox/free/explore-20261007-1813.md (2026-10-07) |
| `explore-20261007-1826` | result in research/inbox/free/explore-20261007-1826.md (2026-10-07) |
| `explore-20261007-1857` | result in research/inbox/free/explore-20261007-1857.md (2026-10-07) |
| `explore-20261007-1924` | result in research/inbox/free/explore-20261007-1924.md (2026-10-07) |
| `explore-20261007-1942` | queued |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-09 | `formations/bb_stretch_fade.yaml` | explore-20261007-1924#3 | testing |
| 2026-10-09 | `strategies/elder_impulse/v1.tsf.yaml` | explore-20261007-1924#2 | testing |
| 2026-10-09 | `strategies/ichimoku_tk_cloud/v1.tsf.yaml` | explore-20261007-1924#1 | testing |
| 2026-10-09 | `strategies/w52wh_long/v1.tsf.yaml` | explore-20261007-1857#5 | testing |
| 2026-10-09 | `strategies/ema200_adx_gold_cross/v1.tsf.yaml` | explore-20261007-1857#3 | testing |
| 2026-10-09 | `strategies/atcandle_breakout_trail/v1.tsf.yaml` | explore-20261007-1857#2 | testing |
| 2026-10-09 | `td_sequential_perfect_setup` | explore-20261007-1857#1 | invalid: dry run: a state, not a one-bar event: 68% of its 1209 true NAS100 M15 bars in t |
| 2026-10-09 | `xauusd_ema_pullback_scalp` | explore-20261007-1826#2 | invalid: dry run: never fires: true on 0 of 19079 XAUUSD M5 bars in the last year (a cond |
| 2026-10-09 | `formations/xauusd_m1_sweep_reclaim.yaml` | explore-20261007-1826#1 | testing |
| 2026-10-09 | `formations/td9_setup_reversal.yaml` | explore-20261007-1924#4 | testing |
| 2026-10-09 | `td_setup9_exhaustion` | explore-20261007-1744#1 | invalid: dry run: a state, not a one-bar event: 70% of its 260 true XAUUSD H1 bars in the |
| 2026-10-09 | `h_btc_expiry_reversal` |  | archived: rejected; 2,556 events; excess +0.01 R; as a trade -0.55R after costs on 2,524 |
| 2026-10-09 | `btc_expiry_reversal` |  | archived: rejected; 1,122 events; excess +0.06 R; as a trade -0.46R after costs on 1,122 |
| 2026-10-09 | `strategies/ichimoku_kijun_cross/v1.tsf.yaml` | explore-20261007-1707#1 | testing |
| 2026-10-09 | `xagusd_three_high_fade` | explore-20261007-1639#3 | archived: 3Y -0.31R/tr ±0.02 on 2519: loses now, the interval is below 0 |
| 2026-10-09 | `liquidity_sweep_bos` |  | archived: superseded by liquidity_sweep_bos_wide (the same claim on more data: rejected);  |
| 2026-10-09 | `strategies/opening_range_breakout/v1.tsf.yaml` | explore-20261007-1544#1 | testing |
| 2026-10-09 | `strategies/nas100_midday_long/v1.tsf.yaml` | explore-20261007-1521#4 | testing |
| 2026-10-09 | `ichimoku_intraday` | explore-20261007-1521#3 | archived: 3Y +0.001R/tr on 1961 (not above +0.02: no edge now), 10Y -258.9R (-0.04R/tr) on |
| 2026-10-09 | `td_setup9_perfected` | explore-20261007-1413#1 | invalid: dry run: a state, not a one-bar event: 70% of its 1055 true XAUUSD M15 bars in t |
