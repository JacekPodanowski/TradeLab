# Formations: the Formationer's verdicts

needs_more_data 5 · rejected 19

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [disc_usdjpy_h1_252699_up06](disc_usdjpy_h1_252699_up06.md) | needs_more_data | 1226 | +0.065 R | [+0.009, +0.121] | 0.2840 | -0.043R | inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [disc_btcusd_h1_252699_up05](disc_btcusd_h1_252699_up05.md) | rejected | 1079 | -0.060 R | [-0.117, -0.003] | 0.3827 | -0.267R | no edge: excess -0.06 R, 90% CI top -0.00 < 0.1; as a trade -0.27R after costs on 1762 |
| [disc_usdjpy_h1_252699_up03](disc_usdjpy_h1_252699_up03.md) | rejected | 2405 | -0.042 R | [-0.081, -0.003] | 0.3511 | -0.113R | no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.11R after costs on 3364 |
| [disc_usdjpy_h1_252699_down03](disc_usdjpy_h1_252699_down03.md) | rejected | 3140 | +0.040 R | [+0.004, +0.075] | 0.3123 | -0.125R | no edge: excess +0.04 R, 90% CI top +0.07 < 0.1; as a trade -0.13R after costs on 3841 |
| [disc_btcusd_h1_252699_down01](disc_btcusd_h1_252699_down01.md) | rejected | 3449 | +0.032 R | [-0.002, +0.065] | 0.4571 | -0.284R | no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.28R after costs on 4579 |
| [disc_btcusd_h1_252699_up04](disc_btcusd_h1_252699_up04.md) | rejected | 1836 | +0.032 R | [-0.016, +0.079] | 0.7147 | -0.178R | no edge: excess +0.03 R, 90% CI top +0.08 < 0.1; as a trade -0.18R after costs on 2266 |
| [disc_usdjpy_h1_252699_down02](disc_usdjpy_h1_252699_down02.md) | rejected | 3144 | -0.025 R | [-0.060, +0.009] | 0.6178 | -0.164R | no edge: excess -0.03 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 4201 |
| [disc_usdjpy_h1_252699_up02](disc_usdjpy_h1_252699_up02.md) | rejected | 3632 | +0.025 R | [-0.008, +0.057] | 0.5925 | -0.073R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.07R after costs on 4503 |
| [disc_btcusd_h1_252699_up02](disc_btcusd_h1_252699_up02.md) | rejected | 3346 | +0.022 R | [-0.014, +0.057] | 0.7546 | -0.240R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.24R after costs on 4067 |
| [disc_usdjpy_h1_252699_down01](disc_usdjpy_h1_252699_down01.md) | rejected | 3674 | -0.018 R | [-0.051, +0.015] | 0.7849 | -0.163R | no edge: excess -0.02 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 4606 |
| [disc_usdjpy_h1_252699_up04](disc_usdjpy_h1_252699_up04.md) | rejected | 2899 | +0.012 R | [-0.024, +0.048] | 0.9381 | -0.097R | no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.10R after costs on 3480 |
| [disc_usdjpy_h1_252699_down04](disc_usdjpy_h1_252699_down04.md) | rejected | 1862 | +0.011 R | [-0.033, +0.056] | 0.9820 | -0.138R | no edge: excess +0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.14R after costs on 2632 |
| [disc_usdjpy_h1_252699_up05](disc_usdjpy_h1_252699_up05.md) | rejected | 1293 | +0.008 R | [-0.046, +0.062] | 1.0000 | -0.114R | no edge: excess +0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.11R after costs on 1887 |
| [disc_btcusd_h1_252699_up03](disc_btcusd_h1_252699_up03.md) | rejected | 2314 | -0.007 R | [-0.046, +0.033] | - | -0.224R | no edge: excess -0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.22R after costs on 3280 |
| [disc_usdjpy_h1_252699_down05](disc_usdjpy_h1_252699_down05.md) | rejected | 1903 | +0.007 R | [-0.037, +0.051] | 1.0000 | -0.151R | no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.15R after costs on 2349 |
| [disc_btcusd_h1_252699_down04](disc_btcusd_h1_252699_down04.md) | rejected | 1634 | +0.005 R | [-0.044, +0.054] | 1.0000 | -0.250R | no edge: excess +0.00 R, 90% CI top +0.05 < 0.1; as a trade -0.25R after costs on 2095 |
| [disc_btcusd_h1_252699_down03](disc_btcusd_h1_252699_down03.md) | rejected | 2646 | +0.004 R | [-0.035, +0.042] | 1.0000 | -0.285R | no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.28R after costs on 3931 |
| [disc_btcusd_h1_252699_down02](disc_btcusd_h1_252699_down02.md) | rejected | 3275 | +0.003 R | [-0.031, +0.038] | 1.0000 | -0.282R | no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.28R after costs on 4234 |
| [disc_btcusd_h1_252699_up01](disc_btcusd_h1_252699_up01.md) | rejected | 3378 | -0.001 R | [-0.034, +0.032] | 1.0000 | -0.270R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.27R after costs on 4370 |
| [disc_usdjpy_h1_252699_up01](disc_usdjpy_h1_252699_up01.md) | rejected | 3533 | -0.000 R | [-0.033, +0.032] | 1.0000 | -0.108R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 4556 |
