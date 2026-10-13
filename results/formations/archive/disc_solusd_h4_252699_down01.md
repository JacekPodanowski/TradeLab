# disc_solusd_h4_252699_down01 · REJECTED

A steady rise of 1.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (SOLUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.08 R, 90% CI top +0.00 < 0.1; as a trade -0.50R after costs on 854

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 503 | 503 | -0.083 | [-0.169, +0.002] | 0.1071 |
| high | 155 | 155 | -0.117 | [-0.263, +0.029] | 0.1868 |
| low | 223 | 223 | -0.172 | [-0.299, -0.045] | 0.0261 |
| mid | 125 | 125 | +0.116 | [-0.067, +0.299] | 0.2960 |
| short | 503 | 503 | -0.083 | [-0.169, +0.002] | 0.1071 |
| 1st half | 251 | 251 | -0.035 | [-0.158, +0.087] | 0.6339 |
| 2nd half | 252 | 252 | -0.131 | [-0.250, -0.012] | 0.0694 |
| SOLUSD@H4 | 503 | 503 | -0.083 | [-0.169, +0.002] | 0.1071 |

Target before stop: 16% of events vs 18% baseline (excess -0.030, 90% CI [-0.057, -0.004]).
FDR: p 0.1071, BH q 0.5077 over 513 tests (every formation ever tested, the untested at p = 1).
Detected on 1904 bars of 8616; 503 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 854 trades, E -0.497R, 90% CI [-0.564, -0.429], PF 0.38, total -424.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H4 | 854 | -424.1 | 0.384 | 153 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 4 s._
