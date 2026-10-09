# close_location_dip_h4 · REJECTED

Close-location dip (H4 re-expression of the daily IBS claim) (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: US500, NAS100, GER40 × H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.03R after costs on 5265

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2857 | 1442 | -0.012 | [-0.051, +0.027] | 0.6155 |
| high | 1088 | 612 | -0.068 | [-0.130, -0.005] | 0.0757 |
| low | 952 | 605 | +0.043 | [-0.019, +0.105] | 0.2542 |
| mid | 817 | 586 | -0.002 | [-0.068, +0.064] | 0.9632 |
| long | 2857 | 1442 | -0.012 | [-0.051, +0.027] | 0.6155 |
| 1st half | 1428 | 743 | -0.019 | [-0.073, +0.035] | 0.5656 |
| 2nd half | 1429 | 699 | -0.005 | [-0.061, +0.051] | 0.8868 |
| GER40@H4 | 992 | 992 | -0.005 | [-0.056, +0.046] | 0.8817 |
| NAS100@H4 | 981 | 981 | -0.038 | [-0.089, +0.014] | 0.2309 |
| US500@H4 | 884 | 884 | +0.008 | [-0.046, +0.062] | 0.7971 |

Target before stop: 48% of events vs 47% baseline (excess +0.004, 90% CI [-0.016, +0.024]).
FDR: p 0.6155, BH q 0.8408 over 151 tests (every formation ever tested, the untested at p = 1).
Detected on 5375 bars of 50063; 2857 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 5265 trades, E -0.031R, 90% CI [-0.061, -0.002], PF 0.94, total -163.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 1611 | -66.0 | 0.914 | 14 | ok |
| NAS100@H4 | 1809 | -13.9 | 0.984 | 10 | ok |
| GER40@H4 | 1845 | -84.0 | 0.907 | 6 | ok |

_Run time 52 s._
