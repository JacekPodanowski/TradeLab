# disc_solusd_h4_252699_up02 · REJECTED

A steady rise of 1.6 ATR over 12 bars, before a 2-ATR move up within 6 bars (SOLUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.12 R (q 0.200), but as a trade -0.32R after costs, 90% CI top -0.25 < 0 on 772

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 552 | 552 | +0.123 | [+0.035, +0.210] | 0.0214 |
| high | 169 | 169 | +0.106 | [-0.046, +0.258] | 0.2507 |
| low | 250 | 250 | +0.178 | [+0.043, +0.314] | 0.0302 |
| mid | 133 | 133 | +0.039 | [-0.138, +0.217] | 0.7141 |
| long | 552 | 552 | +0.123 | [+0.035, +0.210] | 0.0214 |
| 1st half | 276 | 276 | +0.031 | [-0.092, +0.154] | 0.6739 |
| 2nd half | 276 | 276 | +0.214 | [+0.089, +0.339] | 0.0050 |
| SOLUSD@H4 | 552 | 552 | +0.123 | [+0.035, +0.210] | 0.0214 |

Target before stop: 24% of events vs 18% baseline (excess +0.054, 90% CI [+0.024, +0.084]).
FDR: p 0.0214, BH q 0.2001 over 513 tests (every formation ever tested, the untested at p = 1).
Detected on 2312 bars of 8616; 552 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 772 trades, E -0.316R, 90% CI [-0.378, -0.253], PF 0.52, total -243.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H4 | 772 | -243.9 | 0.522 | 2 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 2 s._
