# Formations: the Formationer's verdicts

needs_more_data 3 · rejected 2

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [adr_exhaustion_reversal](adr_exhaustion_reversal.md) | rejected | 7954 | +0.029 R | [+0.007, +0.051] | 0.1604 | -0.129R | no edge: excess +0.03 R, 90% CI top +0.05 < 0.1; as a trade -0.13R after costs on 10303 |
| [gold_london_open_0815](gold_london_open_0815.md) | rejected | 2574 | -0.017 R | [-0.049, +0.015] | 0.7489 | -0.203R | no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 2574 |
