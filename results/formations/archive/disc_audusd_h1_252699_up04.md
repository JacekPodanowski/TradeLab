# disc_audusd_h1_252699_up04 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.09R after costs on 3752

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3023 | 1996 | +0.024 | [-0.012, +0.060] | 0.2786 |
| high | 759 | 584 | -0.016 | [-0.086, +0.053] | 0.6991 |
| low | 1328 | 950 | +0.035 | [-0.022, +0.091] | 0.3083 |
| mid | 936 | 771 | +0.041 | [-0.024, +0.105] | 0.3027 |
| long | 3023 | 1996 | +0.024 | [-0.012, +0.060] | 0.2786 |
| 1st half | 1511 | 994 | +0.071 | [+0.020, +0.122] | 0.0225 |
| 2nd half | 1512 | 1002 | -0.023 | [-0.074, +0.028] | 0.4512 |
| AUDUSD@H1 | 3023 | 1996 | +0.024 | [-0.012, +0.060] | 0.2786 |

Target before stop: 19% of events vs 18% baseline (excess +0.008, 90% CI [-0.004, +0.019]).
FDR: p 0.2786, BH q 0.7626 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 8872 bars of 68978; 3023 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3752 trades, E -0.089R, 90% CI [-0.121, -0.057], PF 0.85, total -332.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 3752 | -332.9 | 0.848 | 5 | ok |

_Run time 5 s._
