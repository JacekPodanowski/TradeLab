# Formations: the Formationer's verdicts

needs_more_data 7 · testing 4 · untested 14

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [cp_broadening_top](cp_broadening_top.md) | needs_more_data | 37 | +0.303 R | [+0.026, +0.580] | - | - | 37 events < 100 |
| [cp_breakaway_gap](cp_breakaway_gap.md) | needs_more_data | 54 | +0.138 R | [-0.113, +0.389] | - | - | 54 events < 100 |
| [island_reversal_top_wide](island_reversal_top_wide.md) | needs_more_data | 21 | +0.085 R | [-0.297, +0.467] | - | - | 21 events < 100 |
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [cp_broadening_bottom](cp_broadening_bottom.md) | needs_more_data | 21 | +0.019 R | [-0.425, +0.463] | - | - | 21 events < 100 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | - | - | - | - | - | AttributeError: 'NoneType' object has no attribute 'get' |
| cp_123_trend_change | testing | - | - | - | - | - |  |
| cp_continuation_gap | testing | - | - | - | - | - |  |
| cp_exhaustion_gap | testing | - | - | - | - | - |  |
| cp_falling_wedge | testing | - | - | - | - | - |  |
| cp_head_and_shoulders_bottom | untested | - | - | - | - | - |  |
| cp_head_and_shoulders_top | untested | - | - | - | - | - |  |
| cp_rising_wedge | untested | - | - | - | - | - |  |
| cp_symmetrical_triangle | untested | - | - | - | - | - |  |
| cp_three_bar_reversal | untested | - | - | - | - | - |  |
| cp_three_falling_peaks | untested | - | - | - | - | - |  |
| cp_three_rising_valleys | untested | - | - | - | - | - |  |
| cp_triple_bottom | untested | - | - | - | - | - |  |
| cp_triple_top | untested | - | - | - | - | - |  |
| cp_two_tall_bars | untested | - | - | - | - | - |  |
| cp_vertical_run_down | untested | - | - | - | - | - |  |
| cp_vertical_run_up | untested | - | - | - | - | - |  |
| xauusd_friday_anomaly | untested | - | - | - | - | - |  |
| xauusd_fvg_h1_trend | untested | - | - | - | - | - |  |
