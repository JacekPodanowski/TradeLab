# vwap_reclaim_continuation · REJECTED

Intraday VWAP reclaim (loss) and continuation (continuation). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: NAS100 × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 95% CI top +0.04 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 15903 | 2418 | +0.015 | [-0.014, +0.045] | 0.3164 |
| high | 5205 | 1095 | +0.006 | [-0.040, +0.053] | 0.7874 |
| low | 5395 | 1149 | +0.037 | [-0.020, +0.094] | 0.2019 |
| mid | 5303 | 1354 | +0.001 | [-0.049, +0.052] | 0.9592 |
| long | 8012 | 2325 | -0.022 | [-0.081, +0.037] | 0.4560 |
| short | 7891 | 2295 | +0.053 | [-0.014, +0.120] | 0.1186 |
| 1st half | 7951 | 1217 | +0.018 | [-0.023, +0.059] | 0.3890 |
| 2nd half | 7952 | 1202 | +0.012 | [-0.030, +0.055] | 0.5749 |
| NAS100@M15 | 7205 | 2336 | +0.016 | [-0.019, +0.050] | 0.3729 |
| NAS100@M5 | 8698 | 2361 | +0.015 | [-0.019, +0.048] | 0.3930 |

Reached 0.5 ATR: 77% of events vs 76% baseline (excess +0.008, 95% CI [+0.002, +0.015]).
FDR: p 0.3164, BH q 0.7436 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 22886 bars of 993471; 15903 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 6 s._
