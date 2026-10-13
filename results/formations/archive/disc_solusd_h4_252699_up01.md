# disc_solusd_h4_252699_up01 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (SOLUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top +0.02 < 0.1; as a trade -0.44R after costs on 869

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 555 | 555 | -0.060 | [-0.144, +0.023] | 0.2364 |
| high | 158 | 158 | -0.099 | [-0.250, +0.052] | 0.2807 |
| low | 249 | 249 | -0.086 | [-0.216, +0.044] | 0.2737 |
| mid | 148 | 148 | +0.025 | [-0.134, +0.184] | 0.7958 |
| long | 555 | 555 | -0.060 | [-0.144, +0.023] | 0.2364 |
| 1st half | 277 | 277 | -0.100 | [-0.216, +0.016] | 0.1571 |
| 2nd half | 278 | 278 | -0.021 | [-0.141, +0.100] | 0.7792 |
| SOLUSD@H4 | 555 | 555 | -0.060 | [-0.144, +0.023] | 0.2364 |

Target before stop: 18% of events vs 18% baseline (excess -0.008, 90% CI [-0.034, +0.019]).
FDR: p 0.2364, BH q 0.6801 over 513 tests (every formation ever tested, the untested at p = 1).
Detected on 2351 bars of 8616; 555 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 869 trades, E -0.439R, 90% CI [-0.498, -0.380], PF 0.38, total -381.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H4 | 869 | -381.3 | 0.383 | 3 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 2 s._
