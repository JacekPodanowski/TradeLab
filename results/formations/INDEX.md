# Formations: the Formationer's verdicts

needs_more_data 4 · rejected 3

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom](island_reversal_bottom.md) | needs_more_data | 4 | +0.940 R | [+0.905, +0.974] | - | - | 4 events < 100 |
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [island_reversal_top](island_reversal_top.md) | needs_more_data | 6 | +0.042 R | [-0.836, +0.920] | - | - | 6 events < 100 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [bb_stretch_fade](bb_stretch_fade.md) | rejected | 1007 | -0.029 R | [-0.082, +0.024] | 0.7005 | -0.156R | no edge: excess -0.03 R, 90% CI top +0.02 < 0.1; as a trade -0.16R after costs on 1043 |
| [xauusd_m1_sweep_reclaim](xauusd_m1_sweep_reclaim.md) | rejected | 8112 | -0.004 R | [-0.023, +0.015] | - | -0.340R | no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.34R after costs on 13909 |
| [td9_setup_reversal](td9_setup_reversal.md) | rejected | 3725 | +0.003 R | [-0.023, +0.029] | 1.0000 | -0.090R | no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 3964 |
