# RISK · 2026-10-15 12:32 UTC

Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, 2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's weekly sd). **Information only** (owner, 2026-10-15): no strategy is removed for its risk; nothing here changes what trades; `cluster_budget: true` in control/sizing.yaml applies the cluster factors (the owner's switch).

## The demo book: 4 strategies

**Verdict:** no scheme beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- none: every strategy is its own bet

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.39 | +86.42 | +6.02 | +1.25 | 261 |
| equal_swing | +2.62 | +94.63 | +5.78 | +4.65 | 261 |
| cluster | +2.62 | +94.63 | +5.78 | +4.65 | 261 |
| erc | +2.63 | +95.21 | +5.88 | +4.62 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc |
|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +23.17 | +20.57 | +20.57 | +20.77 |
| bear 2022 | +9.83 | +10.69 | +10.69 | +10.73 |
| covid crash 2020-02..04 | +8.03 | +8.19 | +8.19 | +8.14 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | tokyo_fix_gotobi@v1 | +0.08 | +0.33 | 523 |
| supertrend_ema200_trend@v9 | tokyo_fix_gotobi@v1 | -0.01 | +0.30 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | supertrend_ema200_trend@v9 | +0.06 | +0.18 | 523 |
| ger40_h1_dual_ma_long_trend@v6 | index_orb@v2 | +0.08 | +0.14 | 523 |
| index_orb@v2 | tokyo_fix_gotobi@v1 | +0.06 | -0.01 | 523 |
| index_orb@v2 | supertrend_ema200_trend@v9 | +0.01 | -0.23 | 523 |

## The wide book: 21 strategies

**Verdict:** no scheme beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: envelope_reversion_index@v1, ger40_four_ema_long@v2, ger40_late_lunch_long@v1, gold_h4_donchian_2r@v1, ichimoku_gold_breakout@v1, keltner_breakout@v7, stoch_daily_breakout_xauusd_h1@v1, supertrend_ema200_trend@v9, tokyo_fix_gotobi@v1, volatility_regime_momentum@v1, vwap_trend_pullback@v1, xauusd_d1_regime_pullback@v1, xauusd_h4_breakout_ema@v1, xauusd_h4_donchian@v5

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.63 | +95.18 | +5.07 | +0.04 | 261 |
| equal_swing | +2.75 | +99.36 | +6.69 | +1.14 | 261 |
| cluster | +3.15 | +113.89 | +4.88 | +5.71 | 261 |
| erc | +2.87 | +103.71 | +5.87 | +2.20 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc |
|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +11.54 | +3.47 | +7.83 | +8.95 |
| bear 2022 | +4.88 | +3.97 | +5.16 | +5.23 |
| covid crash 2020-02..04 | +9.03 | +2.51 | +2.48 | +1.84 |

**The most related pairs:**

| a | b | weekly corr | quarterly corr | weeks |
|---|---|---|---|---|
| gold_h4_donchian_2r@v1 | xauusd_h4_donchian@v5 | +0.74 | +0.85 | 523 |
| xauusd_h4_breakout_ema@v1 | xauusd_h4_donchian@v5 | +0.80 | +0.77 | 523 |
| gold_h4_donchian_2r@v1 | xauusd_h4_breakout_ema@v1 | +0.63 | +0.74 | 523 |
| supertrend_ema200_trend@v9 | ichimoku_gold_breakout@v1 | +0.10 | +0.52 | 523 |
| tokyo_fix_gotobi@v1 | ger40_four_ema_long@v2 | +0.06 | +0.49 | 523 |
| supertrend_ema200_trend@v9 | keltner_breakout@v7 | +0.19 | +0.49 | 523 |
| envelope_reversion_index@v1 | volatility_regime_momentum@v1 | +0.31 | +0.48 | 523 |
| volatility_regime_momentum@v1 | xauusd_d1_regime_pullback@v1 | +0.12 | +0.48 | 523 |
| stoch_daily_breakout_xauusd_h1@v1 | xauusd_d1_regime_pullback@v1 | +0.07 | +0.45 | 523 |
| supertrend_ema200_trend@v9 | xauusd_h4_breakout_ema@v1 | +0.15 | +0.45 | 523 |
| ger40_four_ema_long@v2 | volatility_regime_momentum@v1 | +0.10 | +0.44 | 523 |
| vwap_trend_pullback@v1 | xauusd_d1_regime_pullback@v1 | +0.00 | +0.43 | 459 |

**Cluster factors** (× the equal-swing weight, for `cluster_budget: true`): bb_rsi_mean_reversion_h4@v2 2.19, envelope_reversion_index@v1 0.39, ger40_four_ema_long@v2 0.39, ger40_h1_dual_ma_long_trend@v6 2.19, ger40_late_lunch_long@v1 0.39, gold_friday_calendar_long@v1 2.19, gold_h4_donchian_2r@v1 0.39, golden_master@v7 2.19, ichimoku_gold_breakout@v1 0.39, index_orb@v2 2.19, keltner_breakout@v7 0.39, keltner_d1_trend@v1 2.19, stoch_daily_breakout_xauusd_h1@v1 0.39, supertrend_ema200_trend@v9 0.39, tokyo_fix_gotobi@v1 0.39, usdjpy_spx_selloff_rebound@v1 2.19, volatility_regime_momentum@v1 0.39, vwap_trend_pullback@v1 0.39, xauusd_d1_regime_pullback@v1 0.39, xauusd_h4_breakout_ema@v1 0.39, xauusd_h4_donchian@v5 0.39
