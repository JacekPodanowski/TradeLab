# Formations: the Formationer's verdicts

needs_more_data 16 · rejected 3

Excess = the move in the claimed direction vs the baseline, in ATR; q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs. Rules: src/tradelab/formations/run.py.

| formation | status | events | excess ATR | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [nas100_opex_pin_inverse](nas100_opex_pin_inverse.md) | needs_more_data | 143 | +0.954 | [+0.403, +1.506] | 0.0432 | +0.046R | edge +0.95 ATR (q 0.043), +0.05R/trade, CI spans 0 |
| [nas100_opening_gap_fill](nas100_opening_gap_fill.md) | needs_more_data | 1276 | -0.262 | [-0.721, +0.198] | 0.7138 | - | inconclusive: excess -0.26 ATR, q 0.714 |
| [pwh_pwl_sweep_reversal](pwh_pwl_sweep_reversal.md) | needs_more_data | 5257 | +0.232 | [-0.011, +0.475] | 0.3261 | - | inconclusive: excess +0.23 ATR, q 0.326 |
| [nas100_down_week_long](nas100_down_week_long.md) | needs_more_data | 209 | +0.198 | [+0.054, +0.341] | 0.1076 | - | inconclusive: excess +0.20 ATR, q 0.108 |
| [xtiusd_eia_day_last_half_hour](xtiusd_eia_day_last_half_hour.md) | needs_more_data | 299 | +0.131 | [-0.134, +0.395] | 0.7839 | - | inconclusive: excess +0.13 ATR, q 0.784 |
| [double_bottom_top](double_bottom_top.md) | needs_more_data | 4273 | +0.130 | [+0.039, +0.221] | 0.1094 | - | inconclusive: excess +0.13 ATR, q 0.109 |
| [asian_range_judas_swing](asian_range_judas_swing.md) | needs_more_data | 9447 | +0.102 | [-0.013, +0.217] | 0.3673 | - | inconclusive: excess +0.10 ATR, q 0.367 |
| [btc_overnight_10d_high](btc_overnight_10d_high.md) | needs_more_data | 266 | +0.081 | [+0.001, +0.161] | 0.2872 | - | inconclusive: excess +0.08 ATR, q 0.287 |
| [nas100_three_down_days](nas100_three_down_days.md) | needs_more_data | 112 | -0.075 | [-0.278, +0.128] | 0.8518 | - | inconclusive: excess -0.07 ATR, q 0.852 |
| [xtiusd_eia_reaction_continuation](xtiusd_eia_reaction_continuation.md) | needs_more_data | 372 | +0.065 | [-0.146, +0.275] | 0.8599 | - | inconclusive: excess +0.06 ATR, q 0.860 |
| [fx_weekend_gap_fill](fx_weekend_gap_fill.md) | needs_more_data | 321 | -0.054 | [-1.177, +1.069] | 0.9729 | - | inconclusive: excess -0.05 ATR, q 0.973 |
| [month_end_fix_reversal](month_end_fix_reversal.md) | needs_more_data | 352 | -0.053 | [-0.214, +0.107] | 0.8568 | - | inconclusive: excess -0.05 ATR, q 0.857 |
| [gold_pm_auction_move](gold_pm_auction_move.md) | needs_more_data | 1072 | +0.029 | [-0.079, +0.137] | 0.8741 | - | inconclusive: excess +0.03 ATR, q 0.874 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.019 | [-0.169, +0.207] | 0.9602 | - | inconclusive: excess +0.02 ATR, q 0.960 |
| [usdjpy_tokyo_fix_reversal](usdjpy_tokyo_fix_reversal.md) | needs_more_data | 1063 | +0.011 | [-0.126, +0.147] | 0.9656 | - | inconclusive: excess +0.01 ATR, q 0.966 |
| [turtle_soup_orb_fail_nas100](turtle_soup_orb_fail_nas100.md) | needs_more_data | 3110 | +0.001 | [-0.102, +0.104] | 0.9900 | - | inconclusive: excess +0.00 ATR, q 0.990 |
| [nas100_opex_pin](nas100_opex_pin.md) | rejected | 143 | -0.954 | [-1.506, -0.403] | 0.0432 | - | moves the other way: excess -0.95 ATR (q 0.043); the inverse nas100_opex_pin_inverse: needs_more_data |
| [xtiusd_friday_afternoon_long](xtiusd_friday_afternoon_long.md) | rejected | 439 | +0.016 | [-0.008, +0.040] | 0.6217 | - | no edge: excess +0.02 ATR, 90% CI top +0.04 < 0.1 |
| [nfp_first15_continuation](nfp_first15_continuation.md) | rejected | 192 | -0.004 | [-0.096, +0.088] | 0.9836 | - | no edge: excess -0.00 ATR, 90% CI top +0.09 < 0.1 |
