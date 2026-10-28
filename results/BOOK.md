# BOOK · 2026-10-28 00:06 UTC · book v3

The book's map (PLAN.md direction 11 parts 1-3 and 5; research/book.py; managed by the Researcher): every trading version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = the members' R summed. **marginal** = the marginal test's gain in standard errors (below). Information only: nothing is chosen or sized here.

## The members: 12 (5 on the demo, 7 other candidates)

| version | role | 10Y R | days | score | drawdown | under water | marginal |
|---|---|---|---|---|---|---|---|
| supertrend_ema200_trend@v13 | demo | +220.5 | 3229 | +3.94 | 24.0 | 347 | +2.06 ✓ |
| keltner_breakout@v13 | demo | +319.0 | 3230 | +3.87 | 16.5 | 592 | +1.82 ✓ |
| tokyo_fix_gotobi@v5 | demo | +95.4 | 3121 | +3.79 | 36.4 | 1544 | +2.13 ✓ |
| index_orb@v5 | demo | +247.6 | 3103 | +3.21 | 21.1 | 402 | +1.38 ✓ |
| ger40_h1_dual_ma_long_trend@v6 | demo | +119.5 | 3036 | +3.01 | 27.3 | 889 | +0.95 |
| xauusd_h4_donchian@v8 | candidate | +64.7 | 3107 | +3.74 | 30.0 | 1317 | +1.80 ✓ |
| xauusd_h4_breakout_ema@v4 | candidate | +60.1 | 3107 | +3.37 | 32.4 | 1303 | +1.49 ✓ |
| eu_close_selloff_continuation_f@v6 | candidate | +67.9 | 3103 | +2.42 | 20.6 | 556 | +0.49 |
| golden_master@v10 | candidate | +55.4 | 3107 | +1.68 | 61.0 | 2245 | -0.12 |
| usdjpy_spx_selloff_rebound@v1 | candidate | +42.8 | 3121 | +1.36 | 46.5 | 2115 | +0.07 |
| gold_friday_calendar_long@v2 | candidate | +13.6 | 3107 | +1.29 | 27.3 | 1337 | -0.76 |
| keltner_d1_trend@v4 | candidate | +21.5 | 3231 | +0.73 | 52.5 | 2569 | -0.82 |

## The marginal test (10Y)

Each candidate against the demo book (5 members, score +7.64), each demo member against the other demo members (leave one out): the book's swing score without → with it, every member at equal swing; **gain** = the paired daily gain of the book with it at equal swing in standard errors, **years** = the share of years it did at least as well. decide.book_marginal: a gain ≥ 1.3 se on ≥ 100 trades. **BH** = still a discovery by Benjamini-Hochberg at q 0.1 over all 12 tested together. Information for the Researcher: nothing joins or leaves the demo here.

**Raise the demo book by ≥ 1.3 se:** xauusd_h4_donchian@v8 (+1.80), xauusd_h4_breakout_ema@v4 (+1.49) (2 of 7 candidates).

| # | version | role | book without → with | gain (se) | years | gate | BH |
|---|---|---|---|---|---|---|---|
| 1 | tokyo_fix_gotobi@v5 | demo | +6.70 → +7.64 | +2.13 | 64% | pass | no |
| 2 | supertrend_ema200_trend@v13 | demo | +6.72 → +7.64 | +2.06 | 55% | pass | no |
| 3 | keltner_breakout@v13 | demo | +6.83 → +7.64 | +1.82 | 64% | pass | no |
| 4 | xauusd_h4_donchian@v8 | candidate | +7.64 → +8.34 | +1.80 | 55% | pass | no |
| 5 | xauusd_h4_breakout_ema@v4 | candidate | +7.64 → +8.22 | +1.49 | 55% | pass | no |
| 6 | index_orb@v5 | demo | +7.04 → +7.64 | +1.38 | 55% | pass | no |
| 7 | ger40_h1_dual_ma_long_trend@v6 | demo | +7.23 → +7.64 | +0.95 | 64% | fail | no |
| 8 | eu_close_selloff_continuation_f@v6 | candidate | +7.64 → +7.83 | +0.49 | 36% | fail | no |
| 9 | usdjpy_spx_selloff_rebound@v1 | candidate | +7.64 → +7.66 | +0.07 | 64% | fail | no |
| 10 | golden_master@v10 | candidate | +7.64 → +7.59 | -0.12 | 45% | fail | no |
| 11 | gold_friday_calendar_long@v2 | candidate | +7.64 → +7.34 | -0.76 | 36% | fail | no |
| 12 | keltner_d1_trend@v4 | candidate | +7.64 → +7.30 | -0.82 | 45% | fail | no |

## The book's exam (10Y)

Each book at equal swing and with the risk book's **hrp** weights (full sample, research/risk.py). **Placebo**: every member's daily R given a random sign day by day, 1000 books: the real swing score must beat 95% of them (q95 = the placebo's line). **Worst drawdown**: the deepest fall in the book's own daily sd, from its high to the day it made a new one (days). **The years the trend fell** (2018, 2020, 2021, 2022): the book's swing score in each and in all together. The Researcher decides from it whether hrp replaces equal swing; nothing is sized here.

**The demo book** (5 members):

- Placebo: equal_swing +7.64 vs q95 +1.58, beats 100.0%, p 0.001, **pass**; hrp +6.66 vs q95 +1.53, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 12.8 sd, 2019-08-13 → 2020-01-07, **147 days** (longest under water 288); hrp 17.4 sd, 2023-05-19 → 2023-10-25, **159 days** (longest under water 339).
- The years the trend fell: equal_swing 2018 +1.23, 2020 +3.18, 2021 +2.35, 2022 +1.08, all **+4.08**; hrp 2018 +0.66, 2020 +2.27, 2021 +2.25, 2022 +1.69, all **+3.39**.

**The wide book** (12 members):

- Placebo: equal_swing +8.05 vs q95 +1.68, beats 100.0%, p 0.001, **pass**; hrp +6.65 vs q95 +1.58, beats 100.0%, p 0.001, **pass**.
- Worst drawdown: equal_swing 28.2 sd, 2019-01-25 → 2020-02-21, **392 days** (longest under water 431); hrp 23.1 sd, 2019-01-25 → 2020-04-09, **440 days** (longest under water 439).
- The years the trend fell: equal_swing 2018 +2.07, 2020 +2.42, 2021 +1.53, 2022 +2.19, all **+4.13**; hrp 2018 +2.47, 2020 +1.36, 2021 +1.14, 2022 +2.71, all **+3.91**.

## 10Y

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 5 | +7.64 | +3.57 | +2.14 | 12.8 | 288 | +1001.9 |
| the wide book | 12 | +8.05 | +2.70 | +2.98 | 28.2 | 431 | +1327.7 |

**Clusters** (weekly R ≥ 0.30 or quarterly ≥ 0.40, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | gold_friday_calendar_long@v2, keltner_breakout@v13, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +4.62 | +3.07 | +1.51 | 27.4 | 1170 | +457.2 |
| eu_close_selloff_continuation_f@v6 | 1 | +2.42 | +2.42 | +1.00 | 20.6 | 556 | +67.9 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +3.01 | +3.01 | +1.00 | 27.3 | 889 | +119.5 |
| golden_master@v10 | 1 | +1.68 | +1.68 | +1.00 | 61.0 | 2245 | +55.4 |
| index_orb@v5 | 1 | +3.21 | +3.21 | +1.00 | 21.1 | 402 | +247.6 |
| keltner_d1_trend@v4 | 1 | +0.73 | +0.73 | +1.00 | 52.5 | 2569 | +21.5 |
| supertrend_ema200_trend@v13 | 1 | +3.94 | +3.94 | +1.00 | 24.0 | 347 | +220.5 |
| tokyo_fix_gotobi@v5 | 1 | +3.79 | +3.79 | +1.00 | 36.4 | 1544 | +95.4 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +1.36 | +1.36 | +1.00 | 46.5 | 2115 | +42.8 |

**The demo's weekly correlation over 10Y** (quarterly in brackets):

| | ger40_h1_dual_ma_long_trend | index_orb | keltner_breakout | supertrend_ema200_trend | tokyo_fix_gotobi |
|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.02 (+0.01) | +0.28 (+0.39) | +0.09 (+0.12) | +0.09 (+0.35) |
| index_orb@v5 | +0.02 (+0.01) | 1 | +0.04 (-0.12) | +0.01 (-0.04) | -0.02 (-0.06) |
| keltner_breakout@v13 | +0.28 (+0.39) | +0.04 (-0.12) | 1 | +0.14 (+0.41) | +0.04 (+0.40) |
| supertrend_ema200_trend@v13 | +0.09 (+0.12) | +0.01 (-0.04) | +0.14 (+0.41) | 1 | -0.01 (+0.24) |
| tokyo_fix_gotobi@v5 | +0.09 (+0.35) | -0.02 (-0.06) | +0.04 (+0.40) | -0.01 (+0.24) | 1 |

## gold fall 2020-08..2022-09

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 5 | +2.46 | +1.15 | +2.14 | 8.4 | 124 | +161.1 |
| the wide book | 12 | +1.68 | +0.34 | +4.94 | 17.1 | 431 | +177.0 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | -1.24 | -1.21 | - | 42.8 | 781 | -14.0 |
| eu_close_selloff_continuation_f@v6 | 1 | +1.43 | +1.43 | +1.00 | 16.4 | 463 | +23.1 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | +0.06 | +0.06 | +1.00 | 20.4 | 286 | +1.1 |
| gold_friday_calendar_long@v2 | 1 | -0.84 | -0.84 | - | 32.4 | 666 | -2.5 |
| golden_master@v10 | 1 | -0.87 | -0.87 | - | 36.0 | 782 | -8.6 |
| index_orb@v5 | 1 | +1.75 | +1.75 | +1.00 | 16.2 | 269 | +66.9 |
| keltner_breakout@v13 | 1 | +0.88 | +0.88 | +1.00 | 14.0 | 256 | +32.9 |
| keltner_d1_trend@v4 | 1 | +1.04 | +1.04 | +1.00 | 12.8 | 217 | +17.6 |
| supertrend_ema200_trend@v13 | 1 | +1.79 | +1.79 | +1.00 | 9.0 | 224 | +48.3 |
| tokyo_fix_gotobi@v5 | 1 | +1.25 | +1.25 | +1.00 | 18.2 | 442 | +11.9 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.01 | +0.01 | +1.00 | 32.1 | 644 | +0.2 |

**One bet only here** (not over 10Y): none.

**Who lost here:** golden_master@v10 -8.6, xauusd_h4_breakout_ema@v4 -7.0, xauusd_h4_donchian@v8 -7.0, gold_friday_calendar_long@v2 -2.5.

## bear 2022

| book | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| the demo book | 5 | +1.09 | +0.24 | +4.48 | 10.8 | 145 | +17.0 |
| the wide book | 12 | +2.20 | +0.48 | +4.56 | 7.0 | 81 | +66.4 |

**Clusters** (weekly R in the window ≥ 0.30 over ≥ 26 weeks, average linkage; singletons are their own bet):

| cluster | members | score | mean | gain | drawdown | under water | R |
|---|---|---|---|---|---|---|---|
| C1 | gold_friday_calendar_long@v2, golden_master@v10, keltner_breakout@v13 | -0.18 | -0.46 | - | 33.3 | 299 | -10.7 |
| C2 | supertrend_ema200_trend@v13, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8 | +0.66 | +0.53 | +1.25 | 12.9 | 278 | +7.7 |
| eu_close_selloff_continuation_f@v6 | 1 | +1.73 | +1.73 | +1.00 | 8.5 | 98 | +25.1 |
| ger40_h1_dual_ma_long_trend@v6 | 1 | -0.02 | -0.02 | - | 14.5 | 214 | -0.3 |
| index_orb@v5 | 1 | +0.97 | +0.97 | +1.00 | 11.3 | 281 | +17.4 |
| keltner_d1_trend@v4 | 1 | +0.47 | +0.47 | +1.00 | 9.9 | 120 | +5.6 |
| tokyo_fix_gotobi@v5 | 1 | +1.67 | +1.67 | +1.00 | 9.6 | 97 | +14.1 |
| usdjpy_spx_selloff_rebound@v1 | 1 | +0.75 | +0.75 | +1.00 | 11.2 | 102 | +7.5 |

**One bet only here** (not over 10Y): gold_friday_calendar_long@v2 + golden_master@v10; golden_master@v10 + keltner_breakout@v13; supertrend_ema200_trend@v13 + xauusd_h4_donchian@v8.

**Who lost here:** keltner_breakout@v13 -17.2, gold_friday_calendar_long@v2 -0.7, ger40_h1_dual_ma_long_trend@v6 -0.3.
