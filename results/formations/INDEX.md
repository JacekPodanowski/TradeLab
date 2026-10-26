# Formations: the Formationer's verdicts

needs_more_data 7 · rejected 1

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [eu_close_selloff_continuation](eu_close_selloff_continuation.md) | needs_more_data | 312 | +0.199 R | [+0.093, +0.306] | 0.0399 | +0.051R | edge +0.20 R (q 0.040), +0.05R/trade, CI spans 0 |
| [fear_index_extreme_fear_rebound_wide](fear_index_extreme_fear_rebound_wide.md) | needs_more_data | 342 | +0.168 R | [-0.029, +0.365] | 0.5866 | +0.080R | inconclusive: excess +0.17 R, q 0.587; as a trade +0.08R after costs on 1024 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [pgo_breakout](pgo_breakout.md) | needs_more_data | 598 | +0.136 R | [+0.066, +0.205] | 0.0288 | +0.003R | edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0 |
| [crypto_extreme_greed_pullback_wide](crypto_extreme_greed_pullback_wide.md) | needs_more_data | 70 | +0.117 R | [-0.288, +0.522] | - | - | 70 events < 100 |
| [pgo_exact](pgo_exact.md) | needs_more_data | 751 | +0.108 R | [+0.045, +0.170] | 0.0674 | +0.001R | edge +0.11 R (q 0.067), +0.00R/trade, CI spans 0 |
| [vol_control_relever_wide](vol_control_relever_wide.md) | needs_more_data | 151 | +0.076 R | [-0.060, +0.212] | 0.7672 | +0.080R | inconclusive: excess +0.08 R, q 0.767; as a trade +0.08R after costs on 147 |
| [efficient_move_continuation](efficient_move_continuation.md) | rejected | 18155 | +0.006 R | [-0.009, +0.020] | 0.8912 | -0.114R | no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.11R after costs on 21590 |
