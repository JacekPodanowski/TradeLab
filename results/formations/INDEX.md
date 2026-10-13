# Formations: the Formationer's verdicts

needs_more_data 9 · rejected 14

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [disc_usdjpy_h1_252699_up06](disc_usdjpy_h1_252699_up06.md) | needs_more_data | 1226 | +0.065 R | [+0.009, +0.121] | 0.2840 | -0.043R | inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522 |
| [disc_ger40_h1_252699_down06](disc_ger40_h1_252699_down06.md) | needs_more_data | 930 | +0.063 R | [-0.008, +0.133] | 0.5439 | -0.025R | inconclusive: excess +0.06 R, q 0.544; as a trade -0.02R after costs on 1187 |
| [disc_audusd_h4_252699_down01](disc_audusd_h4_252699_down01.md) | needs_more_data | 981 | +0.051 R | [-0.012, +0.114] | 0.6301 | -0.039R | inconclusive: excess +0.05 R, q 0.630; as a trade -0.04R after costs on 1659 |
| [disc_audusd_h1_252699_down06](disc_audusd_h1_252699_down06.md) | needs_more_data | 1151 | +0.049 R | [-0.009, +0.107] | 0.5979 | -0.028R | inconclusive: excess +0.05 R, q 0.598; as a trade -0.03R after costs on 1660 |
| [disc_xauusd_h4_252699_up02](disc_xauusd_h4_252699_up02.md) | needs_more_data | 980 | +0.036 R | [-0.031, +0.102] | 0.8127 | -0.001R | inconclusive: excess +0.04 R, q 0.813; as a trade -0.00R after costs on 1543 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [disc_usdcad_h1_252699_down03](disc_usdcad_h1_252699_down03.md) | rejected | 2178 | +0.070 R | [+0.027, +0.112] | 0.0982 | -0.097R | edge +0.07 R (q 0.098) doesn't pay: -0.10R after costs |
| [disc_usdcad_h1_252699_up06](disc_usdcad_h1_252699_up06.md) | rejected | 962 | +0.053 R | [-0.011, +0.117] | 0.5897 | -0.089R | doesn't pay: excess +0.05 R (q 0.590), but as a trade -0.09R after costs, 90% CI top -0.04 < 0 on 1396 |
| [disc_usdcad_h1_252699_up02](disc_usdcad_h1_252699_up02.md) | rejected | 2221 | +0.052 R | [+0.010, +0.094] | 0.2873 | -0.064R | no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.06R after costs on 3027 |
| [disc_usdcad_h1_252699_up04](disc_usdcad_h1_252699_up04.md) | rejected | 2331 | +0.052 R | [+0.010, +0.094] | 0.2893 | -0.072R | no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.07R after costs on 2596 |
| [disc_usdcad_h1_252699_down01](disc_usdcad_h1_252699_down01.md) | rejected | 3397 | +0.048 R | [+0.014, +0.081] | 0.1811 | -0.120R | no edge: excess +0.05 R, 90% CI top +0.08 < 0.1; as a trade -0.12R after costs on 4546 |
| [disc_usdcad_h1_252699_up07](disc_usdcad_h1_252699_up07.md) | rejected | 1052 | -0.045 R | [-0.108, +0.017] | 0.6607 | -0.140R | no edge: excess -0.05 R, 90% CI top +0.02 < 0.1; as a trade -0.14R after costs on 1235 |
| [disc_usdcad_h1_252699_up05](disc_usdcad_h1_252699_up05.md) | rejected | 2479 | -0.044 R | [-0.083, -0.004] | 0.3819 | -0.171R | no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.17R after costs on 3070 |
| [disc_audusd_h4_252699_up02](disc_audusd_h4_252699_up02.md) | rejected | 1191 | -0.042 R | [-0.100, +0.015] | 0.6708 | -0.084R | no edge: excess -0.04 R, 90% CI top +0.02 < 0.1; as a trade -0.08R after costs on 1893 |
| [disc_usdcad_h1_252699_down04](disc_usdcad_h1_252699_down04.md) | rejected | 2820 | -0.041 R | [-0.076, -0.005] | 0.3557 | -0.185R | no edge: excess -0.04 R, 90% CI top -0.01 < 0.1; as a trade -0.18R after costs on 3499 |
| [disc_audusd_h4_252699_up01](disc_audusd_h4_252699_up01.md) | rejected | 973 | +0.031 R | [-0.034, +0.096] | 0.8626 | -0.046R | no edge: excess +0.03 R, 90% CI top +0.10 < 0.1; as a trade -0.05R after costs on 1757 |
| [disc_usdcad_h1_252699_up01](disc_usdcad_h1_252699_up01.md) | rejected | 3222 | -0.026 R | [-0.061, +0.008] | 0.6557 | -0.120R | no edge: excess -0.03 R, 90% CI top +0.01 < 0.1; as a trade -0.12R after costs on 3945 |
| [disc_audusd_h4_252699_down02](disc_audusd_h4_252699_down02.md) | rejected | 1151 | +0.024 R | [-0.035, +0.083] | 0.9129 | -0.066R | no edge: excess +0.02 R, 90% CI top +0.08 < 0.1; as a trade -0.07R after costs on 1893 |
| [disc_usdcad_h1_252699_down02](disc_usdcad_h1_252699_down02.md) | rejected | 3799 | +0.022 R | [-0.008, +0.053] | 0.6857 | -0.130R | no edge: excess +0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.13R after costs on 4812 |
| [disc_usdcad_h1_252699_up03](disc_usdcad_h1_252699_up03.md) | rejected | 2785 | -0.012 R | [-0.048, +0.024] | 0.9667 | -0.101R | no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.10R after costs on 3465 |
