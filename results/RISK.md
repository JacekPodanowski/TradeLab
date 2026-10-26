# RISK · 2026-10-26 07:41 UTC · risk v3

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

## The wide book: 28 strategies

**Verdict:** equal_swing: Sharpe +2.87 vs +2.72, worst drawdown 7.78 vs 7.91, worst 52 weeks -1.42 vs -1.75 (equal R), at the same swing, on the half its weights never saw.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: gold_h4_donchian_2r@v1, h_ichimoku_tk_cloud@v1, xauusd_forecast_to_fill@v1, xauusd_h4_breakout_ema@v4, xauusd_h4_donchian@v8
- one bet: ger40_four_ema_long@v2, ichimoku_gold_breakout@v1, tokyo_fix_gotobi@v5, williams_r_trend_pullback@v1
- one bet: envelope_reversion_index@v1, volatility_regime_momentum@v1
- one bet: gold_btc_dual_mom@v1, supertrend_ema200_trend@v13
- one bet: keltner_breakout@v13, xrp_d1_bb_breakout_wide@v1
- one bet: stoch_daily_breakout_xauusd_h1@v1, xauusd_d1_regime_pullback@v1

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.72 | +98.57 | +7.91 | -1.75 | 261 |
| equal_swing | +2.87 | +103.90 | +7.78 | -1.42 | 261 |
| cluster | +2.97 | +107.50 | +8.43 | -1.05 | 261 |
| erc | +2.93 | +106.02 | +7.72 | -0.71 | 261 |
| hrp | +2.86 | +103.51 | +7.50 | +3.15 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc | hrp |
|---|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +18.29 | +8.54 | +15.00 | +14.11 | +12.29 |
| bear 2022 | +4.99 | +4.33 | +6.50 | +6.60 | +10.02 |
| covid crash 2020-02..04 | +10.43 | +4.99 | +3.50 | +4.66 | +2.31 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| xauusd_h4_breakout_ema@v4 | xauusd_h4_donchian@v8 | +0.89 | +0.97 | 523 |
| xauusd_h4_donchian@v8 | xauusd_forecast_to_fill@v1 | +0.31 | +0.72 | 523 |
| xauusd_h4_breakout_ema@v4 | xauusd_forecast_to_fill@v1 | +0.27 | +0.70 | 523 |
| xauusd_h4_donchian@v8 | gold_h4_donchian_2r@v1 | +0.58 | +0.70 | 523 |
| xauusd_h4_breakout_ema@v4 | gold_h4_donchian_2r@v1 | +0.54 | +0.68 | 523 |
| xauusd_h4_breakout_ema@v4 | h_ichimoku_tk_cloud@v1 | +0.09 | +0.58 | 523 |
| gold_h4_donchian_2r@v1 | xauusd_forecast_to_fill@v1 | +0.28 | +0.57 | 523 |
| xauusd_h4_donchian@v8 | xauusd_d1_regime_pullback@v1 | +0.16 | +0.54 | 523 |
| ichimoku_gold_breakout@v1 | williams_r_trend_pullback@v1 | +0.12 | +0.53 | 523 |
| supertrend_ema200_trend@v13 | gold_btc_dual_mom@v1 | +0.25 | +0.52 | 523 |
| xauusd_h4_breakout_ema@v4 | stoch_daily_breakout_xauusd_h1@v1 | +0.36 | +0.51 | 523 |
| xauusd_h4_donchian@v8 | h_ichimoku_tk_cloud@v1 | +0.10 | +0.51 | 523 |

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): bb_rsi_mean_reversion_h4@v2 1.56, envelope_reversion_index@v1 0.97, eu_close_selloff_continuation_f@v4 1.56, ger40_four_ema_long@v2 0.72, ger40_h1_dual_ma_long_trend@v6 1.56, ger40_late_lunch_long@v1 1.56, gold_btc_dual_mom@v1 0.99, gold_friday_calendar_long@v1 1.56, gold_h4_donchian_2r@v1 0.46, golden_master@v10 1.56, h_ichimoku_tk_cloud@v1 0.46, ichimoku_gold_breakout@v1 0.72, index_orb@v5 1.56, keltner_breakout@v13 1.03, keltner_d1_trend@v4 1.56, nas100_macd_session@v3 1.56, stoch_daily_breakout_xauusd_h1@v1 1.07, supertrend_ema200_trend@v13 0.99, tokyo_fix_gotobi@v5 0.72, usdjpy_spx_selloff_rebound@v1 1.56, volatility_regime_momentum@v1 0.97, vwap_trend_pullback@v1 1.56, williams_r_trend_pullback@v1 0.72, xauusd_d1_regime_pullback@v1 1.07, xauusd_forecast_to_fill@v1 0.46, xauusd_h4_breakout_ema@v4 0.46, xauusd_h4_donchian@v8 0.46, xrp_d1_bb_breakout_wide@v1 1.03
