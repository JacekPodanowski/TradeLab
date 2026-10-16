# Formations: the Formationer's verdicts

needs_more_data 15 · rejected 4

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [island_reversal_bottom_wide](island_reversal_bottom_wide.md) | needs_more_data | 38 | +0.390 R | [+0.122, +0.659] | - | - | 38 events < 100 |
| [fear_index_extreme_fear_rebound_wide](fear_index_extreme_fear_rebound_wide.md) | needs_more_data | 342 | +0.168 R | [-0.029, +0.365] | 0.5866 | +0.080R | inconclusive: excess +0.17 R, q 0.587; as a trade +0.08R after costs on 1024 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [pgo_breakout](pgo_breakout.md) | needs_more_data | 598 | +0.136 R | [+0.066, +0.205] | 0.0288 | +0.003R | edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0 |
| [herd_climax_reversal_wide](herd_climax_reversal_wide.md) | needs_more_data | 59 | +0.122 R | [-0.033, +0.277] | - | - | 59 events < 100 |
| [crypto_extreme_greed_pullback_wide](crypto_extreme_greed_pullback_wide.md) | needs_more_data | 70 | +0.117 R | [-0.288, +0.522] | - | - | 70 events < 100 |
| [crypto_weekend_monday_continuation](crypto_weekend_monday_continuation.md) | needs_more_data | 569 | +0.092 R | [+0.012, +0.172] | 0.3243 | -0.065R | inconclusive: excess +0.09 R, q 0.324; as a trade -0.06R after costs on 574 |
| [disc_usdjpy_h1_252699_up06](disc_usdjpy_h1_252699_up06.md) | needs_more_data | 1226 | +0.065 R | [+0.009, +0.121] | 0.2840 | -0.043R | inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522 |
| [disc_ger40_h1_252699_down06](disc_ger40_h1_252699_down06.md) | needs_more_data | 930 | +0.063 R | [-0.008, +0.133] | 0.5439 | -0.025R | inconclusive: excess +0.06 R, q 0.544; as a trade -0.02R after costs on 1187 |
| [disc_audusd_h4_252699_down01](disc_audusd_h4_252699_down01.md) | needs_more_data | 981 | +0.051 R | [-0.012, +0.114] | 0.6301 | -0.039R | inconclusive: excess +0.05 R, q 0.630; as a trade -0.04R after costs on 1659 |
| [disc_audusd_h1_252699_down06](disc_audusd_h1_252699_down06.md) | needs_more_data | 1151 | +0.049 R | [-0.009, +0.107] | 0.5979 | -0.028R | inconclusive: excess +0.05 R, q 0.598; as a trade -0.03R after costs on 1660 |
| [disc_xauusd_h4_252699_up02](disc_xauusd_h4_252699_up02.md) | needs_more_data | 980 | +0.036 R | [-0.031, +0.102] | 0.8127 | -0.001R | inconclusive: excess +0.04 R, q 0.813; as a trade -0.00R after costs on 1543 |
| [fear_index_sharp_drop_rebound_wide](fear_index_sharp_drop_rebound_wide.md) | needs_more_data | 576 | -0.013 R | [-0.179, +0.154] | - | +0.037R | inconclusive: excess -0.01 R, q -; as a trade +0.04R after costs on 896 |
| [trend_crash_rebound_wide](trend_crash_rebound_wide.md) | needs_more_data | 144 | -0.002 R | [-0.152, +0.147] | 0.9972 | +0.054R | inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337 |
| [quarter_hour_boundary_reversal](quarter_hour_boundary_reversal.md) | needs_more_data | - | - | - | - | - | its worker died 3 times (out of memory?): too big for this machine's research memory (LAB_RAM_MB) |
| [sge_am_auction_unwind](sge_am_auction_unwind.md) | rejected | 2579 | -0.059 R | [-0.082, -0.036] | 0.0016 | - | moves the other way: excess -0.06 R (q 0.002); the inverse sge_am_auction_unwind_inverse: rejected |
| [sge_am_auction_unwind_inverse](sge_am_auction_unwind_inverse.md) | rejected | 2579 | +0.057 R | [+0.035, +0.078] | 0.0016 | -0.217R / -0.129R at 1.67 ATR | edge +0.06 R (q 0.002) doesn't pay: -0.22R after costs; with a 1.67-ATR stop -0.13R |
| [sge_pm_auction_unwind](sge_pm_auction_unwind.md) | rejected | 2580 | -0.044 R | [-0.067, -0.020] | 0.0391 | - | moves the other way: excess -0.04 R (q 0.039); the inverse sge_pm_auction_unwind_inverse: rejected |
| [sge_pm_auction_unwind_inverse](sge_pm_auction_unwind_inverse.md) | rejected | 2580 | +0.026 R | [+0.003, +0.048] | 0.0391 | -0.299R / -0.178R at 1.91 ATR | edge +0.03 R (q 0.039) doesn't pay: -0.30R after costs; with a 1.91-ATR stop -0.18R |
