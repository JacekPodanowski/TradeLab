# Archive

What stopped being tested or used, and why (src/tradelab/archive.py; `tradelab archive restore` brings it back).

- 2026-10-03 · **asian_range_london_breakout** · rejected: no edge: excess -0.12 ATR, 90% CI top -0.02 < 0.1
- 2026-10-03 · **atr_spike_mean_reversion** · rejected: no edge: excess -0.29 ATR, 90% CI top +0.03 < 0.1
- 2026-10-03 · **bb_keltner_squeeze_release** · rejected: no edge: excess +0.01 ATR, 90% CI top +0.04 < 0.1
- 2026-10-03 · **breakout_retest_pd_level** · rejected: no edge: excess -0.01 ATR, 90% CI top +0.06 < 0.1
- 2026-10-03 · **btc_weekend_monday_fade** · rejected: no edge: excess -0.26 ATR, 90% CI top -0.06 < 0.1
- 2026-10-03 · **bull_bear_flag** · rejected: no edge: excess +0.02 ATR, 90% CI top +0.07 < 0.1
- 2026-10-03 · **donchian20_breakout_continuation** · rejected: no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1
- 2026-10-03 · **engulfing_at_extreme** · rejected: no edge: excess -0.04 ATR, 90% CI top -0.01 < 0.1
- 2026-10-03 · **inside_bar_breakout** (+ its inverse) · rejected (its inverse too): moves the other way: excess -0.03 ATR (q 0.001); the inverse inside_bar_breakout_inverse: rejected
- 2026-10-03 · **key_reversal_bar** · rejected: no edge: excess +0.01 ATR, 90% CI top +0.10 < 0.1
- 2026-10-03 · **london_fix_reversal** · rejected: no edge: excess +0.03 ATR, 90% CI top +0.08 < 0.1
- 2026-10-03 · **nas100_last_half_hour_momentum** · rejected: no edge: excess -0.05 ATR, 90% CI top +0.00 < 0.1
- 2026-10-03 · **nas100_orb_breakout** · rejected: edge +0.44 ATR (q 0.075) doesn't pay: -0.14R after costs
- 2026-10-03 · **nr7_breakout** (+ its inverse) · rejected (its inverse too): moves the other way: excess -0.02 ATR (q 0.001); the inverse nr7_breakout_inverse: rejected
- 2026-10-03 · **pdh_sweep_reversal** · rejected: no edge: excess +0.03 ATR, 90% CI top +0.09 < 0.1
- 2026-10-03 · **pin_bar_rejection** · rejected: no edge: excess -0.02 ATR, 90% CI top +0.01 < 0.1
- 2026-10-03 · **round_number_reaction_gold** · rejected: no edge: excess +0.01 ATR, 90% CI top +0.06 < 0.1
- 2026-10-03 · **round_number_stop_run_fx** · rejected: no edge: excess +0.00 ATR, 90% CI top +0.03 < 0.1
- 2026-10-03 · **rsi2_oversold_uptrend** · rejected: no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1
- 2026-10-03 · **usdjpy_gotobi_prefix_rise** · rejected: edge +0.60 ATR (q 0.005) doesn't pay: -0.50R after costs; with a 2.76-ATR stop -0.19R
- 2026-10-03 · **vwap_reclaim_continuation** · rejected: no edge: excess +0.02 ATR, 90% CI top +0.04 < 0.1
- 2026-10-03 · **wide_range_bar_followthrough** · rejected: edge +0.02 ATR (q 0.094) doesn't pay: -0.20R after costs
- 2026-10-03 · **xtiusd_last_half_hour_momentum** · rejected: no edge: excess -0.02 ATR, 90% CI top -0.00 < 0.1
- 2026-10-05 · **nfp_first15_continuation** · no direction after NFP: excess -0.00 ATR on 192 events (90% CI [-0.10,+0.09]), q 0.98, no symbol or half positive; only volatility: 28% vs 18% reach 0.5 ATR
- 2026-10-05 · **xtiusd_friday_afternoon_long** · no edge: excess +0.02 ATR on 439 Fridays (90% CI [-0.01,+0.04]), q 0.62; 1st half +0.05, 2nd half -0.02: faded
- 2026-10-06 · **turtle_soup_orb_fail_nas100** · flat: excess +0.00 ATR on 3110 events (90% CI [-0.10,+0.10]), q 0.99; no regime, side or half significant
- 2026-10-06 · **usdjpy_tokyo_fix_reversal** · flat: excess +0.01 ATR on 1063 days (90% CI [-0.13,+0.15]), q 0.97; both halves ~0
- 2026-10-06 · **gold_pm_auction_move** · flat: excess +0.03 ATR on 1072 days (90% CI [-0.08,+0.14]), q 0.87; halves disagree (-0.04 / +0.09)
- 2026-10-06 · **month_end_fix_reversal** · flat: excess -0.05 ATR on 352 events / 118 month-ends (90% CI [-0.21,+0.11]), q 0.86; no side positive
- 2026-10-06 · **ny_sweep_london_range_reversal** · study 2 (2026-10-06): 4,931 events on NAS100/XAUUSD/EURUSD M5 over 10 years, excess -0.02 ATR, 90% CI [-0.105, +0.067], q 0.92: no edge; the LiquiditySweep repo's claim doesn't hold on our data
