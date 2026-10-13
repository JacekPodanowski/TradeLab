# disc_audusd_h1_252699_up02 · REJECTED

A steady fall of 2.3 ATR over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.10 < 0.1; as a trade -0.08R after costs on 2964

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2153 | 1579 | +0.055 | [+0.013, +0.096] | 0.0300 |
| high | 648 | 514 | +0.006 | [-0.069, +0.081] | 0.8975 |
| low | 817 | 661 | +0.103 | [+0.033, +0.173] | 0.0152 |
| mid | 688 | 581 | +0.044 | [-0.030, +0.118] | 0.3276 |
| long | 2153 | 1579 | +0.055 | [+0.013, +0.096] | 0.0300 |
| 1st half | 1076 | 785 | +0.057 | [-0.003, +0.117] | 0.1170 |
| 2nd half | 1077 | 794 | +0.053 | [-0.005, +0.111] | 0.1344 |
| AUDUSD@H1 | 2153 | 1579 | +0.055 | [+0.013, +0.096] | 0.0300 |

Target before stop: 19% of events vs 18% baseline (excess +0.012, 90% CI [-0.002, +0.025]).
FDR: p 0.0300, BH q 0.2295 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 6496 bars of 68978; 2153 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2964 trades, E -0.076R, 90% CI [-0.111, -0.041], PF 0.87, total -224.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 2964 | -224.0 | 0.867 | 3 | ok |

_Run time 5 s._
