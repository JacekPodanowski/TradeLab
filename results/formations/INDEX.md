# Formations: the Formationer's verdicts

needs_more_data 10 · testing 1 · rejected 13

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [herd_climax_reversal](herd_climax_reversal.md) | needs_more_data | 39 | +0.123 R | [-0.054, +0.300] | - | - | 39 events < 100 |
| [disc_usdjpy_h1_252699_up06](disc_usdjpy_h1_252699_up06.md) | needs_more_data | 1226 | +0.065 R | [+0.009, +0.121] | 0.2840 | -0.043R | inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522 |
| [disc_ger40_h1_252699_down06](disc_ger40_h1_252699_down06.md) | needs_more_data | 930 | +0.063 R | [-0.008, +0.133] | 0.5439 | -0.025R | inconclusive: excess +0.06 R, q 0.544; as a trade -0.02R after costs on 1187 |
| [disc_audusd_h4_252699_down01](disc_audusd_h4_252699_down01.md) | needs_more_data | 981 | +0.051 R | [-0.012, +0.114] | 0.6301 | -0.039R | inconclusive: excess +0.05 R, q 0.630; as a trade -0.04R after costs on 1659 |
| [disc_audusd_h1_252699_down06](disc_audusd_h1_252699_down06.md) | needs_more_data | 1151 | +0.049 R | [-0.009, +0.107] | 0.5979 | -0.028R | inconclusive: excess +0.05 R, q 0.598; as a trade -0.03R after costs on 1660 |
| [disc_xauusd_h4_252699_up02](disc_xauusd_h4_252699_up02.md) | needs_more_data | 980 | +0.036 R | [-0.031, +0.102] | 0.8127 | -0.001R | inconclusive: excess +0.04 R, q 0.813; as a trade -0.00R after costs on 1543 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| zscore_extreme_reversion | testing | - | - | - | - | - |  |
| [disc_ethusd_h4_252699_down02](disc_ethusd_h4_252699_down02.md) | rejected | 963 | +0.047 R | [-0.021, +0.114] | 0.7099 | -0.171R | doesn't pay: excess +0.05 R (q 0.710), but as a trade -0.17R after costs, 90% CI top -0.11 < 0 on 1349 |
| [disc_xrpusd_h1_252699_down01](disc_xrpusd_h1_252699_down01.md) | rejected | 2653 | +0.033 R | [-0.005, +0.071] | 0.5718 | -0.788R | no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.79R after costs on 3002 |
| [disc_ethusd_h4_252699_up01](disc_ethusd_h4_252699_up01.md) | rejected | 1165 | +0.027 R | [-0.031, +0.086] | 0.8686 | -0.218R | no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade -0.22R after costs on 1744 |
| [herd_euphoria_streak](herd_euphoria_streak.md) | rejected | 118 | -0.017 R | [-0.124, +0.091] | 1.0000 | -0.089R | no edge: excess -0.02 R, 90% CI top +0.09 < 0.1; as a trade -0.09R after costs on 162 |
| [disc_ethusd_h4_252699_down01](disc_ethusd_h4_252699_down01.md) | rejected | 1191 | +0.016 R | [-0.042, +0.075] | 0.9827 | -0.226R | no edge: excess +0.02 R, 90% CI top +0.07 < 0.1; as a trade -0.23R after costs on 1819 |
| [disc_xrpusd_h1_252699_down03](disc_xrpusd_h1_252699_down03.md) | rejected | 1732 | +0.015 R | [-0.031, +0.061] | 0.9722 | -0.746R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.75R after costs on 2166 |
| [disc_xrpusd_h1_252699_down04](disc_xrpusd_h1_252699_down04.md) | rejected | 1123 | -0.015 R | [-0.076, +0.045] | 1.0000 | -0.728R | no edge: excess -0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.73R after costs on 1297 |
| [disc_xrpusd_h1_252699_up04](disc_xrpusd_h1_252699_up04.md) | rejected | 802 | -0.014 R | [-0.088, +0.059] | - | -0.617R | no edge: excess -0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.62R after costs on 1075 |
| [disc_xrpusd_h1_252699_down02](disc_xrpusd_h1_252699_down02.md) | rejected | 2583 | +0.013 R | [-0.026, +0.051] | 0.9783 | -0.748R | no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.75R after costs on 2791 |
| [disc_xrpusd_h1_252699_up02](disc_xrpusd_h1_252699_up02.md) | rejected | 2472 | +0.013 R | [-0.027, +0.052] | 0.9692 | -0.638R | no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.64R after costs on 3173 |
| [disc_xrpusd_h1_252699_up03](disc_xrpusd_h1_252699_up03.md) | rejected | 1358 | -0.009 R | [-0.060, +0.042] | - | -0.606R | no edge: excess -0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.61R after costs on 2111 |
| [disc_ethusd_h4_252699_up02](disc_ethusd_h4_252699_up02.md) | rejected | 1021 | +0.007 R | [-0.056, +0.071] | 1.0000 | -0.202R | no edge: excess +0.01 R, 90% CI top +0.07 < 0.1; as a trade -0.20R after costs on 1392 |
| [disc_xrpusd_h1_252699_up01](disc_xrpusd_h1_252699_up01.md) | rejected | 2917 | +0.006 R | [-0.028, +0.041] | 1.0000 | -0.640R | no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.64R after costs on 3979 |
