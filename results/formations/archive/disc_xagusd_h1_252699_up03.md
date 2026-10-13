# disc_xagusd_h1_252699_up03 · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (XAGUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.37R after costs on 3171

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2233 | 1679 | +0.017 | [-0.024, +0.058] | 0.4865 |
| high | 735 | 596 | +0.022 | [-0.050, +0.093] | 0.6169 |
| low | 857 | 698 | +0.017 | [-0.050, +0.083] | 0.6822 |
| mid | 641 | 551 | +0.013 | [-0.062, +0.088] | 0.7757 |
| long | 2233 | 1679 | +0.017 | [-0.024, +0.058] | 0.4865 |
| 1st half | 1116 | 833 | +0.007 | [-0.050, +0.065] | 0.8349 |
| 2nd half | 1117 | 847 | +0.027 | [-0.031, +0.085] | 0.4383 |
| XAGUSD@H1 | 2233 | 1679 | +0.017 | [-0.024, +0.058] | 0.4865 |

Target before stop: 18% of events vs 18% baseline (excess -0.002, 90% CI [-0.015, +0.011]).
FDR: p 0.4865, BH q 0.9179 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 6724 bars of 65500; 2233 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3171 trades, E -0.372R, 90% CI [-0.401, -0.344], PF 0.43, total -1181.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 3171 | -1181.0 | 0.426 | 3 | ok |

_Run time 6 s._
