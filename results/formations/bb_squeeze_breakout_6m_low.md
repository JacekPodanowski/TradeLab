# bb_squeeze_breakout_6m_low · NEEDS_MORE_DATA

Bollinger-band squeeze breakout (bandwidth at 6-month low) (breakout). Claim: with the detected side, 2.2 ATR within 8 bars.
Tracks: BTCUSD, ETHUSD, SOLUSD, XRPUSD × H4. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: edge +0.38 R (q 0.015), +0.04R/trade, CI spans 0

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.2 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 194 | 165 | +0.379 | [+0.198, +0.560] | 0.0007 |
| high | 19 | 18 | +0.322 | [-0.203, +0.847] | 0.3015 |
| low | 129 | 113 | +0.279 | [+0.059, +0.500] | 0.0379 |
| mid | 46 | 44 | +0.681 | [+0.312, +1.050] | 0.0034 |
| long | 98 | 85 | +0.334 | [+0.078, +0.589] | 0.0326 |
| short | 96 | 82 | +0.425 | [+0.168, +0.681] | 0.0073 |
| 1st half | 97 | 86 | +0.297 | [+0.056, +0.539] | 0.0439 |
| 2nd half | 97 | 79 | +0.460 | [+0.185, +0.735] | 0.0067 |
| BTCUSD@H4 | 70 | 69 | +0.513 | [+0.228, +0.799] | 0.0038 |
| ETHUSD@H4 | 49 | 49 | +0.022 | [-0.308, +0.351] | 0.9127 |
| SOLUSD@H4 | 24 | 24 | +0.617 | [+0.065, +1.168] | 0.0678 |
| XRPUSD@H4 | 51 | 51 | +0.425 | [+0.078, +0.771] | 0.0451 |

Target before stop: 34% of events vs 20% baseline (excess +0.135, 90% CI [+0.076, +0.193]).
FDR: p 0.0007, BH q 0.0151 over 618 tests (every formation ever tested, the untested at p = 1).
Detected on 211 bars of 52448; 194 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 2.2 ATR, closed at the horizon), after costs: 193 trades, E +0.038R, 90% CI [-0.132, +0.207], PF 1.06, total +7.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 71 | +21.9 | 1.661 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 49 | -6.5 | 0.8 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@H4 | 22 | -1.9 | 0.875 | 2 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| XRPUSD@H4 | 51 | -6.3 | 0.808 | 3 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 14 s._
