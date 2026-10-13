# disc_xauusd_h1_252699_down01 · REJECTED

A tight range (0.7 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XAUUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.01 < 0.1; as a trade -0.11R after costs on 5002

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3743 | 2238 | -0.016 | [-0.047, +0.015] | 0.3919 |
| high | 1057 | 724 | -0.035 | [-0.090, +0.021] | 0.3082 |
| low | 1547 | 1045 | -0.018 | [-0.068, +0.033] | 0.5605 |
| mid | 1139 | 866 | +0.003 | [-0.053, +0.059] | 0.9319 |
| short | 3743 | 2238 | -0.016 | [-0.047, +0.015] | 0.3919 |
| 1st half | 1871 | 1109 | -0.001 | [-0.045, +0.043] | 0.9693 |
| 2nd half | 1872 | 1129 | -0.031 | [-0.076, +0.013] | 0.2409 |
| XAUUSD@H1 | 3743 | 2238 | -0.016 | [-0.047, +0.015] | 0.3919 |

Target before stop: 18% of events vs 18% baseline (excess -0.004, 90% CI [-0.014, +0.006]).
FDR: p 0.3919, BH q 0.8073 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 13139 bars of 65510; 3743 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 5002 trades, E -0.113R, 90% CI [-0.141, -0.086], PF 0.81, total -566.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 5002 | -566.2 | 0.806 | 5 | ok |

_Run time 8 s._
