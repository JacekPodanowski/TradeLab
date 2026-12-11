# BOOK · 2026-11-12 20:52 UTC · book v3

The book's map (PLAN.md direction 11 parts 1-3 and 5; research/book.py; managed by the Inventor): every trading version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = the members' R summed. **marginal** = the marginal test's gain in standard errors (below). Information only: nothing is chosen or sized here.

## The members: 17 (6 on the demo, 11 other candidates)

| version | role | 10Y R | days | score | drawdown | under water | marginal |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | demo | +220.5 | 3229 | +3.94 | 24.0 | 347 | +2.12 ✓ |
| keltner_breakout@v13 | demo | +319.0 | 3230 | +3.87 | 16.5 | 592 | +1.45 ✓ |
| tokyo_fix_gotobi@v5 | demo | +95.4 | 3121 | +3.79 | 36.4 | 1544 | +2.10 ✓ |
| xauusd_h4_donchian@v8 | demo | +64.7 | 3107 | +3.74 | 30.0 | 1317 | +1.80 ✓ |
| index_orb@v5 | demo | +247.6 | 3103 | +3.21 | 21.1 | 402 | +1.35 ✓ |
| ger40_h1_dual_ma_long_trend@v6 | demo | +119.5 | 3036 | +3.01 | 27.3 | 889 | +1.01 |
| tokyo_fix_gotobi_fade@v1 | candidate | +213.8 | 3121 | +4.04 | 22.0 | 1402 | -0.10 |
| usdjpy_h1_donchian_engine@v1 | candidate | +187.9 | 3122 | +3.49 | 24.1 | 521 | +1.83 ✓ |
| xauusd_h4_breakout_ema@v4 | candidate | +60.1 | 3107 | +3.37 | 32.4 | 1303 | -0.82 |
| eu_close_selloff_continuation_f@v6 | candidate | +67.9 | 3103 | +2.42 | 20.6 | 556 | +0.49 |
| keltner_d1_trend@v8 | candidate | +214.2 | 3237 | +2.29 | 38.6 | 2021 | +0.75 |
| gold_friday_calendar_long@v3 | candidate | +31.0 | 3107 | +2.28 | 26.5 | 595 | +0.06 |
| us_index_preopen_high_opening_drive@v1 | candidate | +77.5 | 3104 | +1.85 | 39.2 | 1836 | -0.51 |
| xrp_d1_bb_breakout_wide@v2 | candidate | +169.0 | 3335 | +1.83 | 23.0 | 859 | +0.83 |
| golden_master@v10 | candidate | +55.4 | 3107 | +1.68 | 61.0 | 2245 | -0.59 |
| usdjpy_spx_selloff_rebound@v1 | candidate | +42.8 | 3121 | +1.36 | 46.5 | 2115 | +0.18 |
| xauusd_friday_drift_long@v1 | candidate | +60.1 | 3107 | +1.12 | 45.7 | 2653 | -1.06 |

## The marginal test (10Y)

Each candidate against the demo book (6 members, score +8.34), each demo member against the other demo members (leave one out): the book's swing score without → with it, every member at equal swing; **gain** = the paired daily gain of the book with it at equal swing in standard errors, **years** = the share of years it did at least as well. decide.book_marginal: a gain ≥ 1.3 se on ≥ 100 trades. **BH** = still a discovery by Benjamini-Hochberg at q 0.1 over all 17 tested together. Information for the Inventor: nothing joins or leaves the demo here.

**Raise the demo book by ≥ 1.3 se:** usdjpy_h1_donchian_engine@v1 (+1.83) (1 of 11 candidates).

| # | version | role | book without → with | gain (se) | years | gate | BH |
|---|---|---|---|---|---|---|---|
| 1 | supertrend_ema200_trend@v13 | demo | +7.49 → +8.34 | +2.12 | 64% | pass | no |
| 2 | tokyo_fix_gotobi@v5 | demo | +7.52 → +8.34 | +2.10 | 64% | pass | no |
| 3 | usdjpy_h1_donchian_engine@v1 | candidate | +8.34 → +8.97 | +1.83 | 64% | pass | no |
| 4 | xauusd_h4_donchian@v8 | demo | +7.64 → +8.34 | +1.80 | 55% | pass | no |
| 5 | keltner_breakout@v13 | demo | +7.77 → +8.34 | +1.45 | 64% | pass | no |
| 6 | index_orb@v5 | demo | +7.81 → +8.34 | +1.35 | 45% | pass | no |
| 7 | ger40_h1_dual_ma_long_trend@v6 | demo | +7.95 → +8.34 | +1.01 | 64% | fail | no |
| 8 | xrp_d1_bb_breakout_wide@v2 | candidate | +8.34 → +8.41 | +0.83 | 45% | fail | no |
| 9 | keltner_d1_trend@v8 | candidate | +8.34 → +8.58 | +0.75 | 55% | fail | no |
| 10 | eu_close_selloff_continuation_f@v6 | candidate | +8.34 → +8.52 | +0.49 | 36% | fail | no |
| 11 | usdjpy_spx_selloff_rebound@v1 | candidate | +8.34 → +8.41 | +0.18 | 64% | fail | no |
| 12 | gold_friday_calendar_long@v3 | candidate | +8.34 → +8.36 | +0.06 | 45% | fail | no |
| 13 | tokyo_fix_gotobi_fade@v1 | candidate | +8.34 → +8.31 | -0.10 | 36% | fail | no |
| 14 | us_index_preopen_high_opening_drive@v1 | candidate | +8.34 → +8.13 | -0.51 | 45% | fail | no |
| 15 | golden_master@v10 | candidate | +8.34 → +8.14 | -0.59 | 36% | fail | no |
| 16 | xauusd_h4_breakout_ema@v4 | candidate | +8.34 → +8.09 | -0.82 | 36% | fail | no |
| 17 | xauusd_friday_drift_long@v1 | candidate | +8.34 → +7.94 | -1.06 | 27% | fail | no |

## The book's exam (10Y)

Each book at equal swing and with the risk book's **hrp** weights (full sample, research/risk.py). **Placebo**: every member's daily R given a random sign day by day, 1000 books: the real swing score must beat 95% of them (q95 = the placebo's line). **Worst drawdown**: the deepest fall in the book's own daily sd, from its high to the day it made a new one (days). **The years the trend fell** (2018, 2020, 2021, 2022): the book's swing score in each and in all together. The Researcher decides from it whether hrp replaces equal swing; nothing is sized here.

**The demo book** (6 members):

- Placebo: equal_swing +8.34 vs q95 +1.63, beats 100.0%, p 0.001, **pass**; hrp +7.34 vs q95 +1.72, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 17.9 sd, 2019-08-25 → 2020-01-07, **135 days** (longest under water 288); hrp 20.8 sd, 2020-08-10 → 2021-11-05, **452 days** (longest under water 451).
- The years the trend fell: equal_swing 2018 +1.14, 2020 +3.13, 2021 +2.21, 2022 +1.22, all **+4.04**; hrp 2018 +0.48, 2020 +1.99, 2021 +1.77, 2022 +1.77, all **+3.05**.

**The wide book** (17 members):

- Placebo: equal_swing +9.32 vs q95 +1.58, beats 100.0%, p 0.001, **pass**; hrp +8.21 vs q95 +1.56, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 16.0 sd, 2019-08-25 → 2020-02-06, **165 days** (longest under water 334); hrp 15.3 sd, 2019-03-25 → 2020-02-02, **314 days** (longest under water 312).
- The years the trend fell: equal_swing 2018 +0.96, 2020 +2.40, 2021 +2.98, 2022 +2.77, all **+4.51**; hrp 2018 +2.22, 2020 +1.83, 2021 +2.13, 2022 +2.77, all **+4.45**.

## 10Y

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 6 | +8.34 | +3.59 | +2.32 | 17.9 | 288 | +1066.5 |
| the wide book | 17 | +9.32 | +2.78 | +3.35 | 16.0 | 334 | +2246.2 |

**Clusters** (weekly R ≥ 0.30 or quarterly ≥ 0.40, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | keltner_breakout@v13, keltner_d1_trend@v8, xrp_d1_bb_breakout_wide@v2 | +4.52 | +2.66 | +1.70 | 28.3 | 810 | +702.2 |
| C2 | gold_friday_calendar_long@v3, xauusd_friday_drift_long@v1 | +1.91 | +1.70 | +1.12 | 31.1 | 910 | +91.2 |
| C3 | tokyo_fix_gotobi@v5, tokyo_fix_gotobi_fade@v1 | +4.05 | +3.92 | +1.03 | 27.2 | 1482 | +309.2 |
| C4 | us_index_preopen_high_opening_drive@v1, usdjpy_h1_donchian_engine@v1 | +3.77 | +2.67 | +1.41 | 22.6 | 1341 | +265.3 |
| C5 | xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +3.73 | +3.56 | +1.05 | 31.1 | 1305 | +124.7 |
| eu_close_selloff_continuation_f@v6 | 1 | +2.42 | +2.42 | +1.00 | 20.6 | 556 | +67.9 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +3.01 | +3.01 | +1.00 | 27.3 | 889 | +119.5 |
| golden_master@v10 | 1 | +1.68 | +1.68 | +1.00 | 61.0 | 2245 | +55.4 |
| index_orb@v5 | 1 | +3.21 | +3.21 | +1.00 | 21.1 | 402 | +247.6 |
| supertrend_ema200_trend@v13 | 1 | +3.94 | +3.94 | +1.00 | 24.0 | 347 | +220.5 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +1.36 | +1.36 | +1.00 | 46.5 | 2115 | +42.8 |

**The demo's weekly correlation over 10Y** (quarterly in brackets):

| | ger40_h1_dual_ma_long_trend | index_orb | keltner_breakout | supertrend_ema200_trend | tokyo_fix_gotobi | xauusd_h4_donchian |
|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.02 (+0.01) | +0.28 (+0.39) | +0.09 (+0.12) | +0.09 (+0.35) | +0.00 (+0.19) |
| index_orb@v5 | +0.02 (+0.01) | 1 | +0.04 (-0.12) | +0.01 (-0.04) | -0.02 (-0.06) | +0.03 (+0.14) |
| keltner_breakout@v13 | +0.28 (+0.39) | +0.04 (-0.12) | 1 | +0.14 (+0.41) | +0.04 (+0.40) | +0.25 (+0.31) |
| supertrend_ema200_trend@v13 | +0.09 (+0.12) | +0.01 (-0.04) | +0.14 (+0.41) | 1 | -0.01 (+0.24) | +0.18 (+0.37) |
| tokyo_fix_gotobi@v5 | +0.09 (+0.35) | -0.02 (-0.06) | +0.04 (+0.40) | -0.01 (+0.24) | 1 | +0.03 (+0.27) |
| xauusd_h4_donchian@v8 | +0.00 (+0.19) | +0.03 (+0.14) | +0.25 (+0.31) | +0.18 (+0.37) | +0.03 (+0.27) | 1 |

## gold fall 2020-08..2022-09

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 6 | +2.01 | +0.75 | +2.66 | 12.9 | 130 | +154.1 |
| the wide book | 17 | +2.96 | +0.66 | +4.50 | 15.8 | 220 | +430.7 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | gold_friday_calendar_long@v3, xauusd_friday_drift_long@v1 | -1.04 | -0.93 | - | 33.8 | 673 | -24.8 |
| C2 | tokyo_fix_gotobi@v5, tokyo_fix_gotobi_fade@v1 | +1.49 | +1.41 | +1.06 | 18.4 | 442 | +43.9 |
| C3 | xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | -1.24 | -1.21 | - | 42.8 | 781 | -14.0 |
| eu_close_selloff_continuation_f@v6 | 1 | +1.43 | +1.43 | +1.00 | 16.4 | 463 | +23.1 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.06 | +0.06 | +1.00 | 20.4 | 286 | +1.1 |
| golden_master@v10 | 1 | -0.87 | -0.87 | - | 36.0 | 782 | -8.6 |
| index_orb@v5 | 1 | +1.75 | +1.75 | +1.00 | 16.2 | 269 | +66.9 |
| keltner_breakout@v13 | 1 | +0.88 | +0.88 | +1.00 | 14.0 | 256 | +32.9 |
| keltner_d1_trend@v8 | 1 | +1.68 | +1.68 | +1.00 | 7.9 | 160 | +76.2 |
| supertrend_ema200_trend@v13 | 1 | +1.79 | +1.79 | +1.00 | 9.0 | 224 | +48.3 |
| us_index_preopen_high_opening_drive@v1 | 1 | +1.00 | +1.00 | +1.00 | 12.5 | 286 | +22.5 |
| usdjpy_h1_donchian_engine@v1 | 1 | +3.05 | +3.05 | +1.00 | 12.0 | 189 | +94.1 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.01 | +0.01 | +1.00 | 32.1 | 644 | +0.2 |
| xrp_d1_bb_breakout_wide@v2 | 1 | +1.87 | +1.87 | +1.00 | 12.2 | 329 | +68.9 |

**One bet only here** (not over 10Y): none.

**Who lost here:** xauusd_friday_drift_long@v1 -20.2, golden_master@v10 -8.6, xauusd_h4_breakout_ema@v4 -7.0, xauusd_h4_donchian@v8 -7.0, gold_friday_calendar_long@v3 -4.6.

## bear 2022

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 6 | +1.22 | +0.31 | +3.94 | 10.6 | 145 | +19.3 |
| the wide book | 17 | +2.78 | +0.37 | +7.51 | 8.9 | 113 | +141.6 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | supertrend_ema200_trend@v13, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +0.66 | +0.53 | +1.25 | 12.9 | 278 | +7.7 |
| C2 | ger40_h1_dual_ma_long_trend@v6, us_index_preopen_high_opening_drive@v1 | -0.01 | -0.01 | - | 14.3 | 186 | -0.2 |
| C3 | gold_friday_calendar_long@v3, xauusd_friday_drift_long@v1 | -0.50 | -0.46 | - | 30.7 | 358 | -8.1 |
| C4 | golden_master@v10, keltner_breakout@v13 | +0.03 | -0.42 | - | 29.0 | 299 | -10.0 |
| C5 | tokyo_fix_gotobi@v5, tokyo_fix_gotobi_fade@v1 | +2.16 | +2.03 | +1.07 | 8.7 | 46 | +58.6 |
| eu_close_selloff_continuation_f@v6 | 1 | +1.73 | +1.73 | +1.00 | 8.5 | 98 | +25.1 |
| index_orb@v5 | 1 | +0.97 | +0.97 | +1.00 | 11.3 | 281 | +17.4 |
| keltner_d1_trend@v8 | 1 | +0.04 | +0.04 | +1.00 | 10.1 | 158 | +1.0 |
| usdjpy_h1_donchian_engine@v1 | 1 | +2.76 | +2.76 | +1.00 | 7.3 | 62 | +64.8 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.75 | +0.75 | +1.00 | 11.2 | 102 | +7.5 |
| xrp_d1_bb_breakout_wide@v2 | 1 | -3.81 | -3.81 | - | 77.5 | 275 | -22.3 |

**One bet only here** (not over 10Y): gold_friday_calendar_long@v3 + golden_master@v10; golden_master@v10 + keltner_breakout@v13; golden_master@v10 + xauusd_friday_drift_long@v1; supertrend_ema200_trend@v13 + xauusd_h4_donchian@v8.

**Who lost here:** xrp_d1_bb_breakout_wide@v2 -22.3, keltner_breakout@v13 -17.2, xauusd_friday_drift_long@v1 -5.9, gold_friday_calendar_long@v3 -2.2, ger40_h1_dual_ma_long_trend@v6 -0.3.
