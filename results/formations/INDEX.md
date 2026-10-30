# Formations: the Formationer's verdicts

needs_more_data 6 · rejected 1

Excess = the claim's trade in R before costs vs the same trade on random bars at the same hour and volatility (study 3; a value marked ATR is from an older study, waiting for its re-test); q = Benjamini-Hochberg over every test ever run. Backtest = the claim as a trade after costs (a screen unless the excess passed FDR). Rules: src/tradelab/formations/run.py.

| formation | status | events | excess | 90% CI | q | backtest E | why |
|---|---|---|---|---|---|---|---|
| [bb_squeeze_breakout_6m_low](bb_squeeze_breakout_6m_low.md) | needs_more_data | 194 | +0.379 R | [+0.198, +0.560] | 0.0151 | +0.038R | edge +0.38 R (q 0.015), +0.04R/trade, CI spans 0 |
| [eu_close_selloff_continuation](eu_close_selloff_continuation.md) | needs_more_data | 312 | +0.199 R | [+0.093, +0.306] | 0.0399 | +0.051R | edge +0.20 R (q 0.040), +0.05R/trade, CI spans 0 |
| [disc_nas100_h1_252699_up06](disc_nas100_h1_252699_up06.md) | needs_more_data | 817 | +0.154 R | [+0.083, +0.225] | 0.0075 | +0.054R | edge +0.15 R (q 0.008), +0.05R/trade, CI spans 0 |
| [pgo_breakout](pgo_breakout.md) | needs_more_data | 598 | +0.136 R | [+0.066, +0.205] | 0.0288 | +0.003R | edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0 |
| [pgo_exact](pgo_exact.md) | needs_more_data | 751 | +0.108 R | [+0.045, +0.170] | 0.0674 | +0.001R | edge +0.11 R (q 0.067), +0.00R/trade, CI spans 0 |
| [usdcad_oil_break_catchup](usdcad_oil_break_catchup.md) | needs_more_data | 156 | +0.075 R | [-0.056, +0.206] | 0.7440 | -0.075R | inconclusive: excess +0.07 R, q 0.744; as a trade -0.07R after costs on 337 |
| [usdcad_oil_break_catchup_wide](usdcad_oil_break_catchup_wide.md) | rejected | 4159 | -0.000 R | [-0.044, +0.044] | 1.0000 | -0.145R | no edge: excess -0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.14R after costs on 7816 |
