# Formations: the Formationer's verdicts

needs_more_data 4 · rejected 20

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [btc_20d_momentum](btc_20d_momentum.md) | needs_more_data | 260 | +0.080 R | [-0.016, +0.177] | 0.4512 | -0.076R | inconclusive: excess +0.08 R, q 0.451; as a trade -0.08R after costs on 365 |
| [trend_crash_rebound](trend_crash_rebound.md) | needs_more_data | 70 | +0.078 R | [-0.104, +0.260] | - | - | 70 events < 100 |
| [pwh_pwl_sweep_reversal_eurusd](pwh_pwl_sweep_reversal_eurusd.md) | needs_more_data | 619 | +0.074 R | [-0.006, +0.154] | 0.3938 | -0.036R | inconclusive: excess +0.07 R, q 0.394; as a trade -0.04R after costs on 1201 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.063 R | [-0.036, +0.162] | 0.6613 | +0.039R | inconclusive: excess +0.06 R, q 0.661; as a trade +0.04R after costs on 109 |
| [nas100_opex_pin_inverse](nas100_opex_pin_inverse.md) | rejected | 143 | +0.954 ATR | [+0.403, +1.506] | 0.0432 | +0.046R | retired: nas100_opex_pin no longer moves the other way (tested 2026-10-06) |
| [xtiusd_eia_day_last_half_hour](xtiusd_eia_day_last_half_hour.md) | rejected | 299 | -0.227 R | [-0.289, -0.165] | 0.0000 | - | moves the other way: excess -0.23 R (q 0.000); the inverse xtiusd_eia_day_last_half_hour_inverse: rejected |
| [xtiusd_eia_day_last_half_hour_inverse](xtiusd_eia_day_last_half_hour_inverse.md) | rejected | 299 | +0.227 R | [+0.165, +0.289] | 0.0000 | -0.228R | edge +0.23 R (q 0.000) doesn't pay: -0.23R after costs |
| [nas100_opex_pin](nas100_opex_pin.md) | rejected | 143 | -0.117 R | [-0.307, +0.073] | 0.6742 | -0.225R | no edge: excess -0.12 R, 90% CI top +0.07 < 0.1; as a trade -0.22R after costs on 143 |
| [nas100_three_down_days](nas100_three_down_days.md) | rejected | 112 | -0.081 R | [-0.192, +0.029] | 0.5354 | -0.072R | no edge: excess -0.08 R, 90% CI top +0.03 < 0.1; as a trade -0.07R after costs on 155 |
| [double_bottom_top](double_bottom_top.md) | rejected | 4273 | +0.073 R | [+0.041, +0.105] | 0.0021 | -0.058R | edge +0.07 R (q 0.002) doesn't pay: -0.06R after costs |
| [nas100_down_week_long](nas100_down_week_long.md) | rejected | 209 | -0.066 R | [-0.147, +0.016] | 0.4634 | -0.094R | no edge: excess -0.07 R, 90% CI top +0.02 < 0.1; as a trade -0.09R after costs on 183 |
| [nas100_opening_gap_fill](nas100_opening_gap_fill.md) | rejected | 1276 | +0.058 R | [-0.007, +0.123] | 0.3867 | -0.232R | doesn't pay: excess +0.06 R (q 0.387), but as a trade -0.23R after costs, 90% CI top -0.17 < 0 on 1271 |
| [xauusd_london_session_continuation](xauusd_london_session_continuation.md) | rejected | 2580 | -0.043 R | [-0.099, +0.012] | 0.4898 | -0.239R | no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.24R after costs on 2580 |
| [pdh_pdl_break_continuation](pdh_pdl_break_continuation.md) | rejected | 15641 | -0.023 R | [-0.036, -0.010] | 0.0385 | - | moves the other way: excess -0.02 R (q 0.039); the inverse pdh_pdl_break_continuation_inverse: rejected |
| [pdh_pdl_break_continuation_inverse](pdh_pdl_break_continuation_inverse.md) | rejected | 15641 | +0.023 R | [+0.010, +0.036] | 0.0385 | -0.213R | edge +0.02 R (q 0.039) doesn't pay: -0.21R after costs |
| [fx_weekend_gap_fill](fx_weekend_gap_fill.md) | rejected | 321 | +0.019 R | [-0.025, +0.063] | 0.8222 | -0.003R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.00R after costs on 321 |
| [pwh_pwl_sweep_reversal](pwh_pwl_sweep_reversal.md) | rejected | 2446 | +0.016 R | [-0.026, +0.057] | 0.8314 | -0.102R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 4648 |
| [asian_range_judas_swing](asian_range_judas_swing.md) | rejected | 9447 | -0.012 R | [-0.031, +0.008] | 0.7128 | -0.301R | no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.30R after costs on 14653 |
| [xtiusd_eia_reaction_continuation](xtiusd_eia_reaction_continuation.md) | rejected | 372 | -0.008 R | [-0.070, +0.054] | 0.9645 | -0.240R | no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.24R after costs on 373 |
| [structure_bos_with_daily_trend](structure_bos_with_daily_trend.md) | rejected | 9602 | -0.007 R | [-0.029, +0.015] | 0.8673 | -0.129R | no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.13R after costs on 13938 |
| [camarilla_h4_l4_breakout](camarilla_h4_l4_breakout.md) | rejected | 10919 | -0.005 R | [-0.021, +0.011] | 0.8294 | -0.222R | no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.22R after costs on 14379 |
| [camarilla_h3_l3_fade](camarilla_h3_l3_fade.md) | rejected | 42863 | -0.004 R | [-0.012, +0.004] | 0.7653 | -0.236R | no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.24R after costs on 64275 |
| [sr_multi_touch_bounce](sr_multi_touch_bounce.md) | rejected | 75234 | +0.002 R | [-0.005, +0.009] | 0.8982 | -0.226R | no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.23R after costs on 154612 |
| [btc_overnight_10d_high](btc_overnight_10d_high.md) | rejected | 266 | -0.001 R | [-0.035, +0.033] | 0.9936 | -0.086R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 267 |
