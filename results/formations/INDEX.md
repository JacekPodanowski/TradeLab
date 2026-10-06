# Formations: the Formationer's verdicts

needs_more_data 11 · rejected 10

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [nas100_opex_pin_inverse](nas100_opex_pin_inverse.md) | needs_more_data | 143 | +0.954 ATR | [+0.403, +1.506] | 0.0432 | +0.046R | edge +0.95 ATR (q 0.043), +0.05R/trade, CI spans 0 |
| [nas100_opening_gap_fill](nas100_opening_gap_fill.md) | needs_more_data | 1276 | -0.262 ATR | [-0.721, +0.198] | 0.7138 | - | inconclusive: excess -0.26 ATR, q 0.714 |
| [pwh_pwl_sweep_reversal](pwh_pwl_sweep_reversal.md) | needs_more_data | 5257 | +0.232 ATR | [-0.011, +0.475] | 0.3261 | - | inconclusive: excess +0.23 ATR, q 0.326 |
| [nas100_down_week_long](nas100_down_week_long.md) | needs_more_data | 209 | +0.198 ATR | [+0.054, +0.341] | 0.1076 | - | inconclusive: excess +0.20 ATR, q 0.108 |
| [xtiusd_eia_day_last_half_hour](xtiusd_eia_day_last_half_hour.md) | needs_more_data | 299 | +0.131 ATR | [-0.134, +0.395] | 0.7839 | - | inconclusive: excess +0.13 ATR, q 0.784 |
| [trend_crash_rebound](trend_crash_rebound.md) | needs_more_data | 70 | +0.078 R | [-0.104, +0.260] | - | - | 70 events < 100 |
| [nas100_three_down_days](nas100_three_down_days.md) | needs_more_data | 112 | -0.075 ATR | [-0.278, +0.128] | 0.8518 | - | inconclusive: excess -0.07 ATR, q 0.852 |
| [xtiusd_eia_reaction_continuation](xtiusd_eia_reaction_continuation.md) | needs_more_data | 372 | +0.065 ATR | [-0.146, +0.275] | 0.8599 | - | inconclusive: excess +0.06 ATR, q 0.860 |
| [fx_weekend_gap_fill](fx_weekend_gap_fill.md) | needs_more_data | 321 | -0.054 ATR | [-1.177, +1.069] | 0.9729 | - | inconclusive: excess -0.05 ATR, q 0.973 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.019 ATR | [-0.169, +0.207] | 0.9602 | - | inconclusive: excess +0.02 ATR, q 0.960 |
| [btc_20d_momentum](btc_20d_momentum.md) | needs_more_data | 0 | - R | - | - | - | 0 events < 100 |
| [nas100_opex_pin](nas100_opex_pin.md) | rejected | 143 | -0.954 ATR | [-1.506, -0.403] | 0.0432 | - | moves the other way: excess -0.95 ATR (q 0.043); the inverse nas100_opex_pin_inverse: needs_more_data |
| [pwh_pwl_sweep_reversal_eurusd](pwh_pwl_sweep_reversal_eurusd.md) | rejected | 619 | +0.512 ATR | [+0.224, +0.800] | 0.0369 | -0.036R | edge +0.51 ATR (q 0.037) doesn't pay: -0.04R after costs |
| [double_bottom_top](double_bottom_top.md) | rejected | 4273 | +0.073 R | [+0.041, +0.105] | 0.0021 | -0.058R | edge +0.07 R (q 0.002) doesn't pay: -0.06R after costs |
| [xauusd_london_session_continuation](xauusd_london_session_continuation.md) | rejected | 2580 | -0.043 R | [-0.099, +0.012] | 0.4898 | -0.239R | no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.24R after costs on 2580 |
| [pdh_pdl_break_continuation](pdh_pdl_break_continuation.md) | rejected | 15641 | -0.023 R | [-0.036, -0.010] | 0.0385 | - | moves the other way: excess -0.02 R (q 0.039); the inverse pdh_pdl_break_continuation_inverse: rejected |
| [pdh_pdl_break_continuation_inverse](pdh_pdl_break_continuation_inverse.md) | rejected | 15641 | +0.023 R | [+0.010, +0.036] | 0.0385 | -0.213R | edge +0.02 R (q 0.039) doesn't pay: -0.21R after costs |
| [asian_range_judas_swing](asian_range_judas_swing.md) | rejected | 9447 | -0.012 R | [-0.031, +0.008] | 0.7128 | -0.301R | no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.30R after costs on 14653 |
| [structure_bos_with_daily_trend](structure_bos_with_daily_trend.md) | rejected | 9602 | -0.007 R | [-0.029, +0.015] | 0.8673 | -0.129R | no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.13R after costs on 13938 |
| [sr_multi_touch_bounce](sr_multi_touch_bounce.md) | rejected | 75234 | +0.002 R | [-0.005, +0.009] | 0.8982 | -0.226R | no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.23R after costs on 154612 |
| [btc_overnight_10d_high](btc_overnight_10d_high.md) | rejected | 266 | -0.001 R | [-0.035, +0.033] | 0.9936 | -0.086R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 267 |
