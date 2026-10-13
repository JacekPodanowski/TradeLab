# disc_usdjpy_h1_252699_down05 · REJECTED

A steady fall of 2.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDJPY H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.15R after costs on 2349

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1903 | 1443 | +0.007 | [-0.037, +0.051] | 0.7825 |
| high | 652 | 517 | -0.051 | [-0.124, +0.021] | 0.2451 |
| low | 675 | 557 | +0.022 | [-0.054, +0.099] | 0.6310 |
| mid | 576 | 498 | +0.056 | [-0.025, +0.138] | 0.2538 |
| short | 1903 | 1443 | +0.007 | [-0.037, +0.051] | 0.7825 |
| 1st half | 951 | 723 | +0.032 | [-0.031, +0.094] | 0.4025 |
| 2nd half | 952 | 721 | -0.017 | [-0.079, +0.045] | 0.6556 |
| USDJPY@H1 | 1903 | 1443 | +0.007 | [-0.037, +0.051] | 0.7825 |

Target before stop: 20% of events vs 18% baseline (excess +0.023, 90% CI [+0.008, +0.038]).
FDR: p 0.7825, BH q 1.0000 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 5978 bars of 68978; 1903 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2349 trades, E -0.151R, 90% CI [-0.190, -0.112], PF 0.76, total -354.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 2349 | -354.3 | 0.757 | 0 | ok |

_Run time 5 s._
