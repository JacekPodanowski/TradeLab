# nas100_stress_day_peak_fade · NEEDS_MORE_DATA

NAS100 stress-day afternoon peak fade (reversal). Claim: against the detected side, 2.0 ATR within 5 bars.
Tracks: NAS100 × M5. Tested 2026-10-22, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.19 R, q 0.462; as a trade +0.07R after costs on 120

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 120 | 120 | +0.194 | [-0.006, +0.394] | 0.1098 |
| high | 37 | 37 | +0.054 | [-0.291, +0.400] | 0.7920 |
| low | 50 | 50 | +0.373 | [+0.044, +0.702] | 0.0631 |
| mid | 33 | 33 | +0.080 | [-0.304, +0.463] | 0.7280 |
| short | 120 | 120 | +0.194 | [-0.006, +0.394] | 0.1098 |
| 1st half | 60 | 60 | -0.038 | [-0.308, +0.233] | 0.8174 |
| 2nd half | 60 | 60 | +0.426 | [+0.134, +0.717] | 0.0177 |
| NAS100@M5 | 120 | 120 | +0.194 | [-0.006, +0.394] | 0.1098 |

Target before stop: 28% of events vs 19% baseline (excess +0.094, 90% CI [+0.026, +0.162]).
FDR: p 0.1098, BH q 0.4622 over 598 tests (every formation ever tested, the untested at p = 1).
Detected on 120 bars of 778012; 120 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 120 trades, E +0.065R, 90% CI [-0.125, +0.255], PF 1.12, total +7.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 120 | +7.8 | 1.12 | 0 | ok |

_Run time 13 s._
