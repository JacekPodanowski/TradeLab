# disc_usdcad_h4_252699_up02 · REJECTED

A steady fall of 1.8 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade +0.00R after costs on 1578

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 929 | 929 | +0.025 | [-0.040, +0.091] | 0.5227 |
| high | 249 | 249 | -0.034 | [-0.154, +0.087] | 0.6449 |
| low | 414 | 414 | +0.045 | [-0.057, +0.148] | 0.4683 |
| mid | 266 | 266 | +0.050 | [-0.071, +0.171] | 0.4943 |
| long | 929 | 929 | +0.025 | [-0.040, +0.091] | 0.5227 |
| 1st half | 464 | 464 | -0.008 | [-0.100, +0.085] | 0.8916 |
| 2nd half | 465 | 465 | +0.059 | [-0.034, +0.151] | 0.2996 |
| USDCAD@H4 | 929 | 929 | +0.025 | [-0.040, +0.091] | 0.5227 |

Target before stop: 20% of events vs 20% baseline (excess +0.001, 90% CI [-0.021, +0.023]).
FDR: p 0.5227, BH q 0.9260 over 469 tests (every formation ever tested, the untested at p = 1).
Detected on 3911 bars of 17258; 929 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1578 trades, E +0.002R, 90% CI [-0.049, +0.054], PF 1.00, total +3.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H4 | 1578 | +3.9 | 1.005 | 2 | ok |

_Run time 7 s._
