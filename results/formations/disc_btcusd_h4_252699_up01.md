# disc_btcusd_h4_252699_up01 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (BTCUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.20R after costs on 1887

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1235 | 1235 | -0.012 | [-0.067, +0.044] | 0.7252 |
| high | 425 | 425 | +0.084 | [-0.012, +0.179] | 0.1500 |
| low | 512 | 512 | -0.074 | [-0.160, +0.012] | 0.1544 |
| mid | 298 | 298 | -0.040 | [-0.152, +0.071] | 0.5495 |
| long | 1235 | 1235 | -0.012 | [-0.067, +0.044] | 0.7252 |
| 1st half | 617 | 617 | -0.017 | [-0.097, +0.062] | 0.7231 |
| 2nd half | 618 | 618 | -0.007 | [-0.084, +0.071] | 0.8891 |
| BTCUSD@H4 | 1235 | 1235 | -0.012 | [-0.067, +0.044] | 0.7252 |

Target before stop: 18% of events vs 19% baseline (excess -0.016, 90% CI [-0.033, +0.002]).
FDR: p 0.7252, BH q 1.0000 over 377 tests (every formation ever tested, the untested at p = 1).
Detected on 5755 bars of 15282; 1235 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1887 trades, E -0.199R, 90% CI [-0.243, -0.155], PF 0.67, total -375.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 1887 | -375.6 | 0.672 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 6 s._
