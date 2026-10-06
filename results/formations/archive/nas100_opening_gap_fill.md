# nas100_opening_gap_fill · REJECTED

NAS100 small opening gap fills during the session (reversal). Claim: with the detected side, 2.0 ATR within 6h, in 60% of cases.
Tracks: NAS100 × M5. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.06 R (q 0.387), but as a trade -0.23R after costs, 90% CI top -0.17 < 0 on 1271

**Claim warning:** horizon 6h is 72 bars of the M5 ATR on M5 (> 50): a higher timeframe, a daily ATR or a shorter horizon.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1276 | 1276 | +0.058 | [-0.007, +0.123] | 0.1400 |
| high | 389 | 389 | +0.150 | [+0.028, +0.271] | 0.0429 |
| low | 344 | 344 | +0.068 | [-0.057, +0.192] | 0.3732 |
| mid | 543 | 543 | -0.013 | [-0.111, +0.085] | 0.8288 |
| long | 537 | 537 | +0.033 | [-0.068, +0.134] | 0.5880 |
| short | 739 | 739 | +0.077 | [-0.009, +0.162] | 0.1399 |
| 1st half | 638 | 638 | +0.004 | [-0.086, +0.095] | 0.9359 |
| 2nd half | 638 | 638 | +0.112 | [+0.019, +0.206] | 0.0480 |
| NAS100@M5 | 1276 | 1276 | +0.058 | [-0.007, +0.123] | 0.1400 |

Target before stop: 33% of events vs 31% baseline (excess +0.020, 90% CI [-0.002, +0.041]); claimed 60%.
FDR: p 0.1400, BH q 0.3867 over 107 tests (every formation ever tested, the untested at p = 1).
Detected on 1276 bars of 774496; 1276 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1271 trades, E -0.232R, 90% CI [-0.291, -0.172], PF 0.69, total -294.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 1271 | -294.5 | 0.69 | 3 | ok |

_Run time 54 s._
