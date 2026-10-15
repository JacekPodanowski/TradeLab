# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261015-0143` since 2026-10-15T01:43:56Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `tv-nas100-us500-h1-h4-published-rules` | failed (2 tries): give it a new id to run it again |
| `ctrader-cbots-gold-fx-h1-h4-scan` | failed (2 tries): give it a new id to run it again |
| `quantconnect-d1-trend-and-carry-rules-after-costs` | failed (2 tries): give it a new id to run it again |
| `crypto-btc-eth-h4-d1-published-trend-rules` | failed (2 tries): give it a new id to run it again |
| `why-intraday-index-edges-vanish-after-costs` | failed (2 tries): give it a new id to run it again |
| `explore-20261015-0017` | result in research/inbox/free/explore-20261015-0017.md (2026-10-15) · 24 searches of about 15 |
| `explore-20261015-0047` | result in research/inbox/free/explore-20261015-0047.md (2026-10-15) · 20 searches of about 15 |
| `explore-20261015-0106` | result in research/inbox/free/explore-20261015-0106.md (2026-10-15) · 15 searches of about 15 |
| `explore-20261015-0123` | result in research/inbox/free/explore-20261015-0123.md (2026-10-15) · 37 searches of about 15 |
| `explore-20261015-0143` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-15 | `usdjpy_london_open_momentum` | explore-20261015-0123#1 | archived: 3Y +0.018R/tr on 776 (not above +0.02: no edge now), 10Y -107.5R (-0.04R/tr) on  |
| 2026-10-15 | `strategies/vortex_approx_15m/v1.tsf.yaml` | explore-20261015-0106#1 | testing |
| 2026-10-15 | `rsi_divergence_reversal_h4` | explore-20261015-0047#2 | archived: 3Y +0.004R/tr on 647 (not above +0.02: no edge now), 10Y -208.2R (-0.12R/tr) on  |
| 2026-10-15 | `hidden_rsi_divergence_cont` | explore-20261015-0047#1 | archived: 3Y -0.032R/tr on 2239 (not above +0.02: no edge now), 10Y -466.3R (-0.06R/tr) on |
| 2026-10-15 | `crt_sweep_entry` | explore-20261015-0017#4 | archived: 3Y -0.16R/tr ±0.01 on 28913: loses now, the interval is below 0 |
| 2026-10-15 | `momentum12_exhaustion` |  | archived: rejected; 38,249 events; excess +0.01 R; as a trade -0.17R after costs on 42,586 |
| 2026-10-15 | `range20_failed_breakout` |  | archived: rejected; 101,106 events; excess -0.00 R; as a trade -0.18R after costs on 124,0 |
| 2026-10-15 | `crt_sweep_reversal` |  | archived: rejected; 131,071 events; excess +0.00 R; as a trade -0.17R after costs on 136,9 |
| 2026-10-15 | `sixty_min_range_reversal` |  | archived: rejected; 80,759 events; excess +0.01 R; as a trade -0.34R after costs on 103,81 |
| 2026-10-15 | `nr7_compression_breakout` |  | archived: rejected; 17,331 events; excess -0.01 R; as a trade -0.12R after costs on 18,474 |
| 2026-10-15 | `strategies/m15_exhaustion_reversal/v1.tsf.yaml` | explore-20261014-2323#2 | testing |
| 2026-10-14 | `gold_comex_open_decline` |  | archived: rejected; 2,580 events; excess +0.02 R; as a trade -0.20R after costs on 4,293 |
| 2026-10-14 | `beanbag_xauusd_m5_trend` | explore-20261014-0258#2 | archived: 3Y -0.19R/tr ±0.04 on 1549: loses now, the interval is below 0 |
| 2026-10-14 | `strategies/usdjpy_dom7_short/v1.tsf.yaml` | explore-20261014-0239#1 | archived |
| 2026-10-14 | `strategies/eurusd_dom16_long/v1.tsf.yaml` | explore-20261014-0239#1 | archived |
| 2026-10-14 | `strategies/envelope_reversion_index/v1.tsf.yaml` | explore-20261014-0220#3 | testing |
| 2026-10-14 | `opening_week_tuesday_tell` |  | archived: superseded by opening_week_tuesday_tell_wide (the same claim on more data: rejec |
| 2026-10-14 | `armani_formula_xauusd` | explore-20261014-0220#1 | archived: 3Y -0.008R/tr on 862 (not above +0.02: no edge now), 10Y -194.4R (-0.08R/tr) on  |
| 2026-10-14 | `open_test_drive_reversal` |  | archived: rejected; 5,550 events; excess +0.02 R; as a trade -0.22R after costs on 7,471 |
| 2026-10-14 | `open_drive_continuation` |  | archived: rejected; 2,673 events; excess +0.05 R; as a trade -0.18R after costs on 2,644 |
