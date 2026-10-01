# Formations: the Formationer's verdicts

needs_more_data 14 · rejected 20

Excess = the move in the claimed direction vs the baseline, in ATR; q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs. Rules: src/tradelab/formations/run.py.

| formation | status | events | excess ATR | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [nas100_orb_breakout](nas100_orb_breakout.md) | needs_more_data | 2565 | +0.438 | [+0.093, +0.782] | 0.1043 | - | inconclusive: excess +0.44 ATR, q 0.104 |
| [nas100_opening_gap_fill](nas100_opening_gap_fill.md) | needs_more_data | 1276 | -0.268 | [-0.816, +0.280] | 1.0000 | - | inconclusive: excess -0.27 ATR, q 1.000 |
| [pwh_pwl_sweep_reversal](pwh_pwl_sweep_reversal.md) | needs_more_data | 5258 | +0.246 | [-0.043, +0.534] | 0.3199 | - | inconclusive: excess +0.25 ATR, q 0.320 |
| [double_bottom_top](double_bottom_top.md) | needs_more_data | 4407 | +0.126 | [+0.019, +0.233] | 0.2311 | - | inconclusive: excess +0.13 ATR, q 0.231 |
| [asian_range_judas_swing](asian_range_judas_swing.md) | needs_more_data | 9447 | +0.102 | [-0.013, +0.217] | 0.3673 | - | inconclusive: excess +0.10 ATR, q 0.367 |
| [xtiusd_eia_reaction_continuation](xtiusd_eia_reaction_continuation.md) | needs_more_data | 373 | +0.062 | [-0.188, +0.313] | 0.8449 | - | inconclusive: excess +0.06 ATR, q 0.845 |
| [fx_weekend_gap_fill](fx_weekend_gap_fill.md) | needs_more_data | 321 | -0.052 | [-1.394, +1.290] | 1.0000 | - | inconclusive: excess -0.05 ATR, q 1.000 |
| [month_end_fix_reversal](month_end_fix_reversal.md) | needs_more_data | 352 | -0.051 | [-0.243, +0.140] | 1.0000 | - | inconclusive: excess -0.05 ATR, q 1.000 |
| [pdh_sweep_reversal](pdh_sweep_reversal.md) | needs_more_data | 26831 | +0.030 | [-0.048, +0.107] | 1.0000 | - | inconclusive: excess +0.03 ATR, q 1.000 |
| [gold_pm_auction_move](gold_pm_auction_move.md) | needs_more_data | 1072 | +0.028 | [-0.101, +0.157] | 1.0000 | - | inconclusive: excess +0.03 ATR, q 1.000 |
| [key_reversal_bar](key_reversal_bar.md) | needs_more_data | 1730 | +0.024 | [-0.072, +0.119] | 1.0000 | - | inconclusive: excess +0.02 ATR, q 1.000 |
| [usdjpy_tokyo_fix_reversal](usdjpy_tokyo_fix_reversal.md) | needs_more_data | 1063 | +0.021 | [-0.141, +0.184] | 0.9979 | - | inconclusive: excess +0.02 ATR, q 0.998 |
| [nas100_turn_of_month](nas100_turn_of_month.md) | needs_more_data | 108 | +0.017 | [-0.208, +0.243] | 1.0000 | - | inconclusive: excess +0.02 ATR, q 1.000 |
| [turtle_soup_orb_fail_nas100](turtle_soup_orb_fail_nas100.md) | needs_more_data | 3110 | +0.001 | [-0.122, +0.124] | 1.0000 | - | inconclusive: excess +0.00 ATR, q 1.000 |
| [nas100_opex_pin](nas100_opex_pin.md) | rejected | 143 | -0.987 | [-1.653, -0.321] | 0.0657 | - | no edge: excess -0.99 ATR, 95% CI top -0.32 < 0.1 |
| [usdjpy_gotobi_prefix_rise](usdjpy_gotobi_prefix_rise.md) | rejected | 713 | +0.606 | [+0.266, +0.945] | 0.0057 | -0.498R | edge +0.61 ATR (q 0.006) doesn't pay: -0.50R after costs |
| [atr_spike_mean_reversion](atr_spike_mean_reversion.md) | rejected | 141 | -0.291 | [-0.610, +0.028] | 0.3461 | - | no edge: excess -0.29 ATR, 90% CI top +0.03 < 0.1 |
| [btc_weekend_monday_fade](btc_weekend_monday_fade.md) | rejected | 288 | -0.264 | [-0.467, -0.061] | 0.1323 | - | no edge: excess -0.26 ATR, 90% CI top -0.06 < 0.1 |
| [asian_range_london_breakout](asian_range_london_breakout.md) | rejected | 13726 | -0.120 | [-0.221, -0.019] | 0.1715 | - | no edge: excess -0.12 ATR, 90% CI top -0.02 < 0.1 |
| [nas100_last_half_hour_momentum](nas100_last_half_hour_momentum.md) | rejected | 6691 | -0.044 | [-0.102, +0.013] | 0.5521 | - | no edge: excess -0.04 ATR, 95% CI top +0.01 < 0.1 |
| [engulfing_at_extreme](engulfing_at_extreme.md) | rejected | 32035 | -0.040 | [-0.072, -0.008] | 0.1891 | - | no edge: excess -0.04 ATR, 95% CI top -0.01 < 0.1 |
| [inside_bar_breakout](inside_bar_breakout.md) | rejected | 103594 | -0.030 | [-0.045, -0.016] | 0.0017 | - | no edge: excess -0.03 ATR, 95% CI top -0.02 < 0.1 |
| [london_fix_reversal](london_fix_reversal.md) | rejected | 5492 | +0.025 | [-0.037, +0.087] | 1.0000 | - | no edge: excess +0.02 ATR, 95% CI top +0.09 < 0.1 |
| [nr7_breakout](nr7_breakout.md) | rejected | 139211 | -0.024 | [-0.036, -0.013] | 0.0011 | - | no edge: excess -0.02 ATR, 95% CI top -0.01 < 0.1 |
| [wide_range_bar_followthrough](wide_range_bar_followthrough.md) | rejected | 35695 | +0.023 | [+0.002, +0.044] | 0.1186 | - | no edge: excess +0.02 ATR, 95% CI top +0.04 < 0.1 |
| [pin_bar_rejection](pin_bar_rejection.md) | rejected | 20456 | -0.022 | [-0.053, +0.010] | 0.4798 | - | no edge: excess -0.02 ATR, 95% CI top +0.01 < 0.1 |
| [donchian20_breakout_continuation](donchian20_breakout_continuation.md) | rejected | 45659 | +0.020 | [-0.018, +0.059] | 0.7550 | - | no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1 |
| [bull_bear_flag](bull_bear_flag.md) | rejected | 6405 | +0.017 | [-0.036, +0.070] | 0.8494 | - | no edge: excess +0.02 ATR, 90% CI top +0.07 < 0.1 |
| [rsi2_oversold_uptrend](rsi2_oversold_uptrend.md) | rejected | 9034 | +0.017 | [-0.037, +0.070] | 0.9539 | - | no edge: excess +0.02 ATR, 95% CI top +0.07 < 0.1 |
| [vwap_reclaim_continuation](vwap_reclaim_continuation.md) | rejected | 15903 | +0.015 | [-0.014, +0.045] | 0.7436 | - | no edge: excess +0.02 ATR, 95% CI top +0.04 < 0.1 |
| [breakout_retest_pd_level](breakout_retest_pd_level.md) | rejected | 6315 | -0.010 | [-0.083, +0.062] | 0.9191 | - | no edge: excess -0.01 ATR, 90% CI top +0.06 < 0.1 |
| [bb_keltner_squeeze_release](bb_keltner_squeeze_release.md) | rejected | 15356 | +0.006 | [-0.025, +0.038] | 0.9031 | - | no edge: excess +0.01 ATR, 90% CI top +0.04 < 0.1 |
| [round_number_reaction_gold](round_number_reaction_gold.md) | rejected | 3049 | +0.004 | [-0.057, +0.065] | 1.0000 | - | no edge: excess +0.00 ATR, 95% CI top +0.06 < 0.1 |
| [round_number_stop_run_fx](round_number_stop_run_fx.md) | rejected | 17886 | +0.002 | [-0.034, +0.038] | 1.0000 | - | no edge: excess +0.00 ATR, 95% CI top +0.04 < 0.1 |
