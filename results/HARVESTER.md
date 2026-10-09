# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `convert-explore-20261007-1744` since 2026-10-09T15:45:36Z

**One-time converter:** 8 older report(s) waiting to become draft files (research/convert.py): explore-20261007-1744, explore-20261007-1813, explore-20261007-1826, explore-20261007-1857, explore-20261007-1924, general-economic-laws, quantconnect-strategy-library-fx-gold-indices, slow-fx-carry-trend-gold-swing-rules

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
| 2026-10-09 | `formations/h_btc_expiry_reversal.yaml` | explore-20261007-1724#3 | testing |
| 2026-10-09 | `btc_expiry_reversal` |  | archived: rejected; 1,122 events; excess +0.06 R; as a trade -0.46R after costs on 1,122 |
| 2026-10-09 | `strategies/ichimoku_kijun_cross/v1.tsf.yaml` | explore-20261007-1707#1 | testing |
| 2026-10-09 | `xagusd_three_high_fade` | explore-20261007-1639#3 | archived: 3Y -0.31R/tr ±0.02 on 2519: loses now, the interval is below 0 |
| 2026-10-09 | `liquidity_sweep_bos` |  | archived: superseded by liquidity_sweep_bos_wide (the same claim on more data: rejected);  |
| 2026-10-09 | `strategies/opening_range_breakout/v1.tsf.yaml` | explore-20261007-1544#1 | testing |
| 2026-10-09 | `strategies/nas100_midday_long/v1.tsf.yaml` | explore-20261007-1521#4 | testing |
| 2026-10-09 | `ichimoku_intraday` | explore-20261007-1521#3 | archived: 3Y +0.001R/tr on 1961 (not above +0.02: no edge now), 10Y -258.9R (-0.04R/tr) on |
| 2026-10-09 | `td_setup9_perfected` | explore-20261007-1413#1 | invalid: dry run: a state, not a one-bar event: 70% of its 1055 true XAUUSD M15 bars in t |
| 2026-10-09 | `close_location_dip_h4` |  | archived: rejected; 2,857 events; excess -0.01 R; as a trade -0.03R after costs on 5,265 |
| 2026-10-09 | `td9_perfected_setup` | explore-20261007-1304#1 | invalid: dry run: a state, not a one-bar event: 74% of its 420 true NAS100 H1 bars in the |
| 2026-10-09 | `strategies/orb_dynamic_range/v1.tsf.yaml` | explore-20261007-1240#1 | testing |
| 2026-10-09 | `triple_bottom` | chart-patterns-part1#8 | archived: coded wrong: `close < sr.support` / `close > sr.resistance` is never true (sr_le |
| 2026-10-09 | `triple_top` | chart-patterns-part1#7 | archived: coded wrong: `close < sr.support` / `close > sr.resistance` is never true (sr_le |
| 2026-10-09 | `double_bottom` | chart-patterns-part1#6 | archived: coded wrong: `close < sr.support` / `close > sr.resistance` is never true (sr_le |
| 2026-10-09 | `double_top` | chart-patterns-part1#5 | archived: coded wrong: `close < sr.support` / `close > sr.resistance` is never true (sr_le |
| 2026-10-09 | `complex_head_and_shoulders_bottom` | chart-patterns-part1#4 | archived: coded wrong: the same rule as the plain head-and-shoulders file with one more to |
| 2026-10-09 | `complex_head_and_shoulders_top` | chart-patterns-part1#3 | archived: coded wrong: the same rule as the plain head-and-shoulders file with one more to |
| 2026-10-09 | `head_and_shoulders_bottom` | chart-patterns-part1#2 | archived: coded wrong: only 'close below the last swing low + a level touched N times', no |
| 2026-10-09 | `head_and_shoulders_top` | chart-patterns-part1#1 | archived: coded wrong: only 'close below the last swing low + a level touched N times', no |
