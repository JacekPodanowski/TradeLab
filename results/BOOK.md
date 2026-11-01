# BOOK · 2026-11-01 08:22 UTC · book v3

The book's map (PLAN.md direction 11 parts 1-3 and 5; research/book.py; managed by the Inventor): every trading version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = the members' R summed. **marginal** = the marginal test's gain in standard errors (below). Information only: nothing is chosen or sized here.

## The members: 14 (6 on the demo, 8 other candidates)

| version | role | 10Y R | days | score | drawdown | under water | marginal |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | demo | +220.5 | 3229 | +3.94 | 24.0 | 347 | +2.12 ✓ |
| keltner_breakout@v13 | demo | +319.0 | 3230 | +3.87 | 16.5 | 592 | +1.45 ✓ |
| tokyo_fix_gotobi@v5 | demo | +95.4 | 3121 | +3.79 | 36.4 | 1544 | +2.10 ✓ |
| xauusd_h4_donchian@v8 | demo | +64.7 | 3107 | +3.74 | 30.0 | 1317 | +1.80 ✓ |
| index_orb@v5 | demo | +247.6 | 3103 | +3.21 | 21.1 | 402 | +1.35 ✓ |
| ger40_h1_dual_ma_long_trend@v6 | demo | +119.5 | 3036 | +3.01 | 27.3 | 889 | +1.01 |
| tokyo_fix_gotobi_fade@v1 | candidate | +213.8 | 3121 | +4.04 | 22.0 | 1402 | -0.10 |
| xauusd_h4_breakout_ema@v4 | candidate | +60.1 | 3107 | +3.37 | 32.4 | 1303 | -0.82 |
| eu_close_selloff_continuation_f@v6 | candidate | +67.9 | 3103 | +2.42 | 20.6 | 556 | +0.49 |
| gold_friday_calendar_long@v3 | candidate | +31.0 | 3107 | +2.28 | 26.5 | 595 | +0.06 |
| keltner_d1_trend@v7 | candidate | +156.0 | 3231 | +2.06 | 41.6 | 2051 | +0.41 |
| xrp_d1_bb_breakout_wide@v2 | candidate | +169.0 | 3335 | +1.83 | 23.0 | 859 | +0.83 |
| golden_master@v10 | candidate | +55.4 | 3107 | +1.68 | 61.0 | 2245 | -0.59 |
| usdjpy_spx_selloff_rebound@v1 | candidate | +42.8 | 3121 | +1.36 | 46.5 | 2115 | +0.18 |

## The marginal test (10Y)

Each candidate against the demo book (6 members, score +8.34), each demo member against the other demo members (leave one out): the book's swing score without → with it, every member at equal swing; **gain** = the paired daily gain of the book with it at equal swing in standard errors, **years** = the share of years it did at least as well. decide.book_marginal: a gain ≥ 1.3 se on ≥ 100 trades. **BH** = still a discovery by Benjamini-Hochberg at q 0.1 over all 14 tested together. Information for the Inventor: nothing joins or leaves the demo here.

**Raise the demo book by ≥ 1.3 se:** none (0 of 8 candidates).

| # | version | role | book without → with | gain (se) | years | gate | BH |
|---|---|---|---|---|---|---|---|
| 1 | supertrend_ema200_trend@v13 | demo | +7.49 → +8.34 | +2.12 | 64% | pass | no |
| 2 | tokyo_fix_gotobi@v5 | demo | +7.52 → +8.34 | +2.10 | 64% | pass | no |
| 3 | xauusd_h4_donchian@v8 | demo | +7.64 → +8.34 | +1.80 | 55% | pass | no |
| 4 | keltner_breakout@v13 | demo | +7.77 → +8.34 | +1.45 | 64% | pass | no |
| 5 | index_orb@v5 | demo | +7.81 → +8.34 | +1.35 | 45% | pass | no |
| 6 | ger40_h1_dual_ma_long_trend@v6 | demo | +7.95 → +8.34 | +1.01 | 64% | fail | no |
| 7 | xrp_d1_bb_breakout_wide@v2 | candidate | +8.34 → +8.41 | +0.83 | 45% | fail | no |
| 8 | eu_close_selloff_continuation_f@v6 | candidate | +8.34 → +8.52 | +0.49 | 36% | fail | no |
| 9 | keltner_d1_trend@v7 | candidate | +8.34 → +8.49 | +0.41 | 55% | fail | no |
| 10 | usdjpy_spx_selloff_rebound@v1 | candidate | +8.34 → +8.41 | +0.18 | 64% | fail | no |
| 11 | gold_friday_calendar_long@v3 | candidate | +8.34 → +8.36 | +0.06 | 45% | fail | no |
| 12 | tokyo_fix_gotobi_fade@v1 | candidate | +8.34 → +8.31 | -0.10 | 36% | fail | no |
| 13 | golden_master@v10 | candidate | +8.34 → +8.14 | -0.59 | 36% | fail | no |
| 14 | xauusd_h4_breakout_ema@v4 | candidate | +8.34 → +8.09 | -0.82 | 36% | fail | no |

## The book's exam (10Y)

Each book at equal swing and with the risk book's **hrp** weights (full sample, research/risk.py). **Placebo**: every member's daily R given a random sign day by day, 1000 books: the real swing score must beat 95% of them (q95 = the placebo's line). **Worst drawdown**: the deepest fall in the book's own daily sd, from its high to the day it made a new one (days). **The years the trend fell** (2018, 2020, 2021, 2022): the book's swing score in each and in all together. The Researcher decides from it whether hrp replaces equal swing; nothing is sized here.

**The demo book** (6 members):

- Placebo: equal_swing +8.34 vs q95 +1.63, beats 100.0%, p 0.001, **pass**; hrp +7.34 vs q95 +1.72, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 17.9 sd, 2019-08-25 → 2020-01-07, **135 days** (longest under water 288); hrp 20.8 sd, 2020-08-10 → 2021-11-05, **452 days** (longest under water 451).
- The years the trend fell: equal_swing 2018 +1.14, 2020 +3.13, 2021 +2.21, 2022 +1.22, all **+4.04**; hrp 2018 +0.48, 2020 +1.99, 2021 +1.77, 2022 +1.77, all **+3.05**.

**The wide book** (14 members):

- Placebo: equal_swing +9.09 vs q95 +1.59, beats 100.0%, p 0.001, **pass**; hrp +6.73 vs q95 +1.63, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 19.8 sd, 2019-08-25 → 2020-02-19, **178 days** (longest under water 222); hrp 14.9 sd, 2019-09-24 → 2020-02-19, **148 days** (longest under water 329).
- The years the trend fell: equal_swing 2018 +1.38, 2020 +2.67, 2021 +2.24, 2022 +2.24, all **+4.31**; hrp 2018 +1.62, 2020 +2.09, 2021 +0.86, 2022 +1.67, all **+3.13**.

## 10Y

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 6 | +8.34 | +3.59 | +2.32 | 17.9 | 288 | +1066.5 |
| the wide book | 14 | +9.09 | +2.90 | +3.13 | 19.8 | 222 | +1862.5 |

**Clusters** (weekly R ≥ 0.30 or quarterly ≥ 0.40, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | ger40_h1_dual_ma_long_trend@v6, keltner_breakout@v13, xrp_d1_bb_breakout_wide@v2 | +4.92 | +2.90 | +1.69 | 20.5 | 820 | +607.4 |
| C2 | tokyo_fix_gotobi@v5, tokyo_fix_gotobi_fade@v1 | +4.05 | +3.92 | +1.03 | 27.2 | 1482 | +309.2 |
| C3 | xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +3.73 | +3.56 | +1.05 | 31.1 | 1305 | +124.7 |
| eu_close_selloff_continuation_f@v6 | 1 | +2.42 | +2.42 | +1.00 | 20.6 | 556 | +67.9 |
| gold_friday_calendar_long@v3 | 1 | +2.28 | +2.28 | +1.00 | 26.5 | 595 | +31.0 |
| golden_master@v10 | 1 | +1.68 | +1.68 | +1.00 | 61.0 | 2245 | +55.4 |
| index_orb@v5 | 1 | +3.21 | +3.21 | +1.00 | 21.1 | 402 | +247.6 |
| keltner_d1_trend@v7 | 1 | +2.06 | +2.06 | +1.00 | 41.6 | 2051 | +156.0 |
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
| the wide book | 14 | +2.33 | +0.59 | +3.97 | 15.0 | 222 | +320.5 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | tokyo_fix_gotobi@v5, tokyo_fix_gotobi_fade@v1 | +1.49 | +1.41 | +1.06 | 18.4 | 442 | +43.9 |
| C2 | xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | -1.24 | -1.21 | - | 42.8 | 781 | -14.0 |
| eu_close_selloff_continuation_f@v6 | 1 | +1.43 | +1.43 | +1.00 | 16.4 | 463 | +23.1 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.06 | +0.06 | +1.00 | 20.4 | 286 | +1.1 |
| gold_friday_calendar_long@v3 | 1 | -0.80 | -0.80 | - | 26.0 | 308 | -4.6 |
| golden_master@v10 | 1 | -0.87 | -0.87 | - | 36.0 | 782 | -8.6 |
| index_orb@v5 | 1 | +1.75 | +1.75 | +1.00 | 16.2 | 269 | +66.9 |
| keltner_breakout@v13 | 1 | +0.88 | +0.88 | +1.00 | 14.0 | 256 | +32.9 |
| keltner_d1_trend@v7 | 1 | +1.70 | +1.70 | +1.00 | 8.7 | 159 | +62.4 |
| supertrend_ema200_trend@v13 | 1 | +1.79 | +1.79 | +1.00 | 9.0 | 224 | +48.3 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.01 | +0.01 | +1.00 | 32.1 | 644 | +0.2 |
| xrp_d1_bb_breakout_wide@v2 | 1 | +1.87 | +1.87 | +1.00 | 12.2 | 329 | +68.9 |

**One bet only here** (not over 10Y): none.

**Who lost here:** golden_master@v10 -8.6, xauusd_h4_breakout_ema@v4 -7.0, xauusd_h4_donchian@v8 -7.0, gold_friday_calendar_long@v3 -4.6.

## bear 2022

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 6 | +1.22 | +0.31 | +3.94 | 10.6 | 145 | +19.3 |
| the wide book | 14 | +2.25 | +0.27 | +8.24 | 10.5 | 155 | +80.5 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | supertrend_ema200_trend@v13, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +0.66 | +0.53 | +1.25 | 12.9 | 278 | +7.7 |
| C2 | golden_master@v10, keltner_breakout@v13 | +0.03 | -0.42 | - | 29.0 | 299 | -10.0 |
| C3 | tokyo_fix_gotobi@v5, tokyo_fix_gotobi_fade@v1 | +2.16 | +2.03 | +1.07 | 8.7 | 46 | +58.6 |
| eu_close_selloff_continuation_f@v6 | 1 | +1.73 | +1.73 | +1.00 | 8.5 | 98 | +25.1 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | -0.02 | -0.02 | - | 14.5 | 214 | -0.3 |
| gold_friday_calendar_long@v3 | 1 | -0.55 | -0.55 | - | 26.6 | 295 | -2.2 |
| index_orb@v5 | 1 | +0.97 | +0.97 | +1.00 | 11.3 | 281 | +17.4 |
| keltner_d1_trend@v7 | 1 | -0.04 | -0.04 | - | 10.4 | 159 | -1.0 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.75 | +0.75 | +1.00 | 11.2 | 102 | +7.5 |
| xrp_d1_bb_breakout_wide@v2 | 1 | -3.81 | -3.81 | - | 77.5 | 275 | -22.3 |

**One bet only here** (not over 10Y): gold_friday_calendar_long@v3 + golden_master@v10; golden_master@v10 + keltner_breakout@v13; supertrend_ema200_trend@v13 + xauusd_h4_donchian@v8.

**Who lost here:** xrp_d1_bb_breakout_wide@v2 -22.3, keltner_breakout@v13 -17.2, gold_friday_calendar_long@v3 -2.2, keltner_d1_trend@v7 -1.0, ger40_h1_dual_ma_long_trend@v6 -0.3.
