# disc_audusd_h4_252699_up02 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.02 < 0.1; as a trade -0.08R after costs on 1893

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1191 | 1191 | -0.042 | [-0.100, +0.015] | 0.2276 |
| high | 336 | 336 | -0.059 | [-0.162, +0.044] | 0.3468 |
| low | 510 | 510 | -0.043 | [-0.135, +0.049] | 0.4404 |
| mid | 345 | 345 | -0.024 | [-0.129, +0.081] | 0.7013 |
| long | 1191 | 1191 | -0.042 | [-0.100, +0.015] | 0.2276 |
| 1st half | 595 | 595 | +0.023 | [-0.060, +0.107] | 0.6429 |
| 2nd half | 596 | 596 | -0.108 | [-0.187, -0.029] | 0.0254 |
| AUDUSD@H4 | 1191 | 1191 | -0.042 | [-0.100, +0.015] | 0.2276 |

Target before stop: 18% of events vs 20% baseline (excess -0.019, 90% CI [-0.037, -0.001]).
FDR: p 0.2276, BH q 0.6708 over 452 tests (every formation ever tested, the untested at p = 1).
Detected on 5571 bars of 17259; 1191 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1893 trades, E -0.084R, 90% CI [-0.128, -0.040], PF 0.86, total -159.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H4 | 1893 | -159.6 | 0.856 | 4 | ok |

_Run time 5 s._
