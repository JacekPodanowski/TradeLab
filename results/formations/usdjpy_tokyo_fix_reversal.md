# usdjpy_tokyo_fix_reversal · NEEDS_MORE_DATA

USDJPY rises into the 9:55 Tokyo fix, then gives it back (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: USDJPY × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.02 ATR, q 0.998

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 1063 | 1063 | +0.021 | [-0.141, +0.184] | 0.7958 |
| high | 252 | 252 | +0.201 | [-0.105, +0.507] | 0.1970 |
| low | 443 | 443 | -0.122 | [-0.391, +0.146] | 0.3700 |
| mid | 368 | 368 | +0.072 | [-0.199, +0.342] | 0.6019 |
| short | 1063 | 1063 | +0.021 | [-0.141, +0.184] | 0.7958 |
| 1st half | 531 | 531 | +0.015 | [-0.218, +0.248] | 0.9002 |
| 2nd half | 532 | 532 | +0.028 | [-0.200, +0.256] | 0.8092 |
| USDJPY@M5 | 1063 | 1063 | +0.021 | [-0.141, +0.184] | 0.7958 |

Reached 0.5 ATR: 84% of events vs 80% baseline (excess +0.036, 95% CI [+0.014, +0.058]).
FDR: p 0.7958, BH q 0.9979 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 1063 bars of 763782; 1063 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 2 s._
