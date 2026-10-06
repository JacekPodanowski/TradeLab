# nas100_down_week_long · REJECTED

NAS100 long after a down week (reversal). Claim: with the detected side, 0.5 ATR within 5d.
Tracks: NAS100 × M30. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.07 R, 90% CI top +0.02 < 0.1; as a trade -0.09R after costs on 183

**Claim warning:** random bars reach the 0.5-ATR target first 64% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 209 | 209 | -0.066 | [-0.147, +0.016] | 0.1836 |
| high | 102 | 102 | -0.035 | [-0.152, +0.082] | 0.6217 |
| low | 61 | 61 | -0.092 | [-0.244, +0.059] | 0.3120 |
| mid | 46 | 46 | -0.098 | [-0.276, +0.080] | 0.3607 |
| long | 209 | 209 | -0.066 | [-0.147, +0.016] | 0.1836 |
| 1st half | 104 | 104 | -0.075 | [-0.191, +0.041] | 0.2847 |
| 2nd half | 105 | 105 | -0.056 | [-0.171, +0.059] | 0.4214 |
| NAS100@M30 | 209 | 209 | -0.066 | [-0.147, +0.016] | 0.1836 |

Target before stop: 64% of events vs 64% baseline (excess -0.006, 90% CI [-0.061, +0.049]).
FDR: p 0.1836, BH q 0.4634 over 106 tests (every formation ever tested, the untested at p = 1).
Detected on 209 bars of 130166; 209 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 183 trades, E -0.094R, 90% CI [-0.181, -0.007], PF 0.74, total -17.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M30 | 183 | -17.2 | 0.742 | 0 | ok |

_Run time 38 s._
