# gold_cross_session_momentum · REJECTED

Gold session momentum continues (long-only) (continuation). Claim: with the detected side, 1.0 ATR within 8 bars.
Tracks: XAUUSD × H1. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.01R after costs on 1332

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1332 | 1332 | +0.047 | [+0.002, +0.092] | 0.0846 |
| high | 417 | 417 | +0.048 | [-0.032, +0.128] | 0.3206 |
| low | 508 | 508 | +0.071 | [-0.002, +0.143] | 0.1098 |
| mid | 407 | 407 | +0.016 | [-0.065, +0.097] | 0.7473 |
| long | 1332 | 1332 | +0.047 | [+0.002, +0.092] | 0.0846 |
| 1st half | 666 | 666 | +0.049 | [-0.014, +0.113] | 0.2016 |
| 2nd half | 666 | 666 | +0.045 | [-0.019, +0.108] | 0.2465 |
| XAUUSD@H1 | 1332 | 1332 | +0.047 | [+0.002, +0.092] | 0.0846 |

Target before stop: 53% of events vs 51% baseline (excess +0.022, 90% CI [-0.000, +0.045]).
FDR: p 0.0846, BH q 0.3548 over 259 tests (every formation ever tested, the untested at p = 1).
Detected on 1332 bars of 65510; 1332 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1332 trades, E -0.014R, 90% CI [-0.057, +0.029], PF 0.97, total -19.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1332 | -19.0 | 0.97 | 0 | ok |

_Run time 5 s._
