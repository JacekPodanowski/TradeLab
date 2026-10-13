# disc_xtiusd_h1_252699_down03 · REJECTED

A steady fall of 1.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (XTIUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.02 < 0.1; as a trade -0.24R after costs on 2820

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2174 | 1574 | -0.062 | [-0.105, -0.020] | 0.0155 |
| high | 744 | 574 | -0.027 | [-0.099, +0.046] | 0.5449 |
| low | 821 | 643 | -0.141 | [-0.207, -0.075] | 0.0005 |
| mid | 609 | 502 | +0.001 | [-0.082, +0.083] | 0.9892 |
| short | 2174 | 1574 | -0.062 | [-0.105, -0.020] | 0.0155 |
| 1st half | 1087 | 792 | -0.078 | [-0.137, -0.019] | 0.0300 |
| 2nd half | 1087 | 783 | -0.047 | [-0.107, +0.014] | 0.2073 |
| XTIUSD@H1 | 2174 | 1574 | -0.062 | [-0.105, -0.020] | 0.0155 |

Target before stop: 19% of events vs 20% baseline (excess -0.013, 90% CI [-0.027, +0.000]).
FDR: p 0.0155, BH q 0.1437 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 6847 bars of 51190; 2174 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2820 trades, E -0.244R, 90% CI [-0.281, -0.207], PF 0.63, total -687.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 2820 | -687.5 | 0.634 | 5 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 5 s._
