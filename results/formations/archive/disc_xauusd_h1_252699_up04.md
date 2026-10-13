# disc_xauusd_h1_252699_up04 · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (XAUUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.07 R, 90% CI top -0.02 < 0.1; as a trade -0.13R after costs on 2781

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1932 | 1488 | -0.067 | [-0.111, -0.023] | 0.0123 |
| high | 627 | 510 | -0.057 | [-0.134, +0.021] | 0.2272 |
| low | 791 | 648 | -0.066 | [-0.136, +0.005] | 0.1264 |
| mid | 514 | 442 | -0.082 | [-0.166, +0.002] | 0.1091 |
| long | 1932 | 1488 | -0.067 | [-0.111, -0.023] | 0.0123 |
| 1st half | 966 | 741 | -0.073 | [-0.136, -0.011] | 0.0548 |
| 2nd half | 966 | 747 | -0.061 | [-0.123, +0.001] | 0.1074 |
| XAUUSD@H1 | 1932 | 1488 | -0.067 | [-0.111, -0.023] | 0.0123 |

Target before stop: 17% of events vs 19% baseline (excess -0.018, 90% CI [-0.032, -0.004]).
FDR: p 0.0123, BH q 0.1177 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 5603 bars of 65510; 1932 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2781 trades, E -0.135R, 90% CI [-0.171, -0.099], PF 0.77, total -375.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2781 | -375.0 | 0.772 | 1 | ok |

_Run time 6 s._
