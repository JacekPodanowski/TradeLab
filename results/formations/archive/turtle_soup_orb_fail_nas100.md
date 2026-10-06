# turtle_soup_orb_fail_nas100 · NEEDS_MORE_DATA

Failed NY opening-range breakout on NAS100 ("turtle soup") (reversal). Claim: with the detected side, 1.0 ATR within 2h.
Tracks: NAS100 × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.00 ATR, q 0.990

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3110 | 2086 | +0.001 | [-0.102, +0.104] | 0.9876 |
| high | 1516 | 1130 | -0.063 | [-0.219, +0.092] | 0.5033 |
| low | 647 | 527 | -0.132 | [-0.371, +0.107] | 0.3630 |
| mid | 947 | 810 | +0.195 | [-0.046, +0.435] | 0.1830 |
| long | 1543 | 1543 | -0.101 | [-0.289, +0.086] | 0.3735 |
| short | 1567 | 1567 | +0.102 | [-0.093, +0.296] | 0.3889 |
| 1st half | 1555 | 1033 | +0.051 | [-0.094, +0.197] | 0.5607 |
| 2nd half | 1555 | 1053 | -0.049 | [-0.196, +0.097] | 0.5792 |
| NAS100@M5 | 3110 | 2086 | +0.001 | [-0.102, +0.104] | 0.9876 |

Reached 1.0 ATR: 78% of events vs 79% baseline (excess -0.006, 90% CI [-0.018, +0.006]).
FDR: p 0.9876, BH q 0.9900 over 77 tests (every formation ever tested, the untested at p = 1).
Detected on 6462 bars of 744823; 3110 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 9 s._
