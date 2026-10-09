# Formations: the Formationer's verdicts

needs_more_data 4 · rejected 1

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [v_top_h4](v_top_h4.md) | needs_more_data | 789 | +0.078 R | [-0.008, +0.163] | 0.4252 | -0.049R | inconclusive: excess +0.08 R, q 0.425; as a trade -0.05R after costs on 1260 |
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [v_bottom_h4](v_bottom_h4.md) | needs_more_data | 717 | +0.034 R | [-0.059, +0.127] | 0.8456 | -0.030R | inconclusive: excess +0.03 R, q 0.846; as a trade -0.03R after costs on 1158 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [btc_expiry_reversal](btc_expiry_reversal.md) | rejected | 1122 | +0.059 R | [+0.010, +0.108] | 0.2458 | -0.458R | doesn't pay: excess +0.06 R (q 0.246), but as a trade -0.46R after costs, 90% CI top -0.42 < 0 on 1122 |
