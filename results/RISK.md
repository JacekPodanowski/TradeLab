# RISK · 2026-10-20 00:08 UTC · risk v2

Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, 2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's weekly sd). No strategy is removed for its risk (owner, 2026-10-15); the demo book's verdict sets the demo's sizing by itself (control/sizing.yaml `mode: auto`): equal swing, with the cluster factors when `cluster` wins, or off.

## The demo book: 7 strategies

**Verdict:** equal_swing: Sharpe +3.23 vs +2.82, worst drawdown 3.65 vs 3.71, worst 52 weeks +2.79 vs +1.47 (equal R), at the same swing, on the half its weights never saw.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: keltner_breakout@v13, supertrend_ema200_trend@v13
- one bet: xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.82 | +102.21 | +3.71 | +1.47 | 261 |
| equal_swing | +3.23 | +117.08 | +3.65 | +2.79 | 261 |
| cluster | +3.28 | +118.72 | +4.45 | +5.82 | 261 |
| erc | +3.28 | +118.84 | +4.05 | +4.01 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc |
|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +20.94 | +13.32 | +17.13 | +16.59 |
| bear 2022 | +4.00 | +6.04 | +7.59 | +7.27 |
| covid crash 2020-02..04 | +8.57 | +10.59 | +9.77 | +9.97 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | xauusd_h4_donchian@v8 | +0.89 | +0.97 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_breakout_ema@v4 | +0.15 | +0.41 | 523 |
| keltner_breakout@v13 | supertrend_ema200_trend@v13 | +0.14 | +0.41 | 523 |
| keltner_breakout@v13 | xauusd_h4_breakout_ema@v4 | +0.24 | +0.40 | 523 |
| keltner_breakout@v13 | tokyo_fix_gotobi@v1 | +0.04 | +0.40 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v13 | +0.28 | +0.39 | 523 |
| supertrend_ema200_trend@v13 | xauusd_h4_donchian@v8 | +0.18 | +0.37 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v1 | +0.08 | +0.33 | 523 |
| keltner_breakout@v13 | xauusd_h4_donchian@v8 | +0.25 | +0.31 | 523 |
| tokyo_fix_gotobi@v1 | xauusd_h4_breakout_ema@v4 | +0.02 | +0.27 | 523 |
| supertrend_ema200_trend@v13 | tokyo_fix_gotobi@v1 | -0.02 | +0.26 | 523 |
| tokyo_fix_gotobi@v1 | xauusd_h4_donchian@v8 | +0.03 | +0.25 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): ger40_h1_dual_ma_long_trend@v6 1.36, index_orb@v5 1.36, keltner_breakout@v13 0.90, supertrend_ema200_trend@v13 0.90, tokyo_fix_gotobi@v1 1.36, xauusd_h4_breakout_ema@v4 0.70, xauusd_h4_donchian@v8 0.70


## The wide book: 25 strategies

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: gold_h4_donchian_2r@v1, h_ichimoku_tk_cloud@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8
- one bet: ichimoku_gold_breakout@v1, supertrend_ema200_trend@v13, williams_r_trend_pullback@v1
- one bet: envelope_reversion_index@v1, volatility_regime_momentum@v1
- one bet: ger40_four_ema_long@v2, tokyo_fix_gotobi@v1
- one bet: keltner_breakout@v13, xrp_d1_bb_breakout_wide@v1
- one bet: stoch_daily_breakout_xauusd_h1@v1, xauusd_d1_regime_pullback@v1

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.77 | +100.21 | +7.73 | -1.48 | 261 |
| equal_swing | +2.93 | +106.10 | +7.45 | -1.51 | 261 |
| cluster | +2.92 | +105.69 | +8.42 | -0.78 | 261 |
| erc | +2.96 | +106.99 | +7.56 | -0.66 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc |
|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +19.09 | +8.37 | +12.47 | +13.00 |
| bear 2022 | +4.26 | +2.98 | +4.54 | +4.16 |
| covid crash 2020-02..04 | +9.89 | +4.63 | +2.49 | +3.50 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | xauusd_h4_donchian@v8 | +0.89 | +0.97 | 523 |
| xauusd_h4_donchian@v8 | gold_h4_donchian_2r@v1 | +0.58 | +0.70 | 523 |
| xauusd_h4_breakout_ema@v4 | gold_h4_donchian_2r@v1 | +0.54 | +0.68 | 523 |
| xauusd_h4_breakout_ema@v4 | h_ichimoku_tk_cloud@v1 | +0.09 | +0.58 | 523 |
| xauusd_h4_donchian@v8 | xauusd_d1_regime_pullback@v1 | +0.16 | +0.54 | 523 |
| ichimoku_gold_breakout@v1 | williams_r_trend_pullback@v1 | +0.12 | +0.53 | 523 |
| xauusd_h4_breakout_ema@v4 | stoch_daily_breakout_xauusd_h1@v1 | +0.36 | +0.51 | 523 |
| xauusd_h4_donchian@v8 | h_ichimoku_tk_cloud@v1 | +0.10 | +0.51 | 523 |
| keltner_breakout@v13 | xrp_d1_bb_breakout_wide@v1 | +0.16 | +0.50 | 516 |
| stoch_daily_breakout_xauusd_h1@v1 | williams_r_trend_pullback@v1 | +0.16 | +0.49 | 523 |
| tokyo_fix_gotobi@v1 | ger40_four_ema_long@v2 | +0.06 | +0.49 | 523 |
| xauusd_h4_breakout_ema@v4 | xauusd_d1_regime_pullback@v1 | +0.15 | +0.48 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): bb_rsi_mean_reversion_h4@v2 1.47, envelope_reversion_index@v1 0.91, ger40_four_ema_long@v2 1.01, ger40_h1_dual_ma_long_trend@v6 1.47, ger40_late_lunch_long@v1 1.47, gold_friday_calendar_long@v1 1.47, gold_h4_donchian_2r@v1 0.50, golden_master@v10 1.47, h_ichimoku_tk_cloud@v1 0.50, ichimoku_gold_breakout@v1 0.73, index_orb@v5 1.47, keltner_breakout@v13 0.97, keltner_d1_trend@v4 1.47, nas100_macd_session@v3 1.47, stoch_daily_breakout_xauusd_h1@v1 1.01, supertrend_ema200_trend@v13 0.73, tokyo_fix_gotobi@v1 1.01, usdjpy_spx_selloff_rebound@v1 1.47, volatility_regime_momentum@v1 0.91, vwap_trend_pullback@v1 1.47, williams_r_trend_pullback@v1 0.73, xauusd_d1_regime_pullback@v1 1.01, xauusd_h4_breakout_ema@v4 0.50, xauusd_h4_donchian@v8 0.50, xrp_d1_bb_breakout_wide@v1 0.97
