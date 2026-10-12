# opening_gap_size_reversion · REJECTED

Small opening gap reverts to the prior session close (reversal). Claim: with the detected side, 0.5 ATR within 50 bars.
Tracks: NAS100, US500 × M5. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.02R after costs on 3221

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3221 | 1777 | +0.007 | [-0.006, +0.021] | 0.3860 |
| high | 1058 | 654 | +0.007 | [-0.017, +0.031] | 0.6214 |
| low | 1432 | 903 | +0.005 | [-0.014, +0.024] | 0.6753 |
| mid | 731 | 535 | +0.011 | [-0.015, +0.038] | 0.4871 |
| long | 1414 | 902 | +0.010 | [-0.011, +0.031] | 0.4445 |
| short | 1807 | 1121 | +0.005 | [-0.014, +0.023] | 0.6623 |
| 1st half | 1610 | 893 | +0.002 | [-0.016, +0.020] | 0.8513 |
| 2nd half | 1611 | 884 | +0.012 | [-0.008, +0.032] | 0.3138 |
| NAS100@M5 | 1635 | 1635 | +0.006 | [-0.011, +0.022] | 0.5725 |
| US500@M5 | 1586 | 1586 | +0.009 | [-0.006, +0.024] | 0.3426 |

Target before stop: 20% of events vs 21% baseline (excess -0.015, 90% CI [-0.029, -0.001]).
FDR: p 0.3860, BH q 0.7690 over 257 tests (every formation ever tested, the untested at p = 1).
Detected on 3221 bars of 1543595; 3221 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 3221 trades, E -0.021R, 90% CI [-0.034, -0.007], PF 0.87, total -66.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 1635 | -25.7 | 0.906 | 0 | ok |
| US500@M5 | 1586 | -40.7 | 0.837 | 0 | ok |

_Run time 32 s._
