# Formations: the Formationer's verdicts

needs_more_data 2 · rejected 1 · untested 2

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [xauusd_m1_sweep_reclaim](xauusd_m1_sweep_reclaim.md) | rejected | 8112 | -0.004 R | [-0.023, +0.015] | - | -0.340R | no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.34R after costs on 13909 |
| bb_stretch_fade | untested | - | - | - | - | - |  |
| td9_setup_reversal | untested | - | - | - | - | - |  |
