# disc_eurusd_h1_252699_up02 · REJECTED

A tight range (1.0 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.07 R (q 0.034) doesn't pay: -0.06R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2512 | 1879 | +0.074 | [+0.033, +0.115] | 0.0029 |
| high | 659 | 525 | +0.094 | [+0.016, +0.173] | 0.0479 |
| low | 1098 | 884 | +0.069 | [+0.007, +0.132] | 0.0678 |
| mid | 755 | 656 | +0.064 | [-0.011, +0.138] | 0.1598 |
| long | 2512 | 1879 | +0.074 | [+0.033, +0.115] | 0.0029 |
| 1st half | 1256 | 941 | +0.058 | [+0.000, +0.115] | 0.0992 |
| 2nd half | 1256 | 938 | +0.091 | [+0.032, +0.149] | 0.0105 |
| EURUSD@H1 | 2512 | 1879 | +0.074 | [+0.033, +0.115] | 0.0029 |

Target before stop: 22% of events vs 20% baseline (excess +0.022, 90% CI [+0.009, +0.035]).
FDR: p 0.0029, BH q 0.0343 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 6599 bars of 68978; 2512 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3188 trades, E -0.059R, 90% CI [-0.095, -0.024], PF 0.90, total -189.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 3188 | -189.6 | 0.899 | 4 | ok |

_Run time 6 s._
