# RISK · 2026-10-15 13:05 UTC · risk v2

Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, 2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's weekly sd). No strategy is removed for its risk (owner, 2026-10-15); the demo book's verdict sets the demo's sizing by itself (control/sizing.yaml `mode: auto`): equal swing, with the cluster factors when `cluster` wins, or off.

## The demo book: 4 strategies

**Verdict:** cluster: Sharpe +2.62 vs +2.39, worst drawdown 5.78 vs 6.02, worst 52 weeks +4.65 vs +1.25 (equal R), at the same swing, on the half its weights never saw.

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

**Verdict:** no scheme the Trader can apply beats equal R at the same swing on the second half.

**Who loses together** (weekly corr ≥ 0.30 or quarterly ≥ 0.40):

- one bet: gold_h4_donchian_2r@v1, xauusd_h4_breakout_ema@v1, xauusd_h4_donchian@v5
- one bet: envelope_reversion_index@v1, volatility_regime_momentum@v1
- one bet: ger40_four_ema_long@v2, tokyo_fix_gotobi@v1
- one bet: ichimoku_gold_breakout@v1, supertrend_ema200_trend@v9
- one bet: stoch_daily_breakout_xauusd_h1@v1, xauusd_d1_regime_pullback@v1

| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |
|---|---|---|---|---|---|
| equal_r | +2.63 | +95.18 | +5.07 | +0.04 | 261 |
| equal_swing | +2.75 | +99.36 | +6.69 | +1.14 | 261 |
| cluster | +2.97 | +107.53 | +5.29 | +2.58 | 261 |
| erc | +2.87 | +103.71 | +5.87 | +2.20 | 261 |

**Stress windows** (book R in weekly-swing units, full-sample weights):

| window | equal_r | equal_swing | cluster | erc |
|---|---|---|---|---|
| gold fall 2020-08..2022-09 | +11.54 | +3.47 | +9.01 | +8.95 |
| bear 2022 | +4.88 | +3.97 | +5.37 | +5.23 |
| covid crash 2020-02..04 | +9.03 | +2.51 | +2.99 | +1.84 |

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

**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): bb_rsi_mean_reversion_h4@v2 1.39, envelope_reversion_index@v1 0.85, ger40_four_ema_long@v2 0.95, ger40_h1_dual_ma_long_trend@v6 1.39, ger40_late_lunch_long@v1 1.39, gold_friday_calendar_long@v1 1.39, gold_h4_donchian_2r@v1 0.51, golden_master@v7 1.39, ichimoku_gold_breakout@v1 0.94, index_orb@v2 1.39, keltner_breakout@v7 1.39, keltner_d1_trend@v1 1.39, stoch_daily_breakout_xauusd_h1@v1 0.95, supertrend_ema200_trend@v9 0.94, tokyo_fix_gotobi@v1 0.95, usdjpy_spx_selloff_rebound@v1 1.39, volatility_regime_momentum@v1 0.85, vwap_trend_pullback@v1 1.39, xauusd_d1_regime_pullback@v1 0.95, xauusd_h4_breakout_ema@v1 0.51, xauusd_h4_donchian@v5 0.51
