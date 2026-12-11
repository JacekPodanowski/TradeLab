# gap_shakeout_continuation · REJECTED

3-candle gap shakeout continuation (continuation). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500, XAUUSD × M15. Tested 2026-11-12, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.21R after costs on 16352

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 13324 | 2570 | +0.004 | [-0.012, +0.019] | 0.6837 |
| high | 4701 | 1568 | +0.013 | [-0.013, +0.039] | 0.4126 |
| low | 4697 | 1690 | +0.021 | [-0.004, +0.046] | 0.1587 |
| mid | 3926 | 1735 | -0.028 | [-0.056, -0.000] | 0.0964 |
| long | 6865 | 2429 | +0.004 | [-0.018, +0.026] | 0.7582 |
| short | 6459 | 2393 | +0.004 | [-0.019, +0.026] | 0.7992 |
| 1st half | 6662 | 1311 | +0.008 | [-0.014, +0.030] | 0.5478 |
| 2nd half | 6662 | 1260 | -0.000 | [-0.022, +0.021] | 0.9753 |
| NAS100@M15 | 4688 | 2344 | +0.012 | [-0.012, +0.036] | 0.4049 |
| US500@M15 | 4034 | 2195 | +0.006 | [-0.019, +0.031] | 0.6912 |
| XAUUSD@M15 | 4602 | 2341 | -0.007 | [-0.030, +0.017] | 0.6490 |

Target before stop: 49% of events vs 49% baseline (excess +0.004, 90% CI [-0.004, +0.012]).
FDR: p 0.6837, BH q 0.9674 over 684 tests (every formation ever tested, the untested at p = 1).
Detected on 17776 bars of 780573; 13324 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 16352 trades, E -0.212R, 90% CI [-0.226, -0.199], PF 0.62, total -3472.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 5726 | -1018.3 | 0.672 | 125 | ok |
| US500@M15 | 4812 | -1396.1 | 0.504 | 129 | ok |
| XAUUSD@M15 | 5814 | -1058.4 | 0.681 | 2 | ok |

_Run time 21 s._
