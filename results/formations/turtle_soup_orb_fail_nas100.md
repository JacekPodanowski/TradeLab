# turtle_soup_orb_fail_nas100 · NEEDS_MORE_DATA

Failed NY opening-range breakout on NAS100 ("turtle soup") (reversal). Claim: with the detected side, 1.0 ATR within 2h.
Tracks: NAS100 × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.00 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 3110 | 2086 | +0.001 | [-0.122, +0.124] | 0.9900 |
| high | 1446 | 1061 | +0.025 | [-0.159, +0.208] | 0.7924 |
| low | 646 | 529 | -0.127 | [-0.442, +0.187] | 0.4270 |
| mid | 1018 | 872 | +0.048 | [-0.224, +0.321] | 0.7278 |
| long | 1543 | 1543 | -0.112 | [-0.335, +0.111] | 0.3232 |
| short | 1567 | 1567 | +0.112 | [-0.120, +0.344] | 0.3423 |
| 1st half | 1555 | 1033 | +0.048 | [-0.125, +0.222] | 0.5855 |
| 2nd half | 1555 | 1053 | -0.047 | [-0.222, +0.128] | 0.6010 |
| NAS100@M5 | 3110 | 2086 | +0.001 | [-0.122, +0.124] | 0.9900 |

Reached 1.0 ATR: 78% of events vs 79% baseline (excess -0.005, 95% CI [-0.019, +0.009]).
FDR: p 0.9900, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 6462 bars of 744823; 3110 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 8 s._
