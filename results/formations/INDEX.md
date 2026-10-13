# Formations: the Formationer's verdicts

needs_more_data 10 · rejected 5

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [herd_climax_reversal_wide](herd_climax_reversal_wide.md) | needs_more_data | 59 | +0.122 R | [-0.033, +0.277] | - | - | 59 events < 100 |
| [disc_usdjpy_h1_252699_up06](disc_usdjpy_h1_252699_up06.md) | needs_more_data | 1226 | +0.065 R | [+0.009, +0.121] | 0.2840 | -0.043R | inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522 |
| [disc_ger40_h1_252699_down06](disc_ger40_h1_252699_down06.md) | needs_more_data | 930 | +0.063 R | [-0.008, +0.133] | 0.5439 | -0.025R | inconclusive: excess +0.06 R, q 0.544; as a trade -0.02R after costs on 1187 |
| [disc_audusd_h4_252699_down01](disc_audusd_h4_252699_down01.md) | needs_more_data | 981 | +0.051 R | [-0.012, +0.114] | 0.6301 | -0.039R | inconclusive: excess +0.05 R, q 0.630; as a trade -0.04R after costs on 1659 |
| [disc_audusd_h1_252699_down06](disc_audusd_h1_252699_down06.md) | needs_more_data | 1151 | +0.049 R | [-0.009, +0.107] | 0.5979 | -0.028R | inconclusive: excess +0.05 R, q 0.598; as a trade -0.03R after costs on 1660 |
| [disc_xauusd_h4_252699_up02](disc_xauusd_h4_252699_up02.md) | needs_more_data | 980 | +0.036 R | [-0.031, +0.102] | 0.8127 | -0.001R | inconclusive: excess +0.04 R, q 0.813; as a trade -0.00R after costs on 1543 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [disc_solusd_h4_252699_up02](disc_solusd_h4_252699_up02.md) | rejected | 552 | +0.123 R | [+0.035, +0.210] | 0.2001 | -0.316R | doesn't pay: excess +0.12 R (q 0.200), but as a trade -0.32R after costs, 90% CI top -0.25 < 0 on 772 |
| [disc_solusd_h4_252699_down01](disc_solusd_h4_252699_down01.md) | rejected | 503 | -0.083 R | [-0.169, +0.002] | 0.5077 | -0.497R | no edge: excess -0.08 R, 90% CI top +0.00 < 0.1; as a trade -0.50R after costs on 854 |
| [disc_solusd_h4_252699_up01](disc_solusd_h4_252699_up01.md) | rejected | 555 | -0.060 R | [-0.144, +0.023] | 0.6801 | -0.439R | no edge: excess -0.06 R, 90% CI top +0.02 < 0.1; as a trade -0.44R after costs on 869 |
| [disc_solusd_h4_252699_down02](disc_solusd_h4_252699_down02.md) | rejected | 614 | +0.056 R | [-0.027, +0.138] | 0.7345 | -0.529R | doesn't pay: excess +0.06 R (q 0.735), but as a trade -0.53R after costs, 90% CI top -0.46 < 0 on 920 |
| [prior_bar_breach_commitment](prior_bar_breach_commitment.md) | rejected | 27239 | -0.002 R | [-0.012, +0.008] | 1.0000 | -0.161R | no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 37085 |
