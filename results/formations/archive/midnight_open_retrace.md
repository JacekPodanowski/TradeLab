# midnight_open_retrace · REJECTED

Midnight-open retracement during the NY session (flow). Claim: with the detected side, 1.0 ATR within 4h.
Tracks: NAS100, US500 × M15, M5. Tested 2026-10-11, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.24R after costs on 838

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 842 | 439 | -0.007 | [-0.076, +0.063] | 0.8734 |
| high | 236 | 127 | +0.029 | [-0.097, +0.155] | 0.7010 |
| low | 344 | 205 | -0.038 | [-0.144, +0.068] | 0.5591 |
| mid | 262 | 177 | +0.001 | [-0.119, +0.122] | 0.9856 |
| long | 440 | 251 | +0.016 | [-0.083, +0.116] | 0.7872 |
| short | 402 | 227 | -0.032 | [-0.137, +0.073] | 0.6153 |
| 1st half | 420 | 222 | -0.010 | [-0.109, +0.088] | 0.8615 |
| 2nd half | 422 | 217 | -0.003 | [-0.102, +0.096] | 0.9594 |
| NAS100@M15 | 271 | 271 | +0.003 | [-0.097, +0.103] | 0.9622 |
| NAS100@M5 | 169 | 169 | -0.051 | [-0.178, +0.076] | 0.5087 |
| US500@M15 | 258 | 258 | -0.002 | [-0.105, +0.101] | 0.9765 |
| US500@M5 | 144 | 144 | +0.018 | [-0.120, +0.157] | 0.8255 |

Target before stop: 49% of events vs 50% baseline (excess -0.004, 90% CI [-0.039, +0.031]).
FDR: p 0.8734, BH q - over 227 tests (every formation ever tested, the untested at p = 1).
Detected on 842 bars of 2062410; 842 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 838 trades, E -0.242R, 90% CI [-0.308, -0.177], PF 0.59, total -203.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 271 | -33.0 | 0.772 | 0 | ok |
| NAS100@M5 | 169 | -45.6 | 0.556 | 0 | ok |
| US500@M15 | 258 | -71.5 | 0.535 | 0 | ok |
| US500@M5 | 140 | -53.0 | 0.401 | 4 | ok |

_Run time 41 s._
