# Formations: the Formationer's verdicts

needs_more_data 15 · rejected 26

Excess = the move in the claimed direction vs the baseline, in ATR; q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs. Rules: src/tradelab/formations/run.py.

| formation | status | events | excess ATR | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [nas100_opex_pin_inverse](nas100_opex_pin_inverse.md) | needs_more_data | 143 | +0.954 | [+0.403, +1.506] | 0.0432 | +0.046R | edge +0.95 ATR (q 0.043), +0.05R/trade, CI spans 0 |
| [nas100_opening_gap_fill](nas100_opening_gap_fill.md) | needs_more_data | 1276 | -0.262 | [-0.721, +0.198] | 0.7138 | - | inconclusive: excess -0.26 ATR, q 0.714 |
| [pwh_pwl_sweep_reversal](pwh_pwl_sweep_reversal.md) | needs_more_data | 5257 | +0.232 | [-0.011, +0.475] | 0.3261 | - | inconclusive: excess +0.23 ATR, q 0.326 |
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
| [usdjpy_gotobi_prefix_rise](usdjpy_gotobi_prefix_rise.md) | rejected | 713 | +0.599 | [+0.315, +0.884] | 0.0054 | -0.498R / -0.194R at 2.76 ATR | edge +0.60 ATR (q 0.005) doesn't pay: -0.50R after costs; with a 2.76-ATR stop -0.19R |
| [nas100_orb_breakout](nas100_orb_breakout.md) | rejected | 2565 | +0.442 | [+0.153, +0.731] | 0.0754 | -0.144R | edge +0.44 ATR (q 0.075) doesn't pay: -0.14R after costs |
| [atr_spike_mean_reversion](atr_spike_mean_reversion.md) | rejected | 141 | -0.291 | [-0.610, +0.028] | 0.3461 | - | no edge: excess -0.29 ATR, 90% CI top +0.03 < 0.1 |
| [btc_weekend_monday_fade](btc_weekend_monday_fade.md) | rejected | 288 | -0.264 | [-0.467, -0.061] | 0.1323 | - | no edge: excess -0.26 ATR, 90% CI top -0.06 < 0.1 |
| [asian_range_london_breakout](asian_range_london_breakout.md) | rejected | 13726 | -0.120 | [-0.221, -0.019] | 0.1715 | - | no edge: excess -0.12 ATR, 90% CI top -0.02 < 0.1 |
| [nas100_last_half_hour_momentum](nas100_last_half_hour_momentum.md) | rejected | 6691 | -0.045 | [-0.094, +0.003] | 0.3456 | - | no edge: excess -0.05 ATR, 90% CI top +0.00 < 0.1 |
| [engulfing_at_extreme](engulfing_at_extreme.md) | rejected | 32010 | -0.039 | [-0.066, -0.012] | 0.1021 | - | no edge: excess -0.04 ATR, 90% CI top -0.01 < 0.1 |
| [inside_bar_breakout](inside_bar_breakout.md) | rejected | 103477 | -0.030 | [-0.042, -0.018] | 0.0008 | - | moves the other way: excess -0.03 ATR (q 0.001); the inverse inside_bar_breakout_inverse: rejected |
| [inside_bar_breakout_inverse](inside_bar_breakout_inverse.md) | rejected | 103477 | +0.030 | [+0.018, +0.042] | 0.0008 | -0.196R | edge +0.03 ATR (q 0.001) doesn't pay: -0.20R after costs |
| [pdh_sweep_reversal](pdh_sweep_reversal.md) | rejected | 26831 | +0.028 | [-0.037, +0.093] | 0.7996 | - | no edge: excess +0.03 ATR, 90% CI top +0.09 < 0.1 |
| [london_fix_reversal](london_fix_reversal.md) | rejected | 5492 | +0.025 | [-0.026, +0.077] | 0.7964 | - | no edge: excess +0.03 ATR, 90% CI top +0.08 < 0.1 |
| [wide_range_bar_followthrough](wide_range_bar_followthrough.md) | rejected | 35671 | +0.024 | [+0.007, +0.042] | 0.0936 | -0.198R | edge +0.02 ATR (q 0.094) doesn't pay: -0.20R after costs |
| [nr7_breakout](nr7_breakout.md) | rejected | 138965 | -0.023 | [-0.033, -0.013] | 0.0010 | - | moves the other way: excess -0.02 ATR (q 0.001); the inverse nr7_breakout_inverse: rejected |
| [nr7_breakout_inverse](nr7_breakout_inverse.md) | rejected | 138965 | +0.023 | [+0.013, +0.033] | 0.0010 | -0.207R | edge +0.02 ATR (q 0.001) doesn't pay: -0.21R after costs |
| [xtiusd_last_half_hour_momentum](xtiusd_last_half_hour_momentum.md) | rejected | 5847 | -0.023 | [-0.046, -0.000] | 0.2893 | - | no edge: excess -0.02 ATR, 90% CI top -0.00 < 0.1 |
| [pin_bar_rejection](pin_bar_rejection.md) | rejected | 20434 | -0.021 | [-0.047, +0.005] | 0.4112 | - | no edge: excess -0.02 ATR, 90% CI top +0.01 < 0.1 |
| [donchian20_breakout_continuation](donchian20_breakout_continuation.md) | rejected | 45659 | +0.020 | [-0.018, +0.059] | 0.7550 | - | no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1 |
| [rsi2_oversold_uptrend](rsi2_oversold_uptrend.md) | rejected | 9034 | +0.019 | [-0.026, +0.064] | 0.8367 | - | no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1 |
| [bull_bear_flag](bull_bear_flag.md) | rejected | 6405 | +0.017 | [-0.036, +0.070] | 0.8494 | - | no edge: excess +0.02 ATR, 90% CI top +0.07 < 0.1 |
| [vwap_reclaim_continuation](vwap_reclaim_continuation.md) | rejected | 15903 | +0.016 | [-0.009, +0.040] | 0.6603 | - | no edge: excess +0.02 ATR, 90% CI top +0.04 < 0.1 |
| [breakout_retest_pd_level](breakout_retest_pd_level.md) | rejected | 6315 | -0.010 | [-0.083, +0.062] | 0.9191 | - | no edge: excess -0.01 ATR, 90% CI top +0.06 < 0.1 |
| [key_reversal_bar](key_reversal_bar.md) | rejected | 1511 | +0.010 | [-0.076, +0.097] | 0.9537 | - | no edge: excess +0.01 ATR, 90% CI top +0.10 < 0.1 |
| [bb_keltner_squeeze_release](bb_keltner_squeeze_release.md) | rejected | 15356 | +0.006 | [-0.025, +0.038] | 0.9031 | - | no edge: excess +0.01 ATR, 90% CI top +0.04 < 0.1 |
| [round_number_reaction_gold](round_number_reaction_gold.md) | rejected | 3043 | +0.005 | [-0.046, +0.057] | 0.9562 | - | no edge: excess +0.01 ATR, 90% CI top +0.06 < 0.1 |
| [round_number_stop_run_fx](round_number_stop_run_fx.md) | rejected | 17886 | +0.004 | [-0.027, +0.034] | 0.9555 | - | no edge: excess +0.00 ATR, 90% CI top +0.03 < 0.1 |
