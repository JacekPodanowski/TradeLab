# Formations: the Formationer's verdicts

needs_more_data 7 · rejected 16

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
| [disc_ger40_h1_252699_up01](disc_ger40_h1_252699_up01.md) | rejected | 3120 | +0.073 R | [+0.037, +0.109] | 0.0162 | -0.052R | edge +0.07 R (q 0.016) doesn't pay: -0.05R after costs |
| [disc_ger40_h1_252699_down04](disc_ger40_h1_252699_down04.md) | rejected | 2369 | +0.053 R | [+0.010, +0.096] | 0.2757 | -0.085R | no edge: excess +0.05 R, 90% CI top +0.10 < 0.1; as a trade -0.08R after costs on 3039 |
| [disc_ger40_h1_252699_up03](disc_ger40_h1_252699_up03.md) | rejected | 2984 | +0.027 R | [-0.009, +0.064] | 0.6515 | -0.060R | no edge: excess +0.03 R, 90% CI top +0.06 < 0.1; as a trade -0.06R after costs on 3817 |
| [disc_ger40_h1_252699_down02](disc_ger40_h1_252699_down02.md) | rejected | 3361 | -0.026 R | [-0.060, +0.008] | 0.6703 | -0.157R | no edge: excess -0.03 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 4601 |
| [disc_ger40_h1_252699_down03](disc_ger40_h1_252699_down03.md) | rejected | 2241 | -0.024 R | [-0.065, +0.017] | - | -0.124R | no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.12R after costs on 3199 |
| [disc_ger40_h1_252699_up04](disc_ger40_h1_252699_up04.md) | rejected | 2460 | +0.024 R | [-0.015, +0.063] | 0.7784 | -0.067R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.07R after costs on 2986 |
| [disc_ger40_h1_252699_up05](disc_ger40_h1_252699_up05.md) | rejected | 1817 | -0.022 R | [-0.070, +0.027] | 0.8939 | -0.087R | no edge: excess -0.02 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 2663 |
| [xauusd_noon_last_halfhour_momentum](xauusd_noon_last_halfhour_momentum.md) | rejected | 3869 | +0.017 R | [+0.002, +0.032] | 0.3386 | -0.100R | no edge: excess +0.02 R, 90% CI top +0.03 < 0.1; as a trade -0.10R after costs on 3758 |
| [disc_ger40_h1_252699_down05](disc_ger40_h1_252699_down05.md) | rejected | 899 | +0.014 R | [-0.053, +0.082] | 1.0000 | -0.083R | no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.08R after costs on 1330 |
| [disc_ger40_h1_252699_up02](disc_ger40_h1_252699_up02.md) | rejected | 2554 | -0.011 R | [-0.051, +0.029] | 0.9779 | -0.078R | no edge: excess -0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.08R after costs on 3327 |
| [disc_ger40_h4_252699_up01](disc_ger40_h4_252699_up01.md) | rejected | 875 | -0.011 R | [-0.081, +0.060] | 1.0000 | -0.025R | no edge: excess -0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.03R after costs on 1605 |
| [disc_ger40_h4_252699_down02](disc_ger40_h4_252699_down02.md) | rejected | 850 | +0.007 R | [-0.065, +0.079] | 1.0000 | -0.095R | no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.10R after costs on 1418 |
| [disc_ger40_h4_252699_down01](disc_ger40_h4_252699_down01.md) | rejected | 1159 | +0.004 R | [-0.056, +0.064] | 1.0000 | -0.115R | no edge: excess +0.00 R, 90% CI top +0.06 < 0.1; as a trade -0.11R after costs on 2053 |
| [disc_ger40_h1_252699_down01](disc_ger40_h1_252699_down01.md) | rejected | 3519 | -0.003 R | [-0.036, +0.031] | 1.0000 | -0.143R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.14R after costs on 4603 |
| [disc_ger40_h1_252699_up06](disc_ger40_h1_252699_up06.md) | rejected | 764 | -0.003 R | [-0.078, +0.072] | 1.0000 | -0.091R | no edge: excess -0.00 R, 90% CI top +0.07 < 0.1; as a trade -0.09R after costs on 1224 |
| [disc_ger40_h4_252699_up02](disc_ger40_h4_252699_up02.md) | rejected | 1155 | -0.002 R | [-0.061, +0.057] | - | -0.033R | no edge: excess -0.00 R, 90% CI top +0.06 < 0.1; as a trade -0.03R after costs on 1843 |
