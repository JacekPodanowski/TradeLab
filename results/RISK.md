# RISK · 2026-10-29 00:08 UTC · risk v3

Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, 2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's weekly sd). No strategy is removed for its risk (owner, 2026-10-15); the demo book's verdict sets the demo's sizing by itself (control/sizing.yaml `mode: auto`): equal swing, with the cluster factors when `cluster` wins, with hierarchical risk parity when `hrp` wins (each cluster capped at one strategy's swing), or off.

## The demo book: 6 strategies

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: keltner_breakout@v13, supertrend_ema200_trend@v13

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.59 | +93.89 | +3.36 | +0.23 | 261 |
| equal_swing | +3.23 | +116.94 | +3.71 | +4.10 | 261 |
| cluster | +3.24 | +117.16 | +3.97 | +5.25 | 261 |
| erc | +3.25 | +117.50 | +3.83 | +4.47 | 261 |
| hrp | +3.27 | +118.52 | +5.22 | +7.25 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc | hrp |
|---|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +22.11 | +18.26 | +17.09 | +19.46 | +10.26 |
| bear 2022 | +2.78 | +6.15 | +7.42 | +7.15 | +9.90 |
| covid crash 2020-02..04 | +7.85 | +9.16 | +9.25 | +8.81 | +8.54 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| keltner_breakout@v13 | supertrend_ema200_trend@v13 | +0.14 | +0.41 | 523 |
| keltner_breakout@v13 | tokyo_fix_gotobi@v5 | +0.04 | +0.40 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v13 | +0.28 | +0.39 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_donchian@v8 | +0.18 | +0.37 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v5 | +0.09 | +0.35 | 523 |
| keltner_breakout@v13 | xauusd_h4_donchian@v8 | +0.25 | +0.31 | 523 |
| tokyo_fix_gotobi@v5 | xauusd_h4_donchian@v8 | +0.03 | +0.27 | 523 |
| supertrend_ema200_trend@v13 | tokyo_fix_gotobi@v5 | -0.01 | +0.24 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | xauusd_h4_donchian@v8 | +0.00 | +0.19 | 523 |
| index_orb@v5 | xauusd_h4_donchian@v8 | +0.03 | +0.14 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | supertrend_ema200_trend@v13 | +0.09 | +0.12 | 523 |
| index_orb@v5 | keltner_breakout@v13 | +0.04 | -0.12 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): ger40_h1_dual_ma_long_trend@v6 1.14, index_orb@v5 1.14, keltner_breakout@v13 0.75, supertrend_ema200_trend@v13 0.75, tokyo_fix_gotobi@v5 1.14, xauusd_h4_donchian@v8 1.14


**The weights** (full sample, weekly swing, each scheme scaled to a mean of 1; control/sizing.yaml takes the hrp column when hrp wins, before its monthly step and limits, and sets equal swing and cluster from each family's 10Y sd_day):

| strategy | cluster | equal_swing | hrp |
|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 0.91 | 0.85 | 0.43 |
| index_orb@v5 | 0.56 | 0.52 | 0.25 |
| keltner_breakout@v13 | 0.30 | 0.43 | 0.09 |
| supertrend_ema200_trend@v13 | 0.46 | 0.65 | 0.28 |
| tokyo_fix_gotobi@v5 | 1.58 | 1.49 | 1.91 |
| xauusd_h4_donchian@v8 | 2.19 | 2.06 | 3.04 |

## The wide book: 13 strategies

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: gold_friday_calendar_long@v3, keltner_breakout@v13
- one bet: tokyo_fix_gotobi@v5, tokyo_fix_gotobi_fade@v1
- one bet: xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +3.33 | +120.71 | +3.51 | +5.25 | 261 |
| equal_swing | +3.52 | +127.52 | +3.68 | +6.26 | 261 |
| cluster | +3.27 | +118.50 | +4.14 | +4.74 | 261 |
| erc | +3.35 | +121.10 | +4.05 | +5.37 | 261 |
| hrp | +2.47 | +89.27 | +5.55 | +0.83 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc | hrp |
|---|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +23.47 | +15.69 | +19.14 | +18.38 | +18.12 |
| bear 2022 | +10.21 | +11.84 | +11.32 | +12.49 | +13.51 |
| covid crash 2020-02..04 | +8.52 | +8.85 | +8.49 | +8.59 | +7.17 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_donchian@v8 | xauusd_h4_breakout_ema@v4 | +0.89 | +0.97 | 523 |
| tokyo_fix_gotobi@v5 | tokyo_fix_gotobi_fade@v1 | +0.87 | +0.90 | 523 |
| keltner_breakout@v13 | gold_friday_calendar_long@v3 | +0.15 | +0.45 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_breakout_ema@v4 | +0.15 | +0.41 | 523 |
| keltner_breakout@v13 | supertrend_ema200_trend@v13 | +0.14 | +0.41 | 523 |
| keltner_breakout@v13 | xauusd_h4_breakout_ema@v4 | +0.24 | +0.40 | 523 |
| keltner_breakout@v13 | tokyo_fix_gotobi@v5 | +0.04 | +0.40 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v13 | +0.28 | +0.39 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_donchian@v8 | +0.18 | +0.37 | 523 |
| golden_master@v10 | xauusd_h4_breakout_ema@v4 | +0.17 | +0.37 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi_fade@v1 | +0.07 | +0.36 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v5 | +0.09 | +0.35 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): eu_close_selloff_continuation_f@v6 1.32, ger40_h1_dual_ma_long_trend@v6 1.32, gold_friday_calendar_long@v3 0.87, golden_master@v10 1.32, index_orb@v5 1.32, keltner_breakout@v13 0.87, keltner_d1_trend@v6 1.32, supertrend_ema200_trend@v13 1.32, tokyo_fix_gotobi@v5 0.68, tokyo_fix_gotobi_fade@v1 0.68, usdjpy_spx_selloff_rebound@v1 1.32, xauusd_h4_breakout_ema@v4 0.68, xauusd_h4_donchian@v8 0.68
