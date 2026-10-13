# disc_ethusd_h4_252699_up02 · REJECTED

A steady rise of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (ETHUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.07 < 0.1; as a trade -0.20R after costs on 1392

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1021 | 1021 | +0.007 | [-0.056, +0.071] | 0.8495 |
| high | 335 | 335 | -0.088 | [-0.195, +0.019] | 0.1776 |
| low | 425 | 425 | +0.098 | [-0.005, +0.201] | 0.1181 |
| mid | 261 | 261 | -0.018 | [-0.140, +0.104] | 0.8063 |
| long | 1021 | 1021 | +0.007 | [-0.056, +0.071] | 0.8495 |
| 1st half | 510 | 510 | +0.012 | [-0.080, +0.105] | 0.8257 |
| 2nd half | 511 | 511 | +0.002 | [-0.085, +0.090] | 0.9653 |
| ETHUSD@H4 | 1021 | 1021 | +0.007 | [-0.056, +0.071] | 0.8495 |

Target before stop: 20% of events vs 18% baseline (excess +0.018, 90% CI [-0.002, +0.039]).
FDR: p 0.8495, BH q 1.0000 over 487 tests (every formation ever tested, the untested at p = 1).
Detected on 4417 bars of 14878; 1021 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1392 trades, E -0.202R, 90% CI [-0.251, -0.152], PF 0.67, total -280.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H4 | 1392 | -280.7 | 0.671 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 3 s._
