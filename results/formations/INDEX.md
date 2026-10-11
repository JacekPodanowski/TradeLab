# Formations: the Formationer's verdicts

needs_more_data 3 · rejected 2

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [three_line_strike](three_line_strike.md) | rejected | 1488 | +0.091 R | [+0.049, +0.134] | 0.0076 | -0.029R | edge +0.09 R (q 0.008) doesn't pay: -0.03R after costs |
| [td_sequential_setup](td_sequential_setup.md) | rejected | 7276 | -0.005 R | [-0.025, +0.015] | 0.9127 | -0.128R | no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.13R after costs on 7541 |
