# RISK · 2026-10-27 00:02 UTC · risk v3

Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, 2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's weekly sd). No strategy is removed for its risk (owner, 2026-10-15); the demo book's verdict sets the demo's sizing by itself (control/sizing.yaml `mode: auto`): equal swing, with the cluster factors when `cluster` wins, with hierarchical risk parity when `hrp` wins (each cluster capped at one strategy's swing), or off.

## The demo book: 7 strategies

**Verdict:** equal_swing: Sharpe +3.28 vs +2.72, worst drawdown 3.02 vs 3.20, worst 52 weeks +2.84 vs +0.34 (equal R), at the same swing, on the half its weights never saw.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: keltner_breakout@v13, supertrend_ema200_trend@v13
- one bet: xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.72 | +98.33 | +3.20 | +0.34 | 261 |
| equal_swing | +3.28 | +118.85 | +3.02 | +2.84 | 261 |
| cluster | +3.33 | +120.60 | +4.13 | +5.61 | 261 |
| erc | +3.33 | +120.41 | +3.32 | +3.97 | 261 |
| hrp | +3.28 | +118.83 | +5.11 | +6.90 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc | hrp |
|---|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +20.44 | +13.27 | +17.05 | +16.52 | +17.52 |
| bear 2022 | +2.98 | +5.93 | +7.44 | +7.10 | +11.36 |
| covid crash 2020-02..04 | +8.69 | +10.57 | +9.74 | +9.94 | +7.21 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | xauusd_h4_donchian@v8 | +0.89 | +0.97 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_breakout_ema@v4 | +0.15 | +0.41 | 523 |
| keltner_breakout@v13 | supertrend_ema200_trend@v13 | +0.14 | +0.41 | 523 |
| keltner_breakout@v13 | xauusd_h4_breakout_ema@v4 | +0.24 | +0.40 | 523 |
| keltner_breakout@v13 | tokyo_fix_gotobi@v5 | +0.04 | +0.40 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v13 | +0.28 | +0.39 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_donchian@v8 | +0.18 | +0.37 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v5 | +0.09 | +0.35 | 523 |
| keltner_breakout@v13 | xauusd_h4_donchian@v8 | +0.25 | +0.31 | 523 |
| tokyo_fix_gotobi@v5 | xauusd_h4_breakout_ema@v4 | +0.03 | +0.28 | 523 |
| tokyo_fix_gotobi@v5 | xauusd_h4_donchian@v8 | +0.03 | +0.27 | 523 |
| supertrend_ema200_trend@v13 | tokyo_fix_gotobi@v5 | -0.01 | +0.24 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): ger40_h1_dual_ma_long_trend@v6 1.36, index_orb@v5 1.36, keltner_breakout@v13 0.90, supertrend_ema200_trend@v13 0.90, tokyo_fix_gotobi@v5 1.36, xauusd_h4_breakout_ema@v4 0.70, xauusd_h4_donchian@v8 0.70


**The weights** (full sample, weekly swing, each scheme scaled to a mean of 1; control/sizing.yaml takes the hrp column when hrp wins, before its monthly step and limits, and sets equal swing and cluster from each family's 10Y sd_day):

| strategy | cluster | equal_swing | hrp |
|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1.05 | 0.75 | 0.76 |
| index_orb@v5 | 0.65 | 0.46 | 0.45 |
| keltner_breakout@v13 | 0.35 | 0.38 | 0.16 |
| supertrend_ema200_trend@v13 | 0.53 | 0.57 | 0.49 |
| tokyo_fix_gotobi@v5 | 1.84 | 1.30 | 3.27 |
| xauusd_h4_breakout_ema@v4 | 1.27 | 1.75 | 0.90 |
| xauusd_h4_donchian@v8 | 1.31 | 1.80 | 0.96 |

## The wide book: 15 strategies

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: w52wh_long@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8
- one bet: keltner_breakout@v13, nas100_macd_session@v3

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +3.01 | +109.08 | +3.16 | +5.30 | 261 |
| equal_swing | +3.37 | +121.81 | +3.83 | +8.42 | 261 |
| cluster | +3.38 | +122.44 | +3.77 | +8.92 | 261 |
| erc | +3.28 | +118.79 | +4.14 | +9.01 | 261 |
| hrp | +2.78 | +100.63 | +4.54 | +7.90 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc | hrp |
|---|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +24.63 | +20.14 | +25.01 | +25.02 | +22.51 |
| bear 2022 | +7.22 | +13.21 | +15.43 | +15.14 | +18.51 |
| covid crash 2020-02..04 | +6.24 | +3.91 | +2.48 | +2.83 | -4.34 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | xauusd_h4_donchian@v8 | +0.89 | +0.97 | 523 |
| keltner_breakout@v13 | nas100_macd_session@v3 | +0.09 | +0.43 | 523 |
| keltner_breakout@v13 | crypto_donchian_trend@v4 | +0.02 | +0.43 | 459 |
| xauusd_h4_breakout_ema@v4 | w52wh_long@v1 | +0.06 | +0.43 | 523 |
| xauusd_h4_donchian@v8 | w52wh_long@v1 | -0.00 | +0.43 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_breakout_ema@v4 | +0.15 | +0.41 | 523 |
| keltner_breakout@v13 | supertrend_ema200_trend@v13 | +0.14 | +0.41 | 523 |
| keltner_breakout@v13 | xauusd_h4_breakout_ema@v4 | +0.24 | +0.40 | 523 |
| keltner_breakout@v13 | tokyo_fix_gotobi@v5 | +0.04 | +0.40 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v13 | +0.28 | +0.39 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_donchian@v8 | +0.18 | +0.37 | 523 |
| xauusd_h4_breakout_ema@v4 | golden_master@v10 | +0.17 | +0.37 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): band_ibs_daily_reversion@v1 1.23, crypto_donchian_trend@v4 1.23, eu_close_selloff_continuation_f@v5 1.23, ger40_h1_dual_ma_long_trend@v6 1.23, gold_friday_calendar_long@v1 1.23, golden_master@v10 1.23, h_turnaround_tuesday@v1 1.23, index_orb@v5 1.23, keltner_breakout@v13 0.83, nas100_macd_session@v3 0.83, supertrend_ema200_trend@v13 1.23, tokyo_fix_gotobi@v5 1.23, w52wh_long@v1 0.55, xauusd_h4_breakout_ema@v4 0.55, xauusd_h4_donchian@v8 0.55
