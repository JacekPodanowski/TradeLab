# Formations: the Formationer's verdicts

needs_more_data 6 · rejected 10

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [low_vol_prior_day_break](low_vol_prior_day_break.md) | needs_more_data | 423 | +0.105 R | [-0.003, +0.214] | 0.4410 | +0.064R | inconclusive: excess +0.11 R, q 0.441; as a trade +0.06R after costs on 548 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [outside_day_reversal](outside_day_reversal.md) | needs_more_data | - | - | - | - | - | EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, floor, folds, halving, mean, neighbours, online_fdr, oos, paired, pbo, ratio, sequential) |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [disc_nas100_h1_252699_up01](disc_nas100_h1_252699_up01.md) | rejected | 3082 | +0.023 R | [-0.013, +0.060] | 0.7068 | -0.102R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 4064 |
| [disc_nas100_h1_252699_down05](disc_nas100_h1_252699_down05.md) | rejected | 1450 | -0.020 R | [-0.075, +0.035] | 0.9003 | -0.149R | no edge: excess -0.02 R, 90% CI top +0.03 < 0.1; as a trade -0.15R after costs on 1852 |
| [disc_nas100_h1_252699_up05](disc_nas100_h1_252699_up05.md) | rejected | 1151 | -0.020 R | [-0.081, +0.042] | - | -0.100R | no edge: excess -0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.10R after costs on 1776 |
| [disc_nas100_h1_252699_up03](disc_nas100_h1_252699_up03.md) | rejected | 2152 | +0.019 R | [-0.025, +0.064] | 0.8529 | -0.099R | no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 3070 |
| [disc_nas100_h1_252699_down01](disc_nas100_h1_252699_down01.md) | rejected | 3357 | -0.017 R | [-0.051, +0.018] | 0.8226 | -0.169R | no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.17R after costs on 4456 |
| [disc_nas100_h1_252699_up04](disc_nas100_h1_252699_up04.md) | rejected | 2519 | -0.012 R | [-0.051, +0.027] | - | -0.126R | no edge: excess -0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.13R after costs on 3077 |
| [disc_nas100_h1_252699_up02](disc_nas100_h1_252699_up02.md) | rejected | 3205 | -0.011 R | [-0.046, +0.024] | 0.9015 | -0.108R | no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.11R after costs on 4000 |
| [disc_nas100_h1_252699_down02](disc_nas100_h1_252699_down02.md) | rejected | 2955 | -0.003 R | [-0.040, +0.033] | - | -0.173R | no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 4127 |
| [disc_nas100_h1_252699_down04](disc_nas100_h1_252699_down04.md) | rejected | 2114 | +0.001 R | [-0.042, +0.045] | 1.0000 | -0.154R | no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.15R after costs on 3044 |
| [disc_nas100_h1_252699_down03](disc_nas100_h1_252699_down03.md) | rejected | 2654 | -0.000 R | [-0.039, +0.039] | 1.0000 | -0.172R | no edge: excess -0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.17R after costs on 3474 |
