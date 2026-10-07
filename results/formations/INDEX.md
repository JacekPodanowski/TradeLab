# Formations: the Formationer's verdicts

needs_more_data 7 · rejected 4

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [trend_crash_rebound](trend_crash_rebound.md) | needs_more_data | 71 | +0.089 R | [-0.091, +0.268] | - | - | 71 events < 100 |
| [d1_level_break_h4](d1_level_break_h4.md) | needs_more_data | 665 | +0.082 R | [-0.009, +0.173] | 0.4045 | -0.007R | inconclusive: excess +0.08 R, q 0.405; as a trade -0.01R after costs on 1368 |
| [btc_20d_momentum](btc_20d_momentum.md) | needs_more_data | 260 | +0.080 R | [-0.017, +0.177] | 0.4499 | -0.076R | inconclusive: excess +0.08 R, q 0.450; as a trade -0.08R after costs on 365 |
| [pwh_pwl_sweep_reversal_eurusd](pwh_pwl_sweep_reversal_eurusd.md) | needs_more_data | 619 | +0.071 R | [-0.009, +0.152] | 0.4031 | -0.036R | inconclusive: excess +0.07 R, q 0.403; as a trade -0.04R after costs on 1201 |
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.062 R | [-0.036, +0.161] | 0.6537 | +0.039R | inconclusive: excess +0.06 R, q 0.654; as a trade +0.04R after costs on 109 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [nas100_turn_of_month_wide](nas100_turn_of_month_wide.md) | rejected | 1541 | +0.047 R | [+0.006, +0.088] | 0.2621 | -0.015R | no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.01R after costs on 1558 |
| [d1_level_break_h4_wide](d1_level_break_h4_wide.md) | rejected | 1680 | +0.043 R | [-0.018, +0.104] | 0.5558 | -0.112R | doesn't pay: excess +0.04 R (q 0.556), but as a trade -0.11R after costs, 90% CI top -0.07 < 0 on 2997 |
| [btc_20d_momentum_wide](btc_20d_momentum_wide.md) | rejected | 855 | +0.013 R | [-0.049, +0.075] | 0.8869 | -0.165R | no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.17R after costs on 1220 |
| [xauusd_us_to_asia_continuation](xauusd_us_to_asia_continuation.md) | rejected | 4759 | +0.004 R | [-0.004, +0.011] | 0.7359 | -0.060R | no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.06R after costs on 4757 |
