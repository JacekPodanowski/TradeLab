# Formations: the Formationer's verdicts

needs_more_data 4 · rejected 4

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [btc_20d_momentum](btc_20d_momentum.md) | needs_more_data | 260 | +0.080 R | [-0.017, +0.177] | 0.4499 | -0.076R | inconclusive: excess +0.08 R, q 0.450; as a trade -0.08R after costs on 365 |
| [trend_crash_rebound](trend_crash_rebound.md) | needs_more_data | 70 | +0.078 R | [-0.104, +0.260] | - | - | 70 events < 100 |
| [pwh_pwl_sweep_reversal_eurusd](pwh_pwl_sweep_reversal_eurusd.md) | needs_more_data | 619 | +0.074 R | [-0.006, +0.154] | 0.3938 | -0.036R | inconclusive: excess +0.07 R, q 0.394; as a trade -0.04R after costs on 1201 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.063 R | [-0.036, +0.162] | 0.6613 | +0.039R | inconclusive: excess +0.06 R, q 0.661; as a trade +0.04R after costs on 109 |
| [xtiusd_eia_day_last_half_hour](xtiusd_eia_day_last_half_hour.md) | rejected | 299 | -0.227 R | [-0.289, -0.165] | 0.0000 | - | moves the other way: excess -0.23 R (q 0.000); the inverse xtiusd_eia_day_last_half_hour_inverse: rejected |
| [xtiusd_eia_day_last_half_hour_inverse](xtiusd_eia_day_last_half_hour_inverse.md) | rejected | 299 | +0.227 R | [+0.165, +0.289] | 0.0000 | -0.228R | edge +0.23 R (q 0.000) doesn't pay: -0.23R after costs |
| [double_bottom_top](double_bottom_top.md) | rejected | 4273 | +0.073 R | [+0.041, +0.105] | 0.0021 | -0.058R | edge +0.07 R (q 0.002) doesn't pay: -0.06R after costs |
| [camarilla_h4_l4_breakout](camarilla_h4_l4_breakout.md) | rejected | 10919 | -0.005 R | [-0.021, +0.011] | 0.8294 | -0.222R | no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.22R after costs on 14379 |
