# Formations: the Formationer's verdicts

needs_more_data 7 · rejected 2

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [island_reversal_top_wide](island_reversal_top_wide.md) | needs_more_data | 21 | +0.085 R | [-0.297, +0.467] | - | - | 21 events < 100 |
| [cp_broadening_top_wide](cp_broadening_top_wide.md) | needs_more_data | 222 | +0.074 R | [-0.039, +0.188] | 0.7194 | -0.098R | inconclusive: excess +0.07 R, q 0.719; as a trade -0.10R after costs on 229 |
| [nas100_turn_of_month_wide](nas100_turn_of_month_wide.md) | needs_more_data | 216 | +0.068 R | [-0.023, +0.158] | 0.5564 | +0.025R | inconclusive: excess +0.07 R, q 0.556; as a trade +0.03R after costs on 218 |
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [eurusd_hour_0200_drift](eurusd_hour_0200_drift.md) | rejected | 2591 | +0.000 R | [-0.013, +0.013] | 1.0000 | -0.060R | no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.06R after costs on 2591 |
| [xauusd_hour_0500_drift](xauusd_hour_0500_drift.md) | rejected | 2580 | +0.000 R | [-0.016, +0.016] | 1.0000 | -0.073R | no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.07R after costs on 2580 |
