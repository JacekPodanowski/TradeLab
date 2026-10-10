# hour_range_break_fade · REJECTED

Hourly-range breakout fade to midpoint (reversal). Claim: against the detected side, 1.0 ATR within 3 bars.
Tracks: NAS100, US500, GER40, XAUUSD, XTIUSD × H1. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.00 < 0.1; as a trade -0.13R after costs on 22973

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 20761 | 2583 | -0.008 | [-0.021, +0.004] | 0.2564 |
| high | 7093 | 1766 | -0.002 | [-0.024, +0.019] | 0.8672 |
| low | 7543 | 1832 | -0.029 | [-0.049, -0.009] | 0.0154 |
| mid | 6125 | 2006 | +0.010 | [-0.012, +0.031] | 0.4662 |
| long | 9998 | 2555 | -0.003 | [-0.022, +0.016] | 0.7885 |
| short | 10763 | 2570 | -0.013 | [-0.031, +0.004] | 0.2069 |
| 1st half | 10380 | 1317 | -0.005 | [-0.023, +0.012] | 0.6010 |
| 2nd half | 10381 | 1267 | -0.011 | [-0.029, +0.006] | 0.2825 |
| GER40@H1 | 4086 | 2477 | -0.020 | [-0.043, +0.003] | 0.1450 |
| NAS100@H1 | 4403 | 2557 | -0.022 | [-0.045, +0.001] | 0.1197 |
| US500@H1 | 4375 | 2557 | -0.003 | [-0.026, +0.020] | 0.8316 |
| XAUUSD@H1 | 4231 | 2524 | +0.000 | [-0.023, +0.024] | 0.9872 |
| XTIUSD@H1 | 3666 | 2190 | +0.004 | [-0.022, +0.030] | 0.7901 |

Target before stop: 43% of events vs 44% baseline (excess -0.002, 90% CI [-0.009, +0.004]).
FDR: p 0.2564, BH q 0.6187 over 219 tests (every formation ever tested, the untested at p = 1).
Detected on 24672 bars of 312213; 20761 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 22973 trades, E -0.127R, 90% CI [-0.139, -0.115], PF 0.75, total -2917.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 4851 | -615.5 | 0.757 | 0 | ok |
| US500@H1 | 4813 | -908.8 | 0.652 | 3 | ok |
| GER40@H1 | 4435 | -337.3 | 0.833 | 0 | ok |
| XAUUSD@H1 | 4732 | -446.8 | 0.809 | 1 | ok |
| XTIUSD@H1 | 4142 | -609.2 | 0.725 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 20 s._
