# disc_solusd_h4_252699_down02 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (SOLUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.06 R (q 0.735), but as a trade -0.53R after costs, 90% CI top -0.46 < 0 on 920

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 614 | 614 | +0.056 | [-0.027, +0.138] | 0.2668 |
| high | 179 | 179 | +0.094 | [-0.054, +0.242] | 0.2930 |
| low | 272 | 272 | +0.074 | [-0.052, +0.200] | 0.3342 |
| mid | 163 | 163 | -0.017 | [-0.181, +0.146] | 0.8618 |
| short | 614 | 614 | +0.056 | [-0.027, +0.138] | 0.2668 |
| 1st half | 307 | 307 | +0.103 | [-0.014, +0.220] | 0.1473 |
| 2nd half | 307 | 307 | +0.008 | [-0.108, +0.125] | 0.9084 |
| SOLUSD@H4 | 614 | 614 | +0.056 | [-0.027, +0.138] | 0.2668 |

Target before stop: 24% of events vs 19% baseline (excess +0.049, 90% CI [+0.021, +0.077]).
FDR: p 0.2668, BH q 0.7345 over 513 tests (every formation ever tested, the untested at p = 1).
Detected on 2737 bars of 8616; 614 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 920 trades, E -0.529R, 90% CI [-0.595, -0.462], PF 0.36, total -486.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H4 | 920 | -486.3 | 0.364 | 298 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 3 s._
