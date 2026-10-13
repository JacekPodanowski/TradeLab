# disc_usdcad_h4_252699_down02 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (USDCAD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.00 < 0.1; as a trade -0.12R after costs on 1788

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1116 | 1116 | -0.061 | [-0.118, -0.004] | 0.0793 |
| high | 293 | 293 | -0.042 | [-0.147, +0.062] | 0.5044 |
| low | 503 | 503 | -0.023 | [-0.115, +0.069] | 0.6803 |
| mid | 320 | 320 | -0.138 | [-0.238, -0.038] | 0.0236 |
| short | 1116 | 1116 | -0.061 | [-0.118, -0.004] | 0.0793 |
| 1st half | 558 | 558 | -0.032 | [-0.115, +0.051] | 0.5282 |
| 2nd half | 558 | 558 | -0.090 | [-0.169, -0.011] | 0.0604 |
| USDCAD@H4 | 1116 | 1116 | -0.061 | [-0.118, -0.004] | 0.0793 |

Target before stop: 16% of events vs 18% baseline (excess -0.024, 90% CI [-0.042, -0.006]).
FDR: p 0.0793, BH q 0.4077 over 469 tests (every formation ever tested, the untested at p = 1).
Detected on 5052 bars of 17258; 1116 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1788 trades, E -0.117R, 90% CI [-0.162, -0.072], PF 0.80, total -208.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H4 | 1788 | -208.8 | 0.803 | 2 | ok |

_Run time 7 s._
