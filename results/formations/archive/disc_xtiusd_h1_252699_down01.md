# disc_xtiusd_h1_252699_down01 · REJECTED

A tight range (0.3 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XTIUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.18R after costs on 4126

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3050 | 1957 | +0.019 | [-0.018, +0.056] | 0.4061 |
| high | 978 | 692 | +0.029 | [-0.034, +0.092] | 0.4517 |
| low | 1257 | 882 | +0.016 | [-0.041, +0.072] | 0.6467 |
| mid | 815 | 626 | +0.011 | [-0.065, +0.088] | 0.8090 |
| short | 3050 | 1957 | +0.019 | [-0.018, +0.056] | 0.4061 |
| 1st half | 1525 | 965 | -0.002 | [-0.054, +0.050] | 0.9444 |
| 2nd half | 1525 | 993 | +0.040 | [-0.013, +0.092] | 0.2188 |
| XTIUSD@H1 | 3050 | 1957 | +0.019 | [-0.018, +0.056] | 0.4061 |

Target before stop: 22% of events vs 20% baseline (excess +0.011, 90% CI [-0.001, +0.023]).
FDR: p 0.4061, BH q 0.8459 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 10437 bars of 51190; 3050 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4126 trades, E -0.182R, 90% CI [-0.213, -0.151], PF 0.72, total -750.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 4126 | -750.9 | 0.718 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 6 s._
