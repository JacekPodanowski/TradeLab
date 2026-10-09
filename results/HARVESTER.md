# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `convert-explore-20261007-1453` since 2026-10-09T17:42:34Z

**One-time converter:** 2 older report(s) waiting to become draft files (research/convert.py): explore-20261007-1453, general-economic-laws

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203

| topic | state |
|---|---|
| `quantconnect-strategy-library-fx-gold-indices` | result in research/inbox/free/quantconnect-strategy-library-fx-gold-indices.md (2026-10-07) |
| `slow-fx-carry-trend-gold-swing-rules` | result in research/inbox/free/slow-fx-carry-trend-gold-swing-rules.md (2026-10-07) |
| `nasdaq-open-slippage-evidence` | result in research/inbox/free/nasdaq-open-slippage-evidence.md (2026-10-07) |
| `placebo-and-edge-or-luck-tests-in-practice` | result in research/inbox/free/placebo-and-edge-or-luck-tests-in-practice.md (2026-10-07) |
| `london-tokyo-open-breakout-fx` | result in research/inbox/free/london-tokyo-open-breakout-fx.md (2026-10-09) · 10 searches of about 10 |
| `fibonacci-swing-retracement-levels` | result in research/inbox/free/fibonacci-swing-retracement-levels.md (2026-10-09) · 5 searches of about 10 |
| `volatility-regime-gate-for-breakouts` | result in research/inbox/free/volatility-regime-gate-for-breakouts.md (2026-10-09) · 10 searches of about 10 |
| `tv-index-opening-range-scripts` | result in research/inbox/free/tv-index-opening-range-scripts.md (2026-10-09) · 25 searches of about 15 |
| `tv-xauusd-h4-trend-scripts` | result in research/inbox/free/tv-xauusd-h4-trend-scripts.md (2026-10-09) · 16 searches of about 15 |
| `explore-20261007-1813` | result in research/inbox/free/explore-20261007-1813.md (2026-10-07) |
| `explore-20261007-1826` | result in research/inbox/free/explore-20261007-1826.md (2026-10-07) |
| `explore-20261007-1857` | result in research/inbox/free/explore-20261007-1857.md (2026-10-07) |
| `explore-20261007-1924` | result in research/inbox/free/explore-20261007-1924.md (2026-10-07) |
| `explore-20261007-1942` | result in research/inbox/free/explore-20261007-1942.md (2026-10-09) · 2 searches of about 15 |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-09 | `formations/xauusd_fvg_h1_trend.yaml` | explore-20261007-1942#2 | testing |
| 2026-10-09 | `formations/xauusd_friday_anomaly.yaml` | explore-20261007-1942#1 | testing |
| 2026-10-09 | `strategies/xauusd_h4_breakout_ema/v1.tsf.yaml` | tv-xauusd-h4-trend-scripts#1 | testing |
| 2026-10-09 | `orb_range_stop` | tv-index-opening-range-scripts#1 | archived: 3Y -0.027R/tr on 1657 (not above +0.02: no edge now), 10Y -173.0R (-0.03R/tr) on |
| 2026-10-09 | `vol_gated_donchian` | volatility-regime-gate-for-breakouts#1 | archived: 3Y -0.044R/tr on 1383 (not above +0.02: no edge now), 10Y -433.2R (-0.10R/tr) on |
| 2026-10-09 | `fib_deep_retracement_continuation` |  | archived: rejected; 4,353 events; excess +0.00 R; as a trade -0.06R after costs on 6,560 |
| 2026-10-09 | `tokyo_magic_candle_break_usdjpy` |  | archived: rejected; 3,326 events; excess -0.02 R; as a trade -0.97R after costs on 7,653 |
| 2026-10-09 | `tokyo_open_range_break_usdjpy` |  | archived: rejected; 170 events; excess -0.20 R; as a trade -0.23R after costs on 244 |
| 2026-10-09 | `strategies/xagusd_h1_ema_cross/v1.tsf.yaml` | slow-fx-carry-trend-gold-swing-rules#2 | testing |
| 2026-10-09 | `strategies/xauusd_h4_donchian/v1.tsf.yaml` | slow-fx-carry-trend-gold-swing-rules#1 | testing |
| 2026-10-09 | `eurusd_stoch_trend` | quantconnect-strategy-library-fx-gold-indices#1 | archived: 3Y -0.10R/tr ±0.08 on 191: loses now, the interval is below 0 |
| 2026-10-09 | `bb_stretch_fade` |  | archived: rejected; 1,007 events; excess -0.03 R; as a trade -0.16R after costs on 1,043 |
| 2026-10-09 | `elder_impulse` | explore-20261007-1924#2 | archived: 3Y -0.103R/tr on 344 (not above +0.02: no edge now), 10Y -84.1R (-0.08R/tr) on 1 |
| 2026-10-09 | `strategies/ichimoku_tk_cloud/v1.tsf.yaml` | explore-20261007-1924#1 | testing |
| 2026-10-09 | `strategies/w52wh_long/v1.tsf.yaml` | explore-20261007-1857#5 | testing |
| 2026-10-09 | `strategies/ema200_adx_gold_cross/v1.tsf.yaml` | explore-20261007-1857#3 | testing |
| 2026-10-09 | `atcandle_breakout_trail` | explore-20261007-1857#2 | archived: 3Y -0.003R/tr on 1229 (not above +0.02: no edge now), 10Y -88.6R (-0.02R/tr) on  |
| 2026-10-09 | `td_sequential_perfect_setup` | explore-20261007-1857#1 | invalid: dry run: a state, not a one-bar event: 68% of its 1209 true NAS100 M15 bars in t |
| 2026-10-09 | `xauusd_ema_pullback_scalp` | explore-20261007-1826#2 | invalid: dry run: never fires: true on 0 of 19079 XAUUSD M5 bars in the last year (a cond |
| 2026-10-09 | `xauusd_m1_sweep_reclaim` |  | archived: rejected; 8,112 events; excess -0.00 R; as a trade -0.34R after costs on 13,909 |
