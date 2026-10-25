# disc_xauusd_h4_252699_up02 · NEEDS_MORE_DATA

A steady rise of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (XAUUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.04 R, q 0.813; as a trade -0.00R after costs on 1543

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 980 | 980 | +0.036 | [-0.031, +0.102] | 0.3770 |
| high | 289 | 289 | -0.025 | [-0.146, +0.097] | 0.7364 |
| low | 430 | 430 | +0.098 | [-0.004, +0.201] | 0.1140 |
| mid | 261 | 261 | -0.001 | [-0.126, +0.124] | 0.9889 |
| long | 980 | 980 | +0.036 | [-0.031, +0.102] | 0.3770 |
| 1st half | 490 | 490 | +0.050 | [-0.045, +0.145] | 0.3837 |
| 2nd half | 490 | 490 | +0.021 | [-0.072, +0.114] | 0.7092 |
| XAUUSD@H4 | 980 | 980 | +0.036 | [-0.031, +0.102] | 0.3770 |

Target before stop: 24% of events vs 21% baseline (excess +0.029, 90% CI [+0.007, +0.051]).
FDR: p 0.3770, BH q 0.8127 over 361 tests (every formation ever tested, the untested at p = 1).
Detected on 4321 bars of 17140; 980 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1543 trades, E -0.001R, 90% CI [-0.051, +0.049], PF 1.00, total -1.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 1543 | -1.7 | 0.998 | 0 | ok |

_Run time 6 s._
