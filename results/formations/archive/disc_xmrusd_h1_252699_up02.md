# disc_xmrusd_h1_252699_up02 · REJECTED

A steady fall of 1.7 ATR over 12 bars, before a 2-ATR move up within 6 bars (XMRUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XMRUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.09 < 0.1; as a trade -0.59R after costs on 829

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 555 | 292 | +0.007 | [-0.072, +0.086] | 0.8853 |
| high | 179 | 104 | -0.089 | [-0.222, +0.044] | 0.2696 |
| low | 195 | 116 | +0.014 | [-0.131, +0.160] | 0.8727 |
| mid | 181 | 114 | +0.094 | [-0.047, +0.235] | 0.2717 |
| long | 555 | 292 | +0.007 | [-0.072, +0.086] | 0.8853 |
| 1st half | 277 | 146 | +0.025 | [-0.087, +0.138] | 0.7084 |
| 2nd half | 278 | 146 | -0.012 | [-0.123, +0.100] | 0.8635 |
| XMRUSD@H1 | 555 | 292 | +0.007 | [-0.072, +0.086] | 0.8853 |

Target before stop: 16% of events vs 16% baseline (excess -0.006, 90% CI [-0.032, +0.019]).
FDR: p 0.8853, BH q 1.0000 over 517 tests (every formation ever tested, the untested at p = 1).
Detected on 2223 bars of 11366; 555 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 829 trades, E -0.587R, 90% CI [-0.628, -0.545], PF 0.15, total -486.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XMRUSD@H1 | 829 | -486.4 | 0.152 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |

_Run time 1 s._
