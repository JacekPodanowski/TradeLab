# Formations: the Formationer's verdicts

needs_more_data 4 · rejected 16

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [disc_eurusd_h1_252699_up02](disc_eurusd_h1_252699_up02.md) | rejected | 2512 | +0.074 R | [+0.033, +0.115] | 0.0343 | -0.059R | edge +0.07 R (q 0.034) doesn't pay: -0.06R after costs |
| [disc_eurusd_h1_252699_up04](disc_eurusd_h1_252699_up04.md) | rejected | 1826 | +0.070 R | [+0.022, +0.118] | 0.1257 | -0.073R | doesn't pay: excess +0.07 R (q 0.126), but as a trade -0.07R after costs, 90% CI top -0.03 < 0 on 2546 |
| [disc_eurusd_h1_252699_down04](disc_eurusd_h1_252699_down04.md) | rejected | 2335 | -0.064 R | [-0.104, -0.023] | 0.0908 | - | moves the other way: excess -0.06 R (q 0.091); the inverse disc_eurusd_h1_252699_down04_inverse: rejected |
| [disc_eurusd_h1_252699_up06](disc_eurusd_h1_252699_up06.md) | rejected | 865 | +0.042 R | [-0.026, +0.110] | 0.7213 | -0.117R | doesn't pay: excess +0.04 R (q 0.721), but as a trade -0.12R after costs, 90% CI top -0.06 < 0 on 1313 |
| [reversed_donchian_mr](reversed_donchian_mr.md) | rejected | 5626 | -0.033 R | [-0.060, -0.006] | 0.2260 | -0.164R | no edge: excess -0.03 R, 90% CI top -0.01 < 0.1; as a trade -0.16R after costs on 10662 |
| [asia_expansion_reversal](asia_expansion_reversal.md) | rejected | 10668 | +0.028 R | [+0.017, +0.040] | 0.0011 | -0.524R / -0.308R at 2.82 ATR | edge +0.03 R (q 0.001) doesn't pay: -0.52R after costs; with a 2.82-ATR stop -0.31R |
| [disc_eurusd_h1_252699_up05](disc_eurusd_h1_252699_up05.md) | rejected | 2115 | -0.026 R | [-0.069, +0.017] | 0.7268 | -0.138R | no edge: excess -0.03 R, 90% CI top +0.02 < 0.1; as a trade -0.14R after costs on 2572 |
| [dual_keltner_counter_inverse](dual_keltner_counter_inverse.md) | rejected | 20430 | +0.022 R | [+0.010, +0.033] | 0.0354 | -0.151R | edge +0.02 R (q 0.035) doesn't pay: -0.15R after costs |
| [disc_eurusd_h1_252699_down04_inverse](disc_eurusd_h1_252699_down04_inverse.md) | rejected | 2335 | +0.021 R | [-0.019, +0.061] | 0.0908 | -0.082R | edge +0.02 R (q 0.091) doesn't pay: -0.08R after costs |
| [dual_keltner_counter](dual_keltner_counter.md) | rejected | 20430 | -0.020 R | [-0.031, -0.009] | 0.0354 | - | moves the other way: excess -0.02 R (q 0.035); the inverse dual_keltner_counter_inverse: rejected |
| [disc_eurusd_h1_252699_up01](disc_eurusd_h1_252699_up01.md) | rejected | 3410 | -0.018 R | [-0.052, +0.015] | 0.7729 | -0.120R | no edge: excess -0.02 R, 90% CI top +0.01 < 0.1; as a trade -0.12R after costs on 4350 |
| [disc_eurusd_h1_252699_down05](disc_eurusd_h1_252699_down05.md) | rejected | 1341 | +0.017 R | [-0.037, +0.070] | 0.9298 | -0.080R | no edge: excess +0.02 R, 90% CI top +0.07 < 0.1; as a trade -0.08R after costs on 1920 |
| [disc_eurusd_h1_252699_down01](disc_eurusd_h1_252699_down01.md) | rejected | 3246 | +0.013 R | [-0.022, +0.048] | 0.9300 | -0.089R | no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.09R after costs on 4205 |
| [disc_eurusd_h1_252699_down02](disc_eurusd_h1_252699_down02.md) | rejected | 2642 | +0.010 R | [-0.029, +0.048] | 0.9779 | -0.073R | no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.07R after costs on 3601 |
| [disc_eurusd_h1_252699_down03](disc_eurusd_h1_252699_down03.md) | rejected | 3221 | -0.002 R | [-0.037, +0.032] | 1.0000 | -0.108R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 3946 |
| [disc_eurusd_h1_252699_up03](disc_eurusd_h1_252699_up03.md) | rejected | 2992 | -0.002 R | [-0.038, +0.033] | 1.0000 | -0.107R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 3594 |
