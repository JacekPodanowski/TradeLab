# Formations: the Formationer's verdicts

needs_more_data 9 · rejected 9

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
| [disc_ethusd_h1_252699_down05](disc_ethusd_h1_252699_down05.md) | rejected | 1047 | -0.102 R | [-0.166, -0.038] | 0.1156 | -0.430R | no edge: excess -0.10 R, 90% CI top -0.04 < 0.1; as a trade -0.43R after costs on 1736 |
| [disc_ethusd_h1_252699_up02](disc_ethusd_h1_252699_up02.md) | rejected | 3301 | +0.042 R | [+0.007, +0.078] | 0.3151 | -0.295R | no edge: excess +0.04 R, 90% CI top +0.08 < 0.1; as a trade -0.29R after costs on 4042 |
| [disc_ethusd_h1_252699_up03](disc_ethusd_h1_252699_up03.md) | rejected | 2163 | -0.042 R | [-0.083, -0.001] | 0.4314 | -0.336R | no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.34R after costs on 3202 |
| [disc_ethusd_h1_252699_down04](disc_ethusd_h1_252699_down04.md) | rejected | 1654 | +0.038 R | [-0.013, +0.090] | 0.6618 | -0.341R | no edge: excess +0.04 R, 90% CI top +0.09 < 0.1; as a trade -0.34R after costs on 2205 |
| [disc_ethusd_h1_252699_down03](disc_ethusd_h1_252699_down03.md) | rejected | 2422 | -0.037 R | [-0.078, +0.004] | 0.5525 | -0.393R | no edge: excess -0.04 R, 90% CI top +0.00 < 0.1; as a trade -0.39R after costs on 3538 |
| [disc_ethusd_h1_252699_down02](disc_ethusd_h1_252699_down02.md) | rejected | 2997 | +0.025 R | [-0.013, +0.064] | 0.7520 | -0.366R | no edge: excess +0.03 R, 90% CI top +0.06 < 0.1; as a trade -0.37R after costs on 3802 |
| [disc_ethusd_h1_252699_up04](disc_ethusd_h1_252699_up04.md) | rejected | 1801 | +0.018 R | [-0.028, +0.065] | 0.9255 | -0.281R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.28R after costs on 2173 |
| [disc_ethusd_h1_252699_down01](disc_ethusd_h1_252699_down01.md) | rejected | 3209 | -0.002 R | [-0.038, +0.033] | - | -0.402R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.40R after costs on 4252 |
| [disc_ethusd_h1_252699_up01](disc_ethusd_h1_252699_up01.md) | rejected | 3512 | +0.002 R | [-0.032, +0.036] | 1.0000 | -0.326R | no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.33R after costs on 4698 |
