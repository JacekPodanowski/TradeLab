# Formations: the Formationer's verdicts

needs_more_data 6 · rejected 1

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [low_vol_prior_day_break](low_vol_prior_day_break.md) | needs_more_data | 423 | +0.105 R | [-0.003, +0.214] | 0.4410 | +0.064R | inconclusive: excess +0.11 R, q 0.441; as a trade +0.06R after costs on 548 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [outside_day_reversal](outside_day_reversal.md) | needs_more_data | - | - | - | - | - | EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, floor, folds, halving, mean, neighbours, online_fdr, oos, paired, pbo, ratio, sequential) |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [crypto_asian_range_break_continuation](crypto_asian_range_break_continuation.md) | rejected | 5599 | +0.060 R | [+0.036, +0.085] | 0.0016 | -0.325R / -0.216R at 2.02 ATR | edge +0.06 R (q 0.002) doesn't pay: -0.33R after costs; with a 2.02-ATR stop -0.22R |
