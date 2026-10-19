# RISK · 2026-10-19 00:01 UTC · risk v2

Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, 2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's weekly sd). No strategy is removed for its risk (owner, 2026-10-15); the demo book's verdict sets the demo's sizing by itself (control/sizing.yaml `mode: auto`): equal swing, with the cluster factors when `cluster` wins, or off.

## The demo book: 5 strategies

**Verdict:** cluster: Sharpe +2.55 vs +2.20, worst drawdown 4.76 vs 4.89, worst 52 weeks +3.36 vs +2.80 (equal R), at the same swing, on the half its weights never saw.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: keltner_breakout@v6, supertrend_ema200_trend@v9

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.20 | +79.63 | +4.89 | +2.80 | 261 |
| equal_swing | +2.55 | +92.39 | +4.76 | +3.36 | 261 |
| cluster | +2.55 | +92.39 | +4.76 | +3.36 | 261 |
| erc | +2.60 | +94.11 | +5.06 | +3.72 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc |
|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +14.45 | +16.00 | +17.05 | +17.28 |
| bear 2022 | +4.54 | +7.38 | +8.83 | +8.12 |
| covid crash 2020-02..04 | +7.51 | +8.06 | +7.92 | +7.92 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| keltner_breakout@v6 | supertrend_ema200_trend@v9 | +0.10 | +0.48 | 523 |
| keltner_breakout@v6 | tokyo_fix_gotobi@v1 | +0.05 | +0.42 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | keltner_breakout@v6 | +0.36 | +0.36 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v1 | +0.08 | +0.33 | 523 |
| supertrend_ema200_trend@v9 | tokyo_fix_gotobi@v1 | -0.01 | +0.30 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | supertrend_ema200_trend@v9 | +0.06 | +0.18 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | index_orb@v2 | +0.08 | +0.14 | 523 |
| index_orb@v2 | tokyo_fix_gotobi@v1 | +0.06 | -0.01 | 523 |
| index_orb@v2 | keltner_breakout@v6 | +0.02 | -0.32 | 523 |
| index_orb@v2 | supertrend_ema200_trend@v9 | +0.01 | -0.23 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): ger40_h1_dual_ma_long_trend@v6 1.14, index_orb@v2 1.14, keltner_breakout@v6 0.77, supertrend_ema200_trend@v9 0.77, tokyo_fix_gotobi@v1 1.14


## The wide book: 25 strategies

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: gold_h4_donchian_2r@v1, h_ichimoku_tk_cloud@v1, xauusd_h4_breakout_ema@v3, xauusd_h4_donchian@v6
- one bet: ichimoku_gold_breakout@v1, supertrend_ema200_trend@v9, williams_r_trend_pullback@v1
- one bet: envelope_reversion_index@v1, volatility_regime_momentum@v1
- one bet: ger40_four_ema_long@v2, tokyo_fix_gotobi@v1
- one bet: ger40_h1_dual_ma_long_trend@v6, keltner_breakout@v6
- one bet: stoch_daily_breakout_xauusd_h1@v1, xauusd_d1_regime_pullback@v1
- one bet: vwap_trend_pullback@v1, xrp_d1_bb_breakout_wide@v1

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.55 | +92.15 | +7.10 | -0.24 | 261 |
| equal_swing | +2.75 | +99.55 | +7.47 | -1.61 | 261 |
| cluster | +2.82 | +102.17 | +8.32 | -1.14 | 261 |
| erc | +2.80 | +101.30 | +7.60 | -0.84 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc |
|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +14.59 | +6.19 | +9.66 | +10.71 |
| bear 2022 | +4.52 | +2.98 | +4.92 | +4.23 |
| covid crash 2020-02..04 | +9.20 | +3.18 | +1.49 | +2.69 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_breakout_ema@v3 | xauusd_h4_donchian@v6 | +0.73 | +0.85 | 523 |
| gold_h4_donchian_2r@v1 | xauusd_h4_donchian@v6 | +0.58 | +0.71 | 523 |
| gold_h4_donchian_2r@v1 | xauusd_h4_breakout_ema@v3 | +0.48 | +0.71 | 523 |
| supertrend_ema200_trend@v9 | williams_r_trend_pullback@v1 | +0.29 | +0.54 | 523 |
| h_ichimoku_tk_cloud@v1 | xauusd_h4_breakout_ema@v3 | +0.10 | +0.53 | 523 |
| keltner_d1_trend@v4 | xauusd_h4_donchian@v6 | +0.03 | +0.53 | 523 |
| ichimoku_gold_breakout@v1 | williams_r_trend_pullback@v1 | +0.12 | +0.53 | 523 |
| supertrend_ema200_trend@v9 | ichimoku_gold_breakout@v1 | +0.10 | +0.52 | 523 |
| stoch_daily_breakout_xauusd_h1@v1 | williams_r_trend_pullback@v1 | +0.16 | +0.49 | 523 |
| tokyo_fix_gotobi@v1 | ger40_four_ema_long@v2 | +0.06 | +0.49 | 523 |
| keltner_breakout@v6 | supertrend_ema200_trend@v9 | +0.10 | +0.48 | 523 |
| xauusd_d1_regime_pullback@v1 | xauusd_h4_donchian@v6 | +0.10 | +0.48 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): bb_rsi_mean_reversion_h4@v2 1.52, envelope_reversion_index@v1 0.94, ger40_four_ema_long@v2 1.05, ger40_h1_dual_ma_long_trend@v6 0.93, ger40_late_lunch_long@v1 1.52, gold_friday_calendar_long@v1 1.52, gold_h4_donchian_2r@v1 0.54, golden_master@v10 1.52, h_ichimoku_tk_cloud@v1 0.54, ichimoku_gold_breakout@v1 0.76, index_orb@v2 1.52, keltner_breakout@v6 0.93, keltner_d1_trend@v4 1.52, nas100_macd_session@v3 1.52, stoch_daily_breakout_xauusd_h1@v1 1.04, supertrend_ema200_trend@v9 0.76, tokyo_fix_gotobi@v1 1.05, usdjpy_spx_selloff_rebound@v1 1.52, volatility_regime_momentum@v1 0.94, vwap_trend_pullback@v1 1.05, williams_r_trend_pullback@v1 0.76, xauusd_d1_regime_pullback@v1 1.04, xauusd_h4_breakout_ema@v3 0.54, xauusd_h4_donchian@v6 0.54, xrp_d1_bb_breakout_wide@v1 1.05
