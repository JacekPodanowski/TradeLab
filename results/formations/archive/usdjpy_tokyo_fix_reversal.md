# usdjpy_tokyo_fix_reversal · NEEDS_MORE_DATA

USDJPY rises into the 9:55 Tokyo fix, then gives it back (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: USDJPY × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.01 ATR, q 0.966

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1063 | 1063 | +0.011 | [-0.126, +0.147] | 0.8983 |
| high | 254 | 254 | -0.001 | [-0.247, +0.246] | 0.9972 |
| low | 493 | 493 | -0.013 | [-0.232, +0.206] | 0.9233 |
| mid | 316 | 316 | +0.056 | [-0.180, +0.292] | 0.6958 |
| short | 1063 | 1063 | +0.011 | [-0.126, +0.147] | 0.8983 |
| 1st half | 531 | 531 | +0.004 | [-0.191, +0.199] | 0.9733 |
| 2nd half | 532 | 532 | +0.017 | [-0.174, +0.208] | 0.8821 |
| USDJPY@M5 | 1063 | 1063 | +0.011 | [-0.126, +0.147] | 0.8983 |

Reached 0.5 ATR: 84% of events vs 80% baseline (excess +0.035, 90% CI [+0.017, +0.054]).
FDR: p 0.8983, BH q 0.9656 over 79 tests (every formation ever tested, the untested at p = 1).
Detected on 1063 bars of 763782; 1063 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 3 s._
