# HARVESTER: the free research agents

The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). Results land in research/inbox/free/ for the Manager to review.

**Agent:** running `explore-20261012-0153` since 2026-10-12T01:54:39Z

**Converter, no draft** (tried twice or nothing codable): explore-20261007-1203, explore-20261007-1453, general-economic-laws

| topic | state |
|---|---|
| `crypto-eth-sol-xrp-h4-d1-published-rules` | result in research/inbox/free/crypto-eth-sol-xrp-h4-d1-published-rules.md (2026-10-11) · 3 searches of about 10 |
| `ger40-xagusd-h1-h4-published-rules` | result in research/inbox/free/ger40-xagusd-h1-h4-published-rules.md (2026-10-11) · 44 searches of about 10 |
| `trend-exit-and-stop-research-for-breakouts` | result in research/inbox/free/trend-exit-and-stop-research-for-breakouts.md (2026-10-11) · 31 searches of about 10 |
| `gold-regime-filters-d1-published` | result in research/inbox/free/gold-regime-filters-d1-published.md (2026-10-11) · 27 searches of about 10 |
| `fx-majors-h4-d1-trend-and-reversal-rules` | result in research/inbox/free/fx-majors-h4-d1-trend-and-reversal-rules.md (2026-10-12) · 25 searches of about 10 |
| `explore-20261012-0043` | result in research/inbox/free/explore-20261012-0043.md (2026-10-12) · 6 searches of about 15 |
| `explore-20261012-0104` | result in research/inbox/free/explore-20261012-0104.md (2026-10-12) · 16 searches of about 15 |
| `explore-20261012-0121` | result in research/inbox/free/explore-20261012-0121.md (2026-10-12) · 19 searches of about 15 |
| `explore-20261012-0133` | result in research/inbox/free/explore-20261012-0133.md (2026-10-12) · 14 searches of about 15 |
| `explore-20261012-0153` | running |

## Imports

The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in the backfill or the Formationer; the Manager reviews one only once it survives.

| date | file | from | state |
|---|---|---|---|
| 2026-10-12 | `xngusd_eia_pre_range_break` | explore-20261012-0133 | archived: 3Y -0.61R/tr ±0.09 on 262: loses now, the interval is below 0 |
| 2026-10-12 | `fvg_retest_late_us` | explore-20261012-0121#3 | invalid: dry run: never fires: true on 0 of 6275 NAS100 M5 bars in the last year (a condi |
| 2026-10-12 | `crypto_asian_range_break_continuation` |  | archived: rejected; 5,599 events; excess +0.06 R; as a trade -0.33R after costs on 10,275 |
| 2026-10-12 | `xagusd_late_half_hour_momentum` |  | archived: rejected; 2,445 events; excess -0.00 R; as a trade -0.78R after costs on 1,689 |
| 2026-10-12 | `xauusd_midday_half_hour_momentum` |  | archived: rejected; 2,574 events; excess -0.00 R; as a trade -0.11R after costs on 2,574 |
| 2026-10-12 | `h_eu_open_index_long` | explore-20261012-0104#1 | archived: 3Y -0.11R/tr ±0.02 on 1235: loses now, the interval is below 0 |
| 2026-10-12 | `xauusd_overlap_range_break_filtered` |  | archived: rejected; 1,354 events; excess -0.06 R; as a trade -0.23R after costs on 1,731 |
| 2026-10-12 | `xauusd_london_open_break` | explore-20261012-0043#1 | archived: 3Y -0.094R/tr on 485 (not above +0.02: no edge now), 10Y -106.2R (-0.09R/tr) on  |
| 2026-10-12 | `square_it_off` | explore-20261012-0025#1 | archived: 3Y -0.08R/tr ±0.05 on 1517: loses now, the interval is below 0 |
| 2026-10-12 | `formations/outside_day_reversal.yaml` | explore-20261012-0009#3 | testing |
| 2026-10-12 | `mp_ib_extreme_order` |  | archived: rejected; 5,028 events; excess +0.03 R; as a trade -0.16R after costs on 5,021 |
| 2026-10-12 | `mp_open_drive` | explore-20261012-0009#1 | invalid: dry run: never fires: true on 0 of 6851 NAS100 M15 bars in the last year (a cond |
| 2026-10-12 | `low_vol_prior_day_break` |  | archived: superseded by low_vol_prior_day_break_wide (the same claim on more data: rejecte |
| 2026-10-12 | `spike_fade` | fx-majors-h4-d1-trend-and-reversal-rules#1 | archived: 3Y -0.032R/tr on 224 (not above +0.02: no edge now), 10Y -8.8R (-0.01R/tr) on 91 |
| 2026-10-11 | `strategies/xauusd_d1_regime_pullback/v1.tsf.yaml` | gold-regime-filters-d1-published#2 | testing |
| 2026-10-11 | `strategies/volatility_regime_momentum/v1.tsf.yaml` | gold-regime-filters-d1-published#1 | testing |
| 2026-10-11 | `strategies/turtle_fixed_bracket/v1.tsf.yaml` | trend-exit-and-stop-research-for-breakouts#2 | testing |
| 2026-10-11 | `strategies/chandelier_exit_trend/v1.tsf.yaml` | trend-exit-and-stop-research-for-breakouts#1 | testing |
| 2026-10-11 | `strategies/ger40_h1_dual_ma_long_trend/v1.tsf.yaml` | ger40-xagusd-h1-h4-published-rules#2 | testing |
| 2026-10-11 | `strategies/xrp_d1_adx_directional/v1.tsf.yaml` | crypto-eth-sol-xrp-h4-d1-published-rules#2 | testing |
