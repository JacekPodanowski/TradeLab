# RISK · 2026-10-28 00:06 UTC · risk v3

Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, 2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's weekly sd). No strategy is removed for its risk (owner, 2026-10-15); the demo book's verdict sets the demo's sizing by itself (control/sizing.yaml `mode: auto`): equal swing, with the cluster factors when `cluster` wins, with hierarchical risk parity when `hrp` wins (each cluster capped at one strategy's swing), or off.

## The demo book: 5 strategies

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: keltner_breakout@v13, supertrend_ema200_trend@v13

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.44 | +88.13 | +3.16 | +0.12 | 261 |
| equal_swing | +2.83 | +102.57 | +3.71 | +4.15 | 261 |
| cluster | +2.83 | +102.57 | +3.71 | +4.15 | 261 |
| erc | +2.87 | +103.98 | +3.90 | +4.49 | 261 |
| hrp | +2.87 | +103.69 | +5.34 | +6.71 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc | hrp |
|---|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +23.67 | +23.69 | +23.09 | +24.81 | +20.85 |
| bear 2022 | +2.52 | +5.88 | +7.30 | +6.73 | +11.34 |
| covid crash 2020-02..04 | +7.14 | +7.22 | +6.99 | +6.86 | +4.83 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| keltner_breakout@v13 | supertrend_ema200_trend@v13 | +0.14 | +0.41 | 523 |
| keltner_breakout@v13 | tokyo_fix_gotobi@v5 | +0.04 | +0.40 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v13 | +0.28 | +0.39 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v5 | +0.09 | +0.35 | 523 |
| supertrend_ema200_trend@v13 | tokyo_fix_gotobi@v5 | -0.01 | +0.24 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | supertrend_ema200_trend@v13 | +0.09 | +0.12 | 523 |
| index_orb@v5 | keltner_breakout@v13 | +0.04 | -0.12 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | index_orb@v5 | +0.02 | +0.01 | 523 |
| index_orb@v5 | supertrend_ema200_trend@v13 | +0.01 | -0.04 | 523 |
| index_orb@v5 | tokyo_fix_gotobi@v5 | -0.02 | -0.06 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): ger40_h1_dual_ma_long_trend@v6 1.15, index_orb@v5 1.15, keltner_breakout@v13 0.76, supertrend_ema200_trend@v13 0.76, tokyo_fix_gotobi@v5 1.15


**The weights** (full sample, weekly swing, each scheme scaled to a mean of 1; control/sizing.yaml takes the hrp column when hrp wins, before its monthly step and limits, and sets equal swing and cluster from each family's 10Y sd_day):

| strategy | cluster | equal_swing | hrp |
|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1.19 | 1.08 | 0.76 |
| index_orb@v5 | 0.73 | 0.66 | 0.43 |
| keltner_breakout@v13 | 0.40 | 0.55 | 0.16 |
| supertrend_ema200_trend@v13 | 0.60 | 0.82 | 0.45 |
| tokyo_fix_gotobi@v5 | 2.08 | 1.89 | 3.20 |

## The wide book: 12 strategies

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: gold_friday_calendar_long@v2, keltner_breakout@v13, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.98 | +107.95 | +3.10 | +0.84 | 261 |
| equal_swing | +3.21 | +116.03 | +3.39 | +0.52 | 261 |
| cluster | +3.24 | +117.43 | +4.00 | +1.88 | 261 |
| erc | +3.10 | +112.02 | +4.35 | -0.75 | 261 |
| hrp | +2.92 | +105.83 | +4.35 | +2.28 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc | hrp |
|---|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +22.47 | +14.85 | +22.16 | +19.00 | +22.98 |
| bear 2022 | +8.36 | +12.09 | +16.43 | +14.50 | +21.06 |
| covid crash 2020-02..04 | +8.16 | +7.96 | +7.09 | +7.28 | +4.51 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | xauusd_h4_donchian@v8 | +0.89 | +0.97 | 523 |
| keltner_breakout@v13 | gold_friday_calendar_long@v2 | +0.19 | +0.57 | 523 |
| gold_friday_calendar_long@v2 | xauusd_h4_breakout_ema@v4 | +0.21 | +0.52 | 523 |
| gold_friday_calendar_long@v2 | xauusd_h4_donchian@v8 | +0.18 | +0.46 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_breakout_ema@v4 | +0.15 | +0.41 | 523 |
| keltner_breakout@v13 | supertrend_ema200_trend@v13 | +0.14 | +0.41 | 523 |
| keltner_breakout@v13 | xauusd_h4_breakout_ema@v4 | +0.24 | +0.40 | 523 |
| keltner_breakout@v13 | tokyo_fix_gotobi@v5 | +0.04 | +0.40 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v13 | +0.28 | +0.39 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_donchian@v8 | +0.18 | +0.37 | 523 |
| golden_master@v10 | xauusd_h4_breakout_ema@v4 | +0.17 | +0.37 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v5 | +0.09 | +0.35 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): eu_close_selloff_continuation_f@v6 1.35, ger40_h1_dual_ma_long_trend@v6 1.35, gold_friday_calendar_long@v2 0.48, golden_master@v10 1.35, index_orb@v5 1.35, keltner_breakout@v13 0.48, keltner_d1_trend@v4 1.35, supertrend_ema200_trend@v13 1.35, tokyo_fix_gotobi@v5 1.35, usdjpy_spx_selloff_rebound@v1 1.35, xauusd_h4_breakout_ema@v4 0.48, xauusd_h4_donchian@v8 0.48
