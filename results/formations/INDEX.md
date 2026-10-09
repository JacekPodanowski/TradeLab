# Formations: the Formationer's verdicts

needs_more_data 4 · testing 5 · untested 1

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [double_bottom](double_bottom.md) | needs_more_data | 0 | - R | - | - | - | 0 events < 100 |
| [double_top](double_top.md) | needs_more_data | 0 | - R | - | - | - | 0 events < 100 |
| complex_head_and_shoulders_bottom | testing | - | - | - | - | - |  |
| complex_head_and_shoulders_top | testing | - | - | - | - | - |  |
| head_and_shoulders_bottom | testing | - | - | - | - | - |  |
| head_and_shoulders_top | testing | - | - | - | - | - |  |
| triple_bottom | testing | - | - | - | - | - |  |
| triple_top | untested | - | - | - | - | - |  |
