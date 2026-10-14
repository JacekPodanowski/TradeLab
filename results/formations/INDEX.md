# Formations: the Formationer's verdicts

needs_more_data 12 · rejected 5

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [fear_index_extreme_fear_rebound_wide](fear_index_extreme_fear_rebound_wide.md) | needs_more_data | 342 | +0.168 R | [-0.029, +0.365] | 0.5866 | +0.080R | inconclusive: excess +0.17 R, q 0.587; as a trade +0.08R after costs on 1024 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [herd_climax_reversal_wide](herd_climax_reversal_wide.md) | needs_more_data | 59 | +0.122 R | [-0.033, +0.277] | - | - | 59 events < 100 |
| [disc_usdjpy_h1_252699_up06](disc_usdjpy_h1_252699_up06.md) | needs_more_data | 1226 | +0.065 R | [+0.009, +0.121] | 0.2840 | -0.043R | inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522 |
| [disc_ger40_h1_252699_down06](disc_ger40_h1_252699_down06.md) | needs_more_data | 930 | +0.063 R | [-0.008, +0.133] | 0.5439 | -0.025R | inconclusive: excess +0.06 R, q 0.544; as a trade -0.02R after costs on 1187 |
| [disc_audusd_h4_252699_down01](disc_audusd_h4_252699_down01.md) | needs_more_data | 981 | +0.051 R | [-0.012, +0.114] | 0.6301 | -0.039R | inconclusive: excess +0.05 R, q 0.630; as a trade -0.04R after costs on 1659 |
| [opening_week_tuesday_tell](opening_week_tuesday_tell.md) | needs_more_data | 251 | +0.050 R | [-0.075, +0.176] | 0.9138 | -0.055R | inconclusive: excess +0.05 R, q 0.914; as a trade -0.05R after costs on 252 |
| [disc_audusd_h1_252699_down06](disc_audusd_h1_252699_down06.md) | needs_more_data | 1151 | +0.049 R | [-0.009, +0.107] | 0.5979 | -0.028R | inconclusive: excess +0.05 R, q 0.598; as a trade -0.03R after costs on 1660 |
| [disc_xauusd_h4_252699_up02](disc_xauusd_h4_252699_up02.md) | needs_more_data | 980 | +0.036 R | [-0.031, +0.102] | 0.8127 | -0.001R | inconclusive: excess +0.04 R, q 0.813; as a trade -0.00R after costs on 1543 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [open_drive_continuation](open_drive_continuation.md) | rejected | 2673 | +0.049 R | [+0.011, +0.087] | 0.2642 | -0.185R | no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.19R after costs on 2644 |
| [open_test_drive_reversal](open_test_drive_reversal.md) | rejected | 5550 | +0.022 R | [-0.002, +0.045] | 0.5229 | -0.223R | no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.22R after costs on 7471 |
| [sr_touch_count_bounce_inverse](sr_touch_count_bounce_inverse.md) | rejected | 1806159 | +0.003 R | [+0.002, +0.004] | 0.0936 | -0.606R / -0.262R at 3.32 ATR | edge +0.00 R (q 0.094) doesn't pay: -0.61R after costs; with a 3.32-ATR stop -0.26R |
| [modified_hikkake](modified_hikkake.md) | rejected | 30182 | -0.002 R | [-0.011, +0.007] | 1.0000 | -0.098R | no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.10R after costs on 40832 |
| [sr_touch_count_bounce](sr_touch_count_bounce.md) | rejected | 1806159 | -0.002 R | [-0.003, -0.001] | 0.0936 | - | moves the other way: excess -0.00 R (q 0.094); the inverse sr_touch_count_bounce_inverse: rejected |
