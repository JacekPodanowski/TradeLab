# disc_xauusd_h1_252699_up03 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XAUUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.07R after costs on 3484

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2912 | 1933 | +0.022 | [-0.014, +0.058] | 0.3174 |
| high | 831 | 616 | +0.091 | [+0.025, +0.157] | 0.0232 |
| low | 1192 | 857 | +0.011 | [-0.047, +0.070] | 0.7488 |
| mid | 889 | 710 | -0.028 | [-0.092, +0.036] | 0.4652 |
| long | 2912 | 1933 | +0.022 | [-0.014, +0.058] | 0.3174 |
| 1st half | 1456 | 960 | +0.003 | [-0.047, +0.054] | 0.9186 |
| 2nd half | 1456 | 973 | +0.041 | [-0.011, +0.092] | 0.1940 |
| XAUUSD@H1 | 2912 | 1933 | +0.022 | [-0.014, +0.058] | 0.3174 |

Target before stop: 20% of events vs 19% baseline (excess +0.009, 90% CI [-0.003, +0.020]).
FDR: p 0.3174, BH q 0.7291 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 9510 bars of 65510; 2912 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3484 trades, E -0.071R, 90% CI [-0.103, -0.039], PF 0.87, total -248.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 3484 | -248.3 | 0.871 | 3 | ok |

_Run time 6 s._
