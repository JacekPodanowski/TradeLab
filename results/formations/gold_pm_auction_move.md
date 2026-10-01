# gold_pm_auction_move · NEEDS_MORE_DATA

Gold LBMA PM auction (15:00 London), the first move continues (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.03 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 1072 | 1072 | +0.028 | [-0.101, +0.157] | 0.6667 |
| high | 416 | 416 | +0.093 | [-0.101, +0.288] | 0.3474 |
| low | 297 | 297 | +0.099 | [-0.154, +0.352] | 0.4421 |
| mid | 359 | 359 | -0.105 | [-0.339, +0.128] | 0.3764 |
| long | 540 | 540 | +0.081 | [-0.110, +0.272] | 0.4074 |
| short | 532 | 532 | -0.025 | [-0.199, +0.149] | 0.7804 |
| 1st half | 536 | 536 | -0.036 | [-0.214, +0.142] | 0.6908 |
| 2nd half | 536 | 536 | +0.093 | [-0.095, +0.281] | 0.3331 |
| XAUUSD@M5 | 1072 | 1072 | +0.028 | [-0.101, +0.157] | 0.6667 |

Reached 0.5 ATR: 81% of events vs 78% baseline (excess +0.032, 95% CI [+0.009, +0.056]).
FDR: p 0.6667, BH q 1.0000 over 46 tests (every formation ever tested, the untested at p = 1).
Detected on 1072 bars of 752130; 1072 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 1 s._
