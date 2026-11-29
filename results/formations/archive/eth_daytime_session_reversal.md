# eth_daytime_session_reversal · REJECTED

Ethereum daytime-session reversal (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: ETHUSD × H1. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.25R after costs on 2176

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2211 | 2211 | +0.032 | [-0.003, +0.067] | 0.1316 |
| high | 748 | 748 | +0.008 | [-0.052, +0.067] | 0.8298 |
| low | 840 | 840 | +0.085 | [+0.028, +0.141] | 0.0138 |
| mid | 623 | 623 | -0.010 | [-0.076, +0.055] | 0.7944 |
| long | 1109 | 1109 | +0.028 | [-0.021, +0.077] | 0.3493 |
| short | 1102 | 1102 | +0.036 | [-0.013, +0.085] | 0.2315 |
| 1st half | 1105 | 1105 | +0.012 | [-0.037, +0.061] | 0.6787 |
| 2nd half | 1106 | 1106 | +0.051 | [+0.002, +0.101] | 0.0865 |
| ETHUSD@H1 | 2211 | 2211 | +0.032 | [-0.003, +0.067] | 0.1316 |

Target before stop: 51% of events vs 49% baseline (excess +0.019, 90% CI [+0.001, +0.036]).
FDR: p 0.1316, BH q 0.4922 over 662 tests (every formation ever tested, the untested at p = 1).
Detected on 2211 bars of 58742; 2211 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2176 trades, E -0.248R, 90% CI [-0.282, -0.215], PF 0.59, total -540.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 2176 | -540.4 | 0.585 | 54 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 6 s._
