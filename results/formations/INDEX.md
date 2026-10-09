# Formations: the Formationer's verdicts

needs_more_data 10 · rejected 3 · untested 15

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_top_wide](island_reversal_top_wide.md) | needs_more_data | 21 | +0.085 R | [-0.297, +0.467] | - | - | 21 events < 100 |
| [cp_head_and_shoulders_bottom](cp_head_and_shoulders_bottom.md) | needs_more_data | 374 | +0.084 R | [-0.002, +0.170] | 0.4440 | -0.040R | inconclusive: excess +0.08 R, q 0.444; as a trade -0.04R after costs on 413 |
| [cp_broadening_top_wide](cp_broadening_top_wide.md) | needs_more_data | 222 | +0.074 R | [-0.039, +0.188] | 0.7194 | -0.098R | inconclusive: excess +0.07 R, q 0.719; as a trade -0.10R after costs on 229 |
| [pwh_pwl_sweep_reversal_eurusd_wide](pwh_pwl_sweep_reversal_eurusd_wide.md) | needs_more_data | 1003 | +0.068 R | [+0.002, +0.133] | 0.3481 | -0.034R | inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773 |
| [cp_rising_wedge](cp_rising_wedge.md) | needs_more_data | 91 | -0.046 R | [-0.227, +0.135] | - | - | 91 events < 100 |
| [cp_symmetrical_triangle](cp_symmetrical_triangle.md) | needs_more_data | 132 | -0.028 R | [-0.177, +0.122] | 1.0000 | -0.109R | inconclusive: excess -0.03 R, q 1.000; as a trade -0.11R after costs on 136 |
| [cp_falling_wedge](cp_falling_wedge.md) | needs_more_data | 42 | +0.020 R | [-0.245, +0.285] | - | - | 42 events < 100 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [cp_falling_wedge_wide](cp_falling_wedge_wide.md) | needs_more_data | - | - | - | - | - | EvidenceError: decide.climb_better: unknown method 'climb_better' (known: any, bh, bootstrap_better, ci, drawdown, dsr, effect, flip, floor, folds, halving, mean, neighbours, online_fdr, oos, paired, pbo, ratio, sequential) |
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | - | - | - | - | - | AttributeError: 'NoneType' object has no attribute 'get' |
| [cp_head_and_shoulders_bottom_wide](cp_head_and_shoulders_bottom_wide.md) | rejected | 605 | +0.067 R | [-0.003, +0.137] | 0.4514 | -0.116R | doesn't pay: excess +0.07 R (q 0.451), but as a trade -0.12R after costs, 90% CI top -0.05 < 0 on 665 |
| [cp_three_falling_peaks](cp_three_falling_peaks.md) | rejected | 979 | -0.040 R | [-0.094, +0.013] | 0.5834 | -0.170R | no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.17R after costs on 1240 |
| [cp_three_bar_reversal](cp_three_bar_reversal.md) | rejected | 13597 | -0.001 R | [-0.016, +0.015] | - | -0.103R | no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.10R after costs on 20051 |
| cp_rising_wedge_wide | untested | - | - | - | - | - |  |
| cp_symmetrical_triangle_wide | untested | - | - | - | - | - |  |
| cp_three_rising_valleys | untested | - | - | - | - | - |  |
| cp_triple_bottom | untested | - | - | - | - | - |  |
| cp_triple_top | untested | - | - | - | - | - |  |
| cp_two_tall_bars | untested | - | - | - | - | - |  |
| cp_vertical_run_down | untested | - | - | - | - | - |  |
| cp_vertical_run_up | untested | - | - | - | - | - |  |
| intraday_dip_recovery | untested | - | - | - | - | - |  |
| last_half_hour_overnight_reversal | untested | - | - | - | - | - |  |
| nas100_turn_of_month_wide | untested | - | - | - | - | - |  |
| overnight_gap_last_half_hour_continuation | untested | - | - | - | - | - |  |
| session_open_fade | untested | - | - | - | - | - |  |
| xauusd_friday_anomaly | untested | - | - | - | - | - |  |
| xauusd_fvg_h1_trend | untested | - | - | - | - | - |  |
