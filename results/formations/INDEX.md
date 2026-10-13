# Formations: the Formationer's verdicts

needs_more_data 7 · rejected 4

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [disc_usdjpy_h1_252699_up06](disc_usdjpy_h1_252699_up06.md) | needs_more_data | 1226 | +0.065 R | [+0.009, +0.121] | 0.2840 | -0.043R | inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522 |
| [disc_ger40_h1_252699_down06](disc_ger40_h1_252699_down06.md) | needs_more_data | 930 | +0.063 R | [-0.008, +0.133] | 0.5439 | -0.025R | inconclusive: excess +0.06 R, q 0.544; as a trade -0.02R after costs on 1187 |
| [disc_xauusd_h4_252699_up02](disc_xauusd_h4_252699_up02.md) | needs_more_data | 980 | +0.036 R | [-0.031, +0.102] | 0.8127 | -0.001R | inconclusive: excess +0.04 R, q 0.813; as a trade -0.00R after costs on 1543 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [disc_xagusd_h4_252699_down02](disc_xagusd_h4_252699_down02.md) | rejected | 1085 | +0.031 R | [-0.029, +0.091] | 0.8337 | -0.497R | no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade -0.50R after costs on 2053 |
| [disc_xagusd_h4_252699_up01](disc_xagusd_h4_252699_up01.md) | rejected | 1050 | -0.014 R | [-0.076, +0.047] | 1.0000 | -0.276R | no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.28R after costs on 1833 |
| [disc_xagusd_h4_252699_up02](disc_xagusd_h4_252699_up02.md) | rejected | 1001 | +0.014 R | [-0.049, +0.077] | 1.0000 | -0.230R | no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.23R after costs on 1560 |
| [disc_xagusd_h4_252699_down01](disc_xagusd_h4_252699_down01.md) | rejected | 985 | -0.012 R | [-0.075, +0.051] | 1.0000 | -0.554R | no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.55R after costs on 2063 |
