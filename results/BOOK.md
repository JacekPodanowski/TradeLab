# BOOK · 2026-10-27 00:02 UTC · book v3

The book's map (PLAN.md direction 11 parts 1-3 and 5; research/book.py; managed by the Researcher): every trading version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = the members' R summed. **marginal** = the marginal test's gain in standard errors (below). Information only: nothing is chosen or sized here.

## The members: 15 (7 on the demo, 8 other candidates)

| version | role | 10Y R | days | score | drawdown | under water | marginal |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | demo | +220.5 | 3229 | +3.94 | 24.0 | 347 | +2.55 ✓✓ |
| keltner_breakout@v13 | demo | +319.0 | 3230 | +3.87 | 16.5 | 592 | +1.66 ✓ |
| tokyo_fix_gotobi@v5 | demo | +95.4 | 3121 | +3.79 | 36.4 | 1544 | +2.36 ✓✓ |
| xauusd_h4_donchian@v8 | demo | +64.7 | 3107 | +3.74 | 30.0 | 1317 | -0.43 |
| xauusd_h4_breakout_ema@v4 | demo | +60.1 | 3107 | +3.37 | 32.4 | 1303 | -0.82 |
| index_orb@v5 | demo | +247.6 | 3103 | +3.21 | 21.1 | 402 | +1.73 ✓ |
| ger40_h1_dual_ma_long_trend@v6 | demo | +119.5 | 3036 | +3.01 | 27.3 | 889 | +1.44 ✓ |
| eu_close_selloff_continuation_f@v5 | candidate | +59.3 | 3103 | +2.66 | 22.3 | 540 | +1.17 |
| gold_friday_calendar_long@v1 | candidate | +29.5 | 3107 | +1.88 | 27.6 | 581 | -0.24 |
| h_turnaround_tuesday@v1 | candidate | +23.1 | 3103 | +1.81 | 28.9 | 1399 | +0.32 |
| nas100_macd_session@v3 | candidate | +31.3 | 3103 | +1.75 | 42.5 | 968 | -0.08 |
| crypto_donchian_trend@v4 | candidate | +55.0 | 2851 | +1.70 | 41.4 | 922 | +0.59 |
| golden_master@v10 | candidate | +55.4 | 3107 | +1.68 | 61.0 | 2245 | -0.57 |
| band_ibs_daily_reversion@v1 | candidate | +10.8 | 3103 | +1.57 | 40.9 | 1703 | +0.22 |
| w52wh_long@v1 | candidate | +18.9 | 2608 | +1.43 | 33.4 | 914 | +0.25 |

## The marginal test (10Y)

Each candidate against the demo book (7 members, score +8.09), each demo member against the other demo members (leave one out): the book's swing score without → with it, every member at equal swing; **gain** = the paired daily gain of the book with it at equal swing in standard errors, **years** = the share of years it did at least as well. decide.book_marginal: a gain ≥ 1.3 se on ≥ 100 trades. **BH** = still a discovery by Benjamini-Hochberg at q 0.1 over all 15 tested together. Information for the Researcher: nothing joins or leaves the demo here.

**Raise the demo book by ≥ 1.3 se:** none (0 of 8 candidates).

| # | version | role | book without → with | gain (se) | years | gate | BH |
|---|---|---|---|---|---|---|---|
| 1 | supertrend_ema200_trend@v13 | demo | +7.24 → +8.09 | +2.55 | 64% | pass | yes |
| 2 | tokyo_fix_gotobi@v5 | demo | +7.32 → +8.09 | +2.36 | 64% | pass | yes |
| 3 | index_orb@v5 | demo | +7.52 → +8.09 | +1.73 | 45% | pass | no |
| 4 | keltner_breakout@v13 | demo | +7.54 → +8.09 | +1.66 | 64% | pass | no |
| 5 | ger40_h1_dual_ma_long_trend@v6 | demo | +7.63 → +8.09 | +1.44 | 64% | pass | no |
| 6 | eu_close_selloff_continuation_f@v5 | candidate | +8.09 → +8.45 | +1.17 | 36% | fail | no |
| 7 | crypto_donchian_trend@v4 | candidate | +8.09 → +8.27 | +0.59 | 45% | fail | no |
| 8 | h_turnaround_tuesday@v1 | candidate | +8.09 → +8.19 | +0.32 | 55% | fail | no |
| 9 | w52wh_long@v1 | candidate | +8.09 → +8.16 | +0.25 | 55% | fail | no |
| 10 | band_ibs_daily_reversion@v1 | candidate | +8.09 → +8.16 | +0.22 | 64% | fail | no |
| 11 | nas100_macd_session@v3 | candidate | +8.09 → +8.07 | -0.08 | 45% | fail | no |
| 12 | gold_friday_calendar_long@v1 | candidate | +8.09 → +8.02 | -0.24 | 55% | fail | no |
| 13 | xauusd_h4_donchian@v8 | demo | +8.22 → +8.09 | -0.43 | 36% | fail | no |
| 14 | golden_master@v10 | candidate | +8.09 → +7.92 | -0.57 | 36% | fail | no |
| 15 | xauusd_h4_breakout_ema@v4 | demo | +8.34 → +8.09 | -0.82 | 36% | fail | no |

## The book's exam (10Y)

Each book at equal swing and with the risk book's **hrp** weights (full sample, research/risk.py). **Placebo**: every member's daily R given a random sign day by day, 1000 books: the real swing score must beat 95% of them (q95 = the placebo's line). **Worst drawdown**: the deepest fall in the book's own daily sd, from its high to the day it made a new one (days). **The years the trend fell** (2018, 2020, 2021, 2022): the book's swing score in each and in all together. The Researcher decides from it whether hrp replaces equal swing; nothing is sized here.

**The demo book** (7 members):

- Placebo: equal_swing +8.09 vs q95 +1.96, beats 100.0%, p 0.001, **pass**; hrp +7.44 vs q95 +1.77, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 22.4 sd, 2019-08-25 → 2020-02-20, **179 days** (longest under water 288); hrp 16.3 sd, 2023-05-19 → 2023-10-19, **153 days** (longest under water 332).
- The years the trend fell: equal_swing 2018 +1.03, 2020 +2.81, 2021 +2.02, 2022 +1.23, all **+3.72**; hrp 2018 +0.64, 2020 +2.42, 2021 +2.13, 2022 +1.79, all **+3.49**.

**The wide book** (15 members):

- Placebo: equal_swing +8.72 vs q95 +1.81, beats 100.0%, p 0.001, **pass**; hrp +5.57 vs q95 +1.70, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 24.4 sd, 2018-12-13 → 2020-01-30, **413 days** (longest under water 412); hrp 32.8 sd, 2018-10-21 → 2020-09-27, **707 days** (longest under water 705).
- The years the trend fell: equal_swing 2018 +0.40, 2020 +3.12, 2021 +1.95, 2022 +2.42, all **+4.01**; hrp 2018 -0.41, 2020 +1.25, 2021 +1.70, 2022 +2.17, all **+2.11**.

## 10Y

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 7 | +8.09 | +3.56 | +2.27 | 22.4 | 288 | +1126.6 |
| the wide book | 15 | +8.72 | +2.63 | +3.32 | 24.4 | 412 | +1410.1 |

**Clusters** (weekly R ≥ 0.30 or quarterly ≥ 0.40, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | w52wh_long@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +3.95 | +2.85 | +1.39 | 32.5 | 1303 | +143.6 |
| C2 | keltner_breakout@v13, nas100_macd_session@v3 | +3.95 | +2.81 | +1.41 | 26.7 | 702 | +350.3 |
| band_ibs_daily_reversion@v1 | 1 | +1.57 | +1.57 | +1.00 | 40.9 | 1703 | +10.8 |
| crypto_donchian_trend@v4 | 1 | +1.70 | +1.70 | +1.00 | 41.4 | 922 | +55.0 |
| eu_close_selloff_continuation_f@v5 | 1 | +2.66 | +2.66 | +1.00 | 22.3 | 540 | +59.3 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +3.01 | +3.01 | +1.00 | 27.3 | 889 | +119.5 |
| gold_friday_calendar_long@v1 | 1 | +1.88 | +1.88 | +1.00 | 27.6 | 581 | +29.5 |
| golden_master@v10 | 1 | +1.68 | +1.68 | +1.00 | 61.0 | 2245 | +55.4 |
| h_turnaround_tuesday@v1 | 1 | +1.81 | +1.81 | +1.00 | 28.9 | 1399 | +23.1 |
| index_orb@v5 | 1 | +3.21 | +3.21 | +1.00 | 21.1 | 402 | +247.6 |
| supertrend_ema200_trend@v13 | 1 | +3.94 | +3.94 | +1.00 | 24.0 | 347 | +220.5 |
| tokyo_fix_gotobi@v5 | 1 | +3.79 | +3.79 | +1.00 | 36.4 | 1544 | +95.4 |

**The demo's weekly correlation over 10Y** (quarterly in brackets):

| | ger40_h1_dual_ma_long_trend | index_orb | keltner_breakout | supertrend_ema200_trend | tokyo_fix_gotobi | xauusd_h4_breakout_ema | xauusd_h4_donchian |
|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.02 (+0.01) | +0.28 (+0.39) | +0.09 (+0.12) | +0.09 (+0.35) | +0.01 (+0.16) | +0.00 (+0.19) |
| index_orb@v5 | +0.02 (+0.01) | 1 | +0.04 (-0.12) | +0.01 (-0.04) | -0.02 (-0.06) | +0.04 (+0.12) | +0.03 (+0.14) |
| keltner_breakout@v13 | +0.28 (+0.39) | +0.04 (-0.12) | 1 | +0.14 (+0.41) | +0.04 (+0.40) | +0.24 (+0.40) | +0.25 (+0.31) |
| supertrend_ema200_trend@v13 | +0.09 (+0.12) | +0.01 (-0.04) | +0.14 (+0.41) | 1 | -0.01 (+0.24) | +0.15 (+0.41) | +0.18 (+0.37) |
| tokyo_fix_gotobi@v5 | +0.09 (+0.35) | -0.02 (-0.06) | +0.04 (+0.40) | -0.01 (+0.24) | 1 | +0.03 (+0.28) | +0.03 (+0.27) |
| xauusd_h4_breakout_ema@v4 | +0.01 (+0.16) | +0.04 (+0.12) | +0.24 (+0.40) | +0.15 (+0.41) | +0.03 (+0.28) | 1 | +0.89 (+0.97) |
| xauusd_h4_donchian@v8 | +0.00 (+0.19) | +0.03 (+0.14) | +0.25 (+0.31) | +0.18 (+0.37) | +0.03 (+0.27) | +0.89 (+0.97) | 1 |

## gold fall 2020-08..2022-09

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 7 | +1.48 | +0.47 | +3.13 | 18.3 | 250 | +147.1 |
| the wide book | 15 | +2.28 | +0.53 | +4.32 | 13.1 | 218 | +198.3 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | supertrend_ema200_trend@v13, w52wh_long@v1 | +1.64 | +1.10 | +1.48 | 11.1 | 370 | +50.8 |
| C2 | xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | -1.24 | -1.21 | - | 42.8 | 781 | -14.0 |
| band_ibs_daily_reversion@v1 | 1 | +1.18 | +1.18 | +1.00 | 22.8 | 140 | +3.5 |
| crypto_donchian_trend@v4 | 1 | +2.16 | +2.16 | +1.00 | 5.9 | 83 | +35.9 |
| eu_close_selloff_continuation_f@v5 | 1 | +1.48 | +1.48 | +1.00 | 18.3 | 452 | +18.6 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.06 | +0.06 | +1.00 | 20.4 | 286 | +1.1 |
| gold_friday_calendar_long@v1 | 1 | -0.80 | -0.80 | - | 26.5 | 455 | -4.9 |
| golden_master@v10 | 1 | -0.87 | -0.87 | - | 36.0 | 782 | -8.6 |
| h_turnaround_tuesday@v1 | 1 | +1.37 | +1.37 | +1.00 | 17.6 | 281 | +7.5 |
| index_orb@v5 | 1 | +1.75 | +1.75 | +1.00 | 16.2 | 269 | +66.9 |
| keltner_breakout@v13 | 1 | +0.88 | +0.88 | +1.00 | 14.0 | 256 | +32.9 |
| nas100_macd_session@v3 | 1 | -0.34 | -0.34 | - | 36.6 | 714 | -3.2 |
| tokyo_fix_gotobi@v5 | 1 | +1.25 | +1.25 | +1.00 | 18.2 | 442 | +11.9 |

**One bet only here** (not over 10Y): supertrend_ema200_trend@v13 + w52wh_long@v1.

**Who lost here:** golden_master@v10 -8.6, xauusd_h4_breakout_ema@v4 -7.0, xauusd_h4_donchian@v8 -7.0, gold_friday_calendar_long@v1 -4.9, nas100_macd_session@v3 -3.2.

## bear 2022

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 7 | +1.23 | +0.36 | +3.43 | 11.9 | 145 | +21.6 |
| the wide book | 15 | +2.42 | +0.51 | +4.76 | 10.9 | 149 | +59.3 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | supertrend_ema200_trend@v13, w52wh_long@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +0.59 | +0.38 | +1.57 | 13.6 | 290 | +7.5 |
| C2 | golden_master@v10, keltner_breakout@v13 | +0.03 | -0.42 | - | 29.0 | 299 | -10.0 |
| C3 | index_orb@v5, nas100_macd_session@v3 | +1.16 | +0.92 | +1.25 | 11.7 | 281 | +21.3 |
| band_ibs_daily_reversion@v1 | 1 | +0.90 | +0.90 | +1.00 | 13.5 | 98 | +2.5 |
| crypto_donchian_trend@v4 | 1 | -0.23 | -0.23 | - | 20.7 | 134 | -1.4 |
| eu_close_selloff_continuation_f@v5 | 1 | +1.75 | +1.75 | +1.00 | 9.3 | 94 | +19.9 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | -0.02 | -0.02 | - | 14.5 | 214 | -0.3 |
| gold_friday_calendar_long@v1 | 1 | -0.53 | -0.53 | - | 29.5 | 295 | -2.4 |
| h_turnaround_tuesday@v1 | 1 | +1.59 | +1.59 | +1.00 | 13.0 | 156 | +8.0 |
| tokyo_fix_gotobi@v5 | 1 | +1.67 | +1.67 | +1.00 | 9.6 | 97 | +14.1 |

**One bet only here** (not over 10Y): eu_close_selloff_continuation_f@v5 + w52wh_long@v1; golden_master@v10 + keltner_breakout@v13; index_orb@v5 + nas100_macd_session@v3; supertrend_ema200_trend@v13 + xauusd_h4_donchian@v8.

**Who lost here:** keltner_breakout@v13 -17.2, gold_friday_calendar_long@v1 -2.4, crypto_donchian_trend@v4 -1.4, ger40_h1_dual_ma_long_trend@v6 -0.3, w52wh_long@v1 -0.2.
