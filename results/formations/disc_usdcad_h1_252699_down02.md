# disc_usdcad_h1_252699_down02 · REJECTED

A tight range (0.7 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (USDCAD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.13R after costs on 4812

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3799 | 2237 | +0.022 | [-0.008, +0.053] | 0.2335 |
| high | 949 | 685 | +0.016 | [-0.046, +0.077] | 0.6767 |
| low | 1710 | 1119 | +0.015 | [-0.031, +0.060] | 0.5957 |
| mid | 1140 | 894 | +0.039 | [-0.018, +0.096] | 0.2595 |
| short | 3799 | 2237 | +0.022 | [-0.008, +0.053] | 0.2335 |
| 1st half | 1899 | 1133 | +0.042 | [-0.003, +0.086] | 0.1204 |
| 2nd half | 1900 | 1104 | +0.003 | [-0.040, +0.045] | 0.9199 |
| USDCAD@H1 | 3799 | 2237 | +0.022 | [-0.008, +0.053] | 0.2335 |

Target before stop: 17% of events vs 17% baseline (excess +0.005, 90% CI [-0.005, +0.015]).
FDR: p 0.2335, BH q 0.6857 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 13225 bars of 68977; 3799 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4812 trades, E -0.130R, 90% CI [-0.158, -0.102], PF 0.78, total -625.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 4812 | -625.4 | 0.782 | 1 | ok |

_Run time 7 s._
