# disc_xtiusd_h4_252699_up02 · REJECTED

A steady rise of 1.7 ATR over 12 bars, before a 2-ATR move up within 6 bars (XTIUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.07R after costs on 1556

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 965 | 965 | -0.010 | [-0.074, +0.055] | 0.8097 |
| high | 274 | 274 | +0.082 | [-0.040, +0.204] | 0.2671 |
| low | 474 | 474 | -0.024 | [-0.121, +0.072] | 0.6793 |
| mid | 217 | 217 | -0.093 | [-0.218, +0.032] | 0.2217 |
| long | 965 | 965 | -0.010 | [-0.074, +0.055] | 0.8097 |
| 1st half | 482 | 482 | +0.028 | [-0.064, +0.121] | 0.6113 |
| 2nd half | 483 | 483 | -0.047 | [-0.139, +0.044] | 0.3940 |
| XTIUSD@H4 | 965 | 965 | -0.010 | [-0.074, +0.055] | 0.8097 |

Target before stop: 20% of events vs 21% baseline (excess -0.008, 90% CI [-0.029, +0.013]).
FDR: p 0.8097, BH q - over 382 tests (every formation ever tested, the untested at p = 1).
Detected on 4634 bars of 13430; 965 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1556 trades, E -0.067R, 90% CI [-0.115, -0.020], PF 0.88, total -105.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H4 | 1556 | -105.0 | 0.879 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 3 s._
