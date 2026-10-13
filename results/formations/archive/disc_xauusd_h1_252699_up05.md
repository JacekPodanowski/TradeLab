# disc_xauusd_h1_252699_up05 · REJECTED

A steady rise of 2.4 ATR over 12 bars, before a 2-ATR move up within 6 bars (XAUUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.09R after costs on 2543

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2118 | 1570 | +0.000 | [-0.043, +0.043] | 0.9921 |
| high | 659 | 521 | +0.006 | [-0.069, +0.080] | 0.8997 |
| low | 798 | 648 | +0.019 | [-0.053, +0.090] | 0.6702 |
| mid | 661 | 569 | -0.027 | [-0.101, +0.047] | 0.5445 |
| long | 2118 | 1570 | +0.000 | [-0.043, +0.043] | 0.9921 |
| 1st half | 1059 | 792 | -0.027 | [-0.089, +0.034] | 0.4646 |
| 2nd half | 1059 | 778 | +0.028 | [-0.032, +0.088] | 0.4480 |
| XAUUSD@H1 | 2118 | 1570 | +0.000 | [-0.043, +0.043] | 0.9921 |

Target before stop: 19% of events vs 18% baseline (excess +0.010, 90% CI [-0.004, +0.024]).
FDR: p 0.9921, BH q 1.0000 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 6731 bars of 65510; 2118 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2543 trades, E -0.088R, 90% CI [-0.127, -0.050], PF 0.84, total -224.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2543 | -224.5 | 0.843 | 3 | ok |

_Run time 6 s._
