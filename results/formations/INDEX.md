# Formations: the Formationer's verdicts

needs_more_data 5 · rejected 6

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [trend_crash_rebound](trend_crash_rebound.md) | needs_more_data | 71 | +0.089 R | [-0.091, +0.268] | - | - | 71 events < 100 |
| [d1_level_break_h4](d1_level_break_h4.md) | needs_more_data | 665 | +0.082 R | [-0.009, +0.173] | 0.4045 | -0.007R | inconclusive: excess +0.08 R, q 0.405; as a trade -0.01R after costs on 1368 |
| [btc_20d_momentum](btc_20d_momentum.md) | needs_more_data | 260 | +0.080 R | [-0.017, +0.177] | 0.4499 | -0.076R | inconclusive: excess +0.08 R, q 0.450; as a trade -0.08R after costs on 365 |
| [pwh_pwl_sweep_reversal_eurusd](pwh_pwl_sweep_reversal_eurusd.md) | needs_more_data | 619 | +0.071 R | [-0.009, +0.152] | 0.4031 | -0.036R | inconclusive: excess +0.07 R, q 0.403; as a trade -0.04R after costs on 1201 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.062 R | [-0.036, +0.161] | 0.6537 | +0.039R | inconclusive: excess +0.06 R, q 0.654; as a trade +0.04R after costs on 109 |
| [xtiusd_eia_day_last_half_hour_inverse](xtiusd_eia_day_last_half_hour_inverse.md) | rejected | 299 | +0.227 R | [+0.165, +0.289] | 0.0000 | -0.228R | retired: xtiusd_eia_day_last_half_hour no longer moves the other way (tested 2026-10-06) |
| [double_bottom_top](double_bottom_top.md) | rejected | 4273 | +0.071 R | [+0.040, +0.103] | 0.0027 | -0.058R | edge +0.07 R (q 0.003) doesn't pay: -0.06R after costs |
| [xtiusd_eia_day_last_half_hour](xtiusd_eia_day_last_half_hour.md) | rejected | 299 | -0.064 R | [-0.120, -0.007] | - | -0.331R | no edge: excess -0.06 R, 90% CI top -0.01 < 0.1; as a trade -0.33R after costs on 239 |
| [level_failed_break_trap](level_failed_break_trap.md) | rejected | 6187 | +0.014 R | [-0.011, +0.039] | 0.6994 | -0.111R | no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.11R after costs on 6911 |
| [level_compression_break](level_compression_break.md) | rejected | 6771 | -0.008 R | [-0.033, +0.017] | 0.8218 | -0.123R | no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.12R after costs on 9539 |
| [level_magnet_approach](level_magnet_approach.md) | rejected | 14428 | +0.003 R | [-0.013, +0.020] | 0.9052 | -0.104R | no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.10R after costs on 21541 |
