# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `fx-majors-h4-d1-trend-and-reversal-rules` since 2026-10-11T23:57:41Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `crypto-eth-sol-xrp-h4-d1-published-rules` | result in research/inbox/free/crypto-eth-sol-xrp-h4-d1-published-rules.md (2026-10-11) · 3 searches of about 10 |
| `ger40-xagusd-h1-h4-published-rules` | result in research/inbox/free/ger40-xagusd-h1-h4-published-rules.md (2026-10-11) · 44 searches of about 10 |
| `trend-exit-and-stop-research-for-breakouts` | result in research/inbox/free/trend-exit-and-stop-research-for-breakouts.md (2026-10-11) · 31 searches of about 10 |
| `gold-regime-filters-d1-published` | result in research/inbox/free/gold-regime-filters-d1-published.md (2026-10-11) · 27 searches of about 10 |
| `fx-majors-h4-d1-trend-and-reversal-rules` | running |
| `explore-20261011-2140` | result in research/inbox/free/explore-20261011-2140.md (2026-10-11) · 15 searches of about 15 |
| `explore-20261011-2202` | result in research/inbox/free/explore-20261011-2202.md (2026-10-11) · 2 searches of about 15 |
| `explore-20261011-2223` | result in research/inbox/free/explore-20261011-2223.md (2026-10-11) · 20 searches of about 15 |
| `explore-20261011-2245` | result in research/inbox/free/explore-20261011-2245.md (2026-10-11) · 28 searches of about 15 |
| `explore-20261011-2303` | result in research/inbox/free/explore-20261011-2303.md (2026-10-11) · 9 searches of about 15 |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-11 | `strategies/xauusd_d1_regime_pullback/v1.tsf.yaml` | gold-regime-filters-d1-published#2 | testing |
| 2026-10-11 | `strategies/volatility_regime_momentum/v1.tsf.yaml` | gold-regime-filters-d1-published#1 | testing |
| 2026-10-11 | `strategies/turtle_fixed_bracket/v1.tsf.yaml` | trend-exit-and-stop-research-for-breakouts#2 | testing |
| 2026-10-11 | `strategies/chandelier_exit_trend/v1.tsf.yaml` | trend-exit-and-stop-research-for-breakouts#1 | testing |
| 2026-10-11 | `strategies/ger40_h1_dual_ma_long_trend/v1.tsf.yaml` | ger40-xagusd-h1-h4-published-rules#2 | testing |
| 2026-10-11 | `strategies/xrp_d1_adx_directional/v1.tsf.yaml` | crypto-eth-sol-xrp-h4-d1-published-rules#2 | testing |
| 2026-10-11 | `strategies/xrp_d1_bb_breakout/v1.tsf.yaml` | crypto-eth-sol-xrp-h4-d1-published-rules#1 | testing |
| 2026-10-11 | `day_night_momentum_reversal` | explore-20261011-2303#1 | invalid: dry run: never fires: true on 0 of 4420 BTCUSD H1 bars in the last year (a condi |
| 2026-10-11 | `strategies/gold_pullback_window/v1.tsf.yaml` | explore-20261011-2245#1 | testing |
| 2026-10-11 | `eu_open_index_long` | explore-20261011-2223#1 | archived: 3Y -0.07R/tr ±0.01 on 3090: loses now, the interval is below 0 |
| 2026-10-11 | `hidden_bull_div_xau_m1` |  | archived: rejected; 125,794 events; excess +0.01 R; as a trade -0.54R after costs on 225,5 |
| 2026-10-11 | `xauusd_power_of_3` | explore-20261011-2140#2 | archived: 3Y -0.007R/tr on 362 (not above +0.02: no edge now), 10Y -53.8R (-0.05R/tr) on 1 |
| 2026-10-11 | `midnight_open_retrace` |  | archived: rejected; 842 events; excess -0.01 R; as a trade -0.24R after costs on 838 |
| 2026-10-11 | `wvf_panic_spike` | explore-20261011-2120#2 | invalid: dry run: never fires: true on 0 of 5852 XAUUSD H1 bars in the last year (a condi |
| 2026-10-11 | `smash_day_reversal` | explore-20261011-2120#1 | archived: 3Y -0.21R/tr ±0.05 on 3045: loses now, the interval is below 0 |
| 2026-10-11 | `gold_london_open_0815` |  | archived: rejected; 2,574 events; excess -0.02 R; as a trade -0.20R after costs on 2,574 |
| 2026-10-11 | `adr_exhaustion_reversal` |  | archived: rejected; 7,954 events; excess +0.03 R; as a trade -0.13R after costs on 10,303 |
| 2026-10-11 | `overnight_first_halfhour_reversal` |  | archived: rejected; 4,820 events; excess +0.01 R; as a trade -0.16R after costs on 4,811 |
| 2026-10-11 | `intraday_zscore_reversion` | explore-20261011-2045#1 | archived: 3Y -0.09R/tr ±0.00 on 49042: loses now, the interval is below 0 |
| 2026-10-11 | `three_line_strike` |  | archived: rejected; 1,488 events; excess +0.09 R; as a trade -0.03R after costs on 1,555 |
